"""Frame-by-frame animation engine for the Kenji Shorts (from Part 36 on).

Everything is redrawn every frame with skia (smooth vector shapes, gradients, blur, glow):
rigged characters that breathe, blink, talk, walk and wave bendy rubber-hose arms and legs,
layered backgrounds with parallax, light glows and weather, a moving camera, and the same
text styles as before (safe.py), popping in screen space.

    pip install --break-system-packages skia-python        (done automatically on import)

Episode script outline (see ep36.py):

    from anim import *
    kenji = Human(KENJI, x=300, y=1500, s=0.55)
    kenji.at(0.0, pose="idle", expr="shock").at(1.2, pose="shrug", expr="smug", talk=1.5)
    mochi = Cat(x=760, y=1500, s=0.45, hat="santa")
    sc = Scene(2.4, bg=street_night, actors=[kenji, mochi], fg=[Snow(200)],
               items=[XS(...), CS(...)], cam=Cam((540, 960, 1.15), (540, 960, 1.0)))
    run("ep37", [sc, ...], score, check="--check" in sys.argv)

Coordinates are screen pixels at camera zoom 1 (1080x1920). Keep text out of the bottom
350 px and the right 150 px (items are checked like before).
"""
import math, os, random, subprocess, sys
import numpy as np

try:
    import skia
except ImportError:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "skia-python"], check=True)
    import skia

sys.path.insert(0, "/home/claude/video")
from safe import XS, CS, TS, BS, SX, SAFE_R, SAFE_B, text_block, ARCH, ANTON  # noqa: F401  (text styles)

W, H, FPS = 1080, 1920, 30
INK = (30, 20, 25)
WHITE = (255, 255, 255)
SMOOTH = False          # story mode: softer pose changes, real blinks, fluid keyframes (call smooth_mode())
_NOBLINK = False


def smooth_mode(on=True):
    """Cinematic motion for slow story episodes. Call once at the top of epN.py, before building scenes."""
    global SMOOTH
    SMOOTH = on


def _lid(phase, d=0.22):
    """Eyelid opening 0..1 for a blink that starts at phase 0 (a smooth close and open)."""
    return 1.0 if phase >= d else 0.5 + 0.5 * math.cos(2 * math.pi * phase / d)


# =============================================================== basics
def C(c, a=255):
    if len(c) == 4:
        return skia.Color(int(c[0]), int(c[1]), int(c[2]), int(c[3]))
    return skia.Color(int(c[0]), int(c[1]), int(c[2]), int(a))


def shade(c, k):
    """k<1 darker, k>1 lighter."""
    if k < 1:
        return tuple(int(v * k) for v in c[:3])
    return tuple(int(v + (255 - v) * (k - 1)) for v in c[:3])


def fillp(c, a=255, blur=0):
    p = skia.Paint(Color=C(c, a), AntiAlias=True)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def strokep(c, w, a=255, cap=True):
    return skia.Paint(Color=C(c, a), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                      StrokeCap=skia.Paint.kRound_Cap if cap else skia.Paint.kButt_Cap,
                      StrokeJoin=skia.Paint.kRound_Join)


def lerp(a, b, k):
    if isinstance(a, (tuple, list)):
        return tuple(lerp(x, y, k) for x, y in zip(a, b))
    return a + (b - a) * k


def smooth(k):
    k = max(0.0, min(1.0, k))
    return k * k * (3 - 2 * k)


def ease_out_back(k):
    c1 = 1.70158
    c3 = c1 + 1
    return 1 + c3 * (k - 1) ** 3 + c1 * (k - 1) ** 2


def wobble(t, seed=0.0, f=1.0):
    """Smooth deterministic noise in [-1, 1]."""
    return (math.sin(t * 1.7 * f + seed) * 0.5 + math.sin(t * 2.9 * f + seed * 1.3) * 0.3 +
            math.sin(t * 4.3 * f + seed * 2.1) * 0.2)


def draw(cv, path, fill, outline=INK, w=6, a=255):
    if fill is not None:
        cv.drawPath(path, fillp(fill, a))
    if outline is not None and w:
        cv.drawPath(path, strokep(outline, w, a))


def ell(cx, cy, rx, ry):
    p = skia.Path()
    p.addOval(skia.Rect(cx - rx, cy - ry, cx + rx, cy + ry))
    return p


def rrect(x0, y0, x1, y1, r):
    p = skia.Path()
    p.addRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), r, r))
    return p


def poly(pts, close=True):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    if close:
        p.close()
    return p


def blob(pts):
    """Closed smooth curve through points (Catmull-Rom -> cubic)."""
    n = len(pts)
    p = skia.Path()
    p.moveTo(*pts[0])
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        p.cubicTo(*c1, *c2, *p2)
    p.close()
    return p


def tube(cv, a, ctrl, b, width, color, ow=6, cap=True):
    """Rubber-hose limb: quadratic curve a -> b bending through ctrl."""
    p = skia.Path()
    p.moveTo(*a)
    p.quadTo(*ctrl, *b)
    cv.drawPath(p, strokep(INK, width + ow * 2, cap=cap))
    cv.drawPath(p, strokep(color, width, cap=cap))


def glow(cv, x, y, r, color, a=150):
    cv.drawCircle(x, y, r, fillp(color, a, blur=r * 0.6))


def shadow(cv, x, y, rx, ry=None, a=70):
    cv.drawOval(skia.Rect(x - rx, y - (ry or rx * 0.18), x + rx, y + (ry or rx * 0.18)), fillp((0, 0, 0), a, blur=10))


_TF = {}


def font(path=ANTON):
    if path not in _TF:
        _TF[path] = skia.Typeface.MakeFromFile(path)
    return _TF[path]


def text(cv, s, x, y, size, color, path=ANTON, stroke=0, scol=INK, align="c"):
    f = skia.Font(font(path), size)
    w = f.measureText(s)
    x0 = x - w / 2 if align == "c" else x
    blob_ = skia.TextBlob.MakeFromString(s, f)
    if stroke:
        cv.drawTextBlob(blob_, x0, y + size * 0.35, strokep(scol, stroke))
    cv.drawTextBlob(blob_, x0, y + size * 0.35, fillp(color))


# =============================================================== animation tracks
class Track:
    """Keyframed value: [(t, v), ...]; eased between keys."""

    def __init__(self, v0):
        self.k = [(0.0, v0)]

    def set(self, t, v, dur=0.35):
        """Move to v starting at t, arriving at t+dur."""
        last = self(t)
        self.k = [kv for kv in self.k if kv[0] < t] + [(t, last), (t + dur, v)]
        return self

    def __call__(self, t):
        k = self.k
        if t <= k[0][0]:
            return k[0][1]
        for (t0, v0), (t1, v1) in zip(k, k[1:]):
            if t0 <= t <= t1:
                if SMOOTH and len(k) > 2:
                    return self._fluid(t)
                return v0 if t1 == t0 else lerp(v0, v1, smooth((t - t0) / (t1 - t0)))
        return k[-1][1]

    def _fluid(self, t):
        """Monotone cubic through all keys: no stop-and-go at the middle keys, no overshoot."""
        k = self.k
        i = next(i for i in range(len(k) - 1) if k[i][0] <= t <= k[i + 1][0])

        def one(g):
            def slope(j):
                h = k[j + 1][0] - k[j][0]
                return (g(k[j + 1][1]) - g(k[j][1])) / h if h > 1e-9 else 0.0

            def tan(j):
                if j == 0 or j == len(k) - 1:
                    return 0.0
                a, b = slope(j - 1), slope(j)
                return 0.0 if a * b <= 0 else 2 * a * b / (a + b)
            h = k[i + 1][0] - k[i][0]
            if h < 1e-9:
                return g(k[i + 1][1])
            u = (t - k[i][0]) / h
            a, b = g(k[i][1]), g(k[i + 1][1])
            return ((2 * u ** 3 - 3 * u * u + 1) * a + (u ** 3 - 2 * u * u + u) * h * tan(i) +
                    (-2 * u ** 3 + 3 * u * u) * b + (u ** 3 - u * u) * h * tan(i + 1))
        v = k[i][1]
        if isinstance(v, (tuple, list)):
            return tuple(one(lambda q, n=n: q[n]) for n in range(len(v)))
        return one(lambda q: q)


class Steps:
    """Piecewise-constant value with the time it last changed (for crossfades)."""

    def __init__(self, v0):
        self.k = [(-99.0, v0)]

    def set(self, t, v):
        self.k = [kv for kv in self.k if kv[0] < t] + [(t, v)]

    def __call__(self, t):
        cur, since, prev = self.k[0][1], -99.0, self.k[0][1]
        for tt, v in self.k:
            if tt <= t:
                prev, cur, since = cur, v, tt
        return cur, prev, t - since


class Actor:
    def __init__(self, x, y, s, flip=False):
        self.x, self.y, self.s = Track(x), Track(y), Track(s)
        self.flip = Steps(flip)
        self.talks = []          # [(t0, t1)]
        self.walks = []          # [(t0, t1)]
        self.hidden = []         # [(t0, t1)]
        self.rot = Track(0.0)
        self.z = 0

    def at(self, t, x=None, y=None, s=None, move=0.5, flip=None, talk=None, walk=None, rot=None, hide=None, **kw):
        """Change things at time t. x/y/s glide over `move` seconds; talk/walk/hide = duration."""
        if x is not None:
            self.x.set(t, x, move)
        if y is not None:
            self.y.set(t, y, move)
        if s is not None:
            self.s.set(t, s, move)
        if rot is not None:
            self.rot.set(t, rot, move)
        if flip is not None:
            self.flip.set(t, flip)
        if talk:
            self.talks.append((t, t + talk))
        if walk:
            self.walks.append((t, t + walk))
        if hide:
            self.hidden.append((t, t + hide))
        for k, v in kw.items():
            getattr(self, k).set(t, v)
        return self

    def talking(self, t):
        return any(a <= t < b for a, b in self.talks)

    def walking(self, t):
        return any(a <= t < b for a, b in self.walks)

    def render(self, cv, t):
        if any(a <= t < b for a, b in self.hidden):
            return
        cv.save()
        cv.translate(self.x(t), self.y(t))
        r = self.rot(t)
        if r:
            cv.rotate(r)
        s = self.s(t)
        cv.scale(-s if self.flip(t)[0] else s, s)
        self.draw(cv, t)
        cv.restore()


# =============================================================== humans
KENJI = dict(skin=(255, 222, 196), hair=(38, 42, 78), hair_hi=(80, 92, 160), hair_style="spiky",
             top=(255, 112, 60), top_sh=(220, 78, 40), pants=(58, 66, 110), shoes=(245, 245, 250),
             sole=(220, 60, 60), eye=(60, 100, 190), hood=True)
MOM = dict(skin=(255, 222, 196), hair=(220, 220, 230), hair_hi=(245, 245, 250), hair_style="bun",
           top=(178, 96, 194), top_sh=(140, 70, 156), pants=(95, 70, 120), shoes=(120, 60, 70),
           sole=(80, 40, 50), eye=(90, 60, 40), glasses=True, pearls=True, apron=False)
GERALD = dict(skin=(250, 215, 185), hair=(225, 225, 230), hair_hi=(245, 245, 250), hair_style="bald",
              top=(48, 58, 100), top_sh=(32, 40, 72), pants=(40, 46, 80), shoes=(30, 30, 35), sole=(20, 20, 20),
              eye=(60, 60, 70), mustache=True, tie=(210, 40, 50), sash=True)
HANA = dict(skin=(255, 226, 200), hair=(120, 62, 40), hair_hi=(170, 100, 70), hair_style="bob",
            top=(240, 82, 124), top_sh=(200, 55, 95), pants=(60, 60, 90), shoes=(250, 250, 250), sole=(240, 80, 120),
            eye=(90, 50, 30))

# hand targets (right side; the left mirrors) relative to feet, for a 0..1 body.
POSES = {
    "idle": ((150, -270), (150, -270)), "hips": ((112, -300), (112, -300)), "cheer": ((185, -760), (185, -760)),
    "wave": ((215, -690), (150, -270)), "shrug": ((235, -480), (235, -480)), "point": ((330, -470), (150, -270)),
    "hold": ((70, -330), (70, -330)), "facepalm": ((25, -575), (150, -270)), "think": ((45, -505), (95, -330)),
    "cold": ((-60, -370), (-60, -370)), "panic": ((170, -720), (170, -720)), "type": ((95, -360), (95, -360)),
    "present": ((260, -400), (260, -400)), "beg": ((40, -430), (40, -430)), "phone": ((265, -470), (150, -270)),
}


class Human(Actor):
    """Chibi human, about 800*s px tall, origin at the feet."""

    def __init__(self, style=KENJI, x=540, y=1500, s=0.5, flip=False, seed=0.0):
        super().__init__(x, y, s, flip)
        self.st = style
        self.pose = Steps("idle")
        self.expr = Steps("neutral")
        self.look = Track((0.0, 0.0))
        self.seed = seed
        self.prop = Steps(None)      # callable(cv, hand_r, hand_l, t) drawn over the hands

    def _hands(self, t):
        cur, prev, since = self.pose(t)
        k = smooth(since / (0.6 if SMOOTH else 0.28))
        out = []
        for side in (0, 1):
            a = POSES.get(prev, POSES["idle"])[side]
            b = POSES.get(cur, POSES["idle"])[side]
            hx, hy = lerp(a, b, k)
            if cur == "wave" and side == 0:
                hx += 45 * math.sin(t * 12)
            if cur == "panic":
                hx += 18 * math.sin(t * 30 + side * 2)
                hy += 12 * math.sin(t * 25 + side)
            if cur in ("idle", "hips"):
                hy += 6 * math.sin(t * 2.6 + side)
            if cur == "cold":
                hx += 5 * math.sin(t * 40 + side * 3)
            out.append((hx, hy))
        return out

    def draw(self, cv, t):
        S = self.st
        expr = self.expr(t)[0]
        walking = self.walking(t)
        ph = (t + self.seed) * (6.5 if SMOOTH else 9.0)
        breath = math.sin((t + self.seed) * 2.6)
        bob = -10 * abs(math.sin(ph)) if walking else 3 * breath
        shiver = 4 * math.sin(t * 45) if self.pose(t)[0] == "cold" else 0
        shadow(cv, 0, 0, 170)
        # ---- legs
        for side in (-1, 1):
            fx = side * 52 + (side * 44 * math.sin(ph) if walking else 0)
            fy = -(max(0, 30 * math.cos(ph + (0 if side > 0 else math.pi))) if walking else 0)
            hip = (side * 42, -250 + bob)
            ctrl = ((hip[0] + fx) / 2 + side * 12, (hip[1] + fy) / 2)
            tube(cv, hip, ctrl, (fx, fy - 18), 58, S["pants"])
            draw(cv, ell(fx + side * 10, fy - 10, 52, 26), S["shoes"])
            cv.drawPath(rrect(fx + side * 10 - 50, fy - 2, fx + side * 10 + 50, fy + 12, 6), fillp(S["sole"]))
        cv.save()
        cv.translate(shiver, bob)
        # ---- torso (hoodie / cardigan / suit)
        sy = 1 + 0.018 * breath
        cv.save()
        cv.translate(0, -250)
        cv.scale(1, sy)
        torso = blob([(-120, -170), (0, -192), (120, -170), (128, -60), (102, 12), (0, 22), (-102, 12), (-128, -60)])
        draw(cv, torso, S["top"], w=7)
        cv.save()
        cv.clipPath(torso, doAntiAlias=True)
        cv.drawPath(ell(115, -60, 70, 160), fillp(S["top_sh"]))
        if S.get("hood"):
            cv.drawPath(rrect(-60, -40, 60, 10, 20), fillp(S["top_sh"]))        # pocket
        if S.get("sash"):
            cv.drawPath(poly([(-110, -170), (-70, -180), (120, 0), (80, 20)]), fillp((245, 245, 245)))
        cv.restore()
        draw(cv, torso, None, w=7)
        if S.get("tie"):
            draw(cv, poly([(-14, -180), (14, -180), (22, -70), (0, -50), (-22, -70)]), S["tie"], w=4)
        if S.get("pearls"):
            for i in range(9):
                a = math.pi * (0.15 + 0.7 * i / 8)
                draw(cv, ell(95 * math.cos(a), -185 + 70 * math.sin(a), 10, 10), (250, 248, 240), w=3)
        if S.get("hood"):
            for sd in (-1, 1):
                cv.drawPath(poly([(sd * 25, -178), (sd * 30, -110)], close=False), strokep((250, 240, 230), 6))
        cv.restore()
        # ---- arms (rubber hose)
        hands = self._hands(t)
        for side, (hx, hy) in zip((1, -1), hands):
            sh = (side * 112, -398 + bob * 0)
            hand = (side * hx, hy)
            mx, my = (sh[0] + hand[0]) / 2, (sh[1] + hand[1]) / 2
            dx, dy = hand[0] - sh[0], hand[1] - sh[1]
            L = math.hypot(dx, dy) + 1e-6
            bend = 55 * side
            ctrl = (mx - dy / L * bend + side * 20, my + dx / L * bend * 0.3 + 25)
            tube(cv, sh, ctrl, hand, 44, S["top"])
            draw(cv, ell(hand[0], hand[1], 30, 30), S["skin"], w=6)
        # ---- head
        tilt = 0.05 * wobble(t, self.seed) + (0.12 if expr in ("sad",) else 0)
        cv.save()
        cv.translate(0, -560 + 4 * breath)
        cv.rotate(math.degrees(tilt) * 0.6)
        self._head(cv, t, expr)
        cv.restore()
        p = self.prop(t)[0]
        if p:
            p(cv, (hands[0][0], hands[0][1]), (-hands[1][0], hands[1][1]), t)
        cv.restore()

    def _head(self, cv, t, expr):
        S = self.st
        hs = S["hair_style"]
        # back hair
        if hs == "bob":
            draw(cv, blob([(-175, -40), (-150, -190), (0, -250), (150, -190), (175, -40), (160, 120), (0, 80), (-160, 120)]), S["hair"])
        if hs == "bun":
            draw(cv, ell(0, -210, 85, 70), S["hair"])
            draw(cv, ell(0, -40, 175, 175), S["hair"])
        for sd in (-1, 1):
            draw(cv, ell(sd * 152, 10, 28, 38), S["skin"], w=6)
        face = blob([(-150, -60), (-120, -165), (0, -195), (120, -165), (150, -60), (128, 70), (60, 135), (0, 148), (-60, 135), (-128, 70)])
        draw(cv, face, S["skin"], w=7)
        # hair front
        sway = 6 * wobble(t * 1.3, self.seed + 1)
        if hs == "spiky":
            pts = [(-160, -20), (-215, -120 + sway), (-150, -150), (-205, -250 + sway), (-90, -215), (-85, -320 + sway),
                   (-10, -235), (40, -330 + sway), (75, -230), (175, -290 + sway), (140, -165), (220, -150 + sway),
                   (158, -40), (120, -120), (60, -80), (30, -140), (-20, -70), (-60, -140), (-110, -60)]
            draw(cv, blob(pts) if False else poly(pts), S["hair"], w=7)
            hl = skia.Path(); hl.moveTo(-95, -175); hl.quadTo(-40, -215, 20, -200)
            cv.drawPath(hl, strokep(S["hair_hi"], 10, 170))
        elif hs == "bob":
            draw(cv, blob([(-160, -30), (-130, -170), (0, -215), (130, -170), (160, -30), (100, -110), (0, -90), (-100, -110)]), S["hair"])
        elif hs == "bun":
            draw(cv, blob([(-165, 0), (-140, -150), (0, -205), (140, -150), (165, 0), (110, -120), (0, -140), (-110, -120)]), S["hair"])
        elif hs == "bald":
            for sd in (-1, 1):
                draw(cv, ell(sd * 130, -40, 36, 60), S["hair"], w=4)
        # eyes
        blink = ((t + self.seed * 3.1 + 1.7) % 3.4) < 0.12
        lid = 1.0
        if SMOOTH:          # eyes also close for an instant while the expression changes
            lid = min(_lid((t + self.seed * 3.1 + 1.7) % 3.4), _lid(max(0, self.expr(t)[2] + .09), .2))
            blink = lid < 0.18
        if getattr(self, "noblink", False):   # staring contests (Part 126)
            blink, lid = False, 1.0
        lx, ly = self.look(t)
        ey = -20
        for sd in (-1, 1):
            ex = sd * 62
            if expr == "joy" or blink or expr == "sleep":
                cv.drawPath(self._arc(ex, ey + 5, 32, 18 if expr == "joy" else 2, up=(expr == "joy")), strokep(INK, 9))
                continue
            rx, ry = (36, 46) if expr != "shock" else (40, 54)
            if lid < 1:
                cv.save(); cv.translate(0, ey + 8); cv.scale(1, lid); cv.translate(0, -ey - 8)
            draw(cv, ell(ex, ey, rx, ry), WHITE, w=6)
            if expr == "shock":
                draw(cv, ell(ex + lx * 8, ey + ly * 8, 11, 11), INK, w=0)
            else:
                draw(cv, ell(ex + lx * 12, ey + 6 + ly * 10, 24, 32), S["eye"], w=0)
                draw(cv, ell(ex + lx * 12, ey + 8 + ly * 10, 13, 18), INK, w=0)
                draw(cv, ell(ex + lx * 12 - 9, ey - 6 + ly * 10, 8, 10), WHITE, w=0)
            if expr in ("smug", "tired"):          # heavy lids
                cv.save()
                cv.clipPath(ell(ex, ey, rx + 2, ry + 2), doAntiAlias=True)
                cv.drawRect(skia.Rect(ex - 50, ey - 60, ex + 50, ey - 2), fillp(S["skin"]))
                cv.restore()
                cv.drawPath(poly([(ex - 38, ey - 2), (ex + 38, ey - 2)], close=False), strokep(INK, 8))
            if lid < 1:
                cv.restore()
        # brows
        for sd in (-1, 1):
            ex = sd * 62
            if expr in ("angry", "shout", "intense"):
                a, b = (ex - sd * 36, -66), (ex + sd * 36, -92)
            elif expr in ("sad", "worried", "beg"):
                a, b = (ex - sd * 36, -100), (ex + sd * 36, -74)
            elif expr == "shock":
                a, b = (ex - 34, -112), (ex + 34, -112)
            else:
                a, b = (ex - 34, -86), (ex + 34, -90)
            cv.drawPath(poly([a, b], close=False), strokep(S["hair"] if S["hair_style"] != "bald" else (150, 150, 160), 10))
        if S.get("glasses"):
            for sd in (-1, 1):
                cv.drawPath(ell(sd * 62, ey, 50, 50), strokep(INK, 6))
            cv.drawPath(poly([(-12, ey - 4), (12, ey - 4)], close=False), strokep(INK, 6))
        # cheeks
        for sd in (-1, 1):
            cv.drawPath(ell(sd * 100, 50, 26, 13), fillp((255, 150, 160), 130))
        # mouth
        talk = self.talking(t)
        open_ = (0.35 + 0.65 * abs(math.sin(t * (10 if SMOOTH else 17)))) if talk else 0.0
        my = 85
        if S.get("mustache"):
            draw(cv, blob([(-80, 55), (-30, 40), (0, 52), (30, 40), (80, 55), (60, 75), (0, 66), (-60, 75)]), (235, 235, 240), w=5)
            my = 100
        if expr in ("shock", "shout") or (talk and expr != "joy"):
            h = 14 + 30 * (open_ if talk else 1.0) * (1.2 if expr in ("shock", "shout") else 1)
            draw(cv, ell(0, my, 26 if expr != "shout" else 38, h), (120, 30, 40), w=6)
            cv.drawPath(ell(0, my + h * 0.5, 16, h * 0.35), fillp((240, 110, 120)))
        elif expr in ("joy", "smile", "smug"):
            p = skia.Path()
            p.moveTo(-40, my - 8)
            p.quadTo(0, my + (40 if expr == "joy" else 25) + (10 * open_), 40, my - 8)
            if expr == "joy":
                p.close()
                draw(cv, p, (120, 30, 40), w=6)
            else:
                cv.drawPath(p, strokep(INK, 7))
        elif expr in ("sad", "worried", "beg"):
            cv.drawPath(self._arc(0, my + 12, 26, 12, up=True), strokep(INK, 7))
        else:
            cv.drawPath(poly([(-22, my), (22, my)], close=False), strokep(INK, 7))
        if expr in ("shock", "worried", "panic"):
            draw(cv, blob([(170, -120), (185, -70), (170, -50), (155, -70)]), (150, 210, 255), w=4)

    @staticmethod
    def _arc(x, y, rx, ry, up=True):
        """up=True: an upside-down U (happy closed eye / frown); False: a U."""
        p = skia.Path()
        p.moveTo(x - rx, y)
        p.quadTo(x, y - 2 * ry if up else y + 2 * ry, x + rx, y)
        return p


# =============================================================== Mochi
CAT_C = (250, 238, 218)
CAT_SH = (232, 210, 182)
PATCH = (238, 160, 88)


class Cat(Actor):
    """Mochi. Sitting height about 560*s px, origin at the feet."""

    def __init__(self, x=700, y=1500, s=0.45, flip=False, hat=None, acc=(), seed=2.0):
        super().__init__(x, y, s, flip)
        self.expr = Steps("neutral")
        self.hat = Steps(hat)
        self.acc = acc
        self.seed = seed
        self.look = Track((0.0, 0.0))
        self.tailspeed = Track(1.0)

    def draw(self, cv, t):
        expr = self.expr(t)[0]
        walking = self.walking(t)
        breath = math.sin((t + self.seed) * 2.2)
        ph = (t + self.seed) * 10
        bob = -8 * abs(math.sin(ph)) if walking else 0
        shadow(cv, 0, 0, 170)
        # tail: travelling wave, bendy
        ts = self.tailspeed(t)
        pts = []
        x, y, ang = 120, -70, -0.3
        for i in range(14):
            u = i / 13
            ang += 0.16 + 0.32 * math.sin((t + self.seed) * 3.2 * ts - u * 3.5) * u
            x += 24 * math.cos(ang)
            y -= 24 * math.sin(ang) * 1.0
            pts.append((x, y))
        tp = skia.Path()
        tp.moveTo(120, -70)
        for q in pts:
            tp.lineTo(*q)
        cv.drawPath(tp, strokep(INK, 52))
        cv.drawPath(tp, strokep(CAT_C, 38))
        tip = skia.Path()
        tip.moveTo(*pts[-4])
        for q in pts[-3:]:
            tip.lineTo(*q)
        cv.drawPath(tip, strokep(PATCH, 38))
        cv.save()
        cv.translate(0, bob)
        # haunches + body
        for sd in (-1, 1):
            draw(cv, ell(sd * 112, -62, 72, 62), CAT_C, w=7)
        body = blob([(-150, -40), (-130, -200), (0, -250 - 6 * breath), (130, -200), (150, -40), (0, -5)])
        draw(cv, body, CAT_C, w=7)
        cv.save()
        cv.clipPath(body, doAntiAlias=True)
        cv.drawPath(ell(0, -110, 72, 105), fillp(WHITE))
        cv.drawPath(ell(150, -120, 60, 150), fillp(CAT_SH))
        cv.restore()
        draw(cv, body, None, w=7)
        # front paws
        for sd in (-1, 1):
            lift = (max(0, 22 * math.sin(ph + (0 if sd > 0 else math.pi))) if walking else 0)
            draw(cv, ell(sd * 52, -14 - lift, 40, 26), WHITE, w=6)
        if "tie" in self.acc:
            draw(cv, poly([(-16, -230), (16, -230), (26, -140), (0, -112), (-26, -140)]), (220, 40, 60), w=5)
        if "scarf" in self.acc:
            draw(cv, rrect(-120, -262, 120, -222, 20), (210, 40, 50), w=5)
            draw(cv, rrect(60, -240, 100, -150, 14), (210, 40, 50), w=5)
        # head
        tilt = 4 * wobble(t, self.seed) + (10 if expr == "smug" else 0)
        cv.save()
        cv.translate(0, -330 + 3 * breath)
        cv.rotate(tilt)
        twitch = 8 if ((t + self.seed) % 2.7) < 0.15 else 0
        for sd in (-1, 1):
            e = poly([(sd * 55, -110), (sd * (150 + twitch), -215 - twitch), (sd * 150, -45)])
            draw(cv, e, CAT_C, w=7)
            cv.drawPath(poly([(sd * 82, -100), (sd * 138, -180), (sd * 136, -70)]), fillp((255, 175, 185)))
        head = blob([(-170, -10), (-140, -120), (0, -150), (140, -120), (170, -10), (150, 70), (70, 120), (0, 128),
                     (-70, 120), (-150, 70)])
        draw(cv, head, CAT_C, w=7)
        cv.save()
        cv.clipPath(head, doAntiAlias=True)
        cv.drawPath(ell(85, -105, 75, 62), fillp(PATCH))
        cv.restore()
        draw(cv, head, None, w=7)
        # eyes
        blink = ((t + self.seed * 1.7 + 2.2) % 4.1) < 0.12
        lid = 1.0
        if SMOOTH:
            lid = min(_lid((t + self.seed * 1.7 + 2.2) % 4.1, .26), _lid(max(0, self.expr(t)[2] + .09), .2))
            blink = lid < 0.18
        if getattr(self, "noblink", False):   # staring contests (Part 126)
            blink, lid = False, 1.0
        lx, ly = self.look(t)
        for sd in (-1, 1):
            ex, ey = sd * 66, -12
            if blink or expr in ("sleep", "happy"):
                p = skia.Path()
                p.moveTo(ex - 30, ey)
                p.quadTo(ex, ey + (-26 if expr == "happy" else 14), ex + 30, ey)
                cv.drawPath(p, strokep(INK, 8))
                continue
            rx, ry = (34, 40) if expr != "shock" else (40, 48)
            if lid < 1:
                cv.save(); cv.translate(0, ey + 6); cv.scale(1, lid); cv.translate(0, -ey - 6)
            draw(cv, ell(ex, ey, rx, ry), (130, 200, 95), w=6)
            pw = 9 if expr != "shock" else 6
            draw(cv, ell(ex + lx * 8, ey + ly * 8, pw, 30 if expr != "shock" else 14), INK, w=0)
            draw(cv, ell(ex + lx * 8 - 10, ey - 14 + ly * 8, 8, 9), WHITE, w=0)
            if expr in ("smug", "stare", "unimpressed"):
                cut = ey - 4 if expr == "smug" else ey - 14
                cv.save()
                cv.clipPath(ell(ex, ey, rx + 2, ry + 2), doAntiAlias=True)
                cv.drawRect(skia.Rect(ex - 50, ey - 60, ex + 50, cut), fillp(CAT_C))
                cv.restore()
                cv.drawPath(poly([(ex - 36, cut), (ex + 36, cut)], close=False), strokep(INK, 8))
            if lid < 1:
                cv.restore()
        if "glasses" in self.acc:
            for sd in (-1, 1):
                draw(cv, rrect(sd * 66 - 52, -45, sd * 66 + 52, 20, 16), (20, 20, 30), w=5)
            cv.drawPath(poly([(-14, -20), (14, -20)], close=False), strokep(INK, 7))
        # nose, mouth, whiskers
        draw(cv, poly([(-13, 42), (13, 42), (0, 56)]), (255, 135, 155), w=3)
        talk = self.talking(t)
        if talk or expr == "shock":
            o = 12 + 14 * abs(math.sin(t * 15)) if talk else 22
            draw(cv, ell(0, 76, 16, o), (130, 40, 55), w=5)
        else:
            p = skia.Path()
            p.moveTo(-26, 62)
            p.quadTo(-13, 80, 0, 62)
            p.quadTo(13, 80, 26, 62)
            cv.drawPath(p, strokep(INK, 6))
        for sd in (-1, 1):
            for k, dy in enumerate((40, 60)):
                cv.drawPath(poly([(sd * 75, dy), (sd * 170, dy - 14 + k * 16)], close=False), strokep(INK, 3))
        hat = self.hat(t)[0]
        if hat == "santa":
            sw = 12 * math.sin((t + self.seed) * 3)
            draw(cv, blob([(-125, -120), (0, -175), (125, -120), (110, -150), (90 + sw, -260), (170 + sw, -300), (40, -215), (-110, -150)]), (215, 40, 50), w=7)
            draw(cv, ell(178 + sw, -300, 30, 30), WHITE, w=6)
            draw(cv, rrect(-145, -150, 145, -100, 25), WHITE, w=6)
        elif hat == "crown":
            draw(cv, poly([(-80, -128), (-80, -205), (-40, -160), (0, -225), (40, -160), (80, -205), (80, -128)]), (255, 215, 50), w=6)
        cv.restore()
        cv.restore()


# =============================================================== pigeon
GREY, GREY_SH, NECK = (152, 158, 175), (118, 124, 142), (110, 190, 170)


class Pigeon(Actor):
    """Side view, faces right (flip=True faces left). About 330*s px tall."""

    def __init__(self, x=540, y=1500, s=0.6, flip=False, mask=False, band=False, seed=1.0):
        super().__init__(x, y, s, flip)
        self.mask = Steps(mask)
        self.band = band
        self.seed = seed
        self.flap = []          # [(t0, t1)]
        self.expr = Steps("neutral")

    def draw(self, cv, t):
        walking = self.walking(t)
        flapping = any(a <= t < b for a, b in self.flap)
        ph = (t + self.seed) * 8
        shadow(cv, 0, 0, 110)
        # legs
        for k, sd in enumerate((-1, 1)):
            off = 22 * math.sin(ph + k * math.pi) if walking else 0
            cv.drawPath(poly([(sd * 22, -70), (sd * 22 + off, -6)], close=False), strokep((255, 140, 125), 9))
            cv.drawPath(poly([(sd * 22 + off - 18, -4), (sd * 22 + off + 22, -4)], close=False), strokep((255, 140, 125), 8))
        breath = math.sin((t + self.seed) * 2.4)
        cv.save()
        cv.translate(0, 2 * breath)
        draw(cv, poly([(-90, -110), (-215, -80), (-205, -45), (-80, -70)]), GREY_SH, w=6)     # tail
        draw(cv, ell(0, -120, 125, 82), GREY, w=7)
        # wing
        if flapping:
            up = math.sin(t * 30)
            draw(cv, poly([(-60, -140), (40, -150), (10 - 30 * up, -150 - 170 * up), (-110, -150 - 120 * up)]), GREY_SH, w=6)
        else:
            draw(cv, blob([(-95, -120), (30, -150), (55, -110), (-30, -70), (-100, -80)]), GREY_SH, w=6)
            for k in range(2):
                cv.drawPath(poly([(-70, -110 + k * 20), (10, -118 + k * 18)], close=False), strokep((80, 80, 100), 6))
        # neck + head (pigeon bob: head pushes forward then holds while walking)
        hb = ((ph / (2 * math.pi)) % 1) if walking else 0.5
        hx = 70 + (28 * hb if walking else 4 * math.sin((t + self.seed) * 1.7))
        draw(cv, ell(55, -175, 58, 60), NECK, w=6)
        hy = -232
        draw(cv, ell(hx, hy, 58, 54), GREY, w=7)
        draw(cv, poly([(hx + 52, hy - 4), (hx + 104, hy + 8), (hx + 52, hy + 20)]), (250, 205, 70), w=5)
        if self.mask(t)[0]:
            draw(cv, rrect(hx - 40, hy - 40, hx + 56, hy + 4, 12), (240, 120, 180), w=5)
        else:
            blink = ((t + self.seed * 2.3 + 1.1) % 3.1) < 0.12
            if blink:
                cv.drawPath(poly([(hx + 8, hy - 12), (hx + 40, hy - 12)], close=False), strokep(INK, 7))
            else:
                draw(cv, ell(hx + 24, hy - 12, 15, 15), (255, 140, 60), w=4)
                draw(cv, ell(hx + 26, hy - 12, 6, 6), INK, w=0)
            if self.expr(t)[0] == "angry":
                cv.drawPath(poly([(hx + 4, hy - 38), (hx + 44, hy - 26)], close=False), strokep(INK, 8))
        if self.band:
            draw(cv, rrect(hx - 50, hy - 46, hx + 50, hy - 28, 6), (230, 30, 50), w=4)
        cv.restore()


# =============================================================== props
class Prop(Actor):
    """Anything drawn by a function f(cv, t) in local coords (origin at its base)."""

    def __init__(self, f, x=540, y=1500, s=1.0, flip=False, z=0):
        super().__init__(x, y, s, flip)
        self.f = f
        self.z = z

    def draw(self, cv, t):
        self.f(cv, t)


def box_prop(label="FREE", sub="(bites)", w=560, h=330):
    def f(cv, t):
        draw(cv, poly([(-w / 2, -h), (-w / 2 - 80, -h - 90), (-w / 2 + 70, -h - 80), (-w / 2 + 110, -h)]), (222, 172, 112), w=6)
        draw(cv, poly([(w / 2, -h), (w / 2 + 80, -h - 90), (w / 2 - 70, -h - 80), (w / 2 - 110, -h)]), (222, 172, 112), w=6)
        body = poly([(-w / 2, -h), (w / 2, -h), (w / 2 - 25, 0), (-w / 2 + 25, 0)])
        draw(cv, body, (206, 150, 92), w=8)
        cv.save()
        cv.clipPath(body, doAntiAlias=True)
        cv.drawRect(skia.Rect(w / 2 - 90, -h, w / 2, 0), fillp((186, 130, 76)))
        cv.restore()
        draw(cv, body, None, w=8)
        text(cv, label, 0, -h * 0.58, 120, INK, path="/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf")
        if sub:
            text(cv, sub, 0, -h * 0.22, 60, INK, path="/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf")
    return f


def box_front(w=560, h=330):
    """Draw only the front of the box (put it in front of a character sitting inside)."""
    return box_prop("FREE", "(bites)", w, h)


# =============================================================== backgrounds (functions of (cv, t, cam))
class Cam:
    """Camera from (x, y, zoom) to (x, y, zoom) over the scene, eased; optional shake (t0, t1, px)."""

    def __init__(self, a=(540, 960, 1.0), b=None, shake=None, ease=True):
        self.a, self.b, self.shake, self.ease = a, b or a, shake, ease

    def at(self, t, dur, seed=0):
        k = smooth(t / dur) if self.ease else t / dur
        x, y, z = lerp(self.a, self.b, k)
        if self.shake and self.shake[0] <= t <= self.shake[1]:
            amp = self.shake[2] * (1 - (t - self.shake[0]) / (self.shake[1] - self.shake[0] + 1e-6))
            x += amp * math.sin(t * 77 + seed)
            y += amp * math.cos(t * 63 + seed)
        return x, y, z


def layer(cv, cam, p, fn, t):
    """Draw fn(cv, t) with parallax factor p (0 = fixed sky, 1 = moves with the actors)."""
    x, y, z = cam
    zl = 1 + (z - 1) * p
    xl, yl = 540 + (x - 540) * p, 960 + (y - 960) * p
    cv.save()
    cv.translate(W / 2, H / 2)
    cv.scale(zl, zl)
    cv.translate(-xl, -yl)
    fn(cv, t)
    cv.restore()


def sky(cv, top, bottom, y0=0, y1=H):
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [C(top), C(bottom)]))
    cv.drawRect(skia.Rect(-600, -600, W + 600, H + 600), p)


def stars(cv, t, n=90, seed=5, y1=1100):
    r = random.Random(seed)
    for i in range(n):
        x, y, s = r.uniform(-300, W + 300), r.uniform(-200, y1), r.uniform(1.5, 4)
        a = 140 + 110 * math.sin(t * r.uniform(1, 4) + i)
        cv.drawCircle(x, y, s, fillp(WHITE, max(0, a)))


def moon(cv, x, y, r=70):
    glow(cv, x, y, r * 2.4, (255, 250, 220), 70)
    cv.drawCircle(x, y, r, fillp((255, 250, 225)))
    cv.drawCircle(x - r * 0.3, y - r * 0.2, r * 0.18, fillp((235, 230, 200)))
    cv.drawCircle(x + r * 0.3, y + r * 0.3, r * 0.12, fillp((235, 230, 200)))


def skyline(cv, t, base=1150, seed=3, col=(40, 40, 80), lit=(255, 214, 120)):
    r = random.Random(seed)
    x = -400
    while x < W + 400:
        w, h = r.uniform(110, 220), r.uniform(220, 620)
        cv.drawRect(skia.Rect(x, base - h, x + w, base + 400), fillp(col))
        for wy in range(int(base - h + 30), base - 20, 46):
            for wx in range(int(x + 18), int(x + w - 20), 38):
                if r.random() < 0.35:
                    cv.drawRect(skia.Rect(wx, wy, wx + 16, wy + 22), fillp(lit, 170 if r.random() < .7 else 90))
        x += w + r.uniform(4, 30)


def clouds(cv, t, y=300, col=(255, 255, 255), a=60, speed=12, seed=8):
    r = random.Random(seed)
    for i in range(5):
        x = (r.uniform(-300, W + 300) + t * speed * r.uniform(0.6, 1.4)) % (W + 800) - 400
        yy = y + r.uniform(-120, 160)
        for k in range(4):
            cv.drawCircle(x + k * 70 - 100, yy + (k % 2) * 15, 70 + (k % 2) * 25, fillp(col, a, blur=18))


def ground(cv, y, top, bottom, y2=H + 400):
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, y), skia.Point(0, y2)], [C(top), C(bottom)]))
    cv.drawRect(skia.Rect(-600, y, W + 600, y2), p)


def string_lights(cv, t, pts, sag=40, n_per=7, seed=0):
    cols = [(255, 70, 70), (80, 230, 110), (255, 215, 60), (90, 170, 255), (255, 120, 220)]
    p = skia.Path()
    p.moveTo(*pts[0])
    for a, b in zip(pts, pts[1:]):
        p.quadTo((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag, *b)
    cv.drawPath(p, strokep((30, 40, 30), 4))
    k = 0
    for a, b in zip(pts, pts[1:]):
        for i in range(n_per):
            u = (i + 0.5) / n_per
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag
            x = (1 - u) ** 2 * a[0] + 2 * (1 - u) * u * mx + u * u * b[0]
            y = (1 - u) ** 2 * a[1] + 2 * (1 - u) * u * my + u * u * b[1] + 12
            c = cols[(k + seed) % len(cols)]
            on = 0.65 + 0.35 * math.sin(t * 3 + k * 1.7)
            glow(cv, x, y, 26, c, int(110 * on))
            draw(cv, ell(x, y, 9, 12), shade(c, 1 + 0.3 * on), w=3)
            k += 1


def wreath(cv, x, y, r=60):
    draw(cv, ell(x, y, r, r), (40, 140, 70), w=6)
    cv.drawCircle(x, y, r * 0.5, fillp((0, 0, 0), 0))
    draw(cv, ell(x, y, r * 0.5, r * 0.5), (110, 70, 50), w=5)
    for k in range(8):
        a = k * math.pi / 4
        cv.drawCircle(x + r * .75 * math.cos(a), y + r * .75 * math.sin(a), 8, fillp((230, 40, 50)))
    draw(cv, poly([(x - 25, y + r - 10), (x + 25, y + r - 10), (x, y + r + 20)]), (230, 40, 50), w=4)


def house(cv, t, x0=470, y0=1180, w=640, h=820, wall=(236, 206, 170), roof=(170, 70, 64), lights=True, snow=True,
          door=(120, 70, 50), window_lit=True):
    """A house whose bottom edge sits on y0."""
    top = y0 - h
    draw(cv, rrect(x0, top, x0 + w, y0, 6), wall, w=8)
    cv.drawRect(skia.Rect(x0 + w - 90, top, x0 + w, y0), fillp(shade(wall, 0.9)))
    draw(cv, rrect(x0, top, x0 + w, y0, 6), None, w=8)
    rp = poly([(x0 - 50, top + 20), (x0 + w / 2, top - 260), (x0 + w + 50, top + 20)])
    draw(cv, rp, roof, w=8)
    if snow:
        draw(cv, blob([(x0 - 54, top + 16), (x0 + w / 2, top - 266), (x0 + w + 54, top + 16), (x0 + w / 2, top - 220)]), (250, 252, 255), w=5)
    dx = x0 + w * 0.28
    draw(cv, rrect(dx, y0 - 420, dx + 190, y0, 8), door, w=7)
    cv.drawCircle(dx + 160, y0 - 210, 9, fillp((255, 215, 60)))
    wx0, wy0 = x0 + w * 0.62, top + 180
    if window_lit:
        glow(cv, wx0 + 90, wy0 + 80, 150, (255, 200, 110), 90)
    draw(cv, rrect(wx0, wy0, wx0 + 180, wy0 + 170, 6), (255, 220, 140) if window_lit else (90, 110, 150), w=7)
    cv.drawPath(poly([(wx0 + 90, wy0), (wx0 + 90, wy0 + 170)], close=False), strokep(INK, 6))
    cv.drawPath(poly([(wx0, wy0 + 85), (wx0 + 180, wy0 + 85)], close=False), strokep(INK, 6))
    if lights:
        string_lights(cv, t, [(x0 - 40, top + 30), (x0 + w / 2, top - 240), (x0 + w + 40, top + 30)], sag=10, n_per=6)
        wreath(cv, dx + 95, y0 - 330, 50)


def lamp_post(cv, t, x, y_base, h=760):
    cv.drawRect(skia.Rect(x - 9, y_base - h, x + 9, y_base), fillp((50, 50, 62)))
    draw(cv, rrect(x - 40, y_base - h - 70, x + 40, y_base - h, 14), (70, 70, 85), w=5)
    glow(cv, x, y_base - h - 30, 120, (255, 230, 150), 120)
    cone = poly([(x - 30, y_base - h), (x + 30, y_base - h), (x + 220, y_base), (x - 220, y_base)])
    p = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
        [skia.Point(0, y_base - h), skia.Point(0, y_base)], [C((255, 230, 150), 70), C((255, 230, 150), 0)]))
    cv.drawPath(cone, p)
    cv.drawCircle(x, y_base - h - 30, 22, fillp((255, 245, 200)))


def snow_piles(cv, y, seed=4):
    r = random.Random(seed)
    for i in range(9):
        x = -200 + i * 170 + r.uniform(-30, 30)
        cv.drawOval(skia.Rect(x - 140, y - 40, x + 140, y + 50), fillp((250, 252, 255)))


def xmas_tree(cv, t, x, y, s=1.0):
    for k, (w, yy) in enumerate([(230, -120), (190, -250), (140, -370)]):
        draw(cv, poly([(x - w * s, y + yy * s), (x + w * s, y + yy * s), (x, y + (yy - 190) * s)]), (40, 140, 70), w=6)
    cv.drawRect(skia.Rect(x - 25 * s, y - 120 * s, x + 25 * s, y), fillp((110, 70, 50)))
    r = random.Random(2)
    for i in range(16):
        bx, by = x + r.uniform(-150, 150) * s, y + r.uniform(-520, -140) * s
        c = [(255, 70, 70), (255, 215, 60), (90, 170, 255)][i % 3]
        glow(cv, bx, by, 18 * s, c, int(100 + 80 * math.sin(t * 4 + i)))
        cv.drawCircle(bx, by, 9 * s, fillp(c))
    draw(cv, poly([(x + 40 * s * math.cos(a * math.pi / 5 - math.pi / 2) * (1 if a % 2 == 0 else 0.45),
                    y - 580 * s + 40 * s * math.sin(a * math.pi / 5 - math.pi / 2) * (1 if a % 2 == 0 else 0.45))
                   for a in range(10)]), (255, 220, 60), w=4)


def room(cv, t, wall=(120, 90, 130), floor=(150, 105, 75), y=1300, window=True, night=True):
    sky(cv, shade(wall, 1.1), shade(wall, 0.8), 0, y)
    for i in range(0, W + 200, 90):           # wallpaper stripes
        cv.drawRect(skia.Rect(i, 0, i + 40, y), fillp(shade(wall, 1.05), 120))
    ground(cv, y, floor, shade(floor, 0.7))
    for k in range(12):
        cv.drawPath(poly([(k * 110 - 60, y), (k * 160 - 400, H + 100)], close=False), strokep(shade(floor, 0.8), 4))
    cv.drawRect(skia.Rect(-600, y - 20, W + 600, y + 6), fillp(shade(wall, 0.6)))
    if window:
        draw(cv, rrect(600, 300, 940, 720, 8), (150, 110, 80), w=8)
        cv.save()
        cv.clipPath(rrect(625, 325, 915, 695, 4), doAntiAlias=True)
        sky(cv, (25, 30, 70) if night else (150, 210, 255), (70, 60, 120) if night else (220, 240, 255), 325, 695)
        if night:
            stars(cv, t, 20, 9, 700)
        cv.restore()
        cv.drawPath(poly([(770, 325), (770, 695)], close=False), strokep((150, 110, 80), 10))


def vignette(cv, a=120):
    p = skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(W / 2, H * 0.45), H * 0.75,
                                                         [C((0, 0, 0), 0), C((0, 0, 0), 0), C((10, 5, 20), a)], [0, 0.55, 1.0]))
    cv.drawRect(skia.Rect(0, 0, W, H), p)


class Snow:
    """Flakes with depth: drifting, swaying. Put one in bg_fx (behind) and one in fg (in front)."""

    def __init__(self, n=160, seed=1, near=False, wind=0.0):
        r = random.Random(seed)
        self.f = [(r.uniform(0, W), r.uniform(0, H), r.uniform(0.3, 1.0), r.uniform(0, 6.28)) for _ in range(n)]
        self.near, self.wind = near, wind

    def __call__(self, cv, t):
        for x, y, z, ph in self.f:
            if self.near and z < 0.75:
                continue
            if not self.near and z >= 0.75:
                continue
            sp = 60 + 170 * z
            yy = (y + t * sp) % (H + 40) - 20
            xx = (x + 22 * math.sin(t * 1.3 + ph) * z + t * self.wind * z) % (W + 40) - 20
            r = 2.5 + 9 * z ** 2
            cv.drawCircle(xx, yy, r, fillp(WHITE, int(140 + 110 * z), blur=1.5 if z > 0.9 else 0))


class Rain:
    def __init__(self, n=140, seed=2):
        r = random.Random(seed)
        self.f = [(r.uniform(0, W), r.uniform(0, H), r.uniform(0.4, 1.0)) for _ in range(n)]

    def __call__(self, cv, t):
        for x, y, z in self.f:
            yy = (y + t * 1400 * z) % (H + 80) - 40
            cv.drawPath(poly([(x, yy), (x - 8 * z, yy + 46 * z)], close=False), strokep((210, 225, 255), 3, int(120 * z)))


# =============================================================== scenes
class Scene:
    """dur seconds. bg(cv, t) layers come as [(parallax, fn), ...] or one fn (parallax 1).
    actors are drawn in list order (later = in front). fg(cv, t) drawn over actors in screen space,
    items = text overlays (same dicts as safe.py; extra keys: until)."""

    def __init__(self, dur, bg=(), actors=(), fg=(), items=(), cam=None, grade=None, flash=False, vig=110):
        self.dur = dur
        self.bg = bg if isinstance(bg, (list, tuple)) else [(1.0, bg)]
        self.actors = list(actors)
        self.fg = list(fg)
        self.items = list(items)
        self.cam = cam or Cam()
        self.grade = grade
        self.flash = flash
        self.vig = vig
        self._imgs = {}

    def render(self, cv, t, seed=0):
        cam = self.cam.at(t, self.dur, seed)
        cv.clear(C((0, 0, 0)))
        for p, fn in self.bg:
            layer(cv, cam, p, fn, t)
        layer(cv, cam, 1.0, lambda c, tt: [a.render(c, tt) for a in sorted(self.actors, key=lambda a: a.z)], t)
        for fn in self.fg:
            fn(cv, t)
        if self.grade:
            cv.drawRect(skia.Rect(0, 0, W, H), fillp(self.grade[:3], self.grade[3]))
        if self.vig:
            vignette(cv, self.vig)
        for it in self.items:
            if t < it["t"] or t >= it.get("until", 1e9):
                continue
            if "vec" in it:
                it["vec"](cv, t)
                continue
            key = id(it["img"])
            if key not in self._imgs:
                self._imgs[key] = skia.Image.fromarray(np.ascontiguousarray(np.asarray(it["img"].convert("RGBA"))),
                                                       colorType=skia.ColorType.kRGBA_8888_ColorType)
            im = self._imgs[key]
            lt = t - it["t"]
            sc = 0.4 + 0.6 * ease_out_back(min(1.0, lt / 0.25)) if it.get("pop", True) else 1.0
            ang = math.sin(lt * 6) * it.get("wobble", 0)
            cx, cy = it["xy"]
            if "to" in it:
                k = 1 - (1 - min(1.0, lt / it.get("mt", 0.5))) ** 2
                cx, cy = lerp((cx, cy), it["to"], k)
            cv.save()
            cv.translate(cx, cy)
            cv.rotate(ang)
            cv.scale(sc, sc)
            cv.drawImage(im, -im.width() / 2, -im.height() / 2, skia.SamplingOptions(skia.FilterMode.kLinear))
            cv.restore()
        if self.flash and t < 0.1:
            cv.drawRect(skia.Rect(0, 0, W, H), fillp(WHITE, int(255 * (1 - t / 0.1))))


def SUB(lines, t, y, until=1e9, size=66, color=WHITE, path=ARCH, x=SX, fade=0.45, stroke=15, gap=1.22, sprite=False):
    """Story caption: vector text (sharp in 4K) that fades and drifts in and out instead of popping."""
    lines = [lines] if isinstance(lines, str) else list(lines)
    f = skia.Font(font(path), size)
    w = max(f.measureText(q) for q in lines) + stroke * 2
    h = size * gap * len(lines) + stroke

    def vec(cv, now):
        k = min(smooth((now - t) / fade), smooth((until - now) / fade))
        if k <= 0.003:
            return
        cv.saveLayerAlpha(None, int(255 * k))
        dy = 16 * (1 - smooth((now - t) / fade))
        for i, q in enumerate(lines):
            yy = y + dy + (i - (len(lines) - 1) / 2) * size * gap
            b = skia.TextBlob.MakeFromString(q, f)
            x0 = x - f.measureText(q) / 2
            sh = strokep((0, 0, 0), stroke, 120); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9))
            cv.drawTextBlob(b, x0, yy + size * .35 + 7, sh)
            cv.drawTextBlob(b, x0, yy + size * .35, strokep(INK, stroke))
            cv.drawTextBlob(b, x0, yy + size * .35, fillp(color))
        cv.restore()
    return dict(vec=vec, size=(w, h), t=t, until=until, xy=(x, y), sprite=sprite)


def check_items(scenes):
    bad = 0
    for i, sc in enumerate(scenes):
        for j, it in enumerate(sc.items):
            if it.get("sprite"):
                continue
            w, h = it["size"] if "vec" in it else it["img"].size
            cx, cy = it["xy"]
            m = 12 if it.get("wobble") else 0
            if cx + w / 2 + m > SAFE_R or cy + h / 2 + m > SAFE_B or cx - w / 2 - m < 0 or cy - h / 2 - m < 0:
                bad += 1
                print(f"scene {i} item {j}: ({cx - w / 2:.0f},{cy - h / 2:.0f})-({cx + w / 2:.0f},{cy + h / 2:.0f}) outside safe zone")
    print("safe-zone issues:", bad)
    return bad


def run(tag, scenes, score=None, check=False, sheet_at=0.85):
    """Render scenes to /home/claude/video/<tag>.mp4 (or a contact sheet with check=True).
    score(path, starts, end) writes the soundtrack (see music.py)."""
    from PIL import Image
    durs = [s.dur for s in scenes]
    starts = list(np.cumsum([0] + durs[:-1]))
    end = float(sum(durs))
    surf = skia.Surface(skia.ImageInfo.Make(W, H, skia.ColorType.kRGBA_8888_ColorType, skia.AlphaType.kPremul_AlphaType))
    cv = surf.getCanvas()
    if check:
        if check_items(scenes) and "--force" not in sys.argv:
            sys.exit("fix safe-zone issues first")
        ims = []
        for i, sc in enumerate(scenes):
            for frac in ((0.15, sheet_at) if "--more" in sys.argv else (sheet_at,)):
                sc.render(cv, sc.dur * frac, i)
                ims.append(Image.fromarray(surf.makeImageSnapshot().toarray()[:, :, :3]).resize((270, 480)))
        cols = 7
        rows = (len(ims) + cols - 1) // cols
        sheet = Image.new("RGB", (270 * cols, 480 * rows), "white")
        for i, im in enumerate(ims):
            sheet.paste(im, ((i % cols) * 270, (i // cols) * 480))
        sheet.save(f"/home/claude/video/sheet_{tag}.jpg", quality=82)
        print(tag, "total", round(end, 2))
        return
    if check_items(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    vid = f"/home/claude/video/{tag}_v.mp4"
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
                             "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                             "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
    for i, sc in enumerate(scenes):
        n = int(round(sc.dur * FPS))
        for f in range(n):
            sc.render(cv, f / FPS, i)
            proc.stdin.write(surf.makeImageSnapshot().tobytes())
    proc.stdin.close()
    if proc.wait():
        sys.exit("ffmpeg failed")
    final = f"/home/claude/video/{tag}.mp4"
    if score:
        wav = f"/home/claude/video/{tag}.wav"
        score(wav, starts, end)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", wav, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", final], check=True)
    else:
        os.replace(vid, final)
    print(tag, "done", round(end, 2))


def frame(cv, scenes, i, t, xf=0.0, scale=1):
    """Draw scene i at time t, dissolving from the previous scene during the first `xf` seconds."""
    cv.save()
    cv.resetMatrix()
    cv.scale(scale, scale)
    scenes[i].render(cv, t, i)
    d = getattr(scenes[i], "xf", xf)
    if i and t < d:
        cv.saveLayerAlpha(None, int(255 * (1 - smooth(t / d))))
        p = scenes[i - 1]
        p.render(cv, p.dur + t, i - 1)
        cv.restore()
    cv.restore()


def _hq_part(job):
    tag, n, frames, scale, fps, xf, crf = job
    out = f"/home/claude/video/{tag}_p{n}.mp4"
    w, h = W * scale, H * scale
    surf = skia.Surface(skia.ImageInfo.Make(w, h, skia.ColorType.kRGBA_8888_ColorType, skia.AlphaType.kPremul_AlphaType))
    cv = surf.getCanvas()
    proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{w}x{h}",
                             "-r", str(fps), "-i", "-", "-c:v", "libx264", "-crf", str(crf), "-preset", "veryfast",
                             "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709",
                             "-color_primaries", "bt709", "-color_trc", "bt709",
                             "-pix_fmt", "yuv420p", "-threads", "2", out], stdin=subprocess.PIPE)
    for i, t in frames:
        frame(cv, _HQ_SCENES, i, t, xf, scale)
        proc.stdin.write(surf.makeImageSnapshot().tobytes())
    proc.stdin.close()
    if proc.wait():
        raise RuntimeError("ffmpeg failed")
    return out


def run_hq(tag, scenes, score=None, scale=2, fps=60, xf=0.5, crf=20, jobs=None):
    """Story-mode render: scale 2 = 2160x3840 (4K vertical), 60 fps, dissolves, one worker per CPU core.
    `--check` writes the usual contact sheet instead."""
    global _HQ_SCENES
    import multiprocessing as mp
    if "--check" in sys.argv:
        return run(tag, scenes, score, check=True)
    if check_items(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    _HQ_SCENES = scenes
    fr = [(i, f / fps) for i, sc in enumerate(scenes) for f in range(int(round(sc.dur * fps)))]
    jobs = jobs or os.cpu_count() or 2
    parts = jobs * 4
    cut = [len(fr) * k // parts for k in range(parts + 1)]
    work = [(tag, k, fr[cut[k]:cut[k + 1]], scale, fps, xf, crf) for k in range(parts)]
    with mp.get_context("fork").Pool(jobs) as pool:
        files = []
        for o in pool.imap(_hq_part, work):
            files.append(o); print("part", len(files), "/", parts, flush=True)
    lst = f"/home/claude/video/{tag}_parts.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p in files))
    final, end = f"/home/claude/video/{tag}.mp4", len(fr) / fps
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst]
    if score:
        wav = f"/home/claude/video/{tag}.wav"
        score(wav, list(np.cumsum([0] + [s.dur for s in scenes[:-1]])), end)
        cmd += ["-i", wav, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "256k"]
    subprocess.run(cmd + ["-c:v", "copy", "-movflags", "+faststart", final], check=True)
    for p in files:
        os.remove(p)
    print(tag, "done", round(end, 2), f"{W * scale}x{H * scale}@{fps}", round(os.path.getsize(final) / 1e6, 1), "MB")


def still(scene, t, path, seed=0):
    """Save one frame (for thumbnails / checks)."""
    from PIL import Image
    surf = skia.Surface(skia.ImageInfo.Make(W, H, skia.ColorType.kRGBA_8888_ColorType, skia.AlphaType.kPremul_AlphaType))
    scene.render(surf.getCanvas(), t, seed)
    Image.fromarray(surf.makeImageSnapshot().toarray()[:, :, :3]).save(path)
