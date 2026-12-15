import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music

# Part 46: the new snowman's first day. FORMAT: You decide.
# Hook: Kenji fans a melting snowman at an office desk: "HIS NEW HIRE IS MELTING."
# CHAD works in cold calls. The cat wants the office at 95 degrees; Kenji sets it to -10 and freezes instead.
# HR (the pigeon): one of them has to go. A) 95: lose Chad, B) -10: lose Kenji. Mochi's paw is on the dial.
# Sets: startup office (cream/teal; turns orange-hot or ice-blue), thermostat wall, HR office.

YELLOW = (255, 225, 40)
RED = (230, 50, 60)
CARROT = (255, 140, 40)
SNOW = (248, 251, 255)
SNOW_SH = (205, 220, 242)
TEAL = (38, 150, 150)
HOT = (255, 120, 30, 46)
ICE = (60, 140, 255, 52)
HOTC, ICEC = (255, 130, 50), (120, 200, 255)


# ---------------------------------------------------------------- sets
def window(cv, t, x0, y0, x1, y1, snow=Snow(150, seed=6)):
    draw(cv, rrect(x0 - 18, y0 - 18, x1 + 18, y1 + 18, 8), (90, 105, 120), w=7)
    cv.save()
    cv.clipPath(rrect(x0, y0, x1, y1, 4), doAntiAlias=True)
    sky(cv, (150, 190, 225), (225, 235, 245), y0, y1)
    r = random.Random(11)
    x = x0 - 20
    while x < x1:
        w, h = r.uniform(70, 120), r.uniform(120, 330)
        cv.drawRect(skia.Rect(x, y1 - h, x + w, y1), fillp((120, 150, 185)))
        cv.drawOval(skia.Rect(x - 4, y1 - h - 12, x + w + 4, y1 - h + 12), fillp(WHITE))
        x += w + 8
    snow(cv, t)
    cv.restore()
    cv.drawPath(poly([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], close=False), strokep((90, 105, 120), 12))


def office(cv, t):
    sky(cv, (250, 236, 205), (240, 215, 175), 0, 1350)
    cv.drawRect(skia.Rect(-600, 1030, W + 600, 1350), fillp(TEAL))
    cv.drawRect(skia.Rect(-600, 1018, W + 600, 1036), fillp((24, 105, 110)))
    ground(cv, 1350, (120, 110, 150), (80, 70, 110))
    for k in range(-4, 12):
        cv.drawPath(poly([(k * 150 - 60, 1350), (k * 260 - 450, H + 200)], close=False), strokep((105, 95, 135), 5))
    window(cv, t, 560, 560, 960, 960)
    string_lights(cv, t, [(-60, 470), (500, 530), (W + 60, 470)], sag=40, n_per=9, seed=1)
    # motivational poster
    draw(cv, rrect(90, 620, 350, 960, 6), (45, 50, 90), w=8)
    cv.drawPath(poly([(130, 900), (190, 840), (230, 865), (310, 760)], close=False), strokep((90, 230, 130), 12))
    xmas_tree(cv, t, 30, 1400, 0.75)


def thermo_wall(cv, t):
    sky(cv, (45, 165, 160), (25, 110, 120), 0, 1600)
    for i in range(-2, 14):
        cv.drawRect(skia.Rect(i * 120, -300, i * 120 + 56, 1600), fillp(WHITE, 16))
    string_lights(cv, t, [(-60, 200), (500, 260), (W + 60, 200)], sag=40, n_per=9, seed=3)
    ground(cv, 1600, (70, 60, 100), (50, 40, 80))


def hr_room(cv, t):
    sky(cv, (150, 120, 190), (105, 80, 150), 0, 1500)
    window(cv, t, 80, 520, 420, 900)
    draw(cv, rrect(540, 500, 900, 740, 8), (250, 245, 230), w=8)
    text(cv, "HR", 720, 585, 130, RED)
    text(cv, "(human? resources)", 720, 690, 40, INK)
    string_lights(cv, t, [(-60, 420), (540, 480), (W + 60, 420)], sag=30, n_per=9, seed=2)
    ground(cv, 1500, (90, 70, 120), (60, 45, 90))


def split_bg(cv, t):
    cv.save()
    cv.clipRect(skia.Rect(-600, -600, 540, H + 600))
    sky(cv, (255, 170, 70), (225, 70, 40))
    for i in range(7):                                       # heat waves
        y = 420 + i * 190 - (t * 120) % 190
        p = skia.Path()
        p.moveTo(-40, y)
        for k in range(9):
            p.quadTo(-40 + k * 80 + 40, y + (30 if k % 2 else -30), 40 + k * 80, y)
        cv.drawPath(p, strokep((255, 215, 120), 12, 110))
    cv.restore()
    cv.save()
    cv.clipRect(skia.Rect(540, -600, W + 600, H + 600))
    sky(cv, (70, 130, 230), (170, 220, 255))
    for i in range(9):
        cv.drawPath(poly([(540 + i * 70, 0), (600 + i * 70, 0), (570 + i * 70, 120 + 70 * (i % 3))]), fillp(WHITE, 200))
    Snow(230, seed=9, wind=-160)(cv, t)
    cv.restore()
    cv.drawRect(skia.Rect(-600, 1560, 540, H + 600), fillp((150, 45, 35)))
    cv.drawRect(skia.Rect(540, 1560, W + 600, H + 600), fillp((225, 240, 255)))
    cv.drawRect(skia.Rect(532, -600, 548, H + 600), fillp(WHITE))


# ---------------------------------------------------------------- props
def chad(melt=lambda t: 0.0, phone=False, mood="sad"):
    """Snowman with a headset, red tie and name badge. Origin at the base; melt 0..1 squashes and drips."""
    def f(cv, t):
        m = melt(t)
        if m > 0.02:
            draw(cv, ell(0, 4, 190 + 190 * m, 26 + 34 * m), (130, 205, 250), w=6)
        shake = 3 * math.sin(t * 2.4)
        sy, sx = 1 - 0.36 * m, 1 + 0.16 * m
        cv.save()
        cv.scale(sx, sy)
        for sd in (-1, 1):
            hx, hy = sd * 285, -430 + 22 * math.sin(t * 3 + sd) + 170 * m
            if phone and sd == 1:
                hx, hy = 175, -540 + 6 * math.sin(t * 9)
            a = (sd * 120, -350)
            cv.drawPath(poly([a, (sd * 250, -380 + 90 * m) if phone and sd == 1 else a, (hx, hy)], close=False), strokep(INK, 24))
            cv.drawPath(poly([a, (sd * 250, -380 + 90 * m) if phone and sd == 1 else a, (hx, hy)], close=False), strokep((130, 85, 55), 13))
            if phone and sd == 1:
                cv.save(); cv.translate(hx - 12, hy); cv.rotate(8)
                draw(cv, rrect(-24, -80, 24, 80, 16), RED, w=6)
                draw(cv, rrect(-46, -86, 14, -42, 14), RED, w=6)
                draw(cv, rrect(-46, 42, 14, 86, 14), RED, w=6)
                cv.restore()
        draw(cv, ell(0, -150, 205, 160), SNOW, w=8)
        cv.drawPath(ell(90, -130, 80, 110), fillp(SNOW_SH, 130))
        draw(cv, ell(shake, -365, 152, 130), SNOW, w=8)
        hx = shake * 2 + 34 * m
        cv.save(); cv.translate(hx, -560); cv.rotate(9 * m)
        draw(cv, ell(0, 0, 138, 126), SNOW, w=8)
        arc = skia.Path(); arc.addArc(skia.Rect(-146, -150, 146, 120), 190, 160)
        cv.drawPath(arc, strokep(INK, 26)); cv.drawPath(arc, strokep((70, 75, 95), 14))
        for sd in (-1, 1):
            draw(cv, rrect(sd * 140 - 26, -40, sd * 140 + 26, 40, 16), (70, 75, 95), w=6)
        mic = skia.Path(); mic.moveTo(-140, 34); mic.quadTo(-130, 100, -66, 84)
        cv.drawPath(mic, strokep(INK, 10)); draw(cv, ell(-60, 82, 14, 11), (70, 75, 95), w=4)
        for sd in (-1, 1):
            drop = 10 * m * (1 if sd > 0 else 2.2)
            cv.drawCircle(sd * 50, -28 + drop, 20, fillp(INK))
            cv.drawCircle(sd * 50 - 6, -35 + drop, 6, fillp(WHITE))
            bw, by = (-16, -66) if mood == "sad" else (0, -74)
            cv.drawPath(poly([(sd * 28, by + bw + drop), (sd * 76, by + drop)], close=False), strokep(INK, 9))
        for i in range(5):
            u = (i - 2) / 2
            cv.drawCircle(u * 54, 62 + (18 * u * u if mood == "sad" else -22 * u * u + 14), 8, fillp(INK))
        cv.save(); cv.translate(0, 10); cv.rotate(30 * m)
        draw(cv, poly([(-4, -20), (112, 6), (-4, 22)]), CARROT, w=6)
        cv.restore()
        cv.restore()
        draw(cv, poly([(shake - 18, -450), (shake + 18, -450), (shake + 34, -300), (shake, -262), (shake - 34, -300)]), RED, w=6)
        draw(cv, rrect(46, -402, 146, -340, 8), WHITE, w=5)
        text(cv, "CHAD", 96, -370, 38, INK)
        cv.restore()
        if m > 0.02:                                             # sweat / drips
            for i in range(9):
                u = (t * 1.5 + i * 0.37) % 1
                x = (-150 + i * 37) * sx
                y = -600 * sy + (i % 3) * 120 + u * (470 - (i % 3) * 120) * sy
                draw(cv, blob([(x, y - 20), (x + 11, y + 6), (x, y + 16), (x - 11, y + 6)]), (120, 200, 250), w=4, a=int(255 * (1 - u * .5)))
    return f


def desk(cv, t):
    draw(cv, rrect(-330, -250, 330, 0, 8), (215, 160, 105), w=8)
    draw(cv, rrect(150, -220, 305, -125, 6), (195, 138, 85), w=5)
    draw(cv, rrect(150, -110, 305, -18, 6), (195, 138, 85), w=5)
    draw(cv, rrect(-360, -290, 360, -240, 8), (240, 195, 140), w=8)
    text(cv, "KENJI CORP", -95, -125, 62, WHITE, stroke=10)
    draw(cv, rrect(-300, -440, -90, -296, 10), (70, 80, 110), w=7)        # laptop back
    draw(cv, ell(-195, -368, 20, 20), YELLOW, w=4)
    draw(cv, rrect(205, -380, 270, -292, 10), WHITE, w=6)                   # mug


def fan_paper(cv, hr, hl, t):
    """He fans with a big folder."""
    cv.save()
    cv.translate(*hr)
    cv.rotate(28 * math.sin(t * 26))
    draw(cv, poly([(-20, 20), (20, 20), (110, -190), (-60, -210)]), (255, 215, 90), w=6)
    cv.drawPath(poly([(-20, -160), (70, -150)], close=False), strokep((200, 150, 40), 8))
    cv.restore()


def thermostat(temp):
    """Round wall thermostat; origin at its centre."""
    def f(cv, t):
        v = temp(t)
        k = (v + 10) / 105
        col = lerp(ICEC, HOTC, max(0, min(1, k)))
        glow(cv, 0, 0, 290, col, 120)
        draw(cv, ell(0, 0, 250, 250), (245, 245, 250), w=10)
        arc = skia.Path(); arc.addArc(skia.Rect(-212, -212, 212, 212), 135, 270)
        cv.drawPath(arc, strokep((205, 210, 220), 30))
        arc = skia.Path(); arc.addArc(skia.Rect(-212, -212, 212, 212), 135, max(2, 270 * k))
        cv.drawPath(arc, strokep(col, 30))
        draw(cv, ell(0, 0, 165, 165), (35, 40, 60), w=8)
        text(cv, f"{int(round(v))}°", 8, 0, 150, col)
        a = math.radians(135 + 270 * k)
        draw(cv, ell(212 * math.cos(a), 212 * math.sin(a), 34, 34), WHITE, w=8)
    return f


def knob(temp, cx, cy, s=1.0):
    def at(t):
        a = math.radians(135 + 270 * (temp(t) + 10) / 105)
        return cx + 212 * s * math.cos(a), cy + 212 * s * math.sin(a)
    return at


def paw(src, dst, w=62):
    """Mochi's arm reaching for the dial (world coords)."""
    def f(cv, t):
        x, y = dst(t)
        tube(cv, src, ((src[0] + x) / 2 + 30, max(src[1], y) + 10), (x, y), w, (250, 238, 218))
        draw(cv, ell(x, y, w * .72, w * .62), WHITE, w=7)
        for d in (-14, 14):
            cv.drawPath(poly([(x + d, y - 20), (x + d, y - 2)], close=False), strokep(INK, 5))
    return f


def cabinet(cv, t):
    draw(cv, rrect(-230, 0, 230, 700, 8), (150, 160, 180), w=9)
    for i in range(3):
        draw(cv, rrect(-200, 30 + i * 180, 200, 190 + i * 180, 8), (172, 182, 200), w=6)
        draw(cv, rrect(-50, 90 + i * 180, 50, 112 + i * 180, 8), (110, 118, 138), w=4)


def ice_block(t_from=0.0):
    def f(cv, t):
        if t < t_from:
            return
        k = ease_out_back(min(1, (t - t_from) / 0.25))
        p = blob([(-215 * k, 10), (-235 * k, -380 * k), (-200 * k, -790 * k), (0, -870 * k), (205 * k, -780 * k), (235 * k, -380 * k), (215 * k, 10)])
        cv.drawPath(p, fillp((150, 215, 255), 120))
        cv.drawPath(p, strokep((235, 250, 255), 14, 230))
        cv.drawPath(p, strokep((60, 110, 180), 5))
        cv.drawPath(poly([(-150 * k, -640 * k), (-110 * k, -740 * k)], close=False), strokep(WHITE, 18, 220))
        cv.drawPath(poly([(-155 * k, -540 * k), (-150 * k, -570 * k)], close=False), strokep(WHITE, 18, 220))
    return f


def hr_desk(cv, t):
    draw(cv, rrect(-420, -40, 420, 420, 8), (130, 80, 60), w=9)
    draw(cv, rrect(-460, -80, 460, -30, 8), (165, 105, 78), w=8)
    draw(cv, rrect(-190, 70, 190, 190, 6), (255, 215, 90), w=7)
    text(cv, "THE PIGEON, HR", 0, 130, 58, INK)


def stapler_tie(cv, t):
    draw(cv, poly([(-20, 0), (20, 0), (32, 110), (0, 150), (-32, 110)]), RED, w=6)


def frost(cv, t):
    for i in range(12):
        x = i * 100 - 20
        cv.drawPath(poly([(x, -5), (x + 84, -5), (x + 42, 90 + 60 * (i * 7 % 5) / 4)]), fillp(WHITE, 225))
    for sd, xx in ((0, -20), (1, W + 20)):
        for i in range(7):
            cv.drawCircle(xx, 250 * i + 120, 95, fillp(WHITE, 110, blur=30))


def breath(x, y):
    def f(cv, t):
        for i in range(3):
            u = (t * 0.8 + i / 3) % 1
            cv.drawCircle(x + 70 * u, y - 40 * u, 16 + 30 * u, fillp(WHITE, int(170 * (1 - u)), blur=8))
    return f


NEAR_ICE = Snow(150, seed=3, near=True, wind=-260)
CAM0 = (520, 1200, 1.16)


# ---------------------------------------------------------------- scenes
def melting_cast(m0, m1, dur, expr="panic"):
    c = Prop(chad(lambda t: lerp(m0, m1, t / dur)), x=690, y=1610, s=1.0)
    d = Prop(desk, x=640, y=1780, s=1.0, z=2)
    k = Human(KENJI, x=235, y=1770, s=0.68, seed=0.4)
    k.pose = Steps("point")
    k.z = 3
    k.at(0.0, pose="point", expr="shock", talk=dur)
    k.look.k = [(0.0, (0.9, -0.2))]
    k.prop = Steps(fan_paper)
    return [c, d, k]


def scene0():
    return Scene(2.4, bg=office, actors=melting_cast(0.45, 0.75, 2.4), grade=HOT, vig=80,
                 cam=Cam(CAM0, (540, 1220, 1.24), shake=(0.0, 1.0, 7)),
                 items=[dict(XS("HIS NEW HIRE IS MELTING.", WHITE, 100, 0.0, (465, 400), ang=-3, wob=2, maxw=820), pop=False)])


def scene1():
    c = Prop(chad(lambda t: 0.0, phone=True, mood="happy"), x=610, y=1640, s=1.0)
    d = Prop(desk, x=560, y=1790, s=1.0, z=2)
    k = Human(KENJI, x=-120, y=1800, s=0.6, seed=1.0)
    k.z = 3
    k.at(0.0, x=185, move=0.4, walk=0.4, pose="present", expr="smug").at(1.4, pose="cheer", expr="joy")
    return Scene(2.8, bg=office, actors=[c, d, k], vig=80,
                 cam=Cam((540, 1180, 1.04), (560, 1150, 1.14)),
                 items=[XS("9 AM. MEET CHAD.", WHITE, 92, 0.05, (465, 340), ang=-3, wob=2, maxw=820),
                        CS(["his job: COLD CALLS."], 1.1, 500, 54, bg=YELLOW)])


def scene2():
    temp = Track(65.0)
    temp.k = [(0.0, 65.0), (0.9, 65.0), (2.0, 95.0)]
    th = Prop(thermostat(temp), x=650, y=830, s=1.0)
    cb = Prop(cabinet, x=300, y=1390, s=1.0)
    m = Cat(x=300, y=1400, s=0.95, hat="santa", seed=2.0)
    m.at(0.0, expr="stare").at(1.9, expr="smug")
    m.look.k = [(0.0, (0.7, -0.5)), (1.8, (0.7, -0.3)), (2.1, (0.0, 0.0))]
    pw = Prop(paw((400, 1260), knob(temp, 650, 830)), x=0, y=0, s=1.0, z=3)
    return Scene(3.0, bg=thermo_wall, actors=[th, cb, m, pw], vig=100,
                 cam=Cam((500, 1010, 1.02), (520, 1000, 1.1), shake=(2.0, 2.3, 10)),
                 items=[dict(CS(["9:01 AM. the cat is chilly."], 0.0, 400, 52, bg=WHITE), until=1.5),
                        XS("95°. PERFECT.", YELLOW, 110, 2.0, (465, 400), ang=-3, wob=2, maxw=820)])


def scene3():
    temp = Track(95.0)
    temp.k = [(0.0, 95.0), (0.3, 95.0), (1.1, -10.0)]
    th = Prop(thermostat(temp), x=650, y=830, s=1.0)
    k = Human(KENJI, x=270, y=1800, s=1.0, seed=3.0)
    k.z = 2
    k.at(0.0, pose="point", expr="angry", talk=1.2)
    k.look.k = [(0.0, (0.9, -0.5))]
    return Scene(1.8, bg=thermo_wall, actors=[th, k], vig=100,
                 cam=Cam((520, 1040, 1.06), (560, 980, 1.16), shake=(0.3, 1.2, 12)),
                 items=[BS(["-10! FOR CHAD!"], 0.1, (400, 420), 68, tail="left")])


def scene4():
    c = Prop(chad(lambda t: 0.0, mood="happy"), x=700, y=1640, s=0.95)
    d = Prop(desk, x=690, y=1790, s=0.9, z=2)
    k = Human(KENJI, x=245, y=1790, s=0.72, seed=4.0)
    k.z = 3
    k.at(0.0, pose="cold", expr="worried", talk=0.9).at(1.35, expr="shock")
    ib = Prop(ice_block(1.35), x=245, y=1790, s=0.82, z=4)
    return Scene(2.8, bg=office, actors=[c, d, k, ib], fg=[NEAR_ICE, frost], grade=ICE, vig=90,
                 cam=Cam((540, 1180, 1.04), (470, 1230, 1.16), shake=(1.35, 1.6, 14)),
                 items=[dict(CS(["Chad: thriving."], 0.0, 430, 56, bg=WHITE), until=1.35),
                        XS("KENJI: FROZEN.", ICEC, 110, 1.35, (465, 430), ang=-3, wob=2, maxw=820)])


def scene5():
    p = Pigeon(x=470, y=1440, s=1.75, seed=5.0)
    p.at(0.0, expr="angry")
    tie = Prop(stapler_tie, x=575, y=1185, s=0.9, z=2)
    d = Prop(hr_desk, x=480, y=1500, s=1.0, z=3)
    return Scene(2.9, bg=hr_room, actors=[p, tie, d], vig=110,
                 cam=Cam((500, 1080, 1.04), (520, 1060, 1.18)),
                 items=[BS(["coo."], 0.1, (330, 350), 84, tail="right"),
                        CS(['[translated: "one of them', 'has to GO."]'], 0.9, 695, 50, bg=YELLOW)])


def scene6():
    temp = Track(42.0)
    temp.k = [(0.0, 42.0), (0.6, 88.0), (1.5, -4.0), (2.4, 88.0), (3.2, 42.0)]
    c = Prop(chad(lambda t: 0.6 + 0.1 * math.sin(t * 3)), x=255, y=1500, s=0.78)
    k = Human(KENJI, x=815, y=1500, s=0.7, seed=6.0)
    k.at(0.0, pose="cold", expr="shock")
    ib = Prop(ice_block(-1), x=815, y=1500, s=0.8, z=1)
    th = Prop(thermostat(temp), x=540, y=1420, s=0.62, z=3)
    m = Cat(x=540, y=1960, s=0.72, hat="santa", seed=6.4)
    m.z = 4
    m.at(0.0, expr="smug")
    pw = Prop(paw((640, 1800), knob(temp, 540, 1420, 0.62), w=44), x=0, y=0, z=5)
    return Scene(3.4, bg=split_bg, actors=[c, k, ib, th, m, pw], vig=70,
                 cam=Cam((540, 960, 1.0), (540, 975, 1.03)),
                 items=[XS("YOU DECIDE.", WHITE, 130, 0.0, (465, 250), ang=-2, wob=2, maxw=820),
                        CS(["A) 95°", "bye, CHAD"], 0.5, 530, 58, bg=YELLOW, x=240),
                        CS(["B) -10°", "bye, KENJI"], 1.2, 530, 52, bg=(170, 225, 255), x=715)])


def scene7():
    return Scene(3.0, bg=office, actors=melting_cast(0.2, 0.45, 3.0), grade=HOT, vig=80,
                 cam=Cam((540, 1220, 1.24), CAM0, shake=(0.0, 0.8, 7)),
                 items=[XS("HURRY. HE'S DRIPPING.", WHITE, 92, 0.0, (465, 320), ang=-3, wob=2, maxw=820),
                        CS(["A or B? comment below.", "the winner keeps the job."], 0.6, 520, 50, bg=YELLOW)])


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6(), scene7()]


def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("jingle_bells", 0.0, st[2], style="jolly", bpm=188)
    m.cue("carol_of_the_bells", st[2], st[3], style="sneaky", bpm=164)
    m.cue("god_rest_ye", st[3], st[5], style="tension", bpm=172)
    m.cue("joy_to_the_world", st[5], st[6], style="sneaky", bpm=104, minor=True)
    m.cue("carol_of_the_bells", st[6], st[7], style="tension", bpm=180)
    m.cue("jingle_bells", st[7], end, style="jolly", bpm=188)
    m.sfx("whoosh", 0.05, 0.5)
    m.sting(st[1] + 1.1, "ding", 0.6)
    m.sting(st[2] + 2.0, "ding", 0.7)
    m.sfx("pop", st[2] + 2.0, 0.8)
    m.sfx("whoosh", st[3] + 0.3, 0.8)
    m.sfx("thud", st[4] + 1.35, 1.0)
    m.sting(st[4] + 1.4, "sad", 0.7)
    m.sting(st[6] + 0.05, "question", 0.6)
    m.sfx("pop", st[6] + 0.5, 0.8)
    m.sfx("pop", st[6] + 1.2, 0.8)
    m.bed("wind", st[4], st[5], 0.5)
    for t in st[1:]:
        m.sfx("whoosh", t - 0.12, 0.3)
    m.save(path, fade=0.1)


if __name__ == "__main__":
    run("ep46", scenes, score, check="--check" in sys.argv)
