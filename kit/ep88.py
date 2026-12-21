import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep85 import tick
from ep87 import TableK

# Part 88: A GHOST RATES HIS SCREAMS. FORMAT: Tier list / ranking. Mom's table listing found a buyer: Lord Boo, a Victorian
# ghost with a monocle who judges screams (spider D, 1% battery B, a 179-year heating bill A+). Then he tries to scare
# the cat, the cat just stares at the empty corner behind him, and the ghost gives the only 10/10 of the night.

SN = Snow(26, seed=88)
POSES["clutch"] = ((92, -420), (92, -420)); POSES["score"] = ((235, -560), (112, -300)); POSES["bill"] = ((190, -470), (190, -470))
D = [2.9, 2.6, 2.7, 2.8, 3.7, 3.3, 3.8, 4.0]
GH, GH2 = (222, 255, 240), (165, 226, 214)


def scorecard(cv, x, y, s, label, col, rot=0):
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s)
    draw(cv, rrect(-10, 0, 10, 130, 5), (180, 120, 70), w=7)
    draw(cv, rrect(-120, -170, 120, 30, 24), (255, 252, 240), w=10); draw(cv, rrect(-104, -154, 104, 14, 14), col, w=0)
    text(cv, label, 0, -66 if len(label) < 3 else -68, 130 if len(label) < 3 else 88, WHITE, stroke=9); cv.restore()


class Ghost(Actor):
    """Lord Boo: top hat, monocle, wavy hem. About 760*s tall, origin at the hem, drawn facing left."""
    def __init__(self, x, y, s, flip=False, seed=0.):
        super().__init__(x, y, s, flip); self.expr = Steps("smug"); self.pose = Steps("down"); self.card = Steps(None); self.look = Track((-.7, .1)); self.hat = Steps(True); self.seed = seed
    def draw(self, cv, t):
        e = self.expr(t)[0]; po, _, since = self.pose(t); T = t + self.seed; bob = 16 * math.sin(T * 3.2); shadow(cv, 0, 30, 190)
        cv.translate((6 * math.sin(t * 60) if e in ("scream", "scared") else 0), -50 + bob); glow(cv, 0, -330, 470, GH, 38)
        p = skia.Path(); p.moveTo(-190, -40); p.cubicTo(-215, -330, -230, -640, 0, -650); p.cubicTo(230, -640, 215, -330, 190, -40)
        for i in range(5):
            x0 = 190 - i * 76; p.quadTo(x0 - 19, 45 + 22 * math.sin(T * 6 + i), x0 - 38, -8); p.quadTo(x0 - 57, -60, x0 - 76, -30 + 10 * math.sin(T * 6 + i))
        p.close(); draw(cv, p, GH, w=9); cv.save(); cv.clipPath(p, doAntiAlias=True); cv.drawPath(ell(215, -250, 90, 420), fillp(GH2)); cv.restore(); draw(cv, p, None, w=9)
        lx, ly = self.look(t); lx *= 26; ly *= 20
        big_ = e in ("scream", "scared"); r = 52 if big_ else 36
        for d in (-1, 1):
            ex, ey = d * 78 + lx, -450 + ly
            if e == "joy":
                q = skia.Path(); q.moveTo(ex - 34, ey + 10); q.quadTo(ex, ey - 38, ex + 34, ey + 10); cv.drawPath(q, strokep(INK, 12))
            elif big_:
                draw(cv, ell(ex, ey, r, r + 8), WHITE, w=8); cv.drawCircle(ex + lx * .7, ey + ly * .6, 15, fillp(INK))
            else:
                cv.drawPath(ell(ex, ey, r - 6, r + 6), fillp(INK)); cv.drawCircle(ex - 9, ey - 14, 10, fillp(WHITE))
                if e in ("smug", "bored"): cv.drawRect(skia.Rect(ex - 44, ey - 52, ex + 44, ey - (14 if e == "smug" else 2)), fillp(GH)); cv.drawPath(poly([(ex - 38, ey - (14 if e == "smug" else 2)), (ex + 38, ey - (14 if e == "smug" else 2))], close=False), strokep(INK, 8))
            cv.drawPath(ell(d * 140 + lx * .5, -385, 30, 18), fillp((255, 150, 190), 150))
        cv.drawPath(ell(78 + lx, -450 + ly, 62, 64), strokep((235, 175, 40), 11)); cv.drawPath(poly([(135 + lx, -420), (165, -300), (150, -230)], close=False), strokep((235, 175, 40), 6))
        mx, my = lx * 1.1, -355
        if e == "scream": draw(cv, ell(mx, my + 45, 74, 92 + 10 * math.sin(t * 40)), (120, 20, 50), w=9); cv.drawPath(ell(mx, my + 96, 44, 30), fillp((255, 110, 130)))
        elif e == "boo": draw(cv, ell(mx, my + 20, 66, 58), (120, 20, 50), w=9)
        elif e == "scared": 
            q = [(mx - 60 + i * 20, my + (12 if i % 2 else -8)) for i in range(7)]; cv.drawPath(poly(q, close=False), strokep(INK, 11))
        elif self.talking(t): draw(cv, ell(mx, my + 8, 38, 10 + 22 * abs(math.sin(t * 13))), (120, 20, 50), w=8)
        else:
            q = skia.Path(); q.moveTo(mx - 38, my); q.quadTo(mx, my + (30 if e != "bored" else -4), mx + 38, my - (8 if e == "smug" else 0)); cv.drawPath(q, strokep(INK, 11))
        if self.hat(t)[0]: self.tophat(cv, 0, -628, -7 + 2 * math.sin(T * 3))
        tg = dict(down=((-215, -190), (215, -190)), card=((-275, -165), (215, -190)), boo=((-265, -640), (265, -640)), mouth=((-95, -300), (95, -300)), card2=((-270, -150), (215, -190)))[po]
        k = smooth(since / .2)
        for d, h in zip((-1, 1), tg):
            h = (h[0], lerp(-190, h[1], k) + 10 * math.sin(T * 5 + d)); c = self.card(t)[0]
            if d == -1 and c: scorecard(cv, h[0] - 14, h[1] - 150, 1.1 * (.5 + .5 * ease_out_back(min(1, self.card(t)[2] / .2))), c[0], c[1], 5 * math.sin(T * 5))
            tube(cv, (d * 170, -290), (d * 250, -270), h, 54, GH); draw(cv, ell(*h, 36, 34), GH, w=8)
    @staticmethod
    def tophat(cv, x, y, r=0):
        cv.save(); cv.translate(x, y); cv.rotate(r); draw(cv, poly([(-100, 0), (-112, -190), (112, -190), (100, 0)]), (70, 40, 110), w=9)
        cv.drawRect(skia.Rect(-101, -56, 101, -14), fillp((235, 60, 90))); draw(cv, ell(0, 4, 165, 26), (70, 40, 110), w=9)
        for d in (-1, 1): draw(cv, ell(60 + d * 30, -44, 34, 15), (50, 175, 90), w=6)
        draw(cv, ell(60, -36, 13, 13), RED, w=5); cv.restore()


def parlor(cv, t):
    sky(cv, (70, 18, 82), (112, 30, 108), 0, 1560)
    for j in range(8):
        for i in range(9):
            x, y = -80 + i * 160 + (j % 2) * 80, 70 + j * 200
            cv.drawPath(ell(x, y, 26, 44), fillp((142, 46, 134))); cv.drawPath(ell(x, y - 56, 13, 13), fillp((142, 46, 134)))
    # crooked portrait and arched moon window
    cv.save(); cv.translate(120, 900); cv.rotate(-7); draw(cv, rrect(-130, -150, 130, 150, 14), (235, 175, 40), w=10); draw(cv, rrect(-98, -118, 98, 118, 6), (60, 150, 150), w=6)
    cv.drawPath(ell(0, 40, 60, 80), fillp(GH)); [cv.drawPath(ell(d * 22, 0, 9, 13), fillp(INK)) for d in (-1, 1)]; cv.restore()
    w = skia.Path(); w.moveTo(760, 1240); w.lineTo(760, 860); w.cubicTo(760, 700, 1060, 700, 1060, 860); w.lineTo(1060, 1240); w.close()
    draw(cv, w, (24, 60, 130), w=20); cv.save(); cv.clipPath(w, doAntiAlias=True); moon(cv, 950, 900, 60); cv.translate(500, 500); SN(cv, t); cv.restore()
    cv.drawPath(poly([(910, 750), (910, 1240)], close=False), strokep(INK, 14)); cv.drawPath(poly([(760, 1000), (1060, 1000)], close=False), strokep(INK, 14))
    string_lights(cv, t, [(-60, 640), (420, 720), (1120, 610)], sag=40)
    ground(cv, 1560, (255, 122, 92), (220, 80, 70)); cv.drawRect(skia.Rect(-400, 1530, 1500, 1568), fillp((255, 205, 90)))
    cv.drawPath(ell(500, 1880, 620, 190), fillp((60, 190, 170))); cv.drawPath(ell(500, 1880, 540, 155), strokep((255, 235, 170), 12))


def wall(a, b, fl, kind="stripe"):
    def f(cv, t):
        sky(cv, a, a, 0, 1560)
        if kind == "stripe":
            for i in range(16): cv.drawRect(skia.Rect(-200 + i * 120, 0, -160 + i * 120, 1560), fillp(b))
        elif kind == "zig":
            for j in range(10): cv.drawPath(poly([(-200 + i * 80, 80 + j * 160 + (50 if i % 2 else 0)) for i in range(20)], close=False), strokep(b, 26))
        else:
            for j in range(8):
                for i in range(9): cv.drawPath(rrect(-90 + i * 150 + (j % 2) * 75, 40 + j * 200, 0 + i * 150 + (j % 2) * 75, 130 + j * 200, 18), fillp(b))
        ground(cv, 1560, fl, shade(fl, .75)); cv.drawRect(skia.Rect(-400, 1538, 1500, 1566), fillp(WHITE))
    return f


def kenji(x, y, s, pose="panic", expr="shout", talk=9, **k):
    h = Human(KENJI, x, y, s, seed=.5, **k); h.z = 4; h.at(-1, pose=pose, expr=expr, talk=talk); return h


def shiver(k, t0, t1, a=9):
    x = k.x(0); k.x.k = [(t0 + i * .05, x + (a if i % 2 else -a)) for i in range(int((t1 - t0) / .05))] + [(t1, x)]; return k


def s0():
    k = kenji(245, 2010, 1.12, expr="shock"); k.at(1.55, pose="shrug", expr="sad", talk=1.2); shiver(k, 0, 1.4); k.look.k = [(0, (.8, -.2))]
    g = Ghost(715, 1990, .95); g.z = 5; g.at(-1, expr="boo", pose="boo").at(1.1, expr="bored", pose="card").at(1.6, expr="bored", talk=.9); g.card.set(1.15, ("4/10", (240, 130, 40)))
    g.x.k = [(0, 640), (.25, 610), (1.0, 700), (9, 715)]; g.s.k = [(0, 1.02), (.25, 1.1), (1.0, .95)]
    return Scene(D[0], bg=[(.9, parlor)], actors=[k, g], vig=60, cam=Cam((480, 1230, 1.05), (480, 1235, 1.0), shake=(0, .7, 16)),
                 items=[dict(big("A GHOST RATES", 0, 330, 225), pop=False), dict(big("HIS SCREAMS.", 0, 500, 225, YELLOW), pop=False), cap("(\"meh.\")", 1.6, 672, 72, bg=WHITE)])


def s1():
    T = 1.15
    m = Human(MOM, 215, 2010, 1.12, seed=.3); m.z = 3; m.at(-1, pose="point", expr="smile", talk=1).at(T, pose="cheer", expr="joy", talk=1.2)
    tb = TableK(KENJI, -40, 60, .42, seed=.5); tb.at(-1, expr="sad")
    def phone(cv, t):
        draw(cv, rrect(-250, -430, 250, 430, 56), (40, 34, 60), w=11); draw(cv, rrect(-222, -396, 222, 396, 36), WHITE, w=6)
        cv.save(); cv.clipPath(rrect(-222, -396, 222, 396, 36), doAntiAlias=True); cv.drawRect(skia.Rect(-222, -396, 222, 95), fillp((255, 205, 60))); tb.render(cv, t); cv.restore()
        text(cv, "TABLE. $12", 0, 190, 84, INK); text(cv, "talks a lot.", 0, 262, 50, (120, 110, 130)); draw(cv, rrect(-180, 295, 180, 365, 30), (40, 190, 110), w=7); text(cv, "BUY", 0, 331, 54, WHITE)
        if t > T:
            q = ease_out_back(min(1, (t - T) / .2)); cv.save(); cv.rotate(-16); cv.scale(2 - q, 2 - q); draw(cv, rrect(-215, -120, 215, 60, 18), RED, w=12); text(cv, "SOLD!", 0, -28, 150, WHITE); cv.restore()
    p = Prop(phone, 665, 1390, .98, z=5); tick(p, 20, .35, 3)
    return Scene(D[1], bg=[(.8, rays((255, 120, 170), (255, 170, 205), 500, 1350))], actors=[m, p, pow_(T, 665, 1360, 1.5)], vig=0, cam=Cam((470, 1230, 1.0), (490, 1235, 1.06), shake=(T, T + .3, 12)),
                 items=[big("MOM SOLD HIM ONLINE.", 0, 385, 210), cap('"FREE SHIPPING!"', T, 545, 74)])


def judge(x=745, y=2010, s=.86, **k):
    g = Ghost(x, y, s, **k); g.z = 3; return g


def s2():
    T = 1.0
    k = kenji(270, 2040, 1.2, "idle", "neutral", 0); k.at(T - .15, expr="worried").at(T, pose="clutch", expr="shock").at(1.5, talk=.3); shiver(k, T, D[2], 5); k.look.k = [(0, (0, 0)), (T, (0, -1)), (T + .1, (.1, -.9))]
    y1 = 2040 - 1.2 * 640
    def sp(cv, t):
        cv.drawPath(poly([(0, -2000), (0, -30)], close=False), strokep(WHITE, 6))
        for d in (-1, 1):
            for i in range(4): a = 6 * math.sin(t * 16 + i); cv.drawPath(poly([(d * 25, -5 + i * 6), (d * (62 + i * 3), -44 + i * 22 + a), (d * (82 + i * 2), 4 + i * 20 + a)], close=False), strokep(INK, 9))
        draw(cv, ell(0, 0, 44, 40), (120, 70, 200), w=8)
        for d in (-1, 1): draw(cv, ell(d * 17, -4, 14, 15), WHITE, w=4); cv.drawCircle(d * 17, -1, 6, fillp(INK))
        cv.drawPath(poly([(-12, 20), (0, 26), (12, 20)], close=False), strokep(INK, 5)); santa(cv, 0, -36)
    def santa(cv, x, y): draw(cv, poly([(-24, y), (24, y), (14, y - 44)]), RED, w=6); draw(cv, ell(14, y - 46, 9, 9), WHITE, w=4); draw(cv, rrect(-29, y - 7, 29, y + 7, 7), WHITE, w=5)
    s = Prop(sp, 270, 700, 1.15, z=8); s.y.k = [(0, 740), (T, y1 - 40), (T + .2, y1 - 80), (T + .4, y1 - 55), (9, y1 - 55)]
    g = judge(); g.at(-1, expr="smug").at(1.5, expr="bored", pose="card", talk=.7); g.card.set(1.55, ("D", (150, 150, 165)))
    return Scene(D[2], bg=[(.8, wall((130, 205, 60), (155, 225, 80), (90, 60, 170), "zig"))], actors=[k, g, s], vig=0, cam=Cam((480, 1230, 1.0), (470, 1235, 1.06)),
                 items=[big("SCREAM 1: SPIDER", 0, 385, 220, until=T), big('"eep."', T, 385, 190, until=1.7), big("MY MUMMY IS LOUDER.", 1.7, 385, 210, YELLOW)])


def s3():
    T = .95
    k = kenji(265, 2050, 1.2, "phone", "smile", 0); k.at(T - .2, expr="worried").at(T, pose="cheer", expr="shock", talk=1.8); shiver(k, T, 2.2, 8); k.look.k = [(0, (.9, 0)), (T, (.6, -.9))]
    def ph(cv, hr, hl, t):
        cv.save(); cv.translate(hr[0] + 10, hr[1] - 60); cv.rotate(8); draw(cv, rrect(-62, -115, 62, 115, 20), (40, 34, 60), w=9); draw(cv, rrect(-48, -98, 48, 98, 10), (255, 60, 70) if int(t * 7) % 2 else (150, 20, 40), w=0)
        text(cv, "1%", 0, 24, 66, WHITE); cv.restore()
    k.prop.set(-1, ph)
    g = judge(); g.at(-1, expr="smug").at(1.5, expr="joy", pose="card", talk=1); g.card.set(1.55, ("B", (50, 130, 240)))
    return Scene(D[3], bg=[(.8, wall((40, 165, 235), (75, 190, 250), (255, 190, 60)))], actors=[k, g, pow_(T, 265, 1230, 1.5)], vig=0, cam=Cam((480, 1230, 1.0), (460, 1225, 1.07), shake=(T, T + .8, 14)),
                 items=[big("SCREAM 2: 1% BATTERY", 0, 385, 215, until=T), big('"NOOOOO!!"', T, 385, 270), cap("(bonus points for crying.)", 1.75, 565, 66, bg=WHITE)])


def s4():
    T, U = 1.05, 2.25
    k = kenji(265, 2050, 1.2, "bill", "neutral", 0); k.at(.5, expr="worried").at(T, expr="shock", talk=1.2).at(U + .1, expr="angry", talk=.4); shiver(k, T, U, 11); k.look.k = [(0, (0, .7)), (T, (0, .5)), (U, (0, .5)), (U + .15, (1, -.2))]
    def bill(cv, hr, hl, t):
        q = smooth((t - .45) / .55); h = 150 + 380 * q; x0, x1 = -170, 170; y = -520
        ps = [(x0, y), (x1, y)] + [(x1 - i * 34, y + h + (14 if i % 2 else 0)) for i in range(11)]
        draw(cv, poly(ps), (255, 253, 240), w=9); cv.save(); cv.clipPath(poly(ps), doAntiAlias=True)
        text(cv, "HEATING BILL", 0, y + 62, 56, INK); text(cv, "since 1847", 0, y + 112, 42, (120, 110, 130))
        for i in range(4): cv.drawRect(skia.Rect(-130, y + 150 + i * 40, 60 + (i * 37) % 60, y + 164 + i * 40), fillp((200, 195, 205)))
        text(cv, "$9,000,000", 0, y + 400, 76, RED); text(cv, "due: TODAY", 0, y + 470, 48, INK); cv.restore()
        for h_ in (hr, hl): draw(cv, ell(*h_, 34, 32), KENJI["skin"], w=7)
    k.prop.set(-1, bill)
    g = judge(755, 1990, .84); g.at(-1, expr="smug").at(T + .4, expr="joy", pose="card").at(U, expr="scared", pose="card2", talk=0); g.at(U, talk=1.2); g.card.set(T + .45, ("A+", (240, 60, 100))); g.look.k = [(0, (-.7, .1)), (U, (-.7, .1)), (U + .2, (.9, -.6))]
    return Scene(D[4], bg=[(.8, wall((255, 215, 90), (255, 230, 135), (215, 60, 80), "tile"))], actors=[k, g, pow_(T, 265, 1300, 1.7)], vig=0, cam=Cam((480, 1230, 1.0), (470, 1235, 1.06), shake=(T, T + 1, 18)),
                 items=[big("SCREAM 3: THE BILL", 0, 385, 220, until=T), big('"AAAAAAAAH!!"', T, 385, 270, RED, until=U), big('"I LEFT IT ON."', U, 385, 240, YELLOW), cap("(for 179 years.)", U + .5, 560, 74, bg=WHITE)])


def attic(cv, t):
    sky(cv, (14, 92, 96), (24, 140, 134), 0, 1560)
    for i in range(12): cv.drawPath(poly([(-100 + i * 110, 0), (-100 + i * 110, 1560)], close=False), strokep((12, 78, 84), 8))
    ground(cv, 1560, (240, 140, 60), (190, 90, 50)); cv.drawRect(skia.Rect(-400, 1538, 1500, 1566), fillp((255, 225, 150)))


def s5():
    """BOO the cat."""
    T = 1.5
    c = Cat(270, 2030, 1.0, hat="santa", seed=1.0); c.z = 5; c.at(-1, expr="stare"); c.look.k = [(0, (.3, -.5)), (T, (.3, -.5)), (T + .25, (1, -1))]
    g = Ghost(690, 2010, 1.0); g.z = 4; g.at(-1, expr="smug").at(.55, expr="boo", pose="boo").at(T + .2, expr="bored", pose="down").at(2.35, expr="scared", pose="mouth")
    g.x.k = [(0, 760), (.5, 760), (.7, 630), (T, 640), (T + .4, 725)]; g.s.k = [(0, .9), (.5, .9), (.7, 1.12), (T, 1.12), (T + .4, .95)]; g.look.k = [(0, (-.7, .2)), (2.4, (-.7, .2)), (2.6, (.9, -.5)), (3.3, (.9, -.7))]
    return Scene(D[5], bg=[(.8, attic)], actors=[g, c, pow_(.62, 640, 1350, 1.7)], vig=80, cam=Cam((480, 1230, 1.0), (460, 1235, 1.08), shake=(.6, 1.1, 16)),
                 items=[big("THEN HE TRIED THE CAT.", 0, 385, 210, until=.58), big('"BOO!!"', .58, 400, 320, until=T), big("THE CAT IS STARING", T, 345, 215), big("AT NOTHING.", T + .75, 520, 230, YELLOW)])


def s6():
    """Look behind you."""
    T, U = 1.5, 2.55
    g = Ghost(480, 2160, 1.5); g.z = 4; g.at(-1, expr="scared", pose="mouth").at(T, expr="scream", pose="boo"); g.hat.set(T, False); g.look.k = [(0, (-.8, 0)), (.35, (-.8, 0)), (.55, (1, -.3)), (.95, (1, -.3)), (1.15, (-1, -.2)), (T, (0, 0))]; g.hidden = [(U, 99)]
    h = Prop(lambda cv, t: Ghost.tophat(cv, 0, 0), 480, 1130, 1.5, z=5); h.hidden = [(-9, T), (U, 99)]; h.y.k = [(T, 1130), (T + .3, 760), (T + .8, 1000)]; h.rot.k = [(T, 0), (T + .8, 40)]
    k = kenji(330, 2050, 1.25, "score", "smug", 0); k.hidden = [(-9, U)]; k.at(U + .3, expr="joy", talk=.7)
    def sc(cv, hr, hl, t): scorecard(cv, hr[0] + 60, hr[1] - 90, 1.35, "10/10", (240, 170, 20), 6 * math.sin(t * 6)); draw(cv, ell(*hr, 32, 32), KENJI["skin"], w=6)
    k.prop.set(-1, sc)
    c = Cat(800, 2020, .72, flip=True, hat="santa", seed=1.0); c.z = 5; c.hidden = [(-9, U)]; c.at(-1, expr="stare"); c.look.k = [(0, (.4, -1))]
    def bg(cv, t): (attic if t < T else rays((225, 30, 80), (255, 90, 110), 480, 1400) if t < U else rays((90, 60, 220), (125, 100, 245), 420, 1300))(cv, t)
    return Scene(D[6], bg=[(.8, bg)], actors=[g, h, k, c, pow_(T, 480, 1500, 2.2), pow_(U, 420, 1350, 1.6)], vig=0, cam=Cam((480, 1230, 1.0), (480, 1225, 1.06), shake=(T, U, 26)),
                 items=[big("WHAT'S BEHIND ME?!", 0, 385, 220, until=T), big("AAAAAAAAAH!!!", T, 385, 270, YELLOW, until=U), big("FINALLY. A 10.", U, 385, 250)])


def s7():
    """Loop: the parlor. The ghost hides behind Kenji; the cat looks past YOU."""
    k = kenji(245, 2010, 1.12, "shrug", "smug", 0); k.at(.4, talk=.7).at(1.35, expr="worried", pose="clutch").at(3.5, pose="panic", expr="shock", talk=1); k.look.k = [(0, (.6, .2)), (1.4, (.9, .6))]
    g = Ghost(740, 1880, .9); g.z = 3; g.at(-1, expr="scared", pose="mouth").at(3.55, expr="boo", pose="boo"); g.x.k = [(0, 735), (3.4, 735), (3.7, 700)]; g.look.k = [(0, (-.2, .8)), (9, (-.2, .8))]
    c = Cat(600, 2110, .85, hat="santa", seed=1.0); c.z = 7; c.at(-1, expr="smug").at(.9, expr="stare"); c.look.k = [(0, (-.6, -.2)), (.9, (-.6, -.2)), (1.15, (0, 0))]; c.s.k = [(0, .8), (1.0, .8), (3.4, .93), (4, .93)]
    return Scene(D[7], bg=[(.9, parlor)], actors=[k, g, c], vig=60, cam=Cam((480, 1235, 1.0), (490, 1250, 1.05)),
                 items=[big("NOW HE'S STARING", 0, 330, 215), big("BEHIND YOU.", .95, 495, 230, YELLOW), CS(["WHAT MAKES YOU", "SCREAM?"], 1.9, 712, 72)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def wail(m, t, d=.9, g=.5, f0=500, f1=900):
    """Ghost / Kenji cartoon scream: a wobbling theremin."""
    np = music.np; tt = np.arange(int(d * music.SR)) / music.SR; u = tt / d
    f = f0 + (f1 - f0) * np.sin(np.pi * np.minimum(1, u * .7 + .1)) + 28 * np.sin(2 * np.pi * 7.5 * tt)
    ph = 2 * np.pi * np.cumsum(f) / music.SR
    m._add((np.sin(ph) + .35 * np.sin(2 * ph) + .15 * np.sin(3 * ph)) * np.minimum(1, u * 14) * (1 - u) ** .5 * .3, t, g)


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("carol_of_the_bells", 0, s[1], style="tension", bpm=204)
    m.cue("deck_the_halls", s[1], s[2], style="jolly", bpm=222)
    m.cue("god_rest_ye", s[2], s[3], style="sneaky", bpm=178)
    m.cue("jingle_bells", s[3], s[3] + .9, style="musicbox", bpm=170)
    m.cue("jingle_bells", s[3] + .95, s[4], style="triumph", bpm=230, minor=True)
    m.cue("we_wish_you", s[4], s[4] + 1.0, style="sneaky", bpm=190)
    m.cue("carol_of_the_bells", s[4] + 1.05, s[4] + 2.25, style="triumph", bpm=226)
    m.cue("silent_night", s[4] + 2.3, s[5], style="musicbox", bpm=130, minor=True)
    m.cue("god_rest_ye", s[5], s[5] + 1.5, style="tension", bpm=200)
    m.cue("silent_night", s[5] + 1.6, s[6] + 1.45, style="musicbox", bpm=96, minor=True)
    m.cue("joy_to_the_world", s[6] + 2.55, s[7], style="triumph", bpm=218)
    m.cue("silent_night", s[7], s[7] + 1.8, style="musicbox", bpm=108, minor=True)
    m.cue("carol_of_the_bells", s[7] + 1.8, end, style="tension", bpm=204)
    m.bed("wind", 0, end, .25)
    wail(m, 0, 1.0, .5, 520, 950); m.sfx("boom", 0.02, .8); m.sfx("pop", 1.15, .9); m.sting(1.6, "sad", .35)
    m.sfx("slam", s[1] + 1.15, 1.1); m.sting(s[1] + 1.3, "ding", .5)
    m.sfx("whoosh", s[2] + .7, .5); wail(m, s[2] + 1.0, .22, .3, 1100, 1300); m.sfx("pop", s[2] + 1.55, .9)
    wail(m, s[3] + .95, 1.0, .5, 480, 820); m.sfx("pop", s[3] + 1.55, .9); m.sting(s[3] + 1.8, "ding", .4)
    m.sfx("scratch", s[4] + .5, .6); wail(m, s[4] + 1.05, 1.15, .6, 520, 1050); m.sfx("boom", s[4] + 1.05, .9); m.sting(s[4] + 2.7, "sad", .35)
    wail(m, s[5] + .58, .6, .5, 260, 420); m.sfx("boom", s[5] + .6, 1.0); m.sting(s[5] + 2.3, "question", .4)
    m.sfx("boom", s[6] + 1.5, 1.2); wail(m, s[6] + 1.5, 1.05, .75, 600, 1400); m.sting(s[6] + 2.6, "fanfare", .5); m.sfx("pop", s[6] + 2.55, .9)
    m.sting(s[7] + 1.0, "chime", .35); meow(m, s[7] + 1.4, .4); m.sfx("whoosh", s[7] + 3.45, .6)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep88", scenes, score, check="--check" in sys.argv)
