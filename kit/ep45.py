import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music

# Part 45: Kenji builds a snowman. FORMAT: Flashback (Kenji, age 7; storybook daylight palette, no money angle).
# Hook: little Kenji runs from a giant rolling snowball: "AGE 7. HE HIRED A SNOWMAN."
# Employee #1 is STEVE (salary: 1 carrot). Lemonade stand at -10 degrees: the lemonade is a brick, Mom buys it anyway.
# A baby pigeon steals Steve's salary (his nose). MARCH: Steve quit (a puddle, a tie). At night Mom hides the last
# snowball of him in her freezer. 22 YEARS LATER grown Kenji opens it: STEVE?! "He never missed a day."
# EMPLOYEE OF THE MONTH x264. Loop: the same hill, grown Kenji runs from a snowball, Mochi riding it: "name the new guy".
# Ending: wholesome, mom's secret. Sets: snowy hill (day), spring yard, Mom's kitchen (moonlit, then today).

YELLOW = (255, 225, 40)
RED = (230, 50, 60)
CARROT = (255, 140, 40)
SNOW = (248, 251, 255)
SNOW_SH = (205, 220, 242)
COMIC = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
KIDSTYLE = dict(KENJI, top=(255, 200, 60), top_sh=(225, 160, 35), pants=(70, 110, 180), shoes=(200, 60, 60),
                sole=(120, 30, 40), hood=False, tie=(60, 90, 200))
YOUNGMOM = dict(MOM, hair=(130, 85, 60), hair_hi=(180, 130, 95))


class Kid(Human):
    """Little Kenji: same rig, bigger head, red beanie with a pompom."""

    def _head(self, cv, t, expr):
        cv.save()
        cv.translate(0, 20)
        cv.scale(1.22, 1.22)
        super()._head(cv, t, expr)
        draw(cv, blob([(-162, -105), (-120, -220), (0, -262), (120, -220), (162, -105), (0, -135)]), RED, w=7)
        draw(cv, rrect(-168, -150, 168, -98, 24), WHITE, w=6)
        draw(cv, ell(5 * math.sin(t * 8), -275, 34, 32), WHITE, w=6)
        cv.restore()


# ---------------------------------------------------------------- sets
def hills(cv, t, a, b, y0, amp, phase):
    p = skia.Path()
    p.moveTo(-700, H + 500)
    for x in range(-700, W + 720, 40):
        p.lineTo(x, y0 + amp * math.sin(x * 0.005 + phase))
    p.lineTo(W + 700, H + 500)
    p.close()
    cv.drawPath(p, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(
        [skia.Point(0, y0), skia.Point(0, y0 + 600)], [C(a), C(b)])))


def pine(cv, x, y, s, snow=True):
    cv.drawRect(skia.Rect(x - 12 * s, y - 60 * s, x + 12 * s, y), fillp((110, 75, 55)))
    for w, yy in ((120, -50), (95, -140), (70, -220)):
        draw(cv, poly([(x - w * s, y + yy * s), (x + w * s, y + yy * s), (x, y + (yy - 130) * s)]), (60, 140, 115), w=5)
        if snow:
            cv.drawPath(poly([(x - w * .42 * s, y + (yy - 76) * s), (x + w * .42 * s, y + (yy - 76) * s),
                              (x, y + (yy - 128) * s)]), fillp(SNOW))


def day_far(cv, t):
    sky(cv, (110, 190, 245), (255, 226, 205), 0, 1300)
    glow(cv, 180, 300, 170, (255, 240, 170), 170)
    cv.drawCircle(180, 300, 70, fillp((255, 244, 190)))
    clouds(cv, t, 420, a=170, speed=22)
    hills(cv, t, (222, 234, 252), (200, 216, 244), 1130, 60, 1.0)


def day_mid(cv, t):
    for x, y, s in ((60, 1290, 1.0), (250, 1270, .75), (560, 1250, .7), (1010, 1290, 1.05)):
        pine(cv, x, y, s)
    house(cv, t, x0=650, y0=1330, w=300, h=330)


def day_near(cv, t):
    hills(cv, t, SNOW, (196, 214, 245), 1340, 26, 0.3)
    for i in range(9):
        cv.drawOval(skia.Rect(i * 160 - 120, 1480 + (i * 67) % 290, i * 160 - 10, 1500 + (i * 67) % 290),
                    fillp(SNOW_SH, 160))


SNOWDAY = [(0.3, day_far), (0.7, day_mid), (1.0, day_near)]


def spring_far(cv, t):
    sky(cv, (90, 185, 250), (215, 245, 255), 0, 1300)
    a0 = t * 0.3
    for i in range(12):
        a = a0 + i * math.pi / 6
        cv.drawPath(poly([(800 + 140 * math.cos(a), 380 + 140 * math.sin(a)),
                          (800 + 215 * math.cos(a), 380 + 215 * math.sin(a))], close=False), strokep((255, 205, 50), 22))
    draw(cv, ell(800, 380, 110, 110), (255, 220, 70), w=7)
    hills(cv, t, (150, 215, 120), (110, 185, 95), 1130, 60, 1.0)


def spring_near(cv, t):
    for x, y, s in ((60, 1290, 1.0), (1010, 1290, 1.05)):
        pine(cv, x, y, s, snow=False)
    hills(cv, t, (130, 205, 100), (80, 160, 80), 1340, 26, 0.3)
    r = random.Random(4)
    for i in range(26):
        x, y = r.uniform(-60, W + 60), r.uniform(1400, 1880)
        sw = 5 * math.sin(t * 2 + i)
        cv.drawPath(poly([(x, y), (x + sw, y - 40)], close=False), strokep((60, 140, 70), 6))
        for k in range(5):
            a = k * 2 * math.pi / 5
            cv.drawCircle(x + sw + 11 * math.cos(a), y - 44 + 11 * math.sin(a), 9,
                          fillp([(255, 130, 170), (255, 235, 90), WHITE][i % 3]))
        cv.drawCircle(x + sw, y - 44, 7, fillp((250, 170, 50)))


SPRING = [(0.3, spring_far), (1.0, spring_near)]


def kitchen(night):
    wall = (62, 78, 130) if night else (246, 196, 120)
    floor = (60, 66, 105) if night else (200, 130, 95)

    def f(cv, t):
        room(cv, t, wall=wall, floor=floor, y=1420, window=False)
        x0, y0, x1, y1 = 70, 480, 330, 800
        draw(cv, rrect(x0 - 22, y0 - 22, x1 + 22, y1 + 22, 8), (235, 230, 220), w=7)
        cv.save()
        cv.clipPath(rrect(x0, y0, x1, y1, 4), doAntiAlias=True)
        sky(cv, (20, 28, 75), (80, 80, 150), y0, y1)
        if night:
            moon(cv, 210, 600, 55)
        else:
            Snow(160, seed=8)(cv, t)
        cv.restore()
        draw(cv, rrect(-80, 1090, 420, 1420, 8), shade(wall, 0.72), w=8)
        draw(cv, rrect(-100, 1060, 440, 1105, 8), (238, 232, 222), w=7)
        if not night:
            string_lights(cv, t, [(-40, 230), (500, 300), (W + 40, 230)], sag=30, n_per=10, seed=2)
            wreath(cv, 200, 930, 50)
    return f


KNIGHT, KTODAY = [(1.0, kitchen(True))], [(1.0, kitchen(False))]


# ---------------------------------------------------------------- props
def snowball(cv, t):
    """Giant rolling ball, centred on the origin (rotate with .rot)."""
    draw(cv, ell(0, 0, 300, 300), SNOW, w=10)
    for a, r, s in ((0.3, 180, 60), (1.5, 120, 46), (2.4, 210, 52), (3.6, 150, 66), (4.7, 215, 44), (5.5, 130, 38)):
        cv.drawCircle(r * math.cos(a), r * math.sin(a), s, fillp(SNOW_SH))
    for a, r in ((0.9, 230), (3.0, 240), (4.2, 120)):     # twigs caught in it
        x, y = r * math.cos(a), r * math.sin(a)
        cv.drawPath(poly([(x - 34, y), (x + 34, y - 20)], close=False), strokep((120, 80, 55), 11))


def snowman(nose_from=None, nose_until=1e9, badge=True, mouth="smile"):
    """Steve, ~700 px tall, origin at the base. The carrot slams in at nose_from and is gone at nose_until."""
    def f(cv, t):
        shadow(cv, 0, 0, 210)
        sway = 3 * math.sin(t * 2.2)
        for sd in (-1, 1):
            hx, hy = sd * 290, -470 + 22 * math.sin(t * 3 + sd)
            cv.drawPath(poly([(sd * 120, -360), (hx, hy)], close=False), strokep(INK, 24))
            cv.drawPath(poly([(sd * 120, -360), (hx, hy)], close=False), strokep((130, 85, 55), 13))
            for dy in (-38, 4):
                cv.drawPath(poly([(hx - sd * 30, hy + 8), (hx + sd * 14, hy + dy)], close=False), strokep((130, 85, 55), 10))
        draw(cv, ell(0, -150, 200, 160), SNOW, w=8)
        cv.drawPath(ell(90, -130, 80, 110), fillp(SNOW_SH, 130))
        draw(cv, ell(sway, -365, 150, 130), SNOW, w=8)
        hx = sway * 2
        draw(cv, ell(hx, -560, 132, 122), SNOW, w=8)
        draw(cv, poly([(sway - 18, -450), (sway + 18, -450), (sway + 34, -300), (sway, -262), (sway - 34, -300)]),
             (60, 90, 200), w=6)
        if badge:
            draw(cv, rrect(40, -400, 148, -335, 8), WHITE, w=5)
            text(cv, "STEVE", 94, -368, 36, INK)
        for sd in (-1, 1):
            cv.drawCircle(hx + sd * 48, -590, 17, fillp(INK))
            cv.drawCircle(hx + sd * 48 - 5, -596, 5, fillp(WHITE))
        for i in range(5):
            u = (i - 2) / 2
            cv.drawCircle(hx + u * 58, -500 + (-22 * u * u if mouth == "smile" else 14 * u * u - 8), 8, fillp(INK))
        if (nose_from is None or t >= nose_from) and t < nose_until:
            k = 1 if nose_from is None else min(1, (t - nose_from) / 0.12)
            cv.save()
            cv.translate(hx + 420 * (1 - k), -552 - 80 * (1 - k))
            carrot(cv, t)
            cv.restore()
        draw(cv, rrect(hx - 105, -690, hx + 105, -664, 8), (50, 50, 70), w=6)       # hat
        draw(cv, rrect(hx - 70, -800, hx + 70, -680, 8), (50, 50, 70), w=6)
        cv.drawRect(skia.Rect(hx - 66, -716, hx + 66, -692), fillp(RED))
    return f


def carrot(cv, t):
    draw(cv, poly([(-4, -22), (120, 6), (-4, 24)]), CARROT, w=6)
    for x in (24, 54):
        cv.drawPath(poly([(x, -10), (x + 4, 4)], close=False), strokep((210, 100, 25), 5))


def stand_front(cv, t):
    draw(cv, rrect(-300, -250, 300, 0, 8), (205, 150, 95), w=8)
    for x in (-180, -60, 60, 180):
        cv.drawPath(poly([(x, -246), (x, -4)], close=False), strokep((175, 120, 72), 6))
    draw(cv, rrect(-330, -290, 330, -240, 8), (235, 190, 130), w=8)
    text(cv, "LEMONADE", 0, -125, 104, YELLOW, stroke=14)


def lemon_brick(cv, hr, hl, t):
    """Upside-down glass; the lemonade does not move."""
    x, y = hr
    draw(cv, poly([(x - 60, y - 150), (x + 60, y - 150), (x + 78, y + 10), (x - 78, y + 10)]), (225, 245, 255), w=6)
    draw(cv, poly([(x - 52, y - 142), (x + 52, y - 142), (x + 62, y - 50), (x - 62, y - 50)]), (255, 232, 90), w=5)
    cv.drawPath(poly([(x - 30, y - 125), (x - 34, y - 75)], close=False), strokep(WHITE, 10))


def puddle(cv, t):
    k = 1 + 0.02 * math.sin(t * 4)
    draw(cv, ell(0, 0, 270 * k, 62), (130, 205, 250), w=7)
    cv.drawOval(skia.Rect(-150, -30, 10, 2), fillp(WHITE, 170))
    draw(cv, ell(60, -36, 92, 48), SNOW, w=6)                       # what's left of him
    cv.drawCircle(36, -48, 11, fillp(INK))
    cv.drawCircle(86, -48, 11, fillp(INK))
    cv.save(); cv.translate(-190, -6); cv.rotate(24)
    draw(cv, poly([(-18, -70), (18, -70), (30, 40), (0, 70), (-30, 40)]), (60, 90, 200), w=6)
    cv.restore()
    draw(cv, rrect(130, -34, 330, -8, 8), (50, 50, 70), w=6)
    draw(cv, rrect(168, -140, 292, -26, 8), (50, 50, 70), w=6)
    cv.drawRect(skia.Rect(172, -62, 288, -38), fillp(RED))


def mini_steve(cv, t):
    draw(cv, ell(0, -55, 78, 58), SNOW, w=6)
    draw(cv, ell(0, -140, 58, 52), SNOW, w=6)
    for sd in (-1, 1):
        cv.drawCircle(sd * 22, -152, 9, fillp(INK))
    cv.drawPath(poly([(-20, -118), (0, -112), (20, -118)], close=False), strokep(INK, 6))
    draw(cv, poly([(-9, -94), (9, -94), (17, -40), (0, -24), (-17, -40)]), (60, 90, 200), w=4)


def mini_in_hands(cv, hr, hl, t):
    cv.save()
    cv.translate((hr[0] + hl[0]) / 2, hr[1] + 10)
    mini_steve(cv, t)
    cv.restore()


def fridge(open_t, steve_t=None, close_t=1e9, lit=True):
    """Freezer on top. Origin bottom-left, 430 x 980. The freezer door swings open at open_t."""
    def f(cv, t):
        k = smooth(min(1, max(0, (t - open_t) / 0.25))) * (1 - smooth(min(1, max(0, (t - close_t) / 0.2))))
        draw(cv, rrect(0, -980, 430, 0, 22), (205, 228, 232), w=9)
        draw(cv, rrect(22, -600, 408, -24, 14), (222, 240, 242), w=6)
        draw(cv, rrect(40, -560, 58, -400, 8), (150, 165, 180), w=4)
        draw(cv, rrect(110, -470, 250, -360, 4), WHITE, w=4)                       # kid drawing
        text(cv, "STEVE", 180, -385, 30, (60, 90, 200), path=COMIC)
        cv.drawPath(ell(180, -425, 18, 18), strokep((60, 90, 200), 5))
        if k > 0.01:
            draw(cv, rrect(22, -956, 408, -625, 10), (170, 215, 250), w=6)
            glow(cv, 215, -790, 170, WHITE, int(190 * k))
            for i in range(8):
                cv.drawPath(poly([(40 + i * 46, -950), (70 + i * 46, -950), (55 + i * 46, -905 + 12 * (i % 3))]), fillp(WHITE))
            if steve_t is not None and t >= steve_t:
                cv.save(); cv.translate(215, -632); cv.scale(1.35, 1.35)
                mini_steve(cv, t)
                cv.restore()
        w = 386 * (1 - k)
        if w > 20:
            draw(cv, rrect(22, -956, 22 + w, -625, 14), (222, 240, 242), w=6)
            draw(cv, rrect(40, -760, 58, -650, 8), (150, 165, 180), w=4)
        else:
            draw(cv, poly([(22, -956), (-110, -1000), (-110, -590), (22, -625)]), (222, 240, 242), w=6)
        if k > 0.3:                                                                  # cold mist
            for i in range(5):
                u = (t * 0.6 + i / 5) % 1
                cv.drawCircle(60 + i * 75, -620 + u * 190, 34 + 34 * u, fillp(WHITE, int(110 * (1 - u)), blur=12))
    return f


def plaque(cv, t):
    draw(cv, rrect(-300, -150, 300, 150, 14), (150, 95, 55), w=9)
    draw(cv, rrect(-268, -118, 268, 118, 8), (255, 215, 90), w=6)
    text(cv, "EMPLOYEE OF THE MONTH", 0, -66, 50, INK)
    n = min(264, int(max(0, t - 1.55) * 330) + 1)
    text(cv, f"x {n}", 0, 36, 124, RED, stroke=10)



NEAR = Snow(90, seed=3, near=True)
WARM = (255, 190, 110, 16)                                      # storybook memory grade
CAM0 = (520, 1230, 1.14)


def chase(runner, rider=None, seed=0):
    """Frame-1 shot and the loop: someone runs at us with a giant snowball right behind."""
    b = Prop(snowball, x=760, y=1250, s=1.0)
    b.x.k = [(0.0, 770), (3.2, 660)]
    b.y.k = [(0.0, 1265), (3.2, 1330)]
    b.rot.k = [(0.0, 0), (3.2, -620)]
    runner.z = 3
    runner.x.k = [(0.0, 330), (3.2, 290)]
    runner.y.k = [(0.0, 1700), (3.2, 1740)]
    return [b, runner] + ([rider] if rider else [])


def scene0():
    k = Kid(KIDSTYLE, s=0.6)
    k.pose = Steps("panic")                                     # arms already up on frame 1
    k.at(0.0, pose="panic", expr="shock", walk=3)
    return Scene(2.5, bg=SNOWDAY, actors=chase(k), fg=[NEAR], grade=WARM, vig=70,
                 cam=Cam(CAM0, (500, 1260, 1.2), shake=(0.0, 1.2, 9)),
                 items=[dict(XS("AGE 7. HE HIRED A SNOWMAN.", WHITE, 100, 0.0, (465, 400), ang=-3, wob=2, maxw=820), pop=False)])


def scene1():
    s = Prop(snowman(nose_from=1.25), x=650, y=1660, s=0.86)
    k = Kid(KIDSTYLE, x=250, y=1700, s=0.5, seed=1.0)
    k.at(0.0, pose="present", expr="smug", talk=1.0).at(1.25, pose="point", expr="joy")
    return Scene(2.7, bg=SNOWDAY, actors=[s, k], fg=[NEAR], grade=WARM, vig=70,
                 cam=Cam((520, 1190, 1.06), (540, 1180, 1.14), shake=(1.3, 1.5, 12)),
                 items=[XS("EMPLOYEE #1: STEVE.", WHITE, 92, 0.05, (465, 380), ang=-3, wob=2, maxw=820),
                        CS(["salary: 1 carrot."], 1.3, 560, 52, bg=YELLOW)])


def scene2():
    s = Prop(snowman(), x=800, y=1610, s=0.66)
    k = Kid(KIDSTYLE, x=440, y=1600, s=0.5, seed=2.0)
    k.at(0.0, pose="hold", expr="joy", talk=1.1).at(1.3, expr="smug")
    k.prop.set(0.0, lemon_brick)
    st = Prop(stand_front, x=520, y=1760, s=1.0)
    st.z = 3
    mom = Human(YOUNGMOM, x=-160, y=1740, s=0.58, seed=2.4)
    mom.z = 4
    mom.at(1.15, x=130, move=0.5, walk=0.5).at(1.6, pose="point", expr="smile", talk=0.9)
    return Scene(2.8, bg=SNOWDAY, actors=[s, k, st, mom], fg=[NEAR], grade=WARM, vig=70,
                 cam=Cam((540, 1210, 1.04), (510, 1220, 1.1)),
                 items=[dict(XS("LEMONADE. AT -10°.", WHITE, 92, 0.0, (465, 370), ang=-3, wob=2, maxw=820), until=1.5),
                        dict(CS(["it doesn't pour."], 0.6, 530, 50, bg=YELLOW), until=1.5),
                        BS(["I'll take 12", "bricks, honey."], 1.6, (400, 440), 52, tail="left")])


def scene3():
    s = Prop(snowman(nose_until=1.0), x=560, y=1660, s=0.95)
    p = Pigeon(x=-150, y=900, s=0.62, seed=3.0)
    p.z = 4
    p.x.k = [(0.0, -150), (0.95, 450), (1.15, 470), (2.3, 1250)]
    p.y.k = [(0.0, 800), (0.95, 1230), (1.15, 1200), (2.3, 640)]
    p.flap.append((0.0, 2.6))
    c = Prop(carrot, x=560, y=1140, s=0.95)
    c.z = 5
    c.at(0.0, hide=1.0)
    c.x.k = [(1.0, 560), (1.15, 560), (2.3, 1340)]
    c.y.k = [(1.0, 1136), (1.15, 1120), (2.3, 560)]
    k = Kid(KIDSTYLE, x=190, y=1780, s=0.46, seed=3.2)
    k.z = 3
    k.at(0.0, expr="smile").at(1.0, pose="panic", expr="shock", talk=1.0)
    return Scene(2.5, bg=SNOWDAY, actors=[s, k, p, c], fg=[NEAR], grade=WARM, vig=70,
                 cam=Cam((540, 1180, 1.05), (560, 1150, 1.12)),
                 items=[dict(CS(["Steve never complained."], 0.0, 380, 52, bg=WHITE), until=1.0),
                        XS("THE PIGEON TOOK HIS SALARY.", WHITE, 92, 1.0, (465, 400), ang=-3, wob=2, maxw=820)])


def scene4():
    pd = Prop(puddle, x=600, y=1700, s=1.05)
    k = Kid(KIDSTYLE, x=250, y=1640, s=0.56, seed=4.0)
    k.at(0.0, pose="idle", expr="shock").at(0.7, pose="beg", expr="sad", talk=0.9)
    k.look.set(0.0, (0.7, 0.8), 0.1)
    return Scene(2.6, bg=SPRING, actors=[pd, k], grade=WARM, vig=60,
                 cam=Cam((540, 1180, 1.0), (500, 1260, 1.16)),
                 items=[XS("MARCH.", YELLOW, 120, 0.0, (330, 330), ang=-4, wob=2),
                        XS("STEVE QUIT.", WHITE, 110, 0.8, (440, 520), ang=-2, wob=2, maxw=800)])


def scene5():
    fr = Prop(fridge(0.45, steve_t=1.35, close_t=2.35), x=500, y=1640, s=1.0)
    mom = Human(YOUNGMOM, x=110, y=1720, s=0.72, seed=5.0)
    mom.z = 3
    mom.at(0.0, x=300, move=0.6, walk=0.6, pose="hold", expr="sad").at(1.2, pose="point", expr="smile")
    mom.prop.set(0.0, mini_in_hands)
    mom.prop.set(1.35, None)
    return Scene(2.8, bg=KNIGHT, actors=[fr, mom], vig=130, grade=(40, 50, 130, 34),
                 cam=Cam((540, 1150, 1.02), (580, 1080, 1.14)),
                 items=[CS(["that night, Mom saved", "what was left of him."], 0.2, 330, 50, bg=WHITE)])


def scene6():
    fr = Prop(fridge(0.5, steve_t=0.5), x=500, y=1640, s=1.0)
    k = Human(KENJI, x=270, y=1730, s=0.64, seed=6.0)
    k.z = 3
    k.at(0.0, pose="point", expr="neutral").at(0.6, pose="panic", expr="shock", talk=0.8).at(1.6, pose="beg", expr="sad")
    k.look.set(0.5, (0.8, -0.5), 0.2)
    return Scene(2.3, bg=KTODAY, actors=[fr, k], vig=80,
                 cam=Cam((540, 1150, 1.02), (560, 1100, 1.16), shake=(0.55, 0.85, 12)),
                 items=[dict(XS("22 YEARS LATER:", WHITE, 92, 0.0, (465, 360), ang=-3, wob=2), until=0.7),
                        BS(["STEVE?!"], 0.7, (330, 420), 84, tail="left")])


def scene7():
    mom = Human(MOM, x=690, y=1850, s=0.88, flip=True, seed=7.0)
    mom.at(0.0, pose="hold", expr="smile", talk=1.3).at(1.5, expr="joy")
    mom.prop.set(0.0, mini_in_hands)
    k = Human(KENJI, x=230, y=1850, s=0.74, seed=7.4)
    k.at(0.0, pose="beg", expr="sad").at(1.5, pose="cheer", expr="joy")
    pl = Prop(plaque, x=465, y=430, s=1.1)
    pl.at(0.0, hide=1.5)
    pl.y.k = [(1.5, 60), (1.75, 640)]
    pl.z = 6
    return Scene(2.9, bg=KTODAY, actors=[mom, k, pl], vig=80,
                 cam=Cam((500, 1120, 1.0), (490, 1130, 1.05), shake=(1.72, 1.95, 12)),
                 items=[dict(BS(["22 years.", "Never missed a day."], 0.1, (440, 420), 56, tail="right"), until=1.5)])


def scene8():
    k = Human(KENJI, s=0.6, seed=8.0)
    k.pose = Steps("panic")
    k.at(0.0, pose="panic", expr="joy", walk=4).at(1.0, expr="shock")
    m = Cat(x=740, y=985, s=0.4, hat="santa", flip=True, seed=8.2)
    m.z = 2
    m.x.k = [(0.0, 770), (3.2, 660)]
    m.y.k = [(0.0, 985), (3.2, 1050)]
    m.at(0.0, expr="smug", walk=4)
    return Scene(3.2, bg=SNOWDAY, actors=chase(k, m), fg=[NEAR], grade=WARM, vig=70,
                 cam=Cam((500, 1260, 1.2), CAM0, shake=(0.0, 1.0, 8)),
                 items=[dict(XS("HE'S HIRING AGAIN.", WHITE, 92, 0.0, (465, 290), ang=-3, wob=2, maxw=820), until=1.1),
                        XS("NAME THE NEW SNOWMAN.", YELLOW, 92, 1.1, (465, 290), ang=-3, wob=2, maxw=820),
                        CS(["best one gets hired. comment!"], 1.5, 1500, 46, bg=WHITE)])


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6(), scene7(), scene8()]


def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("deck_the_halls", 0.0, st[3], style="jolly", bpm=160)
    m.cue("carol_of_the_bells", st[3], st[4], style="sneaky", bpm=176)
    m.cue("joy_to_the_world", st[4], st[5], style="musicbox", bpm=84, minor=True)
    m.cue("silent_night", st[5], st[6] + 0.5, style="musicbox", bpm=96)
    m.cue("joy_to_the_world", st[6] + 0.5, st[8], style="triumph", bpm=132)
    m.cue("deck_the_halls", st[8], end, style="jolly", bpm=160)
    m.sfx("whoosh", 0.05, 0.5)
    m.sfx("pop", st[1] + 1.3, 0.9)
    m.sting(st[1] + 1.35, "ding", 0.6)
    m.sfx("thud", st[2] + 0.6, 0.7)
    m.sting(st[2] + 1.6, "ding", 0.5)
    m.sfx("pop", st[3] + 1.0, 1.0)
    m.sting(st[4] + 0.8, "sad", 0.7)
    m.sting(st[5] + 1.35, "chime", 0.6)
    m.sfx("thud", st[5] + 2.5, 0.5)
    m.sting(st[6] + 0.6, "chime", 0.7)
    m.sfx("thud", st[7] + 1.72, 0.8)
    m.sting(st[7] + 1.75, "fanfare", 0.7)
    m.sting(st[8] + 1.1, "question", 0.5)
    m.bed("wind", 0.0, st[4], 0.25)
    for t in st[1:]:
        m.sfx("whoosh", t - 0.12, 0.3)
    m.save(path, fade=0.1)


if __name__ == "__main__":
    run("ep45", scenes, score, check="--check" in sys.argv)
