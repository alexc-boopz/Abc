import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music
from ep47 import Santa, Elf, confetti, flashes

# Part 48: the elf is on strike. FORMAT: Classic (DAY badges), with a new winner: HANA, the mall manager.
# Hook: Mochi in an elf hat on a crate with a PAY ME picket sign, Santa-Kenji panicking.
# Replacement elf (the pigeon) joins the strike in a minute; talks fail; then EVERYONE strikes; Hana sells photos of it.
# Sets: tangerine-and-plum sunrise in front of the mall, a dark green negotiation room. Loops on the picket line.

YELLOW = (255, 225, 40)
RED = (214, 40, 52)
GOLD = (255, 205, 70)
PLUM = (92, 52, 110)
NOBEARD = lambda t: None


# ---------------------------------------------------------------- sets
def dawn(cv, t):
    sky(cv, (120, 84, 170), (255, 176, 104), 0, 1400)
    glow(cv, 850, 1050, 420, (255, 225, 140), 170)
    clouds(cv, t, y=260, col=(255, 205, 190), a=110, speed=22)


def mall(cv, t):
    draw(cv, rrect(-260, 640, 1340, 1500, 10), PLUM, w=9)
    draw(cv, rrect(-290, 600, 1370, 690, 14), (245, 245, 255), w=8)            # snowy roof edge
    for i in range(16):
        cv.drawPath(ell(-260 + i * 108, 690, 60, 26 + 10 * (i % 3)), fillp((245, 245, 255)))
    for x in (-200, 60, 760, 1020):                                            # lit windows
        draw(cv, rrect(x, 800, x + 210, 1080, 8), (255, 214, 120), w=7)
        cv.drawPath(poly([(x + 105, 800), (x + 105, 1080)], close=False), strokep(INK, 6))
    draw(cv, rrect(330, 900, 700, 1500, 8), (120, 200, 210), w=9)              # glass doors
    cv.drawPath(poly([(515, 900), (515, 1500)], close=False), strokep(INK, 8))
    for x in (370, 560):
        cv.drawPath(poly([(x + 30, 1300), (x + 100, 1010)], close=False), strokep(WHITE, 14, 130))
    for k in range(8):                                                         # striped awning
        draw(cv, poly([(300 + k * 54, 830), (354 + k * 54, 830), (354 + k * 58 - 20, 930), (290 + k * 58, 930)]),
             RED if k % 2 else WHITE, w=5)
    string_lights(cv, t, [(-200, 710), (330, 760), (700, 760), (1280, 710)], sag=40, n_per=8, seed=3)
    draw(cv, rrect(340, 715, 690, 820, 14), GOLD, w=8)
    text(cv, "MALL", 515, 775, 84, INK)


def street(cv, t):
    ground(cv, 1470, (255, 240, 236), (205, 180, 220))
    r = random.Random(7)
    for _ in range(26):
        cv.drawPath(ell(r.uniform(-100, 1180), r.uniform(1530, 1950), r.uniform(30, 80), 9), fillp((215, 190, 225)))


SN, SNF = Snow(130, seed=4), Snow(150, seed=9, near=True)
BG = [(0.2, dawn), (0.75, mall), (1.0, street), (1.0, SN)]


def war_room(cv, t):
    sky(cv, (26, 66, 58), (44, 98, 82), 0, 1500)
    for x in range(-200, 1400, 200):
        draw(cv, rrect(x, 960, x + 170, 1480, 6), (84, 52, 40), w=6)
    draw(cv, rrect(-300, 910, 1400, 965, 4), (110, 70, 50), w=6)
    draw(cv, ell(850, 690, 95, 95), WHITE, w=9)
    a = t * 2.5
    cv.drawPath(poly([(850, 690), (850 + 70 * math.sin(a), 690 - 70 * math.cos(a))], close=False), strokep(INK, 9))
    cv.drawPath(poly([(850, 690), (850 + 40 * math.sin(a / 8 + 2), 690 - 40 * math.cos(a / 8 + 2))], close=False), strokep(RED, 11))
    ground(cv, 1480, (70, 50, 60), (40, 28, 40))


def lamp(cv, t):
    r = 7 * math.sin(t * 1.9)
    cv.save(); cv.translate(500, -60); cv.rotate(r)
    cv.drawPath(poly([(0, 0), (0, 720)], close=False), strokep(INK, 9))
    cv.drawPath(poly([(-90, 800), (90, 800), (560, 1700), (-560, 1700)]), fillp((255, 236, 160), 46))
    draw(cv, poly([(-50, 700), (50, 700), (130, 805), (-130, 805)]), RED, w=8)
    cv.drawPath(ell(0, 808, 60, 24), fillp((255, 245, 190)))
    cv.restore()


def table(cv, t):
    draw(cv, rrect(-620, 0, 620, 90, 14), (176, 112, 66), w=9)
    draw(cv, rrect(-560, 90, 560, 520, 4), (134, 82, 50), w=9)


# ---------------------------------------------------------------- props
def placard(lines, col=WHITE, w=300, h=180, size=82, pole=520, fg=INK, seed=0.0, amp=5):
    """Picket sign; origin at the bottom of the pole."""
    def f(cv, t):
        cv.save()
        cv.translate(0, -16 * abs(math.sin(t * 6 + seed)))
        cv.rotate(amp * math.sin(t * 6 + seed))
        draw(cv, rrect(-11, -pole, 11, 0, 5), (190, 130, 80), w=6)
        draw(cv, rrect(-w / 2, -pole - h + 30, w / 2, -pole + 30, 10), col, w=8)
        for i, l in enumerate(lines):
            text(cv, l, 0, -pole + 30 - h / 2 + (i - (len(lines) - 1) / 2) * size * 1.12 + size * 0.06, size, fg)
        cv.restore()
    return f


def held(lines, flip=False, **k):
    f = placard(lines, **k)

    def p(cv, hr, hl, t):
        cv.save(); cv.translate(hr[0], hr[1] + 150)
        if flip:
            cv.scale(-1, 1)
        f(cv, t)
        cv.restore()
    return p


def crate(cv, t):
    draw(cv, rrect(-190, -190, 190, 0, 8), (206, 150, 92), w=8)
    for y in (-128, -64):
        cv.drawPath(poly([(-186, y), (186, y)], close=False), strokep((150, 100, 60), 7))


def scroll(cv, t):
    k = ease_out_back(min(1, t / 0.45))
    h = 120 + 780 * k
    draw(cv, rrect(-330, 0, 330, h, 6), (255, 244, 214), w=9)
    for y in (0, h):
        draw(cv, rrect(-370, y - 34, 370, y + 34, 30), (214, 160, 96), w=8)
    cv.save(); cv.clipRect(skia.Rect(-330, 30, 330, h - 40))
    text(cv, "DEMANDS", 0, 130, 120, RED)
    for i, (l, t0) in enumerate([("1. TUNA", 0.35), ("2. MORE TUNA", 0.8), ("3. YOUR BED", 1.3)]):
        if t >= t0:
            text(cv, l, 0, 300 + i * 145, 108, INK)
    cv.restore()


def mug(cv, t):
    draw(cv, ell(52, -55, 30, 32), None, w=14)
    draw(cv, rrect(-52, -115, 52, 0, 10), (90, 170, 230), w=7)
    text(cv, "BOSS", 0, -58, 42, WHITE)


def shards(cv, t):
    r = random.Random(3)
    for i in range(12):
        a = -math.pi * r.uniform(0.05, 0.95)
        d = r.uniform(300, 800) * t
        cv.save(); cv.translate(math.cos(a) * d, math.sin(a) * d + 1100 * t * t); cv.rotate(t * 500 + i * 30)
        draw(cv, poly([(-20, -14), (22, -6), (2, 22)]), (90, 170, 230), w=5); cv.restore()


def cash(cv, hr, hl, t):
    for (hx, hy), sd in ((hr, 1), (hl, -1)):
        for i in range(5):
            cv.save(); cv.translate(hx, hy); cv.rotate(-50 + i * 25 + 5 * math.sin(t * 9 + i))
            draw(cv, rrect(-38, -170, 38, -10, 6), (120, 205, 130), w=5)
            cv.drawCircle(0, -90, 20, fillp((60, 140, 80)))
            cv.restore()


def cane(cv, hr, hl, t):
    cv.save(); cv.translate(hr[0], hr[1]); candy(cv); cv.restore()


def candy(cv, s=1.0):
    p = skia.Path(); p.moveTo(0, 60); p.lineTo(0, -120); p.cubicTo(0, -190, 85, -190, 85, -115)
    cv.drawPath(p, strokep(INK, 40)); cv.drawPath(p, strokep(WHITE, 28))
    q = strokep(RED, 28, cap=False); q.setPathEffect(skia.DashPathEffect.Make([24, 24], 0)); cv.drawPath(p, q)


def queue(cv, t):
    """Shoppers in line at the bottom front, phones up, screens lit."""
    for i in range(7):
        x = -120 + ((i * 210 + t * 70) % 1470)
        y = 1800 + 14 * math.sin(t * 7 + i * 2)
        c = [(60, 40, 80), (80, 46, 84), (48, 44, 92)][i % 3]
        cv.drawPath(rrect(x - 105, y + 70, x + 105, 2200, 70), fillp(c))
        cv.drawCircle(x, y, 78, fillp(c))
        cv.drawPath(rrect(x + 52, y - 190, x + 128, y - 60, 10), fillp(INK))
        cv.drawPath(rrect(x + 60, y - 180, x + 120, y - 70, 6), fillp((190, 235, 255)))


def badge(s, t=0.0, until=1e9):
    return dict(CS([s], t, 270, 54, bg=GOLD, x=300), until=until)


class ElfPigeon(Pigeon):
    def draw(self, cv, t):
        super().draw(cv, t)
        cv.save(); cv.translate(66, -275); cv.rotate(-8)
        s = 8 * math.sin(t * 5)
        draw(cv, poly([(-52, 0), (52, 0), (10 + s, -110)]), (50, 160, 90), w=6)
        draw(cv, ell(10 + s, -114, 14, 14), GOLD, w=5)
        cv.restore()


# ---------------------------------------------------------------- scenes
CAM0 = (520, 1170, 1.08)


def picket(label=("PAY", "ME."), seed=0.0):
    k = Santa(x=235, y=1740, s=0.80, seed=0.6, beard=NOBEARD)
    k.pose, k.expr = Steps("panic"), Steps("shock")
    k.look.k = [(0.0, (0.9, 0.1))]
    c = Prop(crate, x=620, y=1745, s=1.0)
    s = Prop(placard(label, YELLOW, 260, 280, 112, pole=640, seed=seed), x=868, y=1730, z=1)
    m = Elf(x=620, y=1570, s=0.82, seed=4.0)
    m.expr = Steps("stare")
    m.z = 2
    return k, c, s, m


def scene0():
    k, c, s, m = picket()
    return Scene(2.4, bg=BG, actors=[k, c, s, m], fg=[SNF], vig=60, cam=Cam(CAM0, (540, 1180, 1.18), shake=(0, .6, 7)),
                 items=[dict(XS("THE ELF IS ON STRIKE.", WHITE, 108, 0.0, (465, 430), ang=-3, wob=2, maxw=840), pop=False),
                        CS(["(the elf is his cat.)"], 0.85, 600, 58, bg=YELLOW)])


def scene1():
    s = Prop(scroll, x=470, y=620)
    m = Elf(x=250, y=1860, s=0.72, seed=4.0)
    m.at(0.0, expr="smug")
    m.z = 2
    k = Santa(x=800, y=1970, s=0.74, seed=1.0, beard=NOBEARD, flip=True)
    k.z = 2
    k.at(0.0, pose="think", expr="neutral").at(1.35, pose="panic", expr="shock")
    return Scene(2.6, bg=BG, actors=[s, m, k], fg=[SNF], vig=80, cam=Cam((500, 1130, 1.0), (500, 1150, 1.07), shake=(1.35, 1.7, 8)),
                 items=[dict(CS(["he made a LIST."], 0.0, 400, 62, bg=WHITE), until=1.35),
                        XS("not the BED!", YELLOW, 112, 1.4, (465, 290), ang=-4, wob=3, maxw=800)])


def scene2():
    k = Santa(x=285, y=1740, s=0.82, seed=1.4, beard=NOBEARD)
    k.at(0.0, pose="hips", expr="smug", talk=1.1).at(1.1, pose="present", expr="joy")
    k.look.k = [(0.0, (0.8, 0.0))]
    p = ElfPigeon(x=1250, y=900, s=1.35, flip=True, seed=1.5)
    p.flap = [(0.0, 1.5)]
    p.at(0.95, x=740, y=1730, move=0.5)
    return Scene(2.5, bg=BG, actors=[k, p], fg=[SNF], vig=60, cam=Cam((540, 1170, 1.04), (540, 1200, 1.14), shake=(1.4, 1.7, 6)),
                 items=[badge("DAY 1"), dict(BS(["I'll hire", "someone ELSE."], 0.1, (470, 490), 66), until=1.15),
                        XS("NEW ELF: HIRED!", WHITE, 108, 1.4, (465, 470), ang=-3, wob=2, maxw=820)])


def scene3():
    k, c, s, m = picket(seed=1.0)
    k.pose, k.expr = Steps("facepalm"), Steps("worried")
    m.at(0.0, expr="smug")
    for a in (c, m):
        a.x.k = [(0.0, 490)]
    c.s.k = [(0.0, 0.85)]; m.s.k = [(0.0, 0.66)]; m.y.k = [(0.0, 1595)]
    k.x.k = [(0.0, 185)]
    s.x.k = [(0.0, 680)]; s.s.k = [(0.0, 0.78)]
    p = ElfPigeon(x=1180, y=1770, s=0.95, flip=True, seed=1.5)
    p.z = 3
    p.at(0.0, x=800, move=0.7, walk=0.7)
    s2 = Prop(placard(["BREAD", "NOW"], (150, 220, 255), 230, 210, 86, pole=430, seed=2.0), x=1280, y=1760, z=1)
    s2.at(0.0, x=905, move=0.7)
    return Scene(2.4, bg=BG, actors=[k, c, s, m, s2, p], fg=[SNF], vig=60, cam=Cam((540, 1200, 1.0), (535, 1230, 1.08)),
                 items=[badge("1 minute later", 0.0), XS("HE JOINED THE STRIKE.", WHITE, 104, 0.6, (465, 440), ang=-3, wob=2, maxw=830)])


def scene4():
    k = Santa(x=270, y=1730, s=0.86, seed=2.0, beard=NOBEARD)
    k.at(0.0, pose="present", expr="smile", talk=0.8).at(1.75, pose="panic", expr="shock")
    k.look.k = [(0.0, (0.9, 0.2))]
    tb = Prop(table, x=540, y=1500, z=2)
    m = Elf(x=700, y=1515, s=0.8, seed=4.0)
    m.z = 3
    m.at(0.0, expr="stare").at(1.8, expr="smug")
    mg = Prop(mug, x=485, y=1520, s=1.15, z=4)
    mg.x.k = [(0.0, 485), (0.9, 485), (1.15, 440), (1.25, 440), (1.5, 385), (1.8, 355)]
    mg.y.k = [(0.0, 1520), (1.5, 1520), (1.8, 1900)]
    mg.rot.k = [(0.0, 0), (1.5, 0), (1.8, -80)]
    paw = Prop(lambda cv, t: (tube(cv, (90, 20), (20, -50), (0, 0), 46, (250, 238, 218)), draw(cv, ell(0, 0, 36, 28), WHITE, w=6)) if 0.75 < t < 1.75 else None,
               x=560, y=1470, z=5)
    paw.x.k = [(0.0, 600), (0.75, 600), (0.9, 555), (1.15, 510), (1.25, 510), (1.5, 455), (1.75, 560)]
    sh = Prop(lambda cv, t: shards(cv, t - 1.8) if 1.8 < t else None, x=355, y=1640, z=6)
    return Scene(2.7, bg=[(0.6, war_room), (0.9, lamp)], actors=[k, tb, m, mg, paw, sh], vig=130,
                 cam=Cam((520, 1200, 1.05), (510, 1230, 1.2), shake=(1.8, 2.2, 14)),
                 items=[badge("DAY 2: TALKS"), dict(BS(["$5? Final", "offer."], 0.1, (360, 490), 66), until=1.5),
                        XS("*CRASH*", YELLOW, 160, 1.8, (465, 470), ang=-5, wob=3, maxw=800)])


def scene5():
    k = Santa(x=330, y=1790, s=0.74, seed=1.0, beard=NOBEARD)
    k.prop = Steps(held(["MORE", "MONEY"], col=WHITE, w=270, h=220, size=92, pole=300, seed=.3))
    k.at(0.0, pose="wave", expr="shout", talk=2.3)
    mo = Human(MOM, x=-260, y=1660, s=0.60, seed=2.0)
    mo.prop = Steps(held(["MOVE", "OUT"], col=(255, 190, 220), w=260, h=230, size=100, pole=520, seed=1.1))
    mo.at(0.0, pose="wave", expr="shout").at(0.75, x=105, move=0.4, walk=0.4)
    g = Human(GERALD, x=1350, y=1680, s=0.62, seed=3.0, flip=True)
    g.prop = Steps(held(["RECOUNT!"], flip=True, col=(190, 235, 190), w=350, h=150, size=86, pole=440, seed=2.2))
    g.at(0.0, pose="wave", expr="shout").at(1.15, x=890, move=0.4, walk=0.4)
    m = Elf(x=640, y=1830, s=0.6, seed=4.0)
    m.z = 2
    m.at(0.0, expr="neutral").at(1.2, expr="shock")
    p = ElfPigeon(x=880, y=1840, s=0.75, flip=True, seed=1.5)
    p.z = 2
    p.flap = [(0.6, 2.6)]
    return Scene(2.7, bg=BG, actors=[mo, g, k, m, p], fg=[SNF], vig=60, cam=Cam((520, 1250, 1.0), (520, 1260, 1.08), shake=(1.1, 2.7, 5)),
                 items=[badge("DAY 3"), dict(BS(["Then I'm on", "strike TOO!"], 0.05, (430, 470), 64), until=0.95),
                        XS("NOW EVERYONE IS.", WHITE, 118, 1.05, (465, 450), ang=-3, wob=3, maxw=830)])


def scene6():
    h = Human(HANA, x=290, y=1700, s=0.92, seed=2.2)
    h.at(0.0, pose="hips", expr="smug", talk=1.2).at(1.35, pose="cheer", expr="joy")
    h.prop.set(1.35, cash)
    b = Prop(placard(["PHOTO WITH", "THE STRIKE", "$20"], YELLOW, 380, 370, 82, pole=470, amp=1.5), x=745, y=1620)
    b.y.k = [(0.0, 2300), (0.35, 2300), (0.6, 1620)]
    return Scene(3.0, bg=BG, actors=[b, h], fg=[queue, SNF, flashes(0.9, 1.35, 1.8, 2.3)], vig=60,
                 cam=Cam((520, 1150, 1.04), (500, 1170, 1.14)),
                 items=[dict(CS(["HANA, mall manager:"], 0.0, 300, 50, bg=WHITE), until=1.35),
                        dict(BS(["I'm not mad."], 0.1, (440, 500), 72), until=1.35),
                        XS("SHE MADE $9,400.", GOLD, 126, 1.35, (465, 400), ang=-3, wob=3, maxw=830)])


def scene7():
    k = Santa(x=300, y=2010, s=1.15, seed=1.0, beard=NOBEARD)
    k.prop = Steps(cane)
    k.at(0.0, pose="phone", expr="neutral").at(0.9, expr="smile", talk=0.7).at(1.7, expr="sad")
    k.look.k = [(0.0, (0.8, 0.5)), (0.9, (0.8, 0.5)), (1.1, (0.9, 0.0))]
    m = Elf(x=790, y=1900, s=0.9, seed=4.0)
    m.at(0.0, expr="stare")
    m.look.k = [(0.0, (0.0, 0.6)), (1.0, (0.0, 0.6)), (1.2, (-0.9, 0.0))]
    c = Prop(lambda cv, t: candy(cv), x=660, y=1850, s=1.1, z=2)
    return Scene(2.5, bg=BG, actors=[k, m, c], fg=[SNF], vig=90, cam=Cam((530, 1250, 1.0), (540, 1270, 1.12)),
                 items=[CS(["THEIR RAISE:", "1 candy cane each."], 0.0, 350, 62, bg=YELLOW),
                        dict(BS(["...did we win?"], 0.9, (430, 610), 64), until=2.5)])


def scene8():
    k, c, s, m = picket()
    return Scene(3.4, bg=BG, actors=[k, c, s, m], fg=[SNF], vig=60, cam=Cam((540, 1180, 1.18), CAM0),
                 items=[dict(XS("STRIKE: DAY 4.", WHITE, 126, 0.0, (465, 430), ang=-3, wob=2, maxw=840), until=1.15),
                        XS("YOUR SIGN SAYS?", WHITE, 122, 1.15, (465, 400), ang=-3, wob=2, maxw=840),
                        CS(["comment it below.", "Mochi will hold it."], 1.35, 590, 54, bg=YELLOW)])


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6(), scene7(), scene8()]


def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("god_rest_ye", 0.0, st[2], style="jolly", bpm=192)
    m.cue("deck_the_halls", st[2], st[3], style="sneaky", bpm=176)
    m.cue("god_rest_ye", st[3], st[4], style="jolly", bpm=192)
    m.cue("carol_of_the_bells", st[4], st[4] + 1.75, style="tension", bpm=170)
    m.cue("god_rest_ye", st[5], st[6], style="triumph", bpm=188)
    m.cue("deck_the_halls", st[6], st[7], style="triumph", bpm=168)
    m.cue("deck_the_halls", st[7], st[8], style="musicbox", bpm=104, minor=True)
    m.cue("god_rest_ye", st[8], end, style="jolly", bpm=192)
    m.sfx("thud", 0.02, 0.6)
    m.sfx("pop", 0.85, 0.8)
    for d in (0.35, 0.8, 1.3):
        m.sfx("pop", st[1] + d, 0.8)
    m.sfx("scratch", st[1] + 1.38, 0.5)
    m.sfx("whoosh", st[2] + 0.95, 0.8)
    m.sting(st[2] + 1.4, "ding", 0.7)
    m.sfx("slam", st[3] + 0.6, 0.7)
    m.sfx("thud", st[4] + 1.0, 0.3)
    m.sfx("slam", st[4] + 1.8, 1.0)
    m.sfx("scratch", st[4] + 1.82, 0.5)
    m.sfx("whoosh", st[5] + 0.75, 0.6)
    m.sfx("slam", st[5] + 1.05, 0.8)
    m.sfx("whoosh", st[6] + 0.35, 0.7)
    m.sfx("pop", st[6] + 0.9, 0.7)
    m.sting(st[6] + 1.35, "fanfare", 0.8)
    m.sting(st[7] + 1.65, "question", 0.6)
    m.sting(st[8] + 1.15, "ding", 0.6)
    m.bed("crowd", 0.0, st[4], 0.12)
    m.bed("crowd", st[5], st[7], 0.28)
    for t in st[1:]:
        m.sfx("whoosh", t - 0.12, 0.3)
    m.save(path, fade=0.1)


if __name__ == "__main__":
    run("ep48", scenes, score, check="--check" in sys.argv)
