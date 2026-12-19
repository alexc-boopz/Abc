import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep69 import bread
from ep72 import coo
from ep78 import shrimp

# Part 79: A PIGEON IS TAXING CHRISTMAS. FORMAT: Pigeon rivalry. A toll gate on the village road: the pigeon taxes snow, HO HO HO
# and the cat's 8 years of shrimp. Kenji audits the pigeon back, the pigeon taxes itself, then Mom shows up with HER bill.

PEACH, MINT, SKY = (255, 206, 170), (190, 255, 220), (190, 230, 255)
NAVY, GOLD = (34, 48, 130), (255, 204, 50)
SANTA = dict(KENJI, top=(226, 40, 54), top_sh=(180, 24, 44), pants=(226, 40, 54), shoes=(40, 40, 50), sole=(20, 20, 24), hood=False)
POSES["haul"] = ((60, -330), (-40, -300))
POSES["scan"] = ((190, -520), (110, -330))
POSES["belly"] = ((120, -250), (120, -250))
POSES["hugs"] = ((250, -380), (250, -380))
POSES["list"] = ((150, -560), (150, -330))
SNB, SNF = Snow(90, seed=79), Snow(26, seed=80, near=True)


def offcap(cv, s=1.0):
    """Officer's cap, origin at the middle of the brim."""
    cv.save(); cv.scale(s, s)
    draw(cv, blob([(-104, -30), (-120, -84), (0, -112), (120, -84), (104, -30)]), NAVY, w=9); draw(cv, rrect(-98, -40, 98, -4, 8), RED, w=8)
    draw(cv, blob([(-90, -6), (0, -14), (96, -6), (128, 22), (0, 12), (-60, 14)]), (20, 24, 60), w=8)
    draw(cv, ell(0, -56, 26, 26), GOLD, w=7); text(cv, "$", 0, -55, 38, INK); cv.restore()


class Taxman(Pigeon):
    capon = True
    def draw(self, cv, t):
        super().draw(cv, t)
        if self.capon:
            hx = 70 + 4 * math.sin((t + self.seed) * 1.7) + 2; cv.save(); cv.translate(hx, -272 + 2 * math.sin((t + self.seed) * 2.4)); offcap(cv, .62); cv.restore()
        draw(cv, poly([(84, -150), (110, -146), (112, -84), (94, -66), (80, -88)]), RED, w=5)


def tag(cv, s="TAX", w=96, c=RED, size=74):
    draw(cv, rrect(-w, -50, w, 50, 14), c, w=9); cv.drawPath(rrect(-w + 12, -38, w - 12, 38, 8), strokep(WHITE, 5)); text(cv, s, 0, 4, size, WHITE)


def gift(cv, c, r, s=1.0, n=90):
    cv.save(); cv.scale(s, s); draw(cv, rrect(-n, -n * 1.5, n, 0, 8), c, w=10); cv.drawRect(skia.Rect(-16, -n * 1.5 + 5, 16, -5), fillp(r))
    for sd in (-1, 1): draw(cv, ell(sd * 36, -n * 1.5 - 22, 36, 22), r, w=8)
    cv.restore()


def road(cv, t):
    """Daytime snow village under a lemon sky."""
    sky(cv, (255, 222, 70), (255, 244, 190), 200, 1400)
    draw(cv, ell(820, 640, 110, 110), (255, 255, 240), w=0)
    draw(cv, blob([(-700, 1500), (-300, 1160), (150, 1250), (600, 1120), (1100, 1230), (1800, 1140), (1800, 1700), (-700, 1700)]), (255, 190, 200), w=10)
    for x, y, s, c in ((40, 1330, 1.0, (90, 190, 255)), (330, 1350, .85, (255, 120, 110)), (900, 1330, 1.05, (170, 120, 255))):
        cv.save(); cv.translate(x, y); cv.scale(s, s); draw(cv, rrect(-95, -150, 95, 40, 6), c, w=9); draw(cv, poly([(-130, -140), (0, -260), (130, -140)]), WHITE, w=9)
        for sd in (-1, 1): draw(cv, rrect(sd * 46 - 24, -100, sd * 46 + 24, -50, 4), YELLOW, w=7)
        cv.restore()
    for x in (180, 520, 700): draw(cv, poly([(x - 66, 1390), (x, 1200), (x + 66, 1390)]), (30, 160, 130), w=9); draw(cv, poly([(x - 26, 1275), (x, 1200), (x + 26, 1275)]), WHITE, w=6)
    ground(cv, 1380, (250, 252, 255), (206, 226, 255)); draw(cv, poly([(-700, 1640), (1800, 1640), (1800, 2300), (-700, 2300)]), (176, 206, 250), w=0); SNB(cv, t)


def booth(sign="TAX"):
    def f(cv, t):
        draw(cv, rrect(-170, -860, 170, 0, 10), (60, 110, 240), w=12); draw(cv, rrect(-130, -650, 130, -330, 10), (255, 240, 200), w=10)
        for i in range(6): draw(cv, poly([(-210 + i * 70, -880), (-140 + i * 70, -880), (-140 + i * 70, -760), (-175 + i * 70, -730), (-210 + i * 70, -760)]), RED if i % 2 else WHITE, w=8)
        draw(cv, blob([(-230, -872), (-120, -920), (20, -904), (130, -924), (230, -872), (0, -862)]), WHITE, w=8)
    return f


def counter(sign="TAX"):
    def f(cv, t):
        draw(cv, rrect(-170, -320, 170, 0, 10), (60, 110, 240), w=12); draw(cv, rrect(-196, -340, 196, -290, 8), GOLD, w=11)
        draw(cv, rrect(-96, -236, 150, -100, 12), GOLD, w=10); text(cv, sign, 27, -166, 110 if len(sign) < 4 else 96, INK)
    return f


def bar(cv, t):
    """Striped barrier arm, hinge on the right."""
    cv.save(); cv.clipPath(rrect(-900, -34, 30, 34, 16)); cv.drawRect(skia.Rect(-900, -40, 40, 40), fillp(WHITE))
    for i in range(8): cv.drawPath(poly([(-920 + i * 130, 40), (-860 + i * 130, 40), (-820 + i * 130, -40), (-880 + i * 130, -40)]), fillp(RED))
    cv.restore(); cv.drawPath(rrect(-900, -34, 30, 34, 16), strokep(INK, 11)); draw(cv, ell(0, 0, 46, 46), NAVY, w=10)


def gate(who, t0, sign="TAX", up=False):
    b = Prop(bar, x=640, y=1560, z=6)
    b.rot.k = [(0, 58), (99, 58)] if up else [(t0, 66), (t0 + .16, -2), (t0 + .26, 12), (t0 + .38, -2), (t0 + .48, 4), (t0 + .58, 0)]
    return [Prop(booth(sign), x=770, y=1740, z=2), who, Prop(counter(sign), x=770, y=1740, z=4), Prop(lambda cv, t: draw(cv, rrect(-32, -200, 32, 0, 8), NAVY, w=10), x=640, y=1750, z=5), b]


D = [2.5, 2.8, 2.6, 3.0, 2.6, 2.9, 3.3, 4.0]


def sled(A, x0, y0, t0=None, z=5):
    def f(cv, t):
        cv.drawPath(poly([(-190, 20), (200, 20), (250, -30)], close=False), strokep(INK, 30)); cv.drawPath(poly([(-190, 20), (200, 20), (250, -30)], close=False), strokep((200, 110, 60), 14)); draw(cv, rrect(-200, -46, 190, -16, 8), (220, 130, 70), w=9)
        for x, y, c, r, s in ((-110, -46, (150, 90, 240), YELLOW, 1), (90, -46, (40, 190, 170), WHITE, 1.05), (-30, -190, (255, 110, 170), YELLOW, .9)):
            cv.save(); cv.translate(x, y); cv.rotate(4 * math.sin(t * 9 + x)); gift(cv, c, r, s); cv.restore()
        for x, y, r in ((-110, -110, -12), (95, -116, 9), (-30, -250, -6)): cv.save(); cv.translate(x, y); cv.rotate(r); cv.scale(.8, .8); tag(cv); cv.restore()
    p = Prop(f, x=x0, y=y0, z=z); return p


def s0():
    k = Human(KENJI, 250, 1850, 1.05, seed=.4); k.z = 4; k.at(-1, pose="panic", expr="shout", talk=9); k.look.k = [(0, (.8, 0)), (9, (.8, 0))]; k.rot.k = [(i * .16, 4 if i % 2 else -4) for i in range(18)]
    def face(cv, a, b, t):
        for x, y, r, n in ((-96, -700, -16, -9), (100, -470, 12, .7), (0, -300, -8, 1.2)):
            if t >= n: cv.save(); cv.translate(x, y); cv.rotate(r); q = 1 + .5 * max(0, 1 - (t - n) * 7) if n > 0 else 1; cv.scale(.8 * q, .8 * q); tag(cv); cv.restore()
    k.prop.set(-9, face)
    p = Taxman(800, 1420, 1.12, flip=True, seed=.4); p.z = 3; p.expr.set(-1, "angry"); p.flap = [(0, .5), (.7, .95), (1.2, 1.45), (1.9, 2.2)]
    fl = []
    for i in range(9):
        q = Prop(lambda cv, t: tag(cv), x=700, y=1200, s=.8, z=8); a = -.1 + i * .26; q.hidden = [(-9, a), (a + .45, 99)]; q.x.k = [(a, 700), (a + .45, 120 + (i * 137) % 330)]; q.y.k = [(a, 1200), (a + .45, 1150 + (i * 211) % 560)]; q.rot.k = [(a, 0), (a + .45, 300)]; fl.append(q)
    fl[0].x.k = [(-.1, 620), (.3, 330)]; fl[0].y.k = [(-.1, 1130), (.3, 1000)]
    return Scene(D[0], bg=[(.9, road)], actors=gate(p, .1) + [k, sled(0, 330, 1890)] + fl, fg=[SNF], vig=0, cam=Cam((500, 1190, 1.08), (510, 1180, 1.0), shake=(.22, .6, 18)),
                 items=[dict(big("A PIGEON IS TAXING CHRISTMAS.", 0, 345, 160), pop=False), dict(cap("(he has a HAT. it's legal.)", 0, 485, 62, bg=WHITE), pop=False)])


def flake(cv, t, s=1.0):
    cv.save(); cv.scale(s, s)
    for w, c in ((24, INK), (12, WHITE)):
        for i in range(3): a = i * math.pi / 3; cv.drawPath(poly([(-64 * math.cos(a), -64 * math.sin(a)), (64 * math.cos(a), 64 * math.sin(a))], close=False), strokep(c, w))
    cv.save(); cv.translate(36, 46); cv.rotate(8); cv.scale(.62, .62); tag(cv, "$1", 60, (20, 160, 90)); cv.restore(); cv.restore()


def s1():
    """Snow tax: it lands on him, the meter climbs."""
    T = 1.15
    k = Human(KENJI, 330, 2010, 1.15, seed=.4); k.z = 3; k.at(-1, pose="cheer", expr="joy").at(T, pose="shrug", expr="shock").at(T + .65, pose="panic", expr="shout", talk=2); k.look.k = [(0, (0, -1)), (T, (0, -1)), (T + .2, (.8, 0)), (9, (.8, 0))]
    F = []
    for i in range(26):
        x = (60, 880, 330, 620, 180, 760, 470)[i % 7] + 12 * (i % 3); q = Prop(flake, x=x, y=0, s=.95 + .25 * (i % 3), z=2 if i % 2 else 5); y0 = 500 - i * 150 + 900; q.y.k = [(0, y0), (3, y0 + 2300)]; q.rot.k = [(0, i * 30), (3, i * 30 + (200 if i % 2 else -200))]; F.append(q)
    def meter(cv, t):
        n = int(max(0, t - .2) ** 2.3 * 130); draw(cv, rrect(-190, -330, 190, -60, 22), NAVY, w=13); draw(cv, rrect(-160, -300, 160, -130, 12), (20, 30, 40), w=8); text(cv, f"${n}", 0, -212, 120, (120, 255, 150)); text(cv, "SNOW", 0, -96, 48, GOLD)
        draw(cv, rrect(-30, -60, 30, 0, 4), NAVY, w=10)
    m = Prop(meter, x=750, y=1920, s=1.0, z=4); m.rot.k = [(i * .1, 3 if i % 2 else -3) for i in range(30)]
    p = Taxman(760, 1610, .95, flip=True, seed=.9); p.z = 4; p.expr.set(-1, "angry"); p.flap = [(T, T + .5)]
    return Scene(D[1], bg=[(.6, rays((90, 110, 240), (130, 160, 255)))], actors=[k, p, m] + F, vig=0, cam=Cam((480, 1220, 1.0), (490, 1220, 1.06)),
                 items=[big("HE TAXES THE SNOW.", 0, 385, 200, until=T), big("$1 A FLAKE.", T, 385, 240, YELLOW)])


def wonder(cv, t):
    """Mint candy-cane street for the Santa scam."""
    sky(cv, (40, 200, 180), (170, 250, 220), 300, 1500); 
    for x in (-40, 300, 660, 1010):
        for w, c in ((66, INK), (46, WHITE)):
            p = skia.Path(); p.moveTo(x, 1600); p.lineTo(x, 900); p.cubicTo(x, 760, x + 150, 760, x + 150, 900); cv.drawPath(p, strokep(c, w))
        for i in range(8): cv.drawPath(poly([(x - 20, 1560 - i * 88), (x + 20, 1530 - i * 88)], close=False), strokep(RED, 22, cap=False))
    string_lights(cv, t, [(-100, 760), (470, 820), (1180, 760)], sag=60); ground(cv, 1560, WHITE, (190, 240, 235)); SNB(cv, t)


def s2():
    """Plan: be Santa. Laughing is taxed too."""
    T1, T2 = .9, 1.75
    k = Human(SANTA, 320, 2000, 1.15, seed=.4); k.z = 3; k.at(-1, pose="belly", expr="joy").at(T1 - .02, expr="shout", talk=T2 - T1).at(T2, pose="idle", expr="worried"); k.y.k = [(0, 2000)] + [(T1 + i * .14, 2000 - (34 if i % 2 else 0)) for i in range(6)] + [(T2, 2000), (9, 2000)]; k.look.k = [(0, (0, 0)), (T2, (0, 0)), (T2 + .15, (.9, 0)), (9, (.9, 0))]
    def suit(cv, a, b, t):
        cv.drawRect(skia.Rect(-112, -300, 112, -268), fillp(INK)); draw(cv, rrect(-28, -310, 28, -258, 6), GOLD, w=7)
        dy = 0 if t < T2 + .1 else 70 * min(1, (t - T2 - .1) * 6); cv.save(); cv.translate(0, dy); cv.rotate(0 if not dy else 10)
        draw(cv, blob([(-150, -560), (-120, -480), (-60, -500), (0, -490), (60, -500), (120, -480), (150, -560), (140, -410), (70, -330), (0, -300), (-70, -330), (-140, -410)]), WHITE, w=9)
        if T1 <= t < T2: draw(cv, ell(0, -450, 34, 14 + 24 * abs(math.sin(t * 22))), (130, 40, 55), w=7)
        cv.restore()
        draw(cv, blob([(-190, -700), (-120, -860), (30, -930), (190, -850), (250, -720), (190, -760), (180, -690)]), RED, w=10); draw(cv, rrect(-200, -730, 200, -660, 34), WHITE, w=9); draw(cv, ell(252, -706, 42, 42), WHITE, w=9)
    k.prop.set(-9, suit)
    p = Taxman(800, 1900, 1.35, flip=True, seed=.9); p.z = 4; p.expr.set(-1, "angry"); p.flap = [(T2, T2 + .4)]
    def slip(cv, t): draw(cv, rrect(-150, -190, 150, 190, 8), WHITE, w=11); text(cv, "LAUGHING", 0, -106, 66, INK); [text(cv, "HO  $10", 0, -36 + i * 58, 56, (90, 90, 110)) for i in range(3)]; text(cv, "$30", 0, 148, 64, RED)
    sl = Prop(slip, x=700, y=1290, s=1.15, z=5); sl.hidden = [(-9, T2)]; sl.rot.k = [(T2, -60), (T2 + .18, 10), (T2 + .3, -5), (9, 2)]
    return Scene(D[2], bg=[(.85, wonder)], actors=[k, p, sl, pow_(T2, 700, 1290, 1.3)], fg=[SNF], vig=0, cam=Cam((480, 1210, 1.0), (490, 1220, 1.06), shake=(T2, T2 + .3, 12)),
                 items=[big("SANTA DOESN'T PAY!", 0, 385, 200, until=T1), big('"HO HO HO!"', T1, 385, 240, YELLOW, until=T2), big("LAUGH TAX: $30.", T2, 385, 220)])


def customs(cv, t):
    """Hot coral inspection room, purple floor, big scanner arch."""
    sky(cv, (255, 110, 90), (255, 150, 110), 0, 1650)
    for i in range(7):
        for j in range(5): cv.drawPath(ell(-60 + i * 190 + (j % 2) * 95, 660 + j * 200, 30, 30), fillp((255, 176, 140)))
    string_lights(cv, t, [(-100, 640), (470, 700), (1180, 640)], sag=50); ground(cv, 1640, (130, 80, 220), (84, 50, 170)); cv.drawRect(skia.Rect(-600, 1618, 1700, 1646), fillp((84, 50, 170)))


def s3():
    """The cat's 8 years of shrimp."""
    T1, T2 = 1.1, 1.95
    def lump(cv, t):
        if t > T1 + .05: return
        j = 8 * math.sin(t * 30) * min(1, t); draw(cv, blob([(-330, 0), (-300, -200 + j), (-150, -330), (60, -360 - j), (240, -290), (330, -120 + j), (340, 0), (0, 14)]), (40, 190, 170), w=12)
        for x, y in ((-190, -170), (0, -240), (180, -160), (-60, -100), (100, -70)): cv.drawPath(ell(x, y + j, 24, 24), fillp(YELLOW))
        for x, y, r in ((-320, -60, 40), (330, -60, -50), (120, -330 - j, 10)): cv.save(); cv.translate(x, y); shrimp(cv, t, .7, r); cv.restore()
    c = Cat(400, 1650, 1.0, hat="santa", acc=("glasses",), seed=1.0); c.z = 3; c.at(-1, expr="stare", talk=.9).at(T1, expr="shock").at(T2, expr="stare", talk=.8); c.y.k = [(0, 1650), (T1, 1650), (T1 + .2, 1380), (T1 + .5, 1860), (9, 1860)]; c.s.k = [(0, 1.0), (T1 + .2, 1.0), (T1 + .5, 1.25)]
    p = Taxman(835, 1960, 1.15, flip=True, seed=.9); p.z = 7; p.expr.set(-1, "angry"); p.x.k = [(0, 1150), (.5, 860), (T1 - .15, 860), (T1, 780), (T1 + .25, 860)]; p.walks = [(0, .5)]; p.flap = [(T1, T1 + .9)]
    r = random.Random(4); A = []
    for i in range(54):
        tx = r.uniform(-30, 980); yy = 1990 - 46 * (i // 11) + 20 * (i % 2); a = T1 + .02 + (i % 9) * .02; l = Prop(lambda cv, t, q=r.uniform(0, 360): shrimp(cv, t, .95, q), x=0, y=0, z=5 if i < 30 else 6); l.hidden = [(-9, a)]
        l.x.k = [(a, 400), (a + .62, tx)]; pk = r.uniform(800, 1200); l.y.k = [(a, 1800), (a + .3, pk), (a + .62, yy), (a + .7, yy - 22), (a + .78, yy)]; l.rot.k = [(a, -200), (a + .62, 0)]; A.append(l)
    return Scene(D[3], bg=[(.85, customs)], actors=[Prop(lump, x=400, y=1960, z=4), c, p, pow_(T1, 400, 1650, 2)] + A, vig=0, cam=Cam((475, 1210, 1.0), (480, 1240, 1.07), shake=(T1, T1 + .5, 24)),
                 items=[big('"NOTHING TO DECLARE."', 0, 385, 200, until=T1), big("8 YEARS OF SHRIMP!", T1, 385, 200, YELLOW), cap('"those are my KIDS."', T2, 545, 74, bg=WHITE)])


def vaultroom(cv, t):
    sky(cv, (30, 60, 190), (50, 100, 230), 0, 1700)
    for j in range(5):
        for i in range(8): cv.save(); cv.translate(-20 + i * 150 + (j % 2) * 70, 780 + j * 205); cv.rotate(i * 37 + j * 20); cv.scale(1.35, 1.35); bread(cv, t); cv.restore()
        draw(cv, rrect(-600, 842 + j * 205, 1700, 866 + j * 205, 3), (255, 150, 70), w=8)
    ground(cv, 1720, (255, 120, 160), (210, 70, 130))


def s4():
    """Kenji finds the bread vault."""
    T = 1.15
    k = Human(KENJI, 300, 2030, 1.18, seed=.4); k.z = 4; k.at(-1, pose="scan", expr="intense").at(T, pose="point", expr="shout", talk=1.3); k.look.k = [(0, (0, -.5)), (T, (.9, 0)), (9, (.9, 0))]
    def hat(cv, a, b, t):
        if t < T:
            cv.drawPath(poly([(a[0], a[1]), (a[0] - 40, a[1] + 90)], close=False), strokep(INK, 34)); draw(cv, ell(a[0] - 60, a[1] - 66, 84, 84), (200, 240, 255), w=14, a=170)
        else: cv.save(); cv.translate(0, -690 - 260 * max(0, 1 - (t - T) * 6)); cv.rotate(-5); offcap(cv, 1.85); cv.restore()
    k.prop.set(-9, hat)
    p = Taxman(800, 1960, 1.35, flip=True, seed=.9); p.z = 3; p.x.k = [(0, 1250), (T, 1250), (T + .22, 800), (9, 800)]
    for i in range(20): p.rot.k.append((T + .3 + i * .06, 4 if i % 2 else -4))
    def sweat(cv, t):
        if t < T + .3: return
        for i in range(5): u = (t * 1.6 + i / 5) % 1; x, y = 700 + (150 * u + 40) * (1 if i % 2 else -1), 1560 - 200 * u + 330 * u * u; draw(cv, blob([(x, y - 30), (x + 20, y + 8), (x, y + 26), (x - 20, y + 8)]), (150, 230, 255), w=6)
    return Scene(D[4], bg=[(.8, vaultroom)], actors=[k, p, Prop(sweat, x=0, y=0, z=6)], vig=20, cam=Cam((475, 1210, 1.0), (500, 1200, 1.08), shake=(T, T + .3, 14)),
                 items=[big("HE HID 4,000 BREADS.", 0, 385, 200, until=T), big('"YOUR TURN."', T, 385, 250, YELLOW)])


def s5():
    """The pigeon taxes itself, by the book."""
    T1, T2 = 1.0, 2.0
    p = Taxman(440, 1900, 2.3, seed=.9); p.z = 3; p.expr.set(-1, "angry"); p.flap = [(T1 - .25, T1 + .15), (T2, 9)]; p.rot.k = [(0, 0), (T1 - .05, 0), (T1 + .06, -9), (T1 + .3, 0), (9, 0)]
    def mirror(cv, t): draw(cv, ell(0, -560, 230, 400), GOLD, w=13); draw(cv, ell(0, -560, 192, 360), (210, 244, 255), w=9); draw(cv, rrect(-150, -160, 150, 0, 14), GOLD, w=12)
    st = Prop(lambda cv, t: tag(cv), x=640, y=1290, s=1.35, z=6); st.hidden = [(-9, T1 - .25)]; st.x.k = [(T1 - .25, 900), (T1, 560), (9, 560)]; st.y.k = [(T1 - .25, 900), (T1, 1490), (9, 1490)]; st.rot.k = [(T1 - .25, 200), (T1, -10)]
    b = Prop(bread, x=250, y=1200, s=2.0, z=7); b.hidden = [(-9, T2 - .25)]; b.x.k = [(T2 - .25, 140)] + [(T2 + i * .3, 800 if i % 2 else 140) for i in range(5)]; b.y.k = [(T2 + i * .15, 1120 if i % 2 else 1620) for i in range(9)]; b.rot.k = [(0, 0), (3, 900)]
    k = Human(KENJI, 860, 2040, .72, seed=.2); k.z = 5; k.at(-1, pose="think", expr="neutral").at(T1, expr="shock", pose="panic").at(T2, pose="facepalm", expr="worried"); k.look.k = [(0, (-.9, -.3)), (9, (-.9, -.3))]; k.prop.set(-9, lambda cv, a, b, t: (cv.save(), cv.translate(0, -690), cv.rotate(-5), offcap(cv, 1.85), cv.restore()))
    return Scene(D[5], bg=[(.6, rays((255, 150, 30), (255, 196, 70)))], actors=[p, st, b, k, pow_(T1, 560, 1490, 1.5)], vig=0, cam=Cam((475, 1220, 1.0), (480, 1220, 1.07), shake=(T1, T1 + .3, 16)),
                 items=[big("RULES ARE RULES.", 0, 385, 220, until=T1), big("HE TAXED HIMSELF.", T1, 385, 210, YELLOW), cap("(he paid himself. on time.)", T2, 545, 62, bg=WHITE)])


def s6():
    """Mom has a bill as well."""
    T1, T2 = 1.0, 2.15
    m = Human(MOM, 530, 1960, 1.2, seed=.6); m.z = 3; m.at(-1, pose="list", expr="joy", talk=.9).at(T1, expr="smile").at(T2, expr="joy", talk=.8)
    ROWS = ["DIAPERS  $9,000", "SNACKS  $80,000", "HIS ROOM  $400,000", "29 YEARS OF LOVE"]
    def bill(cv, a, b, t):
        L = 260 + 620 * smooth(min(1, max(0, t - .3) / .7)); x = 0; y = -330
        draw(cv, rrect(-215, y - 60, 215, y - 60 + L, 10), WHITE, w=11); cv.save(); cv.clipRect(skia.Rect(-215, y - 60, 215, y - 70 + L)); text(cv, "KENJI'S BILL", 0, y + 26, 70, RED)
        for i, r in enumerate(ROWS): text(cv, r, 0, y + 92 + i * 56, 42, INK)
        cv.restore()
        for sd in (-1, 1): draw(cv, ell(sd * 205, y - 40, 32, 32), MOM["skin"], w=7)
    POSES["list"] = ((205, -370), (205, -370)); m.prop.set(-9, bill)
    k = Human(KENJI, 95, 2080, .9, seed=.4); k.z = 5; k.at(-1, expr="shock").at(T1, pose="panic", expr="shock").at(T2, pose="beg", expr="sad"); k.look.k = [(0, (.9, -.4)), (9, (.9, -.4))]
    p = Taxman(935, 2110, .95, flip=True, seed=.9); p.z = 5; p.flap = [(T1, T1 + .4)]; p.rot.k = [(T2, 0), (T2 + .3, -80), (T2 + .4, -72), (9, -78)]
    def total(cv, t): tag(cv, "TOTAL: $900,000", 330, RED, 92)
    tt = Prop(total, x=470, y=1030, s=1.15, z=8); tt.hidden = [(-9, T1), (T2, 99)]; tt.s.k = [(T1, 2.4), (T1 + .12, 1.1), (T1 + .2, 1.2)]; tt.rot.k = [(0, -6)]
    return Scene(D[6], bg=[(.6, rays((220, 50, 130), (250, 100, 170)))], actors=[m, k, p, tt, pow_(T1, 470, 1030, 2)], vig=0, cam=Cam((475, 1200, 1.0), (480, 1220, 1.07), shake=(T1, T1 + .35, 22)),
                 items=[big('MOM: "MY TURN, HONEY."', 0, 385, 200, until=T1), big("RAISING KENJI:", T1, 385, 230, until=T2), big('"OR... 1 HUG."', T2, 385, 240, YELLOW)])


def hearts(t0):
    def f(cv, t):
        if t < t0: return
        for i in range(9):
            u = ((t - t0) * .6 + i / 9) % 1; cv.save(); cv.translate(60 + i * 105, 1700 - 900 * u); draw(cv, blob([(0, 44), (-50, -8), (-30, -44), (0, -20), (30, -44), (50, -8)]), (255, 90, 130), w=7, a=int(255 * min(1, 3 * (1 - u)))); cv.restore()
    return Prop(f, x=0, y=0, z=7)


def s7():
    """Loop: frame 1's gate, Mom runs it now and the price is a hug. The cat pays cash."""
    T = 1.25
    m = Human(MOM, 770, 1800, .86, seed=.6); m.z = 3; m.at(-1, pose="wave", expr="joy", talk=3)
    m.prop.set(-9, lambda cv, a, b, t: (cv.save(), cv.translate(0, -690), offcap(cv, 1.7), cv.restore()))
    k = Human(KENJI, 235, 1850, 1.05, seed=.4); k.z = 4; k.at(-1, pose="hugs", expr="joy").at(T + 1.0, expr="shock"); k.rot.k = [(i * .3, 6 if i % 2 else 1) for i in range(15)]; k.look.k = [(0, (.6, .5)), (9, (.6, .5))]
    p = Taxman(375, 1655, .95, flip=True, seed=.9); p.z = 5; p.capon = False; p.rot.k = [(i * .3, -6 if i % 2 else 4) for i in range(15)]; p.flap = [(0, .5), (1.6, 1.9)]
    c = Cat(560, 1975, .74, hat="santa", acc=("glasses",), seed=1.0); c.z = 8; c.x.k = [(0, 1250), (T, 1250), (T + .6, 650), (9, 650)]; c.walks = [(T, T + .6)]; c.at(-1, expr="stare")
    sh = []
    for i in range(7): q = Prop(lambda cv, t, r=i * 50: shrimp(cv, t, .72, r), x=0, y=0, z=9); a = T + .7 + i * .12; q.hidden = [(-9, a)]; q.x.k = [(a, 610), (a + .25, 330 + (i * 61) % 190)]; q.y.k = [(a, 1800), (a + .12, 1660), (a + .25, 1950 - 22 * (i % 3))]; sh.append(q)
    return Scene(D[7], bg=[(.9, road)], actors=gate(m, 0, "HUGS", up=False) + [k, p, hearts(.1), c] + sh, fg=[SNF], vig=0, cam=Cam((510, 1180, 1.0), (500, 1190, 1.08)),
                 items=[big("NEW TAX: 1 HUG.", 0, 335, 215), dict(CS(["(the cat paid cash.)"], T + .75, 480, 62, bg=WHITE), until=2.75), CS(["WHAT SHOULD BE TAXED", "AT CHRISTMAS?"], 2.75, 500, 52, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("jingle_bells", 0, s[1], style="triumph", bpm=210)
    m.cue("deck_the_halls", s[1], s[1] + 1.1, style="musicbox", bpm=170)
    m.cue("carol_of_the_bells", s[1] + 1.15, s[2], style="tension", bpm=214)
    m.cue("we_wish_you", s[2], s[2] + 1.7, style="jolly", bpm=206)
    m.cue("god_rest_ye", s[3], s[3] + 1.05, style="sneaky", bpm=180)
    m.cue("joy_to_the_world", s[3] + 1.15, s[4], style="triumph", bpm=212)
    m.cue("carol_of_the_bells", s[4], s[4] + 1.1, style="sneaky", bpm=188)
    m.cue("god_rest_ye", s[4] + 1.15, s[5], style="triumph", bpm=214)
    m.cue("silent_night", s[5], s[5] + .95, style="sneaky", bpm=150, minor=True)
    m.cue("deck_the_halls", s[5] + 1.05, s[6], style="sneaky", bpm=196)
    m.cue("we_wish_you", s[6], s[6] + 1.0, style="musicbox", bpm=160)
    m.cue("carol_of_the_bells", s[6] + 1.05, s[6] + 2.1, style="tension", bpm=210)
    m.cue("silent_night", s[6] + 2.15, s[7], style="musicbox", bpm=126)
    m.cue("jingle_bells", s[7], end, style="jolly", bpm=210)
    m.sfx("slam", .24, .9)
    for i in range(1, 9): m.sfx("pop", .33 + i * .26, .4)
    coo(m, .75, .4); coo(m, s[1] + 1.2, .5); m.sting(s[1] + 1.2, "sad", .4)
    for i in range(10): m.sfx("pop", s[1] + 1.3 + i * .14, .2)
    for i in range(3): m.sfx("thud", s[2] + .95 + i * .27, .5)
    m.sfx("scratch", s[2] + 1.72, .5); m.sting(s[2] + 1.85, "ding", .7); coo(m, s[2] + 1.95, .5)
    meow(m, s[3] + .2, .5); m.sfx("boom", s[3] + 1.1, .9)
    for i in range(16): m.sfx("pop", s[3] + 1.6 + i * .05, .2)
    meow(m, s[3] + 1.98, .6)
    m.sting(s[4] + .1, "question", .5); m.sfx("slam", s[4] + 1.2, .7)
    m.sfx("slam", s[5] + 1.0, .9); coo(m, s[5] + 1.2, .6); m.sting(s[5] + 2.0, "ding", .6); coo(m, s[5] + 2.3, .4)
    m.sfx("slam", s[6] + 1.05, 1.0); m.sfx("boom", s[6] + 1.05, .7); m.sting(s[6] + 2.2, "chime", .7); m.sfx("thud", s[6] + 2.45, .5)
    m.sting(s[7] + .05, "chime", .5); coo(m, s[7] + .5, .35); meow(m, s[7] + 1.95, .6); m.sting(s[7] + 2.75, "ding", .6)
    for i in range(7): m.sfx("pop", s[7] + 2.2 + i * .12, .3)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep79", scenes, score, check="--check" in sys.argv)
