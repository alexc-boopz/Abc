import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep76 import sock, pot

# Part 78: A MAN LIVES IN MY CEILING. FORMAT: Mochi's POV. Gerald has lived in the attic for 8 years and pays the cat
# in shrimp to keep quiet. Kenji thinks it is ghosts. Then the hot tub comes through the ceiling.

ROBE = dict(GERALD, top=(255, 140, 180), top_sh=(226, 100, 146), pants=(255, 140, 180), sash=False, tie=None, shoes=(255, 236, 120), sole=(230, 190, 60))
BARE = dict(GERALD, top=(250, 215, 185), top_sh=(236, 190, 160), sash=False, tie=None)
PINK, CORAL = (255, 190, 220), (255, 120, 90)
POSES["grab"] = ((230, -850), (130, -800))
POSES["dangle"] = ((150, -800), (150, -800))
POSES["plate"] = ((110, -330), (110, -330))
POSES["torch"] = ((200, -420), (90, -470))
POSES["rim"] = ((215, -330), (215, -330))
POSES["hugs"] = ((250, -380), (250, -380))
SN = Snow(70, seed=44)


def shrimp(cv, t=0, s=1.0, rot=0):
    cv.save(); cv.rotate(rot); cv.scale(s, s)
    p = skia.Path(); p.addArc(skia.Rect(-62, -62, 62, 62), 150, 250)
    draw(cv, poly([(-4, 60), (-84, 30), (-70, 78), (-96, 112), (-10, 88)]), (240, 70, 60), w=8)
    cv.drawPath(p, strokep(INK, 66)); cv.drawPath(p, strokep((255, 150, 110), 50))
    for i in range(6):
        a = math.radians(175 + i * 38); cv.drawPath(poly([(40 * math.cos(a), 40 * math.sin(a)), (84 * math.cos(a), 84 * math.sin(a))], close=False), strokep((240, 84, 66), 9))
    a = math.radians(30); cv.restore()


def sandwich(cv, x, y, s=1.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    draw(cv, rrect(-120, 10, 120, 56, 18), (236, 176, 96), w=9); draw(cv, rrect(-130, -14, 130, 16, 10), (255, 90, 90), w=7)
    draw(cv, blob([(-140, -30), (-70, -8), (0, -32), (70, -8), (140, -30), (110, -48), (-110, -48)]), (110, 220, 90), w=7)
    draw(cv, blob([(-124, -44), (-100, -108), (0, -128), (100, -108), (124, -44)]), (246, 190, 110), w=9)
    for i in range(5): cv.drawOval(skia.Rect(-76 + i * 34, -100 + 10 * (i % 2), -62 + i * 34, -92 + 10 * (i % 2)), fillp(WHITE))
    cv.restore()


def living(hole=False):
    """Hot-pink living room with a deep violet ceiling and a hatch."""
    def f(cv, t):
        sky(cv, (255, 92, 138), (255, 130, 150), 500, 1700)
        for i in range(8):
            for j in range(5):
                x, y = -40 + i * 160 + (j % 2) * 80, 800 + j * 190; cv.save(); cv.translate(x, y); cv.rotate(45); cv.drawPath(rrect(-30, -30, 30, 30, 6), fillp((255, 160, 180))); cv.restore()
        cv.drawRect(skia.Rect(-700, -700, 1800, 640), fillp((92, 52, 170)))
        for i in range(-3, 9): cv.drawPath(poly([(i * 200, 640), (470 + (i * 200 - 470) * 2.2, -300)], close=False), strokep((116, 72, 200), 10))
        draw(cv, rrect(-700, 630, 1800, 672, 4), (255, 236, 200), w=9)
        string_lights(cv, t, [(-80, 690), (250, 720), (900, 720), (1180, 690)], sag=44)
        draw(cv, rrect(20, 840, 250, 1130, 14), (40, 60, 150), w=11); cv.save(); cv.clipRect(skia.Rect(26, 846, 244, 1124)); SN(cv, t); cv.restore(); cv.drawPath(poly([(135, 840), (135, 1130)], close=False), strokep(INK, 9))
        if hole:
            draw(cv, poly([(130, 560), (250, 500), (360, 540), (520, 480), (640, 545), (790, 520), (850, 620), (770, 700), (640, 676), (560, 730), (430, 680), (300, 736), (180, 680)]), (40, 20, 60), w=12)
        else:
            draw(cv, poly([(330, 570), (850, 570), (900, 668), (280, 668)]), (255, 214, 120), w=12); draw(cv, poly([(372, 586), (808, 586), (842, 668), (338, 668)]), (60, 30, 80), w=8)
        ground(cv, 1700, (40, 190, 190), (24, 140, 160))
    return f


def couch(cv, t):
    draw(cv, rrect(-120, 1440, 1100, 2100, 70), (160, 226, 60), w=13)
    for x in (150, 480, 810): cv.drawCircle(x, 1560, 15, fillp((90, 150, 30)))
    draw(cv, rrect(-160, 1760, 1140, 2200, 50), (186, 244, 90), w=12)


def hang(who, t0=0, clip=640):
    """Draw an actor upside down, only below the ceiling."""
    def f(cv, t): cv.save(); cv.clipRect(skia.Rect(-500, clip, 1600, 2300)); who.render(cv, t); cv.restore()
    return Prop(f, x=0, y=0, z=6)


def down(style, x, y, s, seed, dur, amp=22):
    g = Human(style, x, y, s, seed=seed); g.rot.k = [(i * .3, 180 + (4 if i % 2 else -4)) for i in range(int(dur / .3) + 2)]; g.y.k = [(i * .3, y + (amp if i % 2 else 0)) for i in range(int(dur / .3) + 2)]
    return g


D = [2.5, 2.6, 3.2, 2.7, 2.7, 3.5, 2.4, 4.2]


def s0():
    g = down(BARE, 610, 440, .98, .5, D[0]); g.at(-1, pose="grab", expr="smug"); g.st = ROBE
    g.prop.set(-9, lambda cv, a, b, t: sandwich(cv, a[0] - 10, a[1] - 40, .95))
    k = Human(KENJI, 260, 2210, .98, seed=.4); k.z = 4; k.at(-1, pose="plate", expr="joy", talk=9)
    k.prop.set(-9, lambda cv, a, b, t: draw(cv, ell(0, a[1] - 14, 170, 36), WHITE, w=9))
    c = Cat(800, 1900, .72, hat="santa", seed=1.0); c.z = 5; c.at(-1, expr="stare"); c.look.k = [(0, (0, 0)), (1.2, (0, 0)), (1.4, (-.5, -.9)), (1.9, (-.5, -.9)), (2.1, (0, 0))]
    return Scene(D[0], bg=[(1.0, living())], actors=[Prop(couch, x=0, y=0, z=1), k, c, hang(g)], vig=10, cam=Cam((475, 1180, 1.0), (500, 1150, 1.08)),
                 items=[dict(big("A MAN LIVES IN MY CEILING.", 0, 335, 160), pop=False), dict(cap("(my human has no idea.)", 0, 480, 64, bg=WHITE), pop=False)])


def s1():
    """The arrangement."""
    T = 1.3
    c = Cat(470, 2030, 1.35, hat="santa", seed=1.0); c.z = 2; c.at(-1, expr="shock").at(.75, expr="happy", talk=.5).at(T, expr="smug"); c.look.k = [(0, (0, -1)), (9, (0, -1))]
    A = [c]
    for i, x in enumerate((200, 470, 740)):
        def line(cv, t, i=i): cv.drawPath(poly([(0, -1600), (0, -70)], close=False), strokep(INK, 8)); shrimp(cv, t, 1.25, 12 * math.sin(t * 6 + i))
        p = Prop(line, x=x, y=0, z=4); p.y.k = [(0, 900 + 60 * (i % 2)), (.55, 1180 + 120 * (i % 2)), (.75 + i * .08, 1500), (.85 + i * .08, 1640)]; p.hidden = [(.85 + i * .08, 99)]; A.append(p)
    r = random.Random(5)
    for i in range(44):
        t0 = T + i * .022; l = Prop(lambda cv, t, q=r.uniform(0, 360): shrimp(cv, t, .95, q), x=r.uniform(-20, 960), y=0, z=5); l.hidden = [(-9, t0)]; yy = 1900 - 60 * (i // 9) - abs(l.x(0) - 470) * .42 + 90; l.y.k = [(t0, 500), (t0 + .3, yy), (t0 + .38, yy - 24), (t0 + .46, yy)]; A.append(l)
    return Scene(D[1], bg=[(.6, rays((20, 170, 220), (60, 200, 240)))], actors=A, vig=10, cam=Cam((470, 1200, 1.0), (470, 1220, 1.07)),
                 items=[big("HE PAYS ME IN SHRIMP.", 0, 385, 185, until=T), big("3 A NIGHT. 8 YEARS.", T, 385, 190, YELLOW)])


def hall(cv, t):
    sky(cv, (16, 92, 96), (10, 60, 76), 0, 1700)
    for i in range(7): cv.drawRect(skia.Rect(-200 + i * 210, 0, -110 + i * 210, 1640), fillp((24, 108, 110)))
    for x, y, c in ((60, 820, CORAL), (760, 760, YELLOW)):
        draw(cv, rrect(x, y, x + 190, y + 240, 8), c, w=11); cv.save(); cv.translate(x + 95, y + 205); cv.scale(.32, .32); k = Cat(0, 0, 1, seed=x); k.at(-1, expr="stare"); k.draw(cv, t); cv.restore()
    string_lights(cv, t, [(-100, 640), (460, 690), (1180, 640)], sag=50)
    ground(cv, 1640, (120, 70, 150), (70, 40, 110)); cv.drawRect(skia.Rect(-600, 1615, 1700, 1645), fillp((8, 44, 60)))


def turkey(cv, a, b, t):
    cv.save(); cv.translate((a[0] + b[0]) / 2, a[1] - 40); draw(cv, ell(0, 60, 190, 34), (220, 226, 240), w=9)
    draw(cv, blob([(-150, 40), (-120, -70), (0, -120), (120, -70), (150, 40)]), (220, 130, 60), w=10)
    for sd in (-1, 1): draw(cv, ell(sd * 130, -10, 50, 34), (200, 110, 50), w=9); draw(cv, ell(sd * 184, -30, 20, 20), WHITE, w=7)
    cv.drawPath(ell(-40, -66, 40, 14), fillp(WHITE, 130)); cv.restore()


def s2():
    """Ghost hunter. Gerald walks past with the turkey."""
    T1, T2 = 1.0, 1.95
    k = Human(KENJI, 290, 2030, 1.08, seed=.4); k.z = 4; k.at(-1, pose="torch", expr="intense").at(T1, expr="shout", talk=.5).at(T2 + .25, expr="joy", talk=.8); k.look.k = [(0, (-.8, 0)), (.5, (-.8, 0)), (.7, (.6, 0)), (9, (.2, 0))]
    def torch(cv, a, b, t):
        cv.save(); cv.translate(a[0], a[1]); cv.rotate(-8 + 8 * math.sin(t * 4)); cv.drawPath(poly([(60, -30), (900, -270), (900, 270), (60, 30)]), fillp((255, 250, 170), 105)); draw(cv, rrect(-60, -24, 40, 24, 8), RED, w=9); draw(cv, poly([(36, -26), (76, -46), (76, 46), (36, 26)]), YELLOW, w=9); cv.restore()
        pot(cv, -710, .92)
    k.prop.set(-9, torch)
    g = Human(ROBE, 1250, 1800, .88, seed=.7); g.z = 2; g.at(-1, pose="hold", expr="smug"); g.x.k = [(0, 1250), (T1, 730), (T2 + .35, 730), (D[2], 1250)]; g.walks = [(0, T1), (T2 + .35, 9)]; g.prop.set(-9, turkey); g.expr.set(T1, "shock"); g.expr.set(T1 + .45, "neutral"); g.talks = [(T1 + .5, T2)]; g.expr.set(T2 + .35, "joy")
    return Scene(D[2], bg=[(.9, hall)], actors=[g, k], vig=40, cam=Cam((480, 1200, 1.0), (510, 1190, 1.06)),
                 items=[big("HE THINKS IT'S GHOSTS.", 0, 385, 180, until=T1), big('"WHO\'S THERE?!"', T1, 385, 215, until=T2), cap('"...nobody."', T1 + .45, 560, 80, bg=PINK, until=T2), big('"OH. GOOD."', T2 + .2, 385, 240, YELLOW)])


def attic(cv, t):
    sky(cv, (255, 176, 60), (255, 140, 60), 0, 1700)
    for i in range(12): cv.drawPath(poly([(-300, 700 + i * 95), (1400, 700 + i * 95)], close=False), strokep((236, 130, 44), 8))
    for sd in (-1, 1): draw(cv, poly([(480, 420), (480 + sd * 900, 1500), (480 + sd * 900, -300), (480, -300)]), (124, 40, 120), w=12)
    for sd in (-1, 1): cv.drawPath(poly([(480, 440), (480 + sd * 800, 1400)], close=False), strokep(INK, 58)); cv.drawPath(poly([(480, 440), (480 + sd * 800, 1400)], close=False), strokep((206, 110, 60), 38))
    draw(cv, ell(480, 800, 96, 96), (30, 50, 130), w=13); cv.save(); cv.clipPath(ell(480, 800, 90, 90)); SN(cv, t); stars(cv, t, 20, 3, 900); cv.restore()
    for i in range(9): q = t * 60 + i * 40; cv.drawCircle(480 + 520 * math.sin(q * .02 + i), 900 + 80 * i, 26, fillp((255, 250, 200), 110))
    xmas_tree(cv, t, 850, 1700, 1.15)
    draw(cv, rrect(-40, 1270, 190, 1440, 10), (30, 30, 60), w=12); cv.drawRect(skia.Rect(-28, 1284, 178, 1428), fillp([(90, 230, 250), (255, 120, 200), (160, 255, 130)][int(t * 4) % 3]))
    draw(cv, rrect(-70, 1440, 220, 1700, 8), (190, 80, 150), w=11)
    ground(cv, 1690, (190, 110, 70), (130, 66, 60))


def tub(cv, t):
    """Front of the hot tub; origin bottom centre, 700 wide, 330 high."""
    for i in range(14):
        x = -300 + i * 46; y = -330 + 10 * math.sin(t * 6 + i * 2); cv.drawCircle(x, y, 40 + 8 * (i % 3), fillp(WHITE)); cv.drawPath(ell(x, y, 40 + 8 * (i % 3), 40 + 8 * (i % 3)), strokep((130, 200, 240), 5))
    draw(cv, blob([(-360, -310), (360, -310), (330, -60), (250, 0), (-250, 0), (-330, -60)]), (60, 170, 255), w=13)
    draw(cv, rrect(-385, -335, 385, -270, 30), (240, 250, 255), w=12)
    for i in range(5): draw(cv, ell(-220 + i * 110, -140, 28, 28), YELLOW if (i + int(t * 5)) % 2 else CORAL, w=8)


def duck(cv, t):
    draw(cv, ell(0, 0, 66, 42), YELLOW, w=8); draw(cv, ell(40, -50, 38, 36), YELLOW, w=8); draw(cv, poly([(70, -56), (112, -44), (70, -34)]), (255, 130, 40), w=6); cv.drawCircle(48, -58, 7, fillp(INK))


def s3():
    """Upstairs is nicer, and the cat is in on it."""
    T = 1.25
    g = Human(BARE, 300, 1850, 1.0, seed=.7); g.z = 2; g.at(-1, pose="rim", expr="joy").at(T + .1, pose="cheer", talk=1); 
    c = Cat(680, 1690, .9, hat="santa", acc=("glasses",), seed=1.0); c.z = 2; c.at(-1, expr="smug")
    tb = Prop(tub, x=480, y=1900, s=1.2, z=4); d = Prop(duck, x=520, y=1480, s=1.0, z=3); d.x.k = [(0, 430), (1.3, 520), (2.7, 440)]; d.rot.k = [(i * .4, 10 if i % 2 else -10) for i in range(9)]
    def steam(cv, t):
        for i in range(9): u = (t * .45 + i / 9) % 1; cv.drawCircle(120 + i * 90 + 40 * math.sin(t * 2 + i), 1500 - 560 * u, 46 + 50 * u, fillp(WHITE, int(120 * math.sin(math.pi * u)), blur=12))
    return Scene(D[3], bg=[(.85, attic)], actors=[g, c, d, tb, Prop(steam, x=0, y=0, z=5)], vig=10, cam=Cam((480, 1060, 1.0), (480, 1220, 1.1)),
                 items=[big("UPSTAIRS IS NICER.", 0, 385, 205, until=T), big("HE HAS A HOT TUB.", T, 385, 205, YELLOW), cap("(we. we have a hot tub.)", T + .55, 545, 62, bg=WHITE)])


def s4():
    """The leak, then the cause of the leak."""
    T = 1.15; a, b = living(), living(True)
    k = Human(KENJI, 250, 1990, 1.0, seed=.4); k.z = 5; k.at(-1, pose="plate", expr="smile", talk=1).at(T, pose="panic", expr="shock"); k.x.k = [(T, 250), (T + .2, 170), (9, 170)]; k.look.k = [(0, (.4, -1)), (T, (.4, -1)), (T + .2, (.9, .2)), (9, (.9, .2))]
    def bucket(cv, a, b, t):
        if t < T: draw(cv, poly([(-120, a[1] - 70), (120, a[1] - 70), (86, a[1] + 110), (-86, a[1] + 110)]), (255, 214, 60), w=10); draw(cv, ell(0, a[1] - 70, 120, 26), (70, 180, 250), w=9)
    k.prop.set(-9, bucket)
    def drops(cv, t):
        if t < T:
            for i in range(9): u = (t * 1.9 + i / 9) % 1; x = 250 + (i % 3) * 190; draw(cv, blob([(x, 660 + 1050 * u), (x + 20, 716 + 1050 * u), (x, 740 + 1050 * u), (x - 20, 716 + 1050 * u)]), (110, 210, 255), w=6)
    grp = []
    g = Human(BARE, 600, 0, .86, seed=.7); g.at(-1, pose="cheer", expr="shock").at(T + .6, pose="wave", expr="worried"); c = Cat(830, 0, .62, hat="santa", acc=("glasses",), seed=1.0); c.at(-1, expr="stare")
    def all_(cv, t):
        if t < T - .18: return
        u = min(1, (t - T + .18) / .18); y = -900 * (1 - u) ** 1.0 - (40 * abs(math.sin((t - T) * 12)) * math.exp(-(t - T) * 5) if u >= 1 else 0)
        cv.save(); cv.translate(0, y); cv.translate(0, 1960); g.x.k = [(0, 560)]; g.y.k = [(0, -90)]; g.render(cv, t); cv.translate(0, -290); c.x.k = [(0, 810)]; c.render(cv, t); cv.translate(660, 230); cv.rotate(-3 if u >= 1 else 5); tub(cv, t); cv.restore()
    def bits(cv, t):
        q = t - T
        if q < 0: return
        for i in range(26):
            an = -math.pi * (.04 + .92 * ((i * .37) % 1)); v = 900 + 90 * (i % 7); x, y = 640 + v * q * math.cos(an), 1650 + v * 1.3 * q * math.sin(an) + 1500 * q * q
            cv.save(); cv.translate(x, y); cv.rotate(q * 500 + i * 40)
            if i % 3: draw(cv, blob([(0, -30), (22, 12), (0, 32), (-22, 12)]), (110, 210, 255), w=6)
            else: draw(cv, rrect(-60, -14, 60, 14, 3), (206, 110, 60), w=8)
            cv.restore()
    return Scene(D[4], bg=[(1.0, lambda cv, t: (a if t < T - .1 else b)(cv, t))], actors=[Prop(drops, x=0, y=0, z=3), Prop(all_, x=0, y=0, z=4), k, Prop(bits, x=0, y=0, z=7), pow_(T, 640, 1500, 2)], vig=10, cam=Cam((475, 1200, 1.0), (500, 1210, 1.05), shake=(T, T + .6, 34)),
                 items=[big('"IT\'S JUST A LEAK."', 0, 345, 200, until=T), big("IT WAS NOT A LEAK.", T + .05, 345, 200, YELLOW)])


def s5():
    """The confession."""
    T1, T2 = .85, 2.05
    k = Human(KENJI, 235, 2060, 1.15, seed=.4); k.z = 4; k.at(-1, pose="point", expr="shout", talk=.8).at(T1, pose="idle", expr="angry").at(T1 + .7, expr="shock").at(T2, pose="hugs", expr="joy", talk=1.4); k.look.k = [(0, (.9, 0)), (9, (.9, 0))]
    k.x.k = [(T2, 235), (T2 + .22, 360), (9, 360)]; k.rot.k = [(T2, 0), (T2 + .2, 9), (T2 + .5, 5), (T2 + .8, 10), (T2 + 1.1, 5), (9, 8)]
    g = Human(ROBE, 745, 2040, 1.12, seed=.7); g.z = 3; g.at(-1, pose="panic", expr="worried").at(T1, pose="beg", expr="sad", talk=1.0).at(T2 + .1, pose="cheer", expr="shock").at(T2 + .7, pose="hugs", expr="joy"); g.look.k = [(0, (-.9, 0)), (9, (-.9, 0))]
    def sk(cv, a, b, t):
        if T1 <= t < T2 + .1: cv.save(); cv.translate(-10, a[1] - 20); cv.scale(.62, .62); sock(cv, t, .9, stink=False); cv.restore()
    g.prop.set(-9, sk); k.prop.set(-9, lambda cv, a, b, t: pot(cv, -710, .92))
    def hearts(cv, t):
        if t < T2: return
        for i in range(9):
            u = ((t - T2) * .8 + i / 9) % 1; cv.save(); cv.translate(60 + i * 105, 1800 - 1100 * u); cv.scale(1.2, 1.2); draw(cv, blob([(0, 40), (-46, -8), (-28, -40), (0, -18), (28, -40), (46, -8)]), WHITE, w=7, a=int(255 * min(1, 3 * (1 - u)))); cv.restore()
    r1, r2 = rays((220, 50, 60), (250, 90, 70)), rays((250, 120, 190), (255, 160, 214))
    return Scene(D[5], bg=[(.6, lambda cv, t: (r1 if t < T2 else r2)(cv, t))], actors=[Prop(hearts, x=0, y=0, z=1), k, g, pow_(T2 + .2, 520, 1500, 1.4)], vig=10, cam=Cam((480, 1220, 1.0), (500, 1220, 1.08), shake=(T2 + .18, T2 + .5, 12)),
                 items=[big('"WHO ARE YOU?!"', 0, 385, 220, until=T1), dict(CS(['GERALD: "I fold', 'your socks."'], T1, 385, 80, bg=PINK), until=T2), big('"NEVER LEAVE."', T2, 385, 225, YELLOW)])


def bowlroom(cv, t):
    sky(cv, (60, 60, 190), (110, 90, 220), 0, 1650)
    for i in range(6): draw(cv, rrect(-160 + i * 220, 700, 30 + i * 220, 1560, 10), (78, 74, 208), w=0)
    ground(cv, 1640, (255, 176, 90), (230, 130, 80)); cv.drawPath(poly([(480, 300), (40, 2000), (920, 2000)]), fillp((255, 250, 200), 60))


def s6():
    """The shrimp stop."""
    c = Cat(470, 1840, 1.1, hat="santa", seed=1.0); c.z = 2; c.at(-1, expr="shock").at(1.1, expr="stare", talk=.8); c.look.k = [(0, (0, 1)), (.9, (0, 1)), (1.1, (0, 0)), (9, (0, 0))]
    def bowl(cv, t):
        draw(cv, ell(0, -110, 220, 50), (30, 90, 140), w=11); draw(cv, blob([(-222, -106), (222, -106), (170, 0), (-170, 0)]), (255, 90, 120), w=11); text(cv, "SHRIMP", 0, -44, 80, WHITE)
        cv.drawCircle(60 * math.cos(t * 5), -190 + 24 * math.sin(t * 9), 10, fillp(INK)); 
        for sd in (-1, 1): cv.drawPath(ell(60 * math.cos(t * 5) + sd * 12, -200 + 24 * math.sin(t * 9), 11, 7), fillp(WHITE, 210))
    def tears(cv, t):
        for sd in (-1, 1):
            for i in range(3): u = (t * 1.1 + i / 3) % 1; x, y = 470 + sd * (100 + 130 * u), 1480 + 330 * u * u - 90 * u; draw(cv, blob([(x, y - 26), (x + 18, y + 8), (x, y + 24), (x - 18, y + 8)]), (130, 220, 255), w=6)
    def web(cv, t):
        for sd in (-1, 1): draw(cv, blob([(470 + sd * 60, -10)] * 3), WHITE, w=0)
    return Scene(D[6], bg=[(.8, bowlroom)], actors=[c, Prop(tears, x=0, y=0, z=3), Prop(bowl, x=470, y=1930, s=1.05, z=4)], vig=60, cam=Cam((470, 1200, 1.0), (470, 1300, 1.14)),
                 items=[big("NOW THEY'RE FRIENDS.", 0, 385, 190, until=1.05), big("NO MORE SHRIMP.", 1.05, 385, 220, YELLOW)])


def s7():
    """Loop: frame 1 again, with two men in the ceiling."""
    g = down(ROBE, 700, 440, .9, .5, D[7]); g.at(-1, pose="dangle", expr="joy", talk=1.2)
    k = down(KENJI, 260, 462, .9, .1, D[7], 30); k.at(-1, pose="dangle", expr="joy", talk=9); 
    fs = lambda cv, a, b, t: (cv.save(), cv.translate(b[0], b[1] - 60), shrimp(cv, t, .95, 190), cv.restore())
    g.prop.set(-9, fs); k.prop.set(-9, fs)
    c = Cat(480, 1960, 1.0, hat="santa", acc=("tie",), seed=1.0); c.z = 5; c.at(-1, expr="smug").at(1.0, expr="happy", talk=.6).at(1.7, expr="smug")
    r = random.Random(8); A = []
    for i in range(26):
        t0 = .1 + i * .13; l = Prop(lambda cv, t, q=r.uniform(0, 360): shrimp(cv, t, .8, q), x=(r.uniform(0, 260) if i % 2 else r.uniform(700, 960)), y=0, z=4 if i % 3 else 7); l.hidden = [(-9, t0)]; yy = 1900 - 40 * (i // 6); l.y.k = [(t0, 1230), (t0 + .35, yy), (t0 + .42, yy - 22), (t0 + .5, yy)]; A.append(l)
    return Scene(D[7], bg=[(1.0, living())], actors=[Prop(couch, x=0, y=0, z=1), c, hang(g), hang(k)] + A, vig=10, cam=Cam((500, 1150, 1.08), (475, 1180, 1.0)),
                 items=[big("NOW THERE ARE 2.", 0, 335, 215), CS(["WHO LIVES IN", "YOUR CEILING?"], 1.0, 500, 56, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("god_rest_ye", 0, s[1], style="sneaky", bpm=188)
    m.cue("deck_the_halls", s[1], s[2], style="jolly", bpm=208)
    m.cue("carol_of_the_bells", s[2], s[2] + 1.0, style="tension", bpm=190)
    m.cue("we_wish_you", s[2] + 2.1, s[3], style="sneaky", bpm=196)
    m.cue("jingle_bells", s[3], s[4], style="jolly", bpm=178)
    m.cue("silent_night", s[4], s[4] + 1.0, style="musicbox", bpm=130)
    m.cue("god_rest_ye", s[4] + 1.5, s[5], style="tension", bpm=200)
    m.cue("carol_of_the_bells", s[5], s[5] + 2.0, style="sneaky", bpm=200)
    m.cue("joy_to_the_world", s[5] + 2.05, s[6], style="triumph", bpm=206)
    m.cue("silent_night", s[6], s[7], style="musicbox", bpm=112, minor=True)
    m.cue("god_rest_ye", s[7], end, style="sneaky", bpm=188)
    m.sfx("pop", .04, .7); meow(m, s[1] + .75, .5)
    for i in range(3): m.sfx("pop", s[1] + .85 + i * .08, .6)
    m.sting(s[1] + 1.3, "ding", .6)
    for i in range(14): m.sfx("pop", s[1] + 1.5 + i * .07, .2)
    m.sfx("scratch", s[2] + 1.0, .5); m.sting(s[2] + 1.45, "question", .6); m.sting(s[2] + 2.15, "chime", .5)
    m.sting(s[3] + 1.25, "fanfare", .5)
    for i in range(5): m.sfx("pop", s[4] + .1 + i * .2, .3)
    m.sfx("slam", s[4] + 1.15, 1.0); m.sfx("boom", s[4] + 1.15, 1.0); m.bed("rain", s[4] + 1.15, s[5], .5)
    m.sfx("slam", s[5] + .03, .5); m.sting(s[5] + 2.05, "chime", .7); m.sfx("thud", s[5] + 2.25, .7)
    m.sting(s[6] + 1.05, "sad", .5); meow(m, s[6] + 1.2, .6)
    m.sting(s[7], "ding", .7); meow(m, s[7] + 1.0, .5)
    for i in range(20): m.sfx("pop", s[7] + .45 + i * .13, .18)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep78", scenes, score, check="--check" in sys.argv)
