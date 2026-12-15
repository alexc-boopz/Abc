import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music

# Part 52: a night locked in the mall. FORMAT: Interview / documentary, told through SECURITY CAMERA footage.
# 2:14 AM he fights a mannequin (loses), rides the floor robot, eats 31 pretzels; the night guard (the pigeon) saw
# nothing; 3 AM a burglar meets Kenji sleepwalking in a bed sheet and runs. Reward $500, pretzels $500.25: he owes 25c.
# Sets: plum neon fashion store, teal atrium, mustard food court, emerald jewelry store, coral security office.

YELLOW = (255, 225, 40)
RED = (232, 52, 66)
GOLD = (255, 205, 70)
FL = 1640


# ---------------------------------------------------------------- sets
def neon(cv, t, s, x, y, size, c):
    k = 0.8 + 0.2 * (math.sin(t * 23) > -0.8)
    glow(cv, x, y, size * 1.3, c, int(90 * k))
    text(cv, s, x, y, size, shade(c, 1.75), stroke=16, scol=shade(c, .55))


def tiles(cv, y, a, b, line):
    ground(cv, y, a, b)
    for k in range(-8, 16):
        cv.drawPath(poly([(540 + (k - 4) * 130, y), (540 + (k - 4) * 330, 2300)], close=False), strokep(line, 5))
    for yy in (y + 50, y + 130, y + 250):
        cv.drawPath(poly([(-600, yy), (1700, yy)], close=False), strokep(line, 5))


def fashion(cv, t):
    sky(cv, (86, 34, 120), (190, 70, 150), 0, FL)
    draw(cv, rrect(-160, 640, 1240, FL, 12), (64, 26, 96), w=10)
    for x in (-90, 180, 790, 1060):
        draw(cv, rrect(x, 800, x + 190, 830, 8), GOLD, w=6)
        for j, c in enumerate([(255, 120, 150), (110, 220, 230), (255, 205, 90)]):
            draw(cv, poly([(x + 18 + j * 58, 835), (x + 58 + j * 58, 835), (x + 72 + j * 58, 1120), (x + 4 + j * 58, 1120)]), c, w=6)
    tiles(cv, FL, (150, 60, 140), (70, 26, 90), (110, 40, 120))


def atrium(cv, t):
    sky(cv, (8, 78, 100), (40, 168, 170), 0, FL)
    for x in range(-240, 1300, 360):
        draw(cv, rrect(x, 640, x + 290, FL, 140), (16, 104, 122), w=9)
        cv.drawPath(rrect(x + 34, 690, x + 256, FL - 30, 110), fillp((120, 226, 214), 70))
    string_lights(cv, t, [(-200, 600), (340, 560), (800, 560), (1300, 600)], sag=80, n_per=7)
    xmas_tree(cv, t, 560, FL + 10, 1.25)
    tiles(cv, FL, (60, 190, 186), (10, 90, 110), (30, 140, 146))


def foodcourt(cv, t):
    sky(cv, (176, 70, 30), (246, 168, 50), 0, FL)
    for x in range(-300, 1500, 150):
        cv.drawRect(skia.Rect(x, 0, x + 75, FL), fillp((255, 214, 110), 50))
    draw(cv, rrect(60, 720, 900, 1180, 20), (110, 34, 34), w=10)
    for k in range(4):
        pretzel(cv, 170 + k * 205, 1010, .62)
    tiles(cv, 1400, (220, 130, 60), (130, 50, 30), (180, 90, 44))


def jewels(cv, t):
    sky(cv, (6, 66, 58), (24, 140, 104), 0, FL)
    for x in (-40, 600):
        draw(cv, rrect(x, 720, x + 520, FL - 10, 14), (8, 50, 48), w=10)
        for r in range(3):
            y = 900 + r * 190
            draw(cv, rrect(x + 24, y, x + 496, y + 18, 5), GOLD, w=5)
            for j in range(4):
                gem(cv, x + 85 + j * 118, y - 4, .5, [(140, 230, 255), (255, 130, 170), (255, 225, 110)][(j + r) % 3])
                if int(t * 5 + j * 2 + r) % 6 == 0:
                    text(cv, "+", x + 100 + j * 118, y - 60, 70, WHITE)
    tiles(cv, FL, (40, 150, 116), (6, 60, 56), (20, 106, 86))


def gem(cv, x, y, s, c):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    draw(cv, poly([(-50, -70), (-28, -104), (28, -104), (50, -70), (0, 0)]), c, w=8)
    cv.drawPath(poly([(-50, -70), (50, -70)], close=False), strokep(WHITE, 6))
    cv.restore()


def daymall(cv, t):
    sky(cv, (90, 200, 255), (226, 246, 255), 0, FL)
    for k in range(16):
        a = k * math.pi / 8 + t * .3
        cv.drawPath(poly([(540, 1200), (540 + 1900 * math.cos(a), 1200 + 1900 * math.sin(a)), (540 + 1900 * math.cos(a + .2), 1200 + 1900 * math.sin(a + .2))]), fillp((255, 244, 170), 130))
    tiles(cv, FL, (255, 236, 190), (240, 180, 120), (236, 200, 150))


def office(cv, t):
    sky(cv, (255, 128, 92), (255, 178, 120), 0, 1920)
    cols = [(86, 34, 120), (16, 120, 130), (220, 130, 50), (20, 120, 94)]
    for r in range(3):
        for c in range(4):
            x, y = -70 + c * 300, 560 + r * 240
            draw(cv, rrect(x, y, x + 270, y + 206, 18), (44, 40, 66), w=8)
            cc = cols[(c + r * 3) % 4]
            cv.drawPath(rrect(x + 16, y + 16, x + 254, y + 190, 10), fillp(cc))
            yy = y + 16 + (t * 90 + c * 50 + r * 70) % 160
            cv.drawRect(skia.Rect(x + 16, yy, x + 254, yy + 12), fillp(WHITE, 60))
            px = x + 135 + 70 * math.sin(t * 2 + c * 2 + r)
            cv.drawCircle(px, y + 96, 20, fillp((255, 222, 196))); cv.drawPath(rrect(px - 22, y + 116, px + 22, y + 180, 10), fillp((255, 112, 60)))


# ---------------------------------------------------------------- props
def pretzel(cv, x, y, s=1.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    p = skia.Path()
    p.moveTo(-60, 70); p.cubicTo(60, 10, 130, -90, 50, -90); p.cubicTo(10, -90, 0, -50, 0, -30)
    p.cubicTo(0, -50, -10, -90, -50, -90); p.cubicTo(-130, -90, -60, 10, 60, 70)
    cv.drawPath(p, strokep(INK, 46)); cv.drawPath(p, strokep((196, 112, 46), 32))
    for a, b in ((-72, -60), (72, -60), (-20, 30), (28, 40), (-40, -88), (40, -88)):
        cv.drawCircle(a, b, 5, fillp(WHITE))
    cv.restore()


SLAP = 0.95


def mannequin(slap=None):
    """Blank shop dummy, feet at the origin, faces left. slap = time its arm swings round."""
    skin, sh = (244, 236, 226), (206, 194, 188)

    def f(cv, t):
        shadow(cv, 0, 0, 170)
        draw(cv, ell(0, -10, 150, 28), (120, 120, 140), w=7)
        cv.drawPath(poly([(0, -20), (0, -260)], close=False), strokep(INK, 30)); cv.drawPath(poly([(0, -20), (0, -260)], close=False), strokep((170, 170, 190), 16))
        for sd in (-1, 1):
            tube(cv, (sd * 42, -260), (sd * 48, -150), (sd * 46, -40), 52, skin)
        draw(cv, blob([(-124, -440), (0, -466), (124, -440), (126, -320), (96, -236), (0, -226), (-96, -236), (-126, -320)]), (30, 190, 200), w=7)
        for y in (-390, -330, -270):
            cv.drawPath(poly([(-108, y), (-54, y - 26), (0, y), (54, y - 26), (108, y)], close=False), strokep(YELLOW, 14))
        tube(cv, (112, -410), (190, -330), (150, -250), 42, (30, 190, 200)); draw(cv, ell(150, -246, 28, 28), skin)
        draw(cv, rrect(-30, -500, 30, -450, 8), sh, w=6)
        head = blob([(-132, -640), (-100, -752), (0, -786), (100, -752), (132, -640), (90, -530), (0, -492), (-90, -530)])
        draw(cv, head, skin, w=7)
        cv.save(); cv.clipPath(head, doAntiAlias=True); cv.drawPath(ell(130, -620, 66, 170), fillp(sh)); cv.restore()
        cv.drawPath(poly([(-40, -650), (-56, -610), (-34, -604)], close=False), strokep(sh, 9))
        draw(cv, blob([(-138, -690), (-110, -800), (0, -850), (110, -800), (138, -690), (0, -712)]), RED, w=7)
        draw(cv, ell(0, -862, 34, 32), WHITE, w=6)
        a = 0
        if slap is not None and t > slap:
            u = t - slap
            a = 92 * ease_out_back(min(1, u / .16)) - 10 * math.sin(min(u, 1) * 9) * max(0, 1 - u)
        cv.save(); cv.translate(-112, -410); cv.rotate(a)
        tube(cv, (0, 0), (-30, 120), (0, 260), 42, (30, 190, 200)); draw(cv, ell(0, 270, 36, 36), skin, w=6)
        cv.restore()
    return f


def burst(col=YELLOW, n=12, r=190):
    def f(cv, t):
        k = 1 + 0.12 * math.sin(t * 40)
        draw(cv, poly([((r if i % 2 == 0 else r * .55) * k * math.cos(i * math.pi / n), (r if i % 2 == 0 else r * .55) * k * math.sin(i * math.pi / n)) for i in range(2 * n)]), col, w=8)
    return f


def robot(cv, t):
    draw(cv, rrect(-250, -190, 250, -30, 60), (255, 214, 60), w=10)
    draw(cv, rrect(-190, -160, 190, -80, 34), (40, 44, 70), w=7)
    for sd in (-1, 1):
        cv.drawCircle(sd * 80, -120, 22, fillp((110, 240, 255)))
        draw(cv, ell(sd * 160 + 20 * math.sin(t * 40), -20, 110, 24), (90, 130, 240), w=7)
    cv.drawPath(poly([(220, -170), (250, -330)], close=False), strokep(INK, 12))
    on = int(t * 8) % 2
    glow(cv, 252, -345, 70, (255, 80, 60), 190 * on)
    draw(cv, ell(252, -345, 26, 26), (255, 80, 60), w=6)


def sheet(cv, t):
    sw = 14 * math.sin(t * 5)
    p = blob([(-250 + sw, -60), (-235, -350), (-205, -640), (-130, -850), (0, -900), (130, -850), (205, -640), (235, -350), (250 + sw, -60),
              (170, -20), (90, -80), (0, -20), (-90, -80), (-170, -20)])
    hole = ell(0, -545, 136, 124)
    p.addPath(hole); p.setFillType(skia.PathFillType.kEvenOdd)
    cv.drawPath(p, fillp((240, 246, 255)))
    cv.drawPath(p, strokep(INK, 9))
    for x in (-150, -60, 70, 160):
        cv.drawPath(poly([(x, -380), (x * 1.15 + sw, -110)], close=False), strokep((180, 196, 226), 10))
    for sd in (-1, 1):
        draw(cv, blob([(sd * 100, -390), (sd * 290, -470), (sd * 330, -410), (sd * 290, -330), (sd * 130, -270)]), (240, 246, 255), w=8)


def zzz(cv, t):
    for k in range(3):
        u = (t * .7 + k / 3) % 1
        text(cv, "Z", 40 * k + 60 * u, -220 * u, 60 + 50 * u, WHITE, stroke=10)


def crook(cv, hr, hl, t):
    """beanie + robber mask over the head, sack on the back hand"""
    cv.save(); cv.translate(0, -560)
    draw(cv, blob([(-158, -60), (-135, -190), (0, -240), (135, -190), (158, -60), (0, -96)]), (46, 46, 62), w=7)
    cv.drawPath(poly([(-150, -100), (0, -128), (150, -100)], close=False), strokep((90, 90, 115), 16))
    for sd in (-1, 1):
        cv.drawPath(ell(sd * 62, -20, 47, 57), strokep((30, 30, 42), 22))
        cv.drawPath(poly([(sd * 112, -20), (sd * 148, -26)], close=False), strokep((30, 30, 42), 60, cap=False))
    cv.restore()
    x, y = hl
    cv.save(); cv.translate(x - 30, y)
    draw(cv, blob([(-20, -10), (20, -10), (110, 110), (70, 220), (-70, 220), (-110, 110)]), (186, 150, 100), w=8)
    text(cv, "$", 0, 130, 130, INK)
    cv.restore()


class Guard(Pigeon):
    def draw(self, cv, t):
        super().draw(cv, t)
        hx = 70 + 4 * math.sin((t + self.seed) * 1.7)
        draw(cv, blob([(hx - 62, -264), (hx - 70, -330), (hx, -350), (hx + 66, -326), (hx + 58, -264)]), (40, 60, 140), w=6)
        draw(cv, rrect(hx - 30, -274, hx + 96, -256, 8), INK, w=3)
        draw(cv, poly([(hx - 14, -322), (hx + 22, -322), (hx + 18, -290), (hx + 4, -278), (hx - 10, -290)]), GOLD, w=4)


def receipt(cv, t):
    draw(cv, poly([(-200, -640)] + [(200, -640)] + [(200 - i * 40, 0 if i % 2 else -24) for i in range(11)]), WHITE, w=8)
    text(cv, "MALL PRICES", 0, -580, 60, INK)
    for y, a, b, c in ((-480, "PRETZELS", "x31", INK), (-390, "", "$500.25", RED), (-280, "REWARD", "-$500", (30, 150, 80))):
        text(cv, a, -175, y, 56, c, align="l"); text(cv, b, 100, y, 56, c)
    cv.drawPath(poly([(-175, -215), (175, -215)], close=False), strokep(INK, 7))
    text(cv, "OWES: 25¢", 0, -130, 92, RED)


def check_(cv, t):
    draw(cv, rrect(-330, -170, 330, 170, 16), (226, 255, 222), w=10)
    cv.drawPath(rrect(-308, -148, 308, 148, 8), strokep((60, 170, 100), 7))
    text(cv, "REWARD", 0, -92, 66, (40, 130, 80)); text(cv, "$500", 0, 46, 190, (30, 140, 80))


# ---------------------------------------------------------------- screen overlays
def cctv(cam, hh, mm, ss=7):
    def f(cv, t):
        for y in range(0, H, 9):
            cv.drawRect(skia.Rect(0, y, W, y + 3), fillp((0, 10, 30), 34))
        yy = (t * 620) % 2300 - 200
        cv.drawRect(skia.Rect(0, yy, W, yy + 120), fillp(WHITE, 18))
        for (x, y, a, b) in ((50, 90, 1, 1), (1030, 90, -1, 1), (50, 1830, 1, -1), (1030, 1830, -1, -1)):
            cv.drawPath(poly([(x + a * 80, y), (x, y), (x, y + b * 80)], close=False), strokep(WHITE, 8, 220))
        draw(cv, rrect(76, 120, 836, 220, 14), (16, 18, 34), None, 0, 205)
        if int(t * 2.5) % 2 == 0:
            cv.drawCircle(122, 170, 22, fillp((255, 50, 50)))
        text(cv, f"CAM {cam}", 165, 170, 64, WHITE, align="l")
        text(cv, f"{hh}:{mm:02d}:{ss + int(t):02d} AM", 440, 170, 64, (130, 255, 170), align="l")
    return f


def lower(name, job, t0=.1):
    def f(cv, t):
        u = smooth((t - t0) / .3)
        cv.save(); cv.translate(-900 * (1 - u), 0)
        draw(cv, rrect(50, 1395, 760, 1545, 12), WHITE, w=8)
        cv.drawRect(skia.Rect(54, 1399, 84, 1541), fillp(RED))
        text(cv, name, 112, 1444, 78, INK, align="l"); text(cv, job, 112, 1510, 46, (110, 100, 120), align="l")
        cv.restore()
    return f


def confetti(cv, t):
    r = random.Random(4)
    P = [(255, 96, 96), (255, 214, 70), (90, 214, 130), (255, 140, 210), (90, 150, 255)]
    for i in range(60):
        x, v, ph = r.uniform(0, W), r.uniform(500, 1000), r.uniform(0, 1900)
        cv.save(); cv.translate(x + 30 * math.sin(t * 4 + i), (ph + t * v) % 2000 - 40); cv.rotate(t * 300 + i * 40)
        cv.drawRect(skia.Rect(-12, -18, 12, 18), fillp(P[i % 5])); cv.restore()


def cap(s, t, y, size=62, bg=YELLOW, until=1e9, x=SX):
    return dict(CS([s], t, y, size, bg=bg), until=until)


def big(s, t, y=380, size=116, col=WHITE, until=1e9, **k):
    return dict(XS(s, col, size, t, (465, y), ang=-3, wob=2, maxw=825, **k), until=until)


# ---------------------------------------------------------------- scenes
POSES["jab"] = ((330, -520), (40, -430))
POSES["cross"] = ((110, -420), (-215, -500))


def fight(dur, items, slap, sec):
    k = Human(KENJI, x=300, y=1790, s=1.08, seed=.6)
    k.at(0, expr="angry", talk=slap or dur)
    k.pose.k = [(-99, "jab"), (-1, "jab")] + [(i * .28, "jab" if i % 2 else "cross") for i in range(1, int((slap or dur) / .28) + 1)]
    c = Cat(x=570, y=1885, s=.44, hat="santa", seed=1.4); c.z = 4
    c.at(0, expr="stare")
    k.look.k = [(0, (.9, -.1))]
    m = Prop(mannequin(slap), x=775, y=1760, s=1.08, z=1)
    lim = slap or dur
    k.x.k = [(i * .14, 300 + (34 if i % 2 else 0)) for i in range(int(lim / .14) + 1)]
    m.rot.k = [(i * .14, (4 if i % 2 else -1)) for i in range(int(lim / .14) + 1)]
    k.z = 2
    acts = [k, m, c]
    if slap:
        k.at(slap + .05, pose="shrug", expr="shock")
        k.x.k += [(slap + .05, 320), (slap + .35, 345)]
        k.rot.k = [(0, 6), (slap + .04, 6), (slap + .2, -16), (slap + .7, -9)]
        m.rot.k += [(slap + .2, -5), (slap + .5, 0)]
        b = Prop(burst(), x=455, y=1225, z=5); b.hidden = [(0, slap + .06), (slap + .4, 99)]
        acts.append(b)
    else:
        k.rot.k = [(0, 6)]
    return Scene(dur, bg=[(.8, fashion)], actors=acts, fg=[cctv(4, 2, 14, sec)], vig=90,
                 cam=Cam((530, 1120, 1.04), (520, 1130, 1.12), shake=(slap or 0, (slap or 0) + .5, 18)), items=items)


def scene0():
    return fight(2.3, [dict(big("HE FOUGHT", 0, 340, 150), pop=False), dict(big("A MANNEQUIN.", 0, 490, 150, YELLOW), pop=False),
                       big("*BONK* he lost.", SLAP + .05, 1460, 92, WHITE)], SLAP, 7)


def scene1():
    h = Human(HANA, x=500, y=2060, s=1.3, seed=2.0)
    h.at(0, pose="idle", expr="neutral", talk=1.1).at(1.2, pose="facepalm", expr="sad")
    return Scene(2.1, bg=[(.7, office)], actors=[h], fg=[lower("HANA", "mall manager. very tired.")], vig=60,
                 cam=Cam((530, 1100, 1.0), (520, 1120, 1.1)),
                 items=[cap("\"He was locked in", 0, 350, 76, bg=WHITE), cap("for ONE night.\"", .35, 460, 76, bg=YELLOW)])


def scene2():
    rb = Prop(robot, x=0, y=1800, s=1.0, z=2)
    k = Human(KENJI, x=0, y=1625, s=.84, seed=.6); k.z = 1
    k.at(0, pose="cheer", expr="joy", talk=2.4)
    m = Cat(x=0, y=1625, s=.5, hat="santa"); m.z = 3
    m.at(0, expr="smug")
    xs = [(0, 250), (.55, 780), (1.1, 260), (1.65, 780), (2.3, 330)]
    for a, d in ((rb, 0), (k, -60), (m, 130)):
        a.x.k = [(t, x + d) for t, x in xs]
    for a, g in ((rb, 3), (k, 13), (m, 8)):
        a.rot.k = [(0, 0), (.28, -g), (.55, g), (.82, g), (1.1, -g), (1.38, -g), (1.65, g), (1.95, g), (2.3, -g)]
    m.flip.k = [(-99, False)]

    def lines(cv, t):
        r = random.Random(int(t * 15))
        for _ in range(8):
            y, x, l = r.uniform(900, 1800), r.uniform(-100, 900), r.uniform(150, 380)
            cv.drawPath(poly([(x, y), (x + l, y)], close=False), strokep(WHITE, r.uniform(5, 11), 150))
    return Scene(2.3, bg=[(.7, atrium)], actors=[rb, k, m], fg=[lines, cctv(2, 12, 5, 31)], vig=90,
                 cam=Cam((540, 1130, 1.02), (530, 1150, 1.08), shake=(0, 2.3, 8)),
                 items=[big("HE FOUND THE", 0, 340, 120), big("FLOOR ROBOT.", .1, 475, 140, YELLOW)])


def scene3():
    k = Human(KENJI, x=480, y=1800, s=1.0, seed=.6); k.z = 1
    k.at(0, pose="beg", expr="joy", talk=2.4)

    def hold(cv, hr, hl, t):
        pretzel(cv, 0, -440 + 14 * math.sin(t * 17), 1.15)
    k.prop = Steps(hold)

    def table(cv, t):
        draw(cv, rrect(-560, 0, 560, 60, 20), (255, 240, 210), w=10)
        draw(cv, rrect(-520, 60, 520, 600, 4), (200, 60, 50), w=10)

    def pile(sd):
        def f(cv, t):
            n = min(9, 2 + int(t * 4.5))
            for i in range(n):
                pretzel(cv, (i % 2) * 26 - 13 + 6 * math.sin(t * 6 + i) * i / 9, -50 - i * 62, .8)
        return f

    def count(cv, t):
        n = min(31, int(6 + t * 16))
        cv.save(); cv.translate(770, 720); cv.rotate(8 + 3 * math.sin(t * 8))
        draw(cv, ell(0, 0, 118, 118), RED, w=10); text(cv, str(n), 0, 0, 150, WHITE)
        cv.restore()
    return Scene(2.3, bg=[(.8, foodcourt)], actors=[k, Prop(table, x=480, y=1600, z=2), Prop(pile(-1), x=130, y=1610, z=3), Prop(pile(1), x=850, y=1610, z=3)],
                 fg=[cctv(5, 1, 20, 12), count], vig=80, cam=Cam((520, 1130, 1.04), (510, 1150, 1.12)),
                 items=[big("HE ATE", 0, 340, 120), big("31 PRETZELS.", .1, 480, 146, YELLOW)])


def scene4():
    p = Guard(x=440, y=1840, s=2.7, seed=1.2)
    p.at(0, expr="neutral")
    cr = Prop(lambda cv, t: pretzel(cv, 0, 0, 1.0), x=815, y=1290, z=2); cr.rot.k = [(0, 30), (1.1, 8), (2.3, 40)]

    def desk(cv, t):
        draw(cv, rrect(-700, 0, 1300, 500, 10), (120, 60, 70), w=10)
    return Scene(2.4, bg=[(.7, office)], actors=[p, cr, Prop(desk, x=0, y=1690, z=1)], fg=[lower("THE PIGEON", "night guard")], vig=60,
                 cam=Cam((530, 1120, 1.02), (520, 1140, 1.12)),
                 items=[big("\"coo.\"", 0, 340, 150), cap("[translated: \"I saw NOTHING.\"]", .5, 490, 58), cap("(paid in pretzels)", 1.3, 600, 50, bg=WHITE)])


CROOK = dict(GERALD, top=(58, 58, 74), top_sh=(40, 40, 54), pants=(40, 40, 54), mustache=False, tie=None, sash=False, hair=(60, 50, 50), eye=(110, 70, 40))


def scene5():
    b = Human(CROOK, x=330, y=1790, s=1.0, seed=1.1); b.prop = Steps(crook); b.z = 2
    b.at(0, pose="idle", expr="smug", walk=1.3).at(1.35, pose="present", expr="joy", talk=.8)
    b.x.k = [(0, 40), (1.3, 430)]; b.y.k = [(0, 1800), (9, 1800)]

    def torch(cv, t):
        x = b.x(t) + 100
        a = math.sin(t * 3) * 60
        cv.drawPath(poly([(x, 1480), (1150, 900 + a), (1150, 1400 + a)]), fillp((255, 250, 180), 80, blur=10))
    return Scene(2.1, bg=[(.8, jewels)], actors=[b, Prop(torch, x=0, y=0, z=3)], fg=[cctv(1, 3, 0, 2)], vig=120,
                 cam=Cam((530, 1120, 1.02), (500, 1150, 1.14)),
                 items=[big("3 AM. THEN...", 0, 340, 120, until=1.0), big("A BURGLAR.", .75, 480, 160, RED)])


SEE = 1.25


def scene6():
    k = Human(KENJI, x=300, y=1800, s=.98, seed=.6); k.z = 2
    k.at(0, pose="hold", expr="sleep", walk=3)
    k.x.k = [(0, 60), (SEE, 290), (2.9, 420)]
    sh = Prop(sheet, x=300, y=1800, s=.98, z=3); sh.x = k.x
    z = Prop(zzz, x=0, y=960, z=6); z.x.k = [(a, x + 120) for a, x in k.x.k]
    b = Human(CROOK, x=790, y=1790, s=.94, seed=1.1); b.prop = Steps(crook); b.z = 1
    b.at(0, pose="idle", expr="smug").at(SEE - .25, pose="panic", expr="shout", talk=2)
    b.look.k = [(0, (.6, 0)), (SEE - .5, (.6, 0)), (SEE - .3, (-1, 0))]
    b.y.k = [(0, 1790), (SEE - .25, 1790), (SEE, 1620), (SEE + .25, 1790)]
    b.x.k = [(0, 790), (SEE + .45, 790), (SEE + 1.1, 1500)]
    b.walks = [(SEE + .4, 9)]
    m = Cat(x=560, y=1830, s=.42, hat="santa"); m.z = 4
    m.x.k = [(0, 330), (SEE, 560), (2.9, 620)]; m.walks = [(0, SEE)]; m.at(0, expr="stare")
    return Scene(2.9, bg=[(.8, jewels)], actors=[k, sh, b, m, z], fg=[cctv(1, 3, 1, 10)], vig=120,
                 cam=Cam((540, 1130, 1.03), (530, 1140, 1.08), shake=(SEE - .2, SEE + .5, 16)),
                 items=[big("KENJI SLEEPWALKS.", 0, 350, 116, YELLOW, until=SEE - .2), big("\"A GHOST!!!\"", SEE - .2, 360, 170, RED),
                        cap("(a bed sheet. from aisle 9.)", SEE + .5, 510, 56, bg=WHITE)])


def scene7():
    k = Human(KENJI, x=300, y=1790, s=1.0, seed=.6); k.z = 2
    k.at(0, pose="shrug", expr="shock", talk=.9).at(1.05, pose="cheer", expr="joy", talk=1.2)
    k.y.k = [(0, 1790), (1.05, 1790), (1.2, 1690), (1.4, 1790), (1.6, 1700), (1.8, 1790)]
    h = Human(HANA, x=790, y=1770, s=.9, seed=2.0); h.at(0, pose="hold", expr="smile", talk=.9); h.z = 1
    c = Prop(check_, x=610, y=1500, s=.82, z=3); c.y.k = [(0, 2200), (.35, 1470), (.5, 1500)]; c.rot.k = [(0, 20), (.5, -5), (2.3, 4)]
    return Scene(2.2, bg=[(.8, daymall)], actors=[k, h, c], fg=[confetti], vig=30, cam=Cam((530, 1120, 1.03), (520, 1140, 1.1)),
                 items=[big("HE'S A HERO!", 0, 350, 156, YELLOW), cap("\"I did WHAT?\"", .35, 500, 76, bg=WHITE)])


def scene8():
    h = Human(HANA, x=235, y=1790, s=1.02, seed=2.0)
    h.at(0, pose="present", expr="smug", talk=1.6)
    r = Prop(receipt, x=640, y=1370, s=1.0, z=3)
    r.y.k = [(0, 500), (.45, 1480), (.6, 1450)]; r.rot.k = [(0, -14), (.6, 4), (2.5, 1)]
    return Scene(2.6, bg=[(.7, office)], actors=[h, r], fg=[lower("HANA", "still tired")], vig=60,
                 cam=Cam((540, 1080, 1.0), (545, 1080, 1.06)),
                 items=[CS(["\"Then we counted", "the pretzels.\""], 0, 350, 70, bg=WHITE), big("HE OWES 25¢.", 1.0, 550, 140, YELLOW)])


def scene9():
    return fight(3.3, [big("REMATCH.", 0, 350, 170, YELLOW), CS(["who wins ROUND 2?", "comment: KENJI or DUMMY"], .5, 1440, 64, bg=WHITE)], None, 40)


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6(), scene7(), scene8(), scene9()]


def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("god_rest_ye", 0, st[1], style="jolly", bpm=184)
    m.cue("silent_night", st[1], st[2], style="sneaky", bpm=150)
    m.cue("jingle_bells", st[2], st[3], style="jolly", bpm=208)
    m.cue("we_wish_you", st[3], st[4], style="jolly", bpm=196)
    m.cue("deck_the_halls", st[4], st[5], style="sneaky", bpm=140)
    m.cue("carol_of_the_bells", st[5], st[6] + SEE - .2, style="tension", bpm=168, minor=True)
    m.cue("carol_of_the_bells", st[6] + SEE - .2, st[7], style="tension", bpm=212)
    m.cue("joy_to_the_world", st[7], st[8], style="triumph", bpm=176)
    m.cue("silent_night", st[8], st[9], style="musicbox", bpm=130, minor=True)
    m.cue("god_rest_ye", st[9], end, style="jolly", bpm=184)
    for a in (st[0], st[9]):
        for i in range(6 if a == 0 else 10):
            m.sfx("pop", a + .05 + i * .14, .35)
    m.sfx("slam", SLAP + .05, 1.0); m.sfx("boom", SLAP + .05, .6); m.sting(SLAP + .3, "sad", .45)
    for i in range(4):
        m.sfx("whoosh", st[2] + .1 + i * .55, .7)
    for i in range(12):
        m.sfx("pop", st[3] + .1 + i * .13, .4)
    m.sting(st[4] + .5, "question", .6)
    m.sfx("boom", st[5] + .75, .8)
    m.sfx("scratch", st[6] + SEE - .2, .8); m.sfx("thud", st[6] + SEE + .25, .7); m.sfx("whoosh", st[6] + SEE + .55, .9)
    m.sting(st[7] + .05, "fanfare", .6)
    m.sfx("whoosh", st[8] + .1, .6); m.sting(st[8] + 1.0, "sad", .6)
    m.sting(st[9] + .5, "ding", .6)
    for t in st[1:]:
        m.sfx("scratch", t - .06, .16)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep52", scenes, score, check="--check" in sys.argv)
