import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music

# Part 41: Kenji's Christmas light war. FORMAT: Pigeon rivalry (head to head; both lose).
# Kenji vs the pigeon across one snowy street: Kenji's house vs the pigeon's mailbox.
# ROUND 1 lights: Kenji 100, the pigeon 101. ROUND 2 a giant inflatable Santa: the pigeon pecks it, PSSSH, it
# flies away. FINAL ROUND Kenji plugs in EVERYTHING (a tower of power strips, 99%); the pigeon adds ONE tiny bulb:
# 100%, BLACKOUT, the whole street. In the dark the only light left is the cat's eyes. Winner: nobody.
# Power comes back and they go straight back at it (loops to frame 1). Ending: both lose.
# Sets: snowy night street (house + mailbox), a close-up porch wall with the power-strip tower, the blackout street.
# Hook style: mid-action (a light string flying), "CHRISTMAS LIGHT WAR." Palette: deep teal-blue night, warm lights.

GROUND_Y = 1500
NIGHT = ((10, 30, 60), (40, 90, 120))
DARK = ((4, 6, 16), (10, 14, 30))
GOLD = (255, 205, 70)
RED = (220, 50, 60)
YELLOW = (255, 225, 40)
LCOLS = [(255, 70, 70), (80, 230, 110), (255, 215, 60), (90, 170, 255), (255, 120, 220)]


# ---------------------------------------------------------------- set pieces
def night_sky(dark=False):
    def f(cv, t):
        sky(cv, *(DARK if dark else NIGHT), 0, 1500)
        stars(cv, t, 120 if dark else 80)
        moon(cv, 880, 230, 58)
        if not dark:
            clouds(cv, t, 420, a=35)
    return f


def far_city(dark=False):
    def f(cv, t):
        if dark:
            skyline(cv, t, 1330, col=(14, 16, 30), lit=(14, 16, 30))
        else:
            skyline(cv, t, 1330, col=(24, 52, 80), lit=(255, 214, 120))
    return f


def snowy_ground(dark=False):
    def f(cv, t):
        if dark:
            ground(cv, GROUND_Y, (60, 66, 90), (30, 34, 52))
        else:
            ground(cv, GROUND_Y, (236, 244, 252), (170, 196, 222))
            snow_piles(cv, GROUND_Y + 10)
    return f


def mailbox(level_fn, dark=False):
    """The pigeon's mailbox (top at about y=1250), decorated with level_fn(t) light rows."""
    def f(cv, t):
        x = 850
        cv.drawRect(skia.Rect(x - 14, 1250, x + 14, GROUND_Y + 20), fillp((60, 50, 50) if not dark else (20, 20, 26)))
        body = rrect(x - 120, 1130, x + 120, 1260, 50)
        draw(cv, body, (40, 90, 170) if not dark else (16, 22, 40), w=7)
        draw(cv, rrect(x + 90, 1080, x + 104, 1170, 4), RED if not dark else (30, 20, 24), w=4)
        text(cv, "P.", x - 10, 1225, 54, WHITE if not dark else (50, 50, 60))
        lv = level_fn(t)
        if dark or lv <= 0:
            return
        rows = [[(x - 150, 1135), (x, 1105), (x + 150, 1135)]]
        if lv >= 2:
            rows += [[(x - 140, 1270), (x, 1300), (x + 140, 1270)], [(x - 40, 1300), (x - 30, 1500)],
                     [(x + 40, 1300), (x + 30, 1500)]]
        for i, r in enumerate(rows):
            string_lights(cv, t, r, sag=14, n_per=6 if i < 2 else 4, seed=i * 2)
        if lv >= 3:      # the ONE tiny bulb, on a stick, glowing bigger than it should
            cv.drawPath(poly([(x + 100, 1130), (x + 100, 1000)], close=False), strokep((60, 50, 50), 6))
            glow(cv, x + 100, 985, 120, (255, 245, 200), 220)
            draw(cv, ell(x + 100, 985, 18, 22), (255, 250, 220), w=4)
    return f


def moms_house(level_fn, dark=False):
    def f(cv, t):
        lv = level_fn(t)
        x0, w, h = 40, 600, 820
        top = GROUND_Y - h
        house(cv, t, x0, GROUND_Y, w, h, wall=(226, 196, 160) if not dark else (40, 36, 46),
              roof=(150, 62, 60) if not dark else (30, 22, 28), lights=(not dark), snow=not dark,
              window_lit=not dark, door=(120, 70, 50) if not dark else (28, 20, 20))
        if dark:
            return
        if lv >= 1:       # 100 lights: every edge, every window, the bushes
            glow(cv, x0 + w / 2, top + 400, 520, (255, 190, 120), 50)
            for i, yy in enumerate((top + 60, top + 300, top + 560, GROUND_Y - 30)):
                string_lights(cv, t, [(x0 - 10, yy), (x0 + w / 2, yy + 30), (x0 + w + 10, yy)], sag=26,
                              n_per=9, seed=i * 3)
            for sd in (0, 1):
                string_lights(cv, t, [(x0 + sd * w, top + 40), (x0 + sd * w, GROUND_Y - 40)], sag=0, n_per=12,
                              seed=sd)
    return f


def street(k_lv, p_lv, dark=False):
    return [(0.0, night_sky(dark)), (0.3, far_city(dark)), (1.0, moms_house(k_lv, dark)),
            (1.0, mailbox(p_lv, dark)), (1.0, snowy_ground(dark))] + ([] if dark else [(1.0, Snow(130, seed=3))])


def porch_wall(cv, t):
    """Close-up: siding, one outlet, a tower of power strips plugged into each other."""
    sky(cv, (62, 96, 120), (40, 66, 90), 0, H)
    for y in range(0, H, 70):
        cv.drawRect(skia.Rect(-600, y, W + 600, y + 8), fillp((30, 50, 70), 150))
    string_lights(cv, t, [(-100, 160), (540, 230), (W + 100, 160)], sag=30, n_per=12, seed=4)
    draw(cv, rrect(700, 600, 900, 860, 20), (236, 236, 236), w=7)                         # outlet
    for yy in (650, 760):
        cv.drawPath(rrect(760, yy, 776, yy + 46, 4), fillp(INK))
        cv.drawPath(rrect(824, yy, 840, yy + 46, 4), fillp(INK))
    # the tower: 6 power strips stacked, cords spaghetti everywhere
    for i in range(6):
        y = 820 + i * 110
        x = 760 + 25 * math.sin(i * 1.7)
        draw(cv, rrect(x - 130, y, x + 130, y + 60, 14), (245, 245, 245), w=6)
        for j in range(4):
            cv.drawCircle(x - 90 + j * 60, y + 30, 11, fillp(INK))
        cv.drawCircle(x + 112, y + 30, 9, fillp((255, 60, 60) if (t * 4 + i) % 2 > 1 else (120, 0, 0)))
        for j in range(3):
            p = skia.Path()
            p.moveTo(x - 90 + j * 60, y + 30)
            p.cubicTo(x - 300 - j * 40, y + 90 + j * 30, x - 420 + i * 30, y - 80, -50, y + 40 + j * 40)
            cv.drawPath(p, strokep(LCOLS[(i + j) % 5], 8))
    ground(cv, 1560, (220, 230, 240), (160, 176, 200))


PORCH = [(1.0, porch_wall), (1.0, Snow(60, seed=31))]


# ---------------------------------------------------------------- props
def light_coil(cv, t):
    """A tangled string of lights (thrown)."""
    for k in range(3):
        cv.drawPath(ell(0, -40, 70 - k * 14, 46 - k * 8), strokep((30, 50, 30), 5))
    for i in range(10):
        a = i * 0.63 + t * 2
        x, y = 60 * math.cos(a), -40 + 40 * math.sin(a)
        c = LCOLS[i % 5]
        glow(cv, x, y, 22, c, 140)
        draw(cv, ell(x, y, 8, 11), c, w=3)


def santa_balloon(cv, t):
    """Giant inflatable Santa (origin at the base)."""
    draw(cv, ell(0, -260, 200, 250), (215, 40, 50), w=8)
    draw(cv, rrect(-190, -250, 190, -195, 25), INK, w=0)
    draw(cv, rrect(-40, -258, 40, -188, 8), GOLD, w=5)
    draw(cv, ell(0, -560, 150, 140), (255, 222, 196), w=8)
    draw(cv, blob([(-150, -560), (-120, -420), (0, -360), (120, -420), (150, -560), (0, -500)]), WHITE, w=7)
    for sd in (-1, 1):
        cv.drawCircle(sd * 50, -590, 14, fillp(INK))
    draw(cv, blob([(-150, -640), (0, -830), (120, -760), (150, -640)]), (215, 40, 50), w=7)
    draw(cv, rrect(-165, -665, 165, -615, 25), WHITE, w=6)
    draw(cv, ell(125, -770, 30, 30), WHITE, w=5)


def plug_in_hand(cv, hr, hl, t):
    x, y = hr
    p = skia.Path()
    p.moveTo(x, y)
    p.cubicTo(x + 120, y + 300, x - 200, y + 400, x - 300, y + 700)
    cv.drawPath(p, strokep((30, 30, 36), 12))
    draw(cv, rrect(x - 30, y - 70, x + 30, y + 10, 10), (245, 245, 245), w=6)
    for sd in (-1, 1):
        cv.drawRect(skia.Rect(x + sd * 14 - 5, y - 110, x + sd * 14 + 5, y - 70), fillp((210, 190, 120)))


def meter(val_fn):
    def f(cv, t):
        v = val_fn(t)
        draw(cv, rrect(-230, -70, 230, 70, 20), (24, 26, 36), w=7)
        col = (90, 220, 110) if v < 80 else ((255, 200, 50) if v < 99 else (255, 60, 60))
        cv.drawRect(skia.Rect(-210, -50, -210 + 420 * v / 100, 50), fillp(col))
        text(cv, f"POWER {v}%", 0, 22, 62, WHITE, stroke=8)
    return f


def darkness(a=225):
    def f(cv, t):
        cv.drawRect(skia.Rect(-800, -800, W + 800, H + 800), fillp((2, 4, 14), a))
    return f


def glowing_eyes(cat):
    def f(cv, t):
        s = cat.s(t)
        for sd in (-1, 1):
            x, y = sd * 66 * s, -342 * s
            glow(cv, x, y, 80 * s, (150, 255, 110), 200)
            draw(cv, ell(x, y, 34 * s, 40 * s), (170, 255, 120), w=0)
            draw(cv, ell(x, y, 9 * s, 30 * s), INK, w=0)
    return f


def zap(t0):
    def f(cv, t):
        if not (t0 <= t < t0 + 0.6):
            return
        r = random.Random(int(t * 30))
        for _ in range(3):
            pts = [(0, 0)]
            for i in range(6):
                pts.append((pts[-1][0] + r.uniform(-70, 70), pts[-1][1] - 60))
            cv.drawPath(poly(pts, close=False), strokep((255, 250, 140), 10))
        glow(cv, 0, -150, 260, (255, 250, 160), 160)
    return f


# ---------------------------------------------------------------- cast
CAM0 = (540, 1000, 1.0)


def cast(seed=0.0):
    k = Human(KENJI, x=300, y=1830, s=0.6, seed=seed)
    p = Pigeon(x=830, y=1135, s=0.68, flip=True, band=True, seed=seed + 1)
    m = Cat(x=560, y=1870, s=0.34, hat="santa", seed=seed + 2)
    return k, p, m


def scene0():
    k, p, m = cast()
    k.at(0.0, pose="present", expr="shout").at(0.5, pose="point", expr="angry", talk=0.9)
    p.expr.set(0.0, "angry")
    p.flap = [(0.6, 1.1)]
    m.at(0.0, expr="stare", look=(0.6, -0.3))
    coil = Prop(light_coil, x=420, y=1400, s=1.0)
    coil.z = 3
    coil.x.k = [(0.0, 420), (0.55, 330)]
    coil.y.k = [(0.0, 1360), (0.28, 820), (0.55, 700)]
    coil.rot.k = [(0.0, 0), (0.55, 300)]
    coil.at(0.0, hide=0.0)
    coil.hidden = [(0.6, 99)]
    return Scene(2.6, bg=street(lambda t: 0 if t < 0.6 else 1, lambda t: 1), actors=[k, p, m, coil],
                 fg=[Snow(70, seed=21, near=True)], cam=Cam(CAM0, (540, 990, 1.04), shake=(0.55, 0.75, 10)),
                 items=[dict(XS("CHRISTMAS LIGHT WAR.", WHITE, 96, 0.0, (465, 230), ang=-3, wob=2, maxw=840), pop=False),
                        CS(["vs. THE PIGEON."], 0.7, 420, 50, bg=YELLOW)])


def scene1():
    k, p, m = cast(seed=1.0)
    k.at(0.0, pose="cheer", expr="joy", talk=1.0).at(1.4, pose="panic", expr="shock")
    p.flap = [(0.9, 1.3)]
    p.at(1.4, expr="angry")
    m.at(0.0, expr="neutral", look=(-0.6, -0.2))
    return Scene(2.6, bg=street(lambda t: 1, lambda t: 1 if t < 1.1 else 2), actors=[k, p, m],
                 fg=[Snow(70, seed=22, near=True)], cam=Cam((540, 1000, 1.02), (600, 1010, 1.08), shake=(1.1, 1.3, 8)),
                 items=[CS(["ROUND 1: lights."], 0.05, 250, 46, bg=WHITE),
                        dict(XS("KENJI: 100.", GOLD, 92, 0.3, (465, 430), ang=-3, wob=2), until=1.1),
                        XS("PIGEON: 101.", (150, 220, 255), 96, 1.15, (465, 430), ang=3, wob=3)])


def scene2():
    k, p, m = cast(seed=2.0)
    k.at(0.0, x=190, pose="present", expr="smug", talk=0.8).at(1.6, pose="panic", expr="shock")
    sb = Prop(santa_balloon, x=470, y=1820, s=0.05)
    sb.z = -1
    sb.s.k = [(0.0, 0.2), (0.8, 0.95), (1.4, 0.95), (1.55, 0.8)]
    sb.x.k = [(0.0, 470), (1.45, 470), (2.6, 1500)]
    sb.y.k = [(0.0, 1820), (1.45, 1820), (2.0, 700), (2.6, -200)]
    sb.rot.k = [(0.0, 0), (1.45, 0), (2.6, 540)]
    p.at(0.0, x=830).at(0.9, x=560, y=1060, move=0.4)
    p.flap = [(0.9, 1.3)]
    p.at(1.35, expr="angry")
    m.at(0.0, x=930, y=1870, expr="stare")
    return Scene(2.8, bg=street(lambda t: 1, lambda t: 2), actors=[sb, k, p, m],
                 fg=[Snow(70, seed=23, near=True)], cam=Cam((540, 1000, 1.0), (540, 980, 1.03), shake=(1.45, 1.8, 10)),
                 items=[CS(["ROUND 2: a GIANT Santa."], 0.05, 250, 46, bg=WHITE),
                        dict(XS("*peck*", WHITE, 80, 1.3, (640, 470), ang=-6, wob=3), until=1.6),
                        XS("PSSSSHHH", (255, 120, 110), 110, 1.6, (465, 470), ang=5, wob=5)])


def scene3():
    k = Human(KENJI, x=330, y=2300, s=1.05, seed=3.0)
    k.at(0.0, pose="hold", expr="intense").at(1.3, pose="phone", expr="smug", talk=0.7)
    k.prop.set(1.3, plug_in_hand)
    mt = Prop(meter(lambda t: min(99, int(40 + 59 * min(1, t / 1.6)))), x=700, y=1150, s=1.0)
    mt.z = 5
    return Scene(2.8, bg=PORCH, actors=[k, mt], cam=Cam((540, 1000, 1.0), (520, 1040, 1.07)),
                 items=[CS(["FINAL ROUND:"], 0.05, 250, 46, bg=WHITE),
                        XS("plug in EVERYTHING.", GOLD, 84, 0.4, (465, 420), ang=-3, wob=2, maxw=820)])


def scene4():
    k, p, m = cast(seed=4.0)
    k.at(0.0, pose="hips", expr="smug")
    p.at(0.0, x=760).at(0.4, x=840, walk=0.6, move=0.6, flip=False).at(1.1, flip=True)
    p.expr.set(1.0, "angry")
    mt = Prop(meter(lambda t: 99 if t < 1.2 else 100), x=520, y=1040, s=0.8)
    mt.z = 5
    return Scene(2.2, bg=street(lambda t: 1, lambda t: 2 if t < 1.1 else 3), actors=[k, p, m, mt],
                 fg=[Snow(70, seed=24, near=True)], cam=Cam((620, 1060, 1.06), (700, 1080, 1.18), shake=(1.15, 1.4, 8)),
                 items=[CS(["the pigeon adds:", "1 tiny bulb."], 0.05, 260, 46, bg=WHITE)])


def scene5():
    k, p, m = cast(seed=5.0)
    k.at(0.0, pose="panic", expr="shock")
    p.at(0.0, expr="angry")
    z = Prop(zap(0.0), x=850, y=1100, s=1.0)
    z.z = 6
    dk = Prop(darkness(150), x=0, y=0)
    dk.z = 5
    return Scene(2.6, bg=street(lambda t: 1, lambda t: 3, dark=True), actors=[k, p, m, dk, z],
                 cam=Cam((540, 1000, 1.06), CAM0, shake=(0.0, 0.6, 18)),
                 items=[dict(XS("*BZZZT*", (255, 250, 140), 96, 0.0, (465, 300), ang=-5, wob=5), until=0.8),
                        XS("BLACKOUT.", WHITE, 120, 0.8, (465, 300), ang=-3, wob=2),
                        CS(["the WHOLE street."], 1.4, 500, 46, bg=(200, 210, 230))])


def scene6():
    m = Cat(x=540, y=1880, s=0.9, hat="santa", seed=6.0)
    m.at(0.0, expr="shock")
    eyes = Prop(glowing_eyes(m), x=540, y=1880)
    eyes.z = 6
    dk = Prop(darkness(235), x=0, y=0)
    dk.z = 5
    return Scene(2.8, bg=street(lambda t: 1, lambda t: 3, dark=True), actors=[m, dk, eyes],
                 cam=Cam((540, 1150, 1.0), (540, 1200, 1.08)),
                 items=[CS(["the only light left:"], 0.05, 260, 46, bg=(200, 210, 230)),
                        XS("the cat's eyes.", (170, 255, 120), 96, 0.7, (465, 450), ang=-3, wob=2),
                        CS(["winner: NOBODY."], 1.6, 640, 46, bg=YELLOW)])


def scene7():
    k, p, m = cast(seed=7.0)
    k.at(0.0, pose="cheer", expr="joy").at(0.6, pose="point", expr="angry", talk=0.9)
    p.expr.set(0.0, "angry")
    p.flap = [(0.7, 1.2)]
    m.at(0.0, expr="stare", look=(0.6, -0.3))
    return Scene(2.8, bg=street(lambda t: 1 if t > 0.35 or (t * 20) % 2 > 1 else 0, lambda t: 3), actors=[k, p, m],
                 fg=[Snow(70, seed=21, near=True)], cam=Cam((540, 990, 1.04), CAM0),
                 items=[dict(CS(["power's back. ROUND 4."], 0.1, 250, 46, bg=WHITE), until=1.2),
                        XS("WHO HAD BETTER LIGHTS?", WHITE, 84, 1.2, (465, 250), ang=-3, wob=2, maxw=820),
                        CS(["comment: KENJI or THE PIGEON?"], 1.6, 440, 42, bg=YELLOW)])


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6(), scene7()]


# ---------------------------------------------------------------- score (public-domain carols)
def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("jingle_bells", 0.0, st[2], style="jolly", bpm=176)
    m.cue("carol_of_the_bells", st[2], st[3], style="sneaky", bpm=168)
    m.cue("god_rest_ye", st[3], st[5], style="tension", bpm=150, minor=True)
    m.cue("silent_night", st[5], st[7], style="musicbox", bpm=90)
    m.cue("jingle_bells", st[7], end, style="jolly", bpm=176)
    m.sfx("whoosh", 0.0, 0.5)                    # lights thrown
    m.sfx("pop", st[0] + 0.6, 0.6)
    m.sting(st[0] + 0.7, "fanfare", 0.6)
    m.sting(st[1] + 0.3, "ding", 0.6)            # 100
    m.sting(st[1] + 1.15, "sad", 0.7)            # 101
    m.sfx("wind", st[2] + 0.1, 0.4)              # inflating
    m.sfx("pop", st[2] + 1.35, 0.8)              # peck
    m.sfx("wind", st[2] + 1.5, 0.9)              # PSSSH
    m.sfx("whoosh", st[2] + 1.9, 0.6)
    m.sfx("slam", st[3] + 1.4, 0.5)              # plug in
    m.sting(st[4] + 1.1, "question", 0.8)        # 1 tiny bulb
    m.sfx("scratch", st[5], 0.9)                 # BZZZT
    m.sfx("boom", st[5] + 0.05, 0.9)
    m.sting(st[6] + 0.7, "chime", 0.6)
    m.sting(st[6] + 1.6, "sad", 0.6)
    m.sfx("pop", st[7] + 0.35, 0.6)              # power back
    m.sting(st[7] + 1.3, "question")
    for t in st[1:]:
        m.sfx("whoosh", t - 0.12, 0.3)
    m.save(path, fade=0.1)


if __name__ == "__main__":
    run("ep41", scenes, score, check="--check" in sys.argv)
