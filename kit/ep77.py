import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep75 import hum
from ep76 import sock, pot, GREEN, LIME, PYJAMA

# Part 77: DON'T WASH THE SOCK. FORMAT: Against the clock. Mom put the 2019 sock in the wash and the washing machine
# is now a bomb with a 20-second display. Bomb-movie cliches (the expert, the wires, the confessions), then: DING.

DEJA = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
ZERO = 18.0                      # the display reaches 00 here (seconds into the episode)
POSES["hug"] = ((30, -300), (30, -300))
POSES["hatch"] = ((190, -330), (150, -270))
POSES["tiny"] = ((235, -450), (112, -300))
SN = Snow(60, seed=91)


def clock(t0, fixed=None):
    return lambda t: fixed if fixed is not None else max(0, math.ceil(20 * (1 - (t0 + t) / ZERO)))


def washer(num, r=1.0, angry=True, clean=False, door=None, dryer=False):
    """The bomb. Origin at its bottom centre, 620 wide, 800 high."""
    def f(cv, t):
        q = 0 if clean else 1
        body = (255, 150, 60) if dryer else (236, 244, 255)
        if q: glow(cv, 0, -330, 430, LIME, 130)
        for sd in (-1, 1): draw(cv, rrect(sd * 230 - 40, -30, sd * 230 + 40, 14, 8), (70, 76, 110), w=8)
        draw(cv, rrect(-310, -800, 310, -16, 46), body, w=12)
        draw(cv, rrect(-310, -800, 310, -628, 46), shade(body, .84), w=11)
        n = num(t); hot = n <= 5 and not clean
        draw(cv, rrect(-130, -772, 130, -650, 18), (24, 16, 30), w=9)
        text(cv, f"00:{n:02d}", 0, -711, 104, (120, 255, 140) if clean else ((255, 240, 90) if hot and int(t * 8) % 2 else (255, 60, 60)))
        draw(cv, ell(-220, -712, 44, 44), (255, 210, 70), w=9); a = t * 7
        cv.drawPath(poly([(-220, -712), (-220 + 32 * math.cos(a), -712 + 32 * math.sin(a))], close=False), strokep(INK, 10))
        draw(cv, ell(218, -712, 34, 34), RED if int(t * 5) % 2 else (130, 30, 50), w=9)
        draw(cv, ell(0, -330, 232, 232), (150, 166, 200), w=12)
        cv.save(); cv.clipPath(ell(0, -330, 184, 184), doAntiAlias=True)
        cv.drawRect(skia.Rect(-200, -540, 200, -100), fillp((190, 236, 255) if clean else (50, 90, 40)))
        if q:
            cv.save(); cv.translate(0, -330); cv.rotate(t * 420)
            cv.save(); cv.translate(-20, -150); sock(cv, t, .9, stink=False); cv.restore(); cv.restore()
            for i in range(16):
                a = i * 2.4 + t * 5; cv.drawCircle(150 * math.cos(a), -250 + 60 * math.sin(a * 1.3) + (i % 4) * 34, 24 + 6 * (i % 4), fillp(LIME, 150))
        cv.restore()
        draw(cv, ell(0, -330, 184, 184), None, w=11)
        if angry and q:                                                       # it has a mean face
            for sd in (-1, 1):
                draw(cv, ell(sd * 84, -356, 48, 54), WHITE, w=8); cv.drawCircle(sd * 76 + 5 * math.sin(t * 20), -346, 18, fillp(INK))
                cv.drawPath(poly([(sd * 146, -440), (sd * 34, -396)], close=False), strokep(INK, 22))
            p = skia.Path(); p.moveTo(-86, -240); [p.lineTo(-86 + 29 * i, -240 + (26 if i % 2 else 0)) for i in range(1, 7)]; cv.drawPath(p, strokep(INK, 15)); cv.drawPath(p, strokep(WHITE, 6))
        cv.drawPath(ell(-90, -450, 46, 18), fillp(WHITE, 120))
    return f


def shaking(p, x, y, dur, amp=10, hop=26):
    n = int(dur / .09) + 2
    p.x.k = [(i * .09, x + (amp if i % 2 else -amp)) for i in range(n)]; p.y.k = [(i * .09, y - (hop if i % 3 == 1 else 0)) for i in range(n)]
    p.rot.k = [(i * .09, (2.6, -2.2, 1.2)[i % 3]) for i in range(n)]
    return p


def laundry(wall=(70, 206, 190), tile=(110, 226, 208), fa=(255, 90, 120), fb=(255, 236, 226), dark=False):
    def f(cv, t):
        sky(cv, wall, wall, 0, 1700)
        for j in range(8):
            for i in range(9):
                if (i + j) % 2: draw(cv, rrect(-160 + i * 160, 440 + j * 160, -8 + i * 160, 592 + j * 160, 14), tile, w=0)
        draw(cv, rrect(-200, 800, 260, 834, 4), (255, 206, 90), w=9)
        for i, c in enumerate(((255, 120, 70), (120, 90, 230), (255, 250, 240))):
            draw(cv, rrect(-60 + i * 104, 680 + i * 14, 26 + i * 104, 800, 12), c, w=9); cv.drawCircle(-17 + i * 104, 750, 20, fillp(YELLOW if i != 2 else RED))
        draw(cv, rrect(760, 620, 1080, 960, 16), (30, 50, 130), w=12)
        cv.save(); cv.clipRect(skia.Rect(766, 626, 1074, 954)); SN(cv, t); cv.restore()
        cv.drawPath(poly([(920, 620), (920, 960)], close=False), strokep(INK, 10)); cv.drawPath(poly([(760, 790), (1080, 790)], close=False), strokep(INK, 10))
        if not dark: string_lights(cv, t, [(-100, 560), (260, 590), (620, 566), (1180, 590)], sag=50)
        for j in range(6):
            for i in range(9):
                y0 = 1640 + j * 120; cv.drawRect(skia.Rect(-280 + i * 180, y0, -100 + i * 180, y0 + 121), fillp(fa if (i + j) % 2 else fb))
        cv.drawPath(poly([(-300, 1640), (1400, 1640)], close=False), strokep(INK, 11))
    return f


def suds(seed, dur, y0=1950):
    r = random.Random(seed); B = [(r.uniform(-40, 1060), r.uniform(0, 1), r.uniform(16, 46), r.uniform(.25, .6)) for _ in range(26)]
    def f(cv, t):
        for x, o, q, v in B:
            u = (o + t * v) % 1; X, Y = x + 30 * math.sin(t * 2 + o * 9), y0 - 1250 * u
            cv.drawCircle(X, Y, q, fillp((236, 255, 210), 90)); cv.drawPath(ell(X, Y, q, q), strokep(WHITE, 5, 190)); cv.drawCircle(X - q * .35, Y - q * .35, q * .2, fillp(WHITE, 230))
    return Prop(f, x=0, y=0, z=8)


def front(num, dur):
    """Frame-1 cast: Kenji hugging the corner of the machine, the cat on top."""
    w = shaking(Prop(washer(num), x=650, y=1850, z=2), 650, 1850, dur, 9, 24)
    k = Human(KENJI, 240, 1960, 1.0, seed=.4); k.z = 4; k.at(-1, pose="panic", expr="shock", talk=9); k.look.k = [(0, (.8, 0)), (9, (.8, 0))]; k.rot.k = [(i * .14, 6 if i % 2 else -3) for i in range(int(dur / .14) + 2)]
    c = Cat(850, 1080, .46, hat="santa", seed=1.0); c.z = 3; c.at(-1, expr="shock"); c.y.k = [(i * .09, 1080 - (64 if i % 3 == 1 else 0)) for i in range(int(dur / .09) + 2)]; c.look.k = [(0, (-.6, .6)), (9, (-.6, .6))]
    return [w, k, c, suds(5, dur)]


D = [2.5, 2.5, 2.9, 3.1, 2.4, 3.5, 3.1, 4.2]
ST = [sum(D[:i]) for i in range(len(D))]


def s0():
    return Scene(D[0], bg=[(.9, laundry())], actors=front(clock(ST[0]), D[0]), vig=10, cam=Cam((470, 1200, 1.0), (500, 1210, 1.07), shake=(0, 2.5, 7)),
                 items=[dict(big("DON'T WASH THE SOCK!", 0, 345, 185), pop=False), dict(cap("(last washed: 2019.)", 0, 500, 66, bg=WHITE), pop=False)])


def lemon(cv, x, y, s=1.0, rot=0):
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s); draw(cv, blob([(-84, 0), (-50, -50), (30, -52), (84, 0), (30, 52), (-50, 50)]), (255, 226, 50), w=9); cv.drawPath(ell(-14, -22, 24, 10), fillp(WHITE, 190)); cv.restore()


def s1():
    """Mom is helpful."""
    T = 1.1
    m = Human(MOM, 470, 1990, 1.22, seed=.3); m.z = 3; m.at(-1, pose="idle", expr="neutral").at(0.1, pose="cheer", expr="joy", talk=2.4); m.y.k = [(0, 2040), (.25, 1970), (.45, 1990), (9, 1990)]
    m.prop.set(-9, lambda cv, a, b, t: (lemon(cv, a[0], a[1] - 50, .9, 12 * math.sin(t * 7)), lemon(cv, b[0], b[1] - 50, .9, -12 * math.sin(t * 7))))
    A = [m]
    for i in range(12):
        t0 = T + i * .07; l = Prop(lambda cv, t: lemon(cv, 0, 0), x=0, y=0, s=.8 + .1 * (i % 4), z=1 + 4 * (i % 2)); l.hidden = [(-9, t0)]; l.x.k = [(t0, 60 + (i * 271) % 860), (t0 + 1.1, 40 + (i * 271) % 900)]; l.y.k = [(t0, 560), (t0 + .9, 2150)]; l.rot.k = [(t0, 0), (t0 + .9, 400 - 90 * i)]; A.append(l)
    return Scene(D[1], bg=[(.6, rays((255, 120, 60), (255, 160, 90)))], actors=A, vig=10, cam=Cam((480, 1200, 1.0), (480, 1180, 1.08)),
                 items=[big("MOM WASHED IT.", 0, 385, 235, until=T), big('"I ADDED LEMON!"', T, 385, 210, YELLOW)])


def soup(cv, a, b, t):
    cv.save(); cv.translate((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 24); draw(cv, blob([(-140, -40), (140, -40), (100, 60), (0, 80), (-100, 60)]), (90, 150, 255), w=10); draw(cv, ell(0, -40, 140, 34), (255, 170, 60), w=9)
    for i in range(3):
        u = (t * .8 + i / 3) % 1; p = skia.Path(); x, y = -60 + 60 * i, -60 - 120 * u; p.moveTo(x, y); p.cubicTo(x + 26, y - 24, x - 26, y - 48, x, y - 76); cv.drawPath(p, strokep(WHITE, 13, int(220 * math.sin(math.pi * u))))
    cv.restore()
    pot(cv, -710, .92)


def s2():
    """The expert."""
    T = 1.35; num = clock(ST[2])
    w = shaking(Prop(washer(num), x=800, y=1800, s=.8, z=1), 800, 1800, D[2], 8, 22)
    g = Human(GERALD, 340, 1980, 1.12, seed=.7); g.z = 4; g.x.k = [(0, -260), (.4, 340), (9, 340)]; g.walks = [(0, .42)]; g.at(-1, pose="hold", expr="intense").at(T, expr="joy", talk=2); g.prop.set(-9, soup); g.look.k = [(0, (.7, 0)), (T, (.7, 0)), (T + .1, (0, .6))]
    k = Human(KENJI, 800, 2060, .78, seed=.4); k.z = 5; k.at(-1, pose="beg", expr="joy").at(T + .3, pose="facepalm", expr="angry"); k.look.k = [(0, (-.8, -.3)), (9, (-.8, -.3))]
    return Scene(D[2], bg=[(.9, laundry((90, 110, 240), (116, 140, 255), (255, 206, 70), (255, 244, 210)))], actors=[w, g, k, suds(6, 3)], vig=10, cam=Cam((480, 1200, 1.0), (470, 1190, 1.07), shake=(0, .4, 10)),
                 items=[big("THE BOMB EXPERT!", 0, 385, 205, until=T), big("HE BROUGHT SOUP.", T, 385, 205, YELLOW)])


def s3():
    """Red or blue? Both. They were the tree lights."""
    T1, T2 = 1.05, 1.85; num = clock(ST[3])
    lit = laundry((150, 70, 210), (176, 100, 232), (255, 190, 60), (110, 50, 170)); off = laundry((26, 26, 66), (34, 34, 82), (40, 40, 90), (26, 26, 60), dark=True)
    def bg(cv, t): (lit if t < T2 else off)(cv, t)
    w = shaking(Prop(washer(num), x=480, y=1800, s=.9, z=1), 480, 1800, D[3], 5, 12)
    def wires(cv, t):
        cut = t > T1 + .25; on = t < T2 - .35
        for y, c in ((1560, (255, 70, 70)), (1680, (70, 150, 255))):
            for sd in (-1, 1):
                p = skia.Path(); d = 150 * smooth((t - T1 - .25) / .2) if cut else 0; e = 480 + sd * (8 + d * .55); p.moveTo(480 + sd * 640, y - 50); p.cubicTo(480 + sd * 400, y + 80, 480 + sd * 190, y - 30, e, y + d * .7)
                cv.drawPath(p, strokep(INK, 40)); cv.drawPath(p, strokep(c, 26))
    sc = []
    def scis(cv, t):
        a = 34 if t < T1 + .18 else 5
        for sd in (-1, 1):
            cv.save(); cv.rotate(sd * a); draw(cv, poly([(-18, 0), (-12, -230), (0, -262), (18, 0)]), (214, 226, 244), w=9); draw(cv, ell(sd * -24, 76, 46, 58), None, w=30); draw(cv, ell(sd * -24, 76, 46, 58), None, RED, 16); cv.restore()
    sx = Prop(scis, x=480, y=1980, z=7, s=1.1); sx.y.k = [(0, 2300), (T1 - .2, 2300), (T1, 1780), (T2, 1780), (T2 + .3, 2300)]
    k = Human(KENJI, 180, 1960, .88, seed=.4); k.z = 4; k.at(-1, pose="think", expr="worried").at(T1 + .25, pose="panic", expr="shock"); k.look.k = [(0, (.8, .6)), (9, (.8, .6))]
    c = Cat(790, 1990, .72, hat="santa", seed=1.0); c.z = 6; c.at(-1, expr="smug").at(T2 + .1, expr="stare"); c.look.k = [(0, (-.8, -.2)), (9, (-.8, -.2))]
    def dark(cv, t):
        if t >= T2:
            cv.drawRect(skia.Rect(-400, 0, 1600, 2400), fillp((10, 10, 50), 110))
            for x, y, q in ((128, 1420, 30), (238, 1420, 30), (720, 1640, 24), (850, 1640, 24)): pass
    return Scene(D[3], bg=[(.9, bg)], actors=[w, Prop(wires, x=0, y=0, z=3), k, c, sx, Prop(dark, x=0, y=0, z=6.5), pow_(T1 + .25, 480, 1620, 1.3)], vig=10, cam=Cam((480, 1200, 1.0), (480, 1210, 1.06), shake=(T1 + .2, T1 + .5, 12)),
                 items=[big("RED OR BLUE?", 0, 385, 235, until=T1), big("THE CAT CUT BOTH.", T1, 385, 200, YELLOW, until=T2), big("THOSE WERE TREE LIGHTS.", T2, 385, 175)])


def s4():
    """Plan B: everyone sits on it."""
    num = clock(ST[4]); n = int(D[4] / .12) + 2; A = [shaking(Prop(washer(num), x=480, y=2010, s=.86, z=2), 480, 2010, D[4], 14, 40)]
    for i, (st, x, e, ex) in enumerate(((GERALD, 250, "joy", .5), (KENJI, 480, "shout", .5), (MOM, 715, "joy", .52))):
        h = Human(st, x, 1290, ex, seed=.3 * i); h.z = 3 + i * .1; h.at(-1, pose="cheer", expr=e, talk=9); h.y.k = [(j * .12, 1316 - ((90 if i == 1 else 60) if (j + i) % 2 else 0)) for j in range(n)]; h.rot.k = [(j * .12, 8 if (j + i) % 2 else -8) for j in range(n)]; A.append(h)
    c = Cat(480, 900, .38, hat="santa", seed=1.0); c.z = 4; c.at(-1, expr="shock"); c.y.k = [(j * .12, 965 - (80 if j % 2 else 0)) for j in range(n)]; c.rot.k = [(j * .12, 14 if j % 2 else -14) for j in range(n)]; A += [c, suds(7, 3)]
    return Scene(D[4], bg=[(.6, rays((240, 60, 120), (255, 100, 150)))], actors=A, vig=10, cam=Cam((480, 1240, 1.0), (480, 1240, 1.05), shake=(0, D[4], 9)),
                 items=[big("PLAN B: SIT ON IT.", 0, 330, 205)])


def hang(p): p.z = 0; return p


def s5():
    """Last words. Everyone confesses."""
    T1, T2, T3 = 0.95, 1.95, 2.75; num = clock(ST[5])
    w = shaking(Prop(washer(num), x=480, y=1560, s=.74, z=1), 480, 1560, D[5], 6, 16)
    g = Human(GERALD, 170, 1980, .9, seed=.7); g.z = 3; g.at(-1, pose="hug", expr="sad"); g.talks = [(T1, T2)]
    k = Human(KENJI, 480, 2020, 1.0, seed=.4); k.z = 4; k.at(-1, pose="hug", expr="sad", talk=.9).at(T1 + .1, expr="shock").at(T2 + .5, expr="worried"); k.look.k = [(0, (0, 0)), (T1, (-.9, 0)), (T2, (-.9, 0)), (T2 + .1, (.9, 0)), (T3, (.9, 0)), (T3 + .1, (0, .9))]
    m = Human(MOM, 800, 1990, .92, seed=.3); m.z = 3; m.at(-1, pose="hug", expr="sad"); m.talks = [(T2, T3)]
    c = Cat(480, 2180, .62, hat="santa", seed=1.0); c.z = 6; c.at(-1, expr="stare").at(T3, expr="smug"); c.y.k = [(0, 2500), (T3 - .2, 2500), (T3, 2070), (9, 2070)]
    return Scene(D[5], bg=[(.6, rays((40, 60, 170), (64, 90, 210)))], actors=[w, g, k, m, c, hang(suds(8, 4))], vig=10, cam=Cam((480, 1230, 1.0), (480, 1260, 1.08)),
                 items=[big("ANY LAST WORDS?", 0, 385, 215, until=T1), dict(CS(['GERALD: "I live', 'in your attic."'], T1, 385, 72, bg=YELLOW), until=T2), dict(CS(['MOM: "you were', '50% OFF, honey."'], T2, 385, 72, bg=(255, 190, 220)), until=T3), cap("THE CAT: \"meh.\"", T3, 385, 76, bg=WHITE)])


def tinysock(cv, t, s=1.0):
    cv.save(); cv.scale(s, s)
    draw(cv, blob([(-52, 0), (52, 0), (56, 120), (70, 176), (170, 206), (176, 262), (90, 284), (-30, 264), (-60, 180)]), WHITE, w=12)
    for y in (26, 60): cv.drawPath(poly([(-46, y), (46, y)], close=False), strokep((255, 80, 80), 17))
    cv.restore()
    for i in range(5):
        a = i * 1.26 + t; x, y = 130 * s * 1.5 * math.cos(a) + 20, 130 * s + 150 * s * 1.3 * math.sin(a); q = (18 + 10 * math.sin(t * 8 + i)) ; cv.drawPath(poly([(x, y - q * 1.6), (x + q * .4, y - q * .4), (x + q * 1.6, y), (x + q * .4, y + q * .4), (x, y + q * 1.6), (x - q * .4, y + q * .4), (x - q * 1.6, y), (x - q * .4, y - q * .4)]), fillp(WHITE))


def s6():
    """00:00. DING."""
    T = ZERO - ST[6]; T2 = T + .95
    w = Prop(washer(clock(ST[6])), x=480, y=1900, s=1.1, z=2); shaking(w, 480, 1900, T, 14, 34); w.hidden = [(T, 99)]
    w2 = Prop(washer(clock(0, 0), clean=True), x=480, y=1900, s=1.1, z=2); w2.hidden = [(-9, T)]
    r1, r2 = rays((200, 30, 40), (250, 90, 50)), rays((110, 200, 255), (160, 224, 255))
    k = Human(KENJI, 480, 2000, 1.22, seed=.4); k.z = 5; k.hidden = [(-9, T + .12)]; k.at(-1, pose="tiny", expr="shock").at(T2, expr="sad"); k.y.k = [(T + .12, 2500), (T + .35, 1990), (9, 2000)]; k.look.k = [(0, (0, .8)), (9, (0, .8))]
    k.prop.set(-9, lambda cv, a, b, t: (cv.save(), cv.translate(a[0] - 10, a[1] - 170), tinysock(cv, t, .52), cv.restore()))
    c = Cat(800, 2010, .62, hat="santa", seed=1.0); c.z = 6; c.hidden = [(-9, T + .12)]; c.at(-1, expr="stare"); c.look.k = [(0, (-.9, -.4)), (9, (-.9, -.4))]
    return Scene(D[6], bg=[(.6, lambda cv, t: (r1 if t < T else r2)(cv, t))], actors=[w, w2, k, c, pow_(T, 480, 1300, 2)], vig=10, cam=Cam((480, 1200, 1.0), (480, 1230, 1.1), shake=(0, T, 14)),
                 items=[big("3... 2... 1...", 0, 385, 235, until=T), big("DING!", T, 385, 270, YELLOW, until=T2), big("IT JUST SHRANK.", T2, 385, 225)])


def s7():
    """Loop: frame 1 again, because socks come in pairs."""
    A = front(clock(0, 20), D[7]); A[1].expr.k = [(-99, "shock")]
    return Scene(D[7], bg=[(.9, laundry())], actors=A, vig=10, cam=Cam((500, 1210, 1.07), (470, 1200, 1.0), shake=(0, 4.2, 7)),
                 items=[big("SOCKS COME IN PAIRS.", 0, 345, 190), CS(["WHERE DO YOUR", "LOST SOCKS GO?"], .95, 512, 56, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def beep(m, t, g=.5, f=1760, d=.09):
    tt = np.arange(int(d * music.SR)) / music.SR; m._add(np.sign(np.sin(2 * np.pi * f * tt)) * np.minimum(1, (d - tt) * 60) * .12, t, g)


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("carol_of_the_bells", 0, s[1], style="tension", bpm=232)
    m.cue("deck_the_halls", s[1], s[2], style="jolly", bpm=214)
    m.cue("joy_to_the_world", s[2], s[2] + 1.3, style="triumph", bpm=200)
    m.cue("god_rest_ye", s[2] + 1.4, s[3], style="sneaky", bpm=190)
    m.cue("carol_of_the_bells", s[3], s[3] + 1.2, style="sneaky", bpm=200)
    m.cue("we_wish_you", s[3] + 1.9, s[4], style="musicbox", bpm=120, minor=True)
    m.cue("jingle_bells", s[4], s[5], style="triumph", bpm=236)
    m.cue("silent_night", s[5], s[6], style="musicbox", bpm=126)
    m.cue("god_rest_ye", s[6], ZERO - .05, style="tension", bpm=236)
    m.cue("joy_to_the_world", ZERO + .9, s[7], style="sneaky", bpm=170, minor=True)
    m.cue("carol_of_the_bells", s[7], end, style="tension", bpm=232)
    n = 20
    for i in range(n + 1): beep(m, ZERO * i / n, .3 if i < 15 else .55)
    for i in range(4): beep(m, s[7] + .86 * i, .3)
    hum(m, .05, 2.3, .22, 70); hum(m, s[4], 2.3, .22, 80); hum(m, s[7], 3.9, .2, 70)
    m.sfx("slam", .05, .7); m.sting(s[1] + 1.1, "ding", .6)
    for i in range(10): m.sfx("pop", s[1] + 1.2 + i * .1, .25)
    m.sfx("slam", s[2] + .05, .6); m.sting(s[2] + 1.35, "sad", .5)
    m.sfx("scratch", s[3] + 1.2, .7); m.sfx("boom", s[3] + 1.85, .6); meow(m, s[3] + 2.1, .4)
    for i in range(18): m.sfx("thud", s[4] + i * .13, .3)
    m.sting(s[5] + .95, "chime", .4); m.sting(s[5] + 1.95, "question", .5); meow(m, s[5] + 2.8, .5)
    m.sting(ZERO, "ding", 1.0); m.sting(ZERO + .95, "sad", .5)
    m.sting(s[7] + .95, "question", .6)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep77", scenes, score, check="--check" in sys.argv)
