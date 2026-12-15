import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music

# Part 51: last-minute Christmas shopping. FORMAT: Against the clock (a hanging mall sign counts down 60 seconds).
# Kenji rides a cart through the toy aisle with 0 gifts: perfume (40 free samples), a scarf tug of war with the
# pigeon (half each), the WRONG escalator, a line of 412 people, "unexpected CAT in bagging area". He makes it at
# 0:00... and the shutter slams: locked in. The cat did it on purpose. Ending: cliffhanger, Mochi's plan worked.
# Sets: electric-blue toy aisle (scrolling), coral perfume counter, teal escalators, lime checkout, indigo night mall.

YELLOW = (255, 225, 40)
RED = (232, 52, 66)
GOLD = (255, 205, 70)
PINK = (255, 130, 160)
FL = 1640
PAL = [(255, 96, 96), (255, 214, 70), (90, 214, 130), (255, 140, 210), (255, 160, 70), (160, 120, 255)]


# ---------------------------------------------------------------- sets
def aisle(speed=900, night=False):
    def f(cv, t):
        a, b = ((34, 38, 96), (66, 52, 130)) if night else ((36, 150, 246), (110, 206, 255))
        sky(cv, a, b, 0, FL)
        off = t * speed
        i0 = int(off // 420) - 2
        for i in range(i0, i0 + 7):
            x = i * 420 - off + 100
            r = random.Random(i % 6 + 3)
            draw(cv, rrect(x, 560, x + 390, FL - 60, 10), (28, 34, 88) if night else (20, 104, 196), w=8)
            for k in range(4):
                y = 810 + k * 245
                for j in range(3):
                    c = PAL[r.randrange(6)]
                    c = shade(c, 0.6) if night else c
                    px, kind = x + 70 + j * 125, r.randrange(4)
                    if kind == 0:
                        draw(cv, rrect(px - 48, y - 130, px + 48, y, 8), c, w=6)
                        cv.drawRect(skia.Rect(px - 10, y - 127, px + 10, y - 3), fillp(WHITE, 190))
                    elif kind == 1:
                        draw(cv, ell(px, y - 52, 52, 52), c, w=6); cv.drawCircle(px - 16, y - 70, 11, fillp(WHITE, 200))
                    elif kind == 2:
                        draw(cv, ell(px, y - 46, 44, 46), c, w=6); draw(cv, ell(px, y - 108, 36, 34), c, w=6)
                        for sd in (-1, 1):
                            draw(cv, ell(px + sd * 28, y - 138, 14, 14), c, w=5); cv.drawCircle(px + sd * 12, y - 110, 5, fillp(INK))
                    else:
                        draw(cv, poly([(px - 46, y), (px + 46, y), (px, y - 136)]), c, w=6)
                draw(cv, rrect(x - 8, y, x + 398, y + 26, 5), (70, 70, 140) if night else (255, 246, 214), w=6)
        ground(cv, FL - 60, (70, 62, 130) if night else (255, 236, 190), (40, 34, 90) if night else (240, 190, 130))
        j0 = int(off // 300) - 2
        for j in range(j0, j0 + 8):
            x = j * 300 - off
            cv.drawPath(poly([(x, FL - 56), (x + 150, FL - 56), (x + 20, 2000), (x - 190, 2000)]), fillp(WHITE, 40 if night else 110))
    return f


def speedlines(cv, t):
    r = random.Random(int(t * 15))
    for _ in range(9):
        y, x, l = r.uniform(600, 1750), r.uniform(-100, 900), r.uniform(180, 420)
        cv.drawPath(poly([(x, y), (x + l, y)], close=False), strokep(WHITE, r.uniform(5, 12), 170))


def perfume(cv, t):
    sky(cv, (255, 120, 120), (255, 190, 160), 0, FL)
    for k in range(-2, 8):
        cv.drawRect(skia.Rect(k * 190, 0, k * 190 + 90, FL), fillp((255, 224, 200), 70))
    for y in (760, 1020):
        draw(cv, rrect(-300, y, 1400, y + 24, 4), (255, 240, 220), w=6)
        for j in range(-1, 9):
            c = PAL[(j * 5 + y // 260) % 6]; x = j * 150 + 40
            draw(cv, rrect(x - 36, y - 96, x + 36, y, 14), c, w=6); draw(cv, rrect(x - 13, y - 130, x + 13, y - 94, 4), GOLD, w=5)
    ground(cv, FL, (190, 70, 100), (130, 40, 80))


def counter(cv, t):
    draw(cv, rrect(-400, 0, 1600, 900, 4), (250, 246, 240), w=9)
    draw(cv, rrect(-400, -36, 1600, 24, 10), GOLD, w=8)
    for x in range(-350, 1600, 210):
        draw(cv, rrect(x, 70, x + 170, 700, 12), (255, 214, 206), w=5)


def scarfshop(cv, t):
    sky(cv, (255, 186, 60), (255, 222, 130), 0, FL)
    for k in range(18):
        a = k * math.pi / 9 + t * 0.25
        cv.drawPath(poly([(540, 1250), (540 + 1900 * math.cos(a), 1250 + 1900 * math.sin(a)), (540 + 1900 * math.cos(a + .17), 1250 + 1900 * math.sin(a + .17))]), fillp((255, 240, 180), 120))
    ground(cv, FL, (200, 110, 60), (140, 70, 50))


def atrium(cv, t):
    sky(cv, (16, 120, 130), (110, 214, 200), 0, 1900)
    for x in (-200, 160, 520, 880):
        draw(cv, rrect(x, 620, x + 300, 1060, 10), (236, 252, 246), w=7)
        draw(cv, rrect(x, 560, x + 300, 640, 10), PAL[(x + 200) // 360 % 6], w=7)
        text(cv, ("SHOES", "SOCKS", "BREAD", "HATS")[(x + 200) // 360], x + 150, 602, 56, WHITE, stroke=6)
        cv.drawPath(poly([(x + 60, 1040), (x + 200, 680)], close=False), strokep((190, 230, 226), 18))
    string_lights(cv, t, [(-200, 520), (340, 480), (800, 480), (1300, 520)], sag=70, n_per=7)


def escal(direction, v, body, y0):
    """Moving stairs along y = y0 - 0.62x; direction +1 rides up, -1 rides down."""
    def f(cv, t):
        pts = []
        off = (t * v * direction) % 120
        for i in range(-5, 14):
            x = i * 120 + off; y = y0 - 0.62 * x
            pts += [(x, y + 74), (x, y), (x + 120, y)]
        draw(cv, poly(pts + [(1800, 2600), (-700, 2600)]), (70, 84, 104), w=8)
        for x, y in pts[2::3]:
            cv.drawPath(poly([(x - 118, y + 9), (x, y + 9)], close=False), strokep(GOLD, 12))
        draw(cv, poly([(-700, y0 + 560), (1800, y0 - 990), (1800, 2700), (-700, 2700)]), body, w=9)
        cv.drawPath(poly([(-700, y0 + 560), (1800, y0 - 990)], close=False), strokep(INK, 46))
        cv.drawPath(poly([(-700, y0 + 560), (1800, y0 - 990)], close=False), strokep((60, 60, 76), 28))
        for i in range(-4, 12):
            ax = i * 260 + (t * v * direction) % 260
            ay = y0 + 126 - 0.62 * ax + 150
            d = 34 * direction
            cv.drawPath(poly([(ax - d, ay + .62 * d - 30), (ax + d * .6, ay - .37 * d), (ax - d, ay + .62 * d + 36)], close=False), strokep(WHITE, 14, 200))
    return f


def checkout(cv, t, signs=True):
    sky(cv, (150, 214, 70), (222, 246, 150), 0, 1500)
    for x in range(-300, 1500, 330) if signs else ():
        cv.save(); cv.translate(0, 75)
        draw(cv, rrect(x, 640, x + 230, 740, 14), RED, w=7)
        text(cv, "LANE " + str((x + 300) // 330 + 1), x + 115, 692, 58, WHITE)
        cv.drawPath(poly([(x + 115, 640), (x + 115, 200)], close=False), strokep(INK, 8)); cv.restore()
    ground(cv, 1080, (246, 244, 226), (200, 206, 170))
    for k in range(-5, 12):
        cv.drawPath(poly([(400 + k * 70, 1080), (400 + (k - 2) * 360, 2100)], close=False), strokep((206, 210, 180), 5))


def exit_(cv, t):
    sky(cv, (150, 110, 220), (214, 176, 246), 0, FL)
    draw(cv, rrect(190, 640, 890, FL, 6), (60, 56, 96), w=10)
    cv.save(); cv.clipPath(rrect(220, 670, 860, FL, 2), doAntiAlias=True)
    sky(cv, (24, 34, 90), (90, 100, 170), 640, FL)
    skyline(cv, t, 1420, col=(34, 38, 84))
    ground(cv, 1500, (240, 246, 255), (200, 214, 240))
    for k in range(40):
        cv.drawCircle(220 + (k * 83 + t * 30) % 640, 670 + (k * 137 + t * 160) % 970, 7, fillp(WHITE, 220))
    cv.restore()
    cv.drawPath(poly([(540, 670), (540, FL)], close=False), strokep((60, 56, 96), 22))
    draw(cv, rrect(400, 560, 680, 640, 10), (40, 190, 100), w=7); text(cv, "EXIT", 540, 602, 66, WHITE)
    ground(cv, FL, (120, 90, 170), (80, 54, 120))


def shutter(cv, t):
    draw(cv, rrect(-380, -1010, 380, 0, 6), (156, 164, 186), w=10)
    for y in range(-960, 0, 70):
        cv.drawPath(poly([(-374, y), (374, y)], close=False), strokep((104, 110, 136), 11))
    draw(cv, rrect(-250, -640, 250, -440, 12), RED, w=8); text(cv, "CLOSED", 0, -538, 130, WHITE)


def nightmall(cv, t):
    sky(cv, (20, 22, 64), (52, 40, 110), 0, FL)
    for x in (-120, 300, 760):
        draw(cv, rrect(x, 620, x + 330, 1260, 12), (32, 36, 88), w=7)
    text(cv, "BEDS", 465, 850, 110, (110, 220, 255))
    glow(cv, 465, 850, 220, (90, 200, 255), 60)
    ground(cv, 1260, (54, 46, 110), (24, 22, 60))
    for k in range(5):
        cv.drawPath(ell(120 + k * 220, 1330 + (k % 2) * 130, 80, 16), fillp((120, 130, 220), 60))


def bed(cv, t):
    draw(cv, rrect(-330, -560, 330, 0, 60), (170, 60, 120), w=10)
    for x in (-200, 0, 200):
        cv.drawCircle(x, -450, 14, fillp(GOLD))
    draw(cv, rrect(-360, -210, 360, 60, 50), (250, 246, 255), w=9)
    for sd in (-1, 1):
        draw(cv, rrect(sd * 170 - 130, -290, sd * 170 + 130, -170, 50), WHITE, w=8)


def blanket(cv, t):
    draw(cv, blob([(-380, -130), (0, -175), (380, -130), (392, 110), (0, 130), (-392, 110)]), (90, 110, 240), w=9)
    for x in (-250, -80, 90, 260):
        text(cv, "*", x, 10, 120, YELLOW)


# ---------------------------------------------------------------- props
def cart(cv, t):
    for x in (-210, 210):
        draw(cv, ell(x, -32, 36, 36), (60, 62, 80), w=8)
        a = t * 26
        cv.drawPath(poly([(x - 24 * math.cos(a), -32 - 24 * math.sin(a)), (x + 24 * math.cos(a), -32 + 24 * math.sin(a))], close=False), strokep(WHITE, 7))
    cv.drawPath(poly([(-300, -420), (-210, -80), (230, -80)], close=False), strokep(INK, 32))
    cv.drawPath(poly([(-300, -420), (-210, -80), (230, -80)], close=False), strokep(RED, 18))
    b = poly([(-330, -430), (330, -430), (270, -130), (-250, -130)])
    cv.drawPath(b, fillp((225, 236, 250), 215))
    cv.save(); cv.clipPath(b, doAntiAlias=True)
    for x in range(-330, 340, 66):
        cv.drawPath(poly([(x, -440), (x * .8, -120)], close=False), strokep((120, 136, 170), 9))
    for y in (-370, -305, -240, -180):
        cv.drawPath(poly([(-340, y), (340, y)], close=False), strokep((120, 136, 170), 9))
    cv.restore()
    draw(cv, b, None, w=10)
    draw(cv, rrect(-350, -454, 350, -412, 18), RED, w=8)


def ball(c, r=46):
    def f(cv, t):
        draw(cv, ell(0, 0, r, r), c, w=7); cv.drawCircle(-r * .3, -r * .35, r * .2, fillp(WHITE, 220))
        cv.drawPath(poly([(-r, 0), (r, 0)], close=False), strokep(WHITE, 9))
    return f


def giftbox(c, c2=WHITE):
    def f(cv, t):
        draw(cv, rrect(-62, -54, 62, 60, 8), c, w=7); cv.drawRect(skia.Rect(-13, -50, 13, 56), fillp(c2))
        for sd in (-1, 1):
            draw(cv, ell(sd * 28, -72, 28, 17), c2, w=6)
    return f


def bottle(cv, hr, hl, t):
    x, y = hr
    cv.save(); cv.translate(x, y - 30); cv.rotate(10 * math.sin(t * 34) if t > 1 else 0)
    draw(cv, rrect(-56, -120, 56, 30, 22), (190, 120, 255), w=8); draw(cv, rrect(-18, -168, 18, -118, 5), GOLD, w=6)
    cv.drawPath(rrect(-40, -100, -22, 4, 8), fillp(WHITE, 170))
    cv.restore()


def mist(cv, t):
    if t < 0: return
    r = random.Random(9)
    for i in range(34):
        b = i * 0.035
        if t < b: continue
        u = min(1, (t - b) * 1.5)
        cv.drawCircle(r.uniform(-330, 330) * u, -r.uniform(-80, 420) * u, 30 + 66 * u, fillp(PAL[3] if i % 2 else (214, 170, 255), 165, blur=7))


def stripes(cv, a, b, sag, frayed=0):
    n = 14
    ps = []
    for i in range(n + 1):
        u = i / n
        ps.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + sag * math.sin(math.pi * u)))
    cv.drawPath(poly(ps, close=False), strokep(INK, 92, cap=False))
    for i in range(n):
        cv.drawPath(poly([ps[i], (ps[i + 1][0] + (1 if b[0] > a[0] else -1), ps[i + 1][1])], close=False), strokep(RED if i % 2 else WHITE, 76, cap=False))
    for sd in (frayed,) if frayed else ():
        for k in range(5):
            cv.drawPath(poly([(ps[-1][0], ps[-1][1] - 34 + k * 17), (ps[-1][0] + sd * 40, ps[-1][1] - 44 + k * 22)], close=False), strokep(RED, 8))


def burst(col=YELLOW, n=12, r=210):
    def f(cv, t):
        k = 1 + 0.12 * math.sin(t * 40)
        cv2 = [((r if i % 2 == 0 else r * 0.55) * k * math.cos(i * math.pi / n), (r if i % 2 == 0 else r * 0.55) * k * math.sin(i * math.pi / n)) for i in range(2 * n)]
        draw(cv, poly(cv2), col, w=8)
    return f


def machine(alarm=0.7):
    def f(cv, t):
        on = t >= alarm
        red = on and int(t * 7) % 2 == 0
        cv.drawPath(poly([(-230, -850), (-230, -1010)], close=False), strokep(INK, 22))
        if red: glow(cv, -230, -1040, 190, (255, 60, 60), 190)
        draw(cv, ell(-230, -1040, 52, 46), (255, 70, 70) if red else (120, 220, 120), w=8)
        draw(cv, rrect(-390, -860, -70, 0, 26), (84, 100, 190), w=10)
        draw(cv, rrect(-360, -820, -100, -540, 16), (255, 70, 80) if red else ((170, 30, 50) if on else (200, 246, 255)), w=8)
        if on:
            text(cv, "!", -230, -676, 230, WHITE)
        else:
            text(cv, "SCAN", -230, -722, 82, INK); text(cv, ":)", -230, -630, 82, INK)
        draw(cv, rrect(-330, -440, -130, -330, 10), (30, 34, 60), w=7)
        cv.drawRect(skia.Rect(-316, -392, -144, -380), fillp((255, 70, 70)))
        draw(cv, rrect(-80, -330, 440, -270, 14), (206, 214, 232), w=9)
        draw(cv, rrect(-40, -270, 400, 0, 10), (110, 126, 210), w=9)
        text(cv, "BAGGING AREA", 180, -60, 64, WHITE)
    return f


def bags(cv, hr, hl, t):
    for (x, y), c in ((hr, PINK), (hl, (90, 214, 230))):
        cv.save(); cv.translate(x, y); cv.rotate(8 * math.sin(t * 9))
        cv.drawPath(poly([(-26, 46), (0, 0), (26, 46)], close=False), strokep(INK, 9))
        draw(cv, rrect(-62, 40, 62, 190, 8), c, w=8); text(cv, "SALE", 0, 115, 50, WHITE, stroke=5)
        cv.restore()


# ---------------------------------------------------------------- the hanging countdown sign (screen space)
def sign(s0, s1, dur, gifts, label="MALL CLOSES IN"):
    def f(cv, t):
        v = lerp(s0, s1, min(1, t / dur)) if s0 != s1 else s0
        v = int(math.ceil(v))
        cv.save(); cv.translate(465, 0); cv.rotate(1.6 * math.sin(t * 5))
        for x in (-250, 250):
            cv.drawPath(poly([(x, -40), (x, 90)], close=False), strokep(INK, 9))
        draw(cv, rrect(-370, 84, 370, 244, 22), (28, 24, 48), w=9)
        cv.drawPath(rrect(-356, 98, 356, 230, 14), strokep(GOLD, 5))
        text(cv, label, -170, 134, 42, WHITE)
        text(cv, f"GIFTS {gifts}/3", -170, 190, 60, (120, 240, 150) if gifts else (255, 120, 130))
        hot = v <= 15 and int(t * 6) % 2 == 0
        text(cv, f"{v // 60}:{v % 60:02d}" if v < 60 else "0:60", 190, 166, 128, WHITE if hot else (255, 72, 72))
        cv.restore()
    return f


# ---------------------------------------------------------------- helpers
def cap(s, t, y, size=62, bg=YELLOW, until=1e9, x=SX):
    return dict(CS([s], t, y, size, bg=bg), until=until)


def big(s, t, y=380, size=116, col=WHITE, until=1e9, **k):
    return dict(XS(s, col, size, t, (465, y), ang=-3, wob=2, maxw=825, **k), until=until)


def ride(dur, items, night=False, fg=()):
    c = Prop(cart, x=500, y=1770, s=1.2, z=4)
    k = Human(KENJI, x=375, y=1650, s=1.06, seed=0.6); k.z = 2
    m = Cat(x=730, y=1375, s=0.74, hat="santa", seed=1.0); m.z = 3
    if night:
        k.at(0.0, pose="cheer", expr="joy", talk=dur); m.at(0.0, expr="happy")
    else:
        k.at(0.0, pose="panic", expr="shout", talk=dur); m.at(0.0, expr="smug")
    k.pose.k = k.pose.k[-1:] if hasattr(k.pose, 'k') else k.pose
    for a, amp in ((c, 2.5), (k, 4), (m, 3)):
        a.rot.k = [(i * 0.16, amp * (1 if i % 2 else -1)) for i in range(int(dur / 0.16) + 2)]
    for a, y0 in ((k, 1650), (m, 1375)):
        a.y.k = [(i * 0.16, y0 - (26 if i % 2 else 0)) for i in range(int(dur / 0.16) + 2)]
    fly = []
    for i in range(9):
        a = i * 0.36 - 0.3
        q = Prop(ball(PAL[i % 6]) if i % 2 else giftbox(PAL[i % 6], GOLD), x=900, y=900, s=1.0, z=1)
        q.x.k = [(a, 1150), (a + 1.0, -200)]
        q.y.k = [(a, 1200 + (i % 3) * 130), (a + .45, 840 + (i % 3) * 150), (a + 1.0, 1650)]
        q.rot.k = [(a, 0), (a + 1.0, -600)]
        q.hidden = [(0, max(0, a)), (a + 1.0, 99)]
        fly.append(q)
    return Scene(dur, bg=[(1.0, aisle(1300, night))], actors=[c, k, m] + fly, fg=[speedlines] + list(fg), vig=60,
                 cam=Cam((540, 1075, 1.02), (530, 1090, 1.09), shake=(0, dur, 9)), items=items)


# ---------------------------------------------------------------- scenes
def scene0():
    return ride(2.2, [dict(big("60 SECONDS.", 0.0, 350, 170), pop=False), dict(big("0 GIFTS.", 0.0, 520, 170, YELLOW), pop=False)],
                fg=[sign(60, 54, 2.2, 0)])


def scene1():
    h = Human(HANA, x=800, y=1740, s=0.92, seed=2.0)
    h.at(0.0, pose="idle", expr="smile", talk=.8).at(1.25, pose="shrug", expr="shock")
    h.look.k = [(0.0, (-.9, 0))]
    k = Human(KENJI, x=300, y=1760, s=1.02, seed=.6); k.prop = Steps(bottle)
    k.look.k = [(0.0, (.8, 0))]
    k.at(0.0, pose="hold", expr="shock", talk=.9).at(1.0, pose="hold", expr="intense")
    mi = Prop(lambda cv, t: mist(cv, t - 1.0), x=470, y=1330, z=6)
    return Scene(2.4, bg=[(.8, perfume)], actors=[h, k, Prop(counter, x=0, y=1500, z=4), mi], vig=60,
                 fg=[sign(53, 44, 2.4, 0)], cam=Cam((530, 1110, 1.06), (520, 1130, 1.15)),
                 items=[cap("MOM: perfume.", 0.0, 350, 64, until=1.0), big("$80?!", 0.3, 500, 170, RED, until=1.0),
                        big("40 FREE SAMPLES.", 1.0, 390, 122), cap("(for Mom. he's keeping the bottle shut... no he isn't.)" if False else "*psst psst psst*", 1.25, 530, 62, bg=WHITE)])


RIP = 1.2


def scene2():
    k = Human(KENJI, x=230, y=1720, s=.95, seed=.6)
    k.at(0, pose="point", expr="intense", talk=1.2).at(RIP, pose="panic", expr="shock")
    p = Pigeon(x=860, y=1700, s=1.35, flip=True, seed=1.5); p.at(0, expr="angry"); p.flap = [(0, RIP + .5)]
    wig = [(i * .15, (18 if i % 2 else -18)) for i in range(9)]
    k.x.k = [(a, 235 + d) for a, d in wig] + [(RIP + .35, 225)]
    p.x.k = [(a, 850 + d) for a, d in wig] + [(RIP + .35, 900)]
    k.rot.k = [(0, -10), (RIP, -12), (RIP + .3, -20), (RIP + .6, 0)]
    p.rot.k = [(0, 8), (RIP, 8), (RIP + .3, 25), (RIP + .6, 0)]

    def sc(cv, t):
        kx, px = k.x(t) + 130, p.x(t) - 150
        if t < RIP:
            stripes(cv, (kx + 92, 1232), (px, 1395), 10 * math.sin(t * 40))
        else:
            u = min(1, (t - RIP) * 3)
            stripes(cv, (kx + 34, 1232 - 190 * u), (kx + 210 - 110 * u, 1240 + 70 * u), -20, 1 if u < .5 else .3)
            stripes(cv, (px + 10, 1385), (px - 170 + 60 * u, 1400 + 200 * u), -20, -1 if u < .5 else -.3)
    b = Prop(burst(WHITE, r=230), x=550, y=1400, z=5); b.hidden = [(0, RIP), (RIP + .25, 99)]
    return Scene(2.3, bg=[(.6, scarfshop)], actors=[k, p, Prop(sc, x=0, y=0, z=4), b], vig=50,
                 fg=[sign(43, 33, 2.3, 1)], cam=Cam((505, 1150, 1.04), (505, 1180, 1.1), shake=(RIP, RIP + .5, 18)),
                 items=[big("LAST SCARF!", 0.0, 380, 150, WHITE, until=RIP), big("*RIIIP*", RIP, 370, 170, RED),
                        cap("half for Gerald. half for the pigeon.", RIP + .3, 530, 54, bg=WHITE)])


def scene3():
    k = Human(KENJI, x=420, y=1440, s=.86, seed=.6)
    k.at(0, pose="panic", expr="shout", talk=2.3, walk=2.3)
    k.seed = .6
    k.rot.k = [(0, 10), (2.3, 13)]
    k.x.k = [(0, 400), (.6, 480), (1.2, 400), (1.8, 470), (2.3, 400)]
    k.y.k = [(a, 1700 - .62 * x) for a, x in k.x.k]
    m = Cat(x=100, y=1200, s=.5, hat="santa", seed=1.0)
    m.at(0, expr="smug")
    m.x.k = [(0, 120), (2.3, 920)]
    m.y.k = [(0, 1290 - .62 * 120), (2.3, 1290 - .62 * 920)]
    m.z = -2
    return Scene(2.3, bg=[(.5, atrium)], actors=[m, Prop(escal(1, 348, (80, 190, 180), 1290), x=0, y=0, z=-1 if False else -3),
                                               k, Prop(escal(-1, 340, (240, 250, 250), 1700), x=0, y=0, z=-.5)],
                 fg=[sign(32, 21, 2.3, 2)], vig=60, cam=Cam((540, 1080, 1.05), (520, 1080, 1.12)),
                 items=[big("WRONG ESCALATOR.", 0.0, 370, 112, YELLOW), cap("this one goes DOWN.", .9, 1490, 62, bg=WHITE)])


def scene4():
    ps = []
    cols = [(230, 80, 90), (80, 130, 230), (250, 180, 60), (120, 90, 200), (70, 170, 120), (240, 120, 180), (90, 100, 120)]
    i = 0
    for row in range(6):
        s = .22 + row * .065
        y = 1140 + row * 72
        for c in range(7 - row // 2):
            st = dict((HANA, GERALD, MOM)[(i * 2 + row) % 3]); st["top"] = cols[i % 7]; st["top_sh"] = shade(cols[i % 7], .8)
            h = Human(st, x=70 + c * (150 + row * 16) + (row % 2) * 50, y=y, s=s, seed=i * .7)
            h.at(0, expr=("neutral", "tired", "sleep")[i % 3], pose=("idle", "hips", "phone")[i % 3])
            h.z = row; ps.append(h); i += 1
    k = Human(KENJI, x=470, y=1990, s=1.0, seed=.6); k.z = 10
    k.at(0, pose="facepalm" if False else "panic", expr="shock").at(1.2, pose="point", expr="joy", talk=1)
    k.y.k = [(0, 1990), (1.2, 1990), (1.35, 1900), (1.5, 1990)]
    return Scene(2.0, bg=[(.8, checkout)], actors=ps + [k], fg=[sign(20, 14, 2.0, 2)], vig=50,
                 cam=Cam((540, 1180, 1.16), (530, 1170, 1.04)),
                 items=[big("THE LINE: 412 PEOPLE.", 0.0, 370, 112, until=1.2), big("SELF-CHECKOUT!", 1.2, 380, 140, YELLOW)])


def scene5():
    mc = Prop(machine(.6), x=575, y=1760, s=1.0, z=1)
    m = Cat(x=765, y=1010, s=.86, hat="santa", seed=1.0); m.z = 3
    m.y.k = [(0, 820), (.35, 820), (.55, 1496), (3, 1496)]
    m.at(0, expr="neutral").at(.6, expr="smug")
    m.look.k = [(0, (-.5, .2))]
    k = Human(KENJI, x=195, y=1850, s=.8, seed=.6); k.z = 4
    k.at(0, pose="hold", expr="joy").at(.65, pose="panic", expr="shock").at(1.4, pose="beg", expr="beg", talk=1.2)
    k.look.k = [(0, (.9, 0))]
    return Scene(2.8, bg=[(.8, lambda cv, t: checkout(cv, t, False))], actors=[mc, m, k], fg=[sign(13, 2, 2.8, 2)], vig=70,
                 cam=Cam((530, 1120, 1.04), (540, 1140, 1.08), shake=(.6, 1.2, 12)),
                 items=[big("UNEXPECTED CAT", .6, 350, 132, YELLOW), big("IN BAGGING AREA.", .6, 490, 112),
                        cap("\"MOVE. PLEASE.\"", 1.5, 1500, 50, bg=WHITE, x=290)])


SL = 1.25


def scene6():
    k = Human(KENJI, x=500, y=1780, s=1.0, seed=.6); k.prop = Steps(bags); k.z = 3
    k.at(0, pose="cheer", expr="joy", talk=SL).at(SL, expr="shock", pose="hold")
    k.y.k = [(0, 1860), (.25, 1680), (.5, 1780), (.75, 1690), (1.0, 1780)]
    sh = Prop(shutter, x=540, y=600, z=1)
    sh.y.k = [(0, 600), (SL - .18, 600), (SL, FL + 6), (9, FL + 6)]
    cf = []
    r = random.Random(3)
    for i in range(22):
        c = PAL[i % 6]
        q = Prop(lambda cv, t, c=c: draw(cv, rrect(-14, -22, 14, 22, 4), c, w=4), x=0, y=0, z=5)
        x = r.uniform(60, 1000)
        q.x.k = [(0, x), (2, x + r.uniform(-90, 90))]; q.y.k = [(0, r.uniform(500, 1000)), (1.7, 2000)]
        q.rot.k = [(0, 0), (2, r.uniform(-900, 900))]
        cf.append(q)

    def dark(cv, t):
        if t >= SL + .25:
            cv.drawRect(skia.Rect(0, 0, W, H), fillp((12, 10, 50), 165))
    return Scene(2.2, bg=[(1.0, exit_)], actors=[sh, k] + cf, fg=[dark, sign(0, 0, 1, 3)], vig=60,
                 cam=Cam((540, 1130, 1.04), (530, 1130, 1.12), shake=(SL, SL + .5, 26)),
                 items=[big("HE MADE IT!!", 0.0, 370, 150, YELLOW, until=SL), big("*SLAM*", SL, 370, 180, RED)])


def scene7():
    b = Prop(bed, x=720, y=1560, s=.95, z=1); bl = Prop(blanket, x=720, y=1590, s=.95, z=3)
    m = Cat(x=720, y=1490, s=.86, hat="santa", seed=1.0); m.z = 2
    m.at(0, expr="stare").at(1.0, expr="smug")
    m.look.k = [(0, (-.4, 0))]
    k = Human(KENJI, x=225, y=1840, s=.92, seed=.6); k.z = 4
    k.at(0, pose="panic", expr="worried", talk=.8).at(1.1, pose="point", expr="shock")
    k.look.k = [(0, (0, 0)), (1.0, (.9, 0))]

    def spot(cv, t):
        a = min(1, t / .25)
        glow(cv, 650, 1180, 620, (255, 224, 160), int(80 * a))
    return Scene(2.6, bg=[(.8, nightmall)], actors=[b, m, bl, k], fg=[spot, sign(0, 0, 1, 3)], vig=130,
                 cam=Cam((530, 1140, 1.04), (540, 1140, 1.1)),
                 items=[big("LOCKED IN.", 0.0, 360, 160, until=1.1), cap("until 9 AM.", .4, 510, 66, bg=WHITE, until=1.1),
                        big("THE CAT", 1.1, 350, 140, YELLOW), big("PLANNED THIS.", 1.1, 490, 134)])


def scene8():
    return ride(3.4, [big("LOCKED IN A MALL", .0, 350, 122), big("ALL NIGHT.", .0, 490, 140, YELLOW),
                      CS(["what do you do FIRST?", "comment it below."], .8, 1400, 64, bg=YELLOW)], night=True,
                fg=[sign(0, 0, 1, 3, "MALL: CLOSED")])


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6(), scene7(), scene8()]


def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("joy_to_the_world", 0.0, st[1], style="jolly", bpm=196)
    m.cue("we_wish_you", st[1], st[2], style="sneaky", bpm=188)
    m.cue("carol_of_the_bells", st[2], st[3], style="tension", bpm=196)
    m.cue("deck_the_halls", st[3], st[4], style="jolly", bpm=204)
    m.cue("god_rest_ye", st[4], st[5], style="tension", bpm=200)
    m.cue("carol_of_the_bells", st[5], st[6], style="sneaky", bpm=208)
    m.cue("joy_to_the_world", st[6], st[6] + SL, style="triumph", bpm=176)
    m.cue("silent_night", st[6] + SL + .3, st[8], style="musicbox", bpm=120, minor=True)
    m.cue("joy_to_the_world", st[8], end, style="jolly", bpm=196)
    t = 0.0
    while t < st[6]:
        m.sfx("pop", t, 0.28); t += 0.5 if t < st[4] else 0.25
    m.sfx("whoosh", 0.02, .9); m.sfx("thud", .05, .6)
    m.sting(st[1] + .3, "ding", .6)
    for i in range(7):
        m.sfx("whoosh", st[1] + 1.0 + i * .17, .35)
    m.sfx("scratch", st[2] + RIP, 1.0); m.sfx("thud", st[2] + RIP + .35, .6)
    m.sting(st[4] + 1.2, "chime", .7)
    m.sfx("thud", st[5] + .55, .9)
    for i in range(4):
        m.sting(st[5] + .65 + i * .4, "ding", .5)
    m.sting(st[6] + .05, "fanfare", .6)
    m.sfx("slam", st[6] + SL, 1.0); m.sfx("boom", st[6] + SL, .9); m.sfx("thud", st[6] + SL + .28, .7)
    m.sting(st[7] + 1.1, "chime", .7)
    m.sfx("whoosh", st[8], .8); m.sting(st[8] + .9, "question", .6)
    for t in st[1:]:
        m.sfx("whoosh", t - .12, .3)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep51", scenes, score, check="--check" in sys.argv)
