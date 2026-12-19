import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep69 import Bird, bread
from ep70 import photo, CAT_C

# Part 72: THE 40 BREAD RANSOM. FORMAT: Interview / documentary, as a true-crime series. The pigeon blackmails Mochi over
# the photo. A baker talks, an "anonymous" witness is clearly the pigeon, Kenji plays the cat in the reenactment.
# The pigeon eats all 40 breads and sits on the proof. Case closed... except this documentary is on TV. Mom made it.

TOM, MINT, CREAM = (255, 92, 70), (150, 236, 200), (255, 244, 220)
TEALD, GOLDY = (8, 92, 112), (255, 190, 50)
POSES["counter"] = ((190, -470), (190, -470)); POSES["paws"] = ((110, -440), (110, -440)); POSES["cam"] = ((120, -560), (60, -420))
SN = Snow(90, seed=33)


# ---------------------------------------------------------------- sets
def bakery(cv, t):
    """Mint wall, tomato awning, shelves of bread, snowy window."""
    sky(cv, MINT, (96, 206, 176), 0, 1600)
    for j in range(2):
        y = 900 + j * 230
        draw(cv, rrect(-80, y, 560, y + 30, 4), (190, 110, 60), w=8)
        for i in range(5): cv.save(); cv.translate(10 + i * 122, y - 36); cv.scale(.78, .78); bread(cv, t); cv.restore()
    draw(cv, rrect(630, 780, 980, 1230, 16), CREAM, w=10); cv.save(); cv.clipPath(rrect(660, 810, 950, 1200, 8), doAntiAlias=True)
    sky(cv, (40, 90, 220), (150, 200, 255), 810, 1200); xmas_tree(cv, t, 800, 1230, .6); SN(cv, t); cv.restore()
    for i in range(-2, 12):
        c = TOM if i % 2 else WHITE; x = i * 110
        draw(cv, blob([(x, 640), (x + 110, 640), (x + 112, 730), (x + 55, 770), (x - 2, 730)]), c, w=7)
    string_lights(cv, t, [(-60, 770), (460, 800), (1140, 770)], sag=24, n_per=8)
    ground(cv, 1600, (255, 214, 120), (240, 150, 80))


def counter(cv, t):
    draw(cv, rrect(-200, 1500, 1300, 1570, 8), (255, 236, 200), w=11); cv.drawRect(skia.Rect(-200, 1576, 1300, 2400), fillp(TOM))
    for i in range(-2, 12): draw(cv, rrect(i * 120, 1610, i * 120 + 90, 2000, 12), shade(TOM, .84), w=0)


def studio(a, b, lamp=True):
    """Interview corner: dark gradient, a soft key light, a blurred tree with bokeh."""
    def f(cv, t):
        sky(cv, a, b, 300, 1800)
        for i in range(16):
            x, y = (i * 197) % 1080, 760 + (i * 311) % 760
            cv.drawCircle(x, y, 22 + 14 * (i % 3), fillp(((255, 190, 90), (255, 110, 120), (130, 230, 200))[i % 3], int(70 + 50 * math.sin(t * 2 + i))))
        if lamp: glow(cv, 200, 1000, 420, (255, 220, 150), 130)
    return f


def lower(name, sub, t0, col=YELLOW):
    """Lower third that slides in (vector, inside the safe zone)."""
    def f(cv, t):
        if t < t0: return
        x = -760 + 800 * smooth((t - t0) / .3)
        draw(cv, rrect(x, 1370, x + 640, 1470, 6), col, w=8); text(cv, name, x + 30, 1420, 76, INK, align="l")
        draw(cv, rrect(x, 1470, x + 520, 1536, 6), INK, w=6); text(cv, sub, x + 30, 1502, 46, WHITE, align="l")
    return f


def rec(cv, t):
    """Documentary viewfinder corners."""
    for x, y, a, b in ((40, 300, 1, 1), (900, 300, -1, 1), (40, 1560, 1, -1), (900, 1560, -1, -1)):
        cv.drawPath(poly([(x, y + 80 * b), (x, y), (x + 80 * a, y)], close=False), strokep(WHITE, 9, 200))


def plaza(cv, t):
    """Cheap reenactment stage: painted night flat, cardboard moon on a string."""
    sky(cv, (250, 120, 170), (255, 180, 150), 0, 1500)
    draw(cv, rrect(60, 720, 1020, 1570, 6), (60, 60, 160), w=12)
    for i in range(10): text(cv, "*", 120 + (i * 173) % 820, 800 + (i * 97) % 330, 90, YELLOW)
    mx = 780 + 26 * math.sin(t * 3); cv.drawPath(poly([(780, 400), (mx, 880)], close=False), strokep(INK, 6)); draw(cv, ell(mx, 940, 84, 84), (255, 236, 140), w=9); text(cv, "MOON", mx, 936, 60, INK)
    for i, h in enumerate((260, 360, 220, 320)): draw(cv, rrect(90 + i * 235, 1570 - h, 290 + i * 235, 1570, 4), (40, 40, 110), w=8); draw(cv, rrect(140 + i * 235, 1610 - h, 200 + i * 235, 1670 - h, 4), YELLOW, w=6)
    ground(cv, 1570, (196, 140, 90), (140, 90, 60))
    for i in range(-2, 10): cv.drawPath(poly([(i * 150, 1570), (i * 150 - 90, 2000)], close=False), strokep((120, 76, 50), 7))


def roof(cv, t):
    """Orange sunrise rooftop."""
    sky(cv, (255, 120, 60), (255, 226, 120), 200, 1500); cv.drawCircle(240, 1150, 190, fillp((255, 246, 190)))
    for i, h in enumerate((200, 330, 250, 400, 280)): draw(cv, rrect(-60 + i * 240, 1500 - h, 170 + i * 240, 1600, 4), (200, 70, 100), w=0)
    ground(cv, 1600, WHITE, (255, 206, 180)); SN(cv, t)


def den(cv, t):
    """Royal-purple living room."""
    sky(cv, (110, 60, 210), (74, 36, 160), 0, 1600)
    for i in range(-2, 12): cv.drawPath(poly([(i * 110, 500), (i * 110, 1600)], close=False), strokep((130, 80, 230), 30))
    xmas_tree(cv, t, 110, 1640, 1.15); ground(cv, 1600, (255, 130, 110), (210, 80, 90))


# ---------------------------------------------------------------- props
def chef(cv, r, l, t):
    draw(cv, blob([(-120, -760), (-190, -850), (-110, -930), (0, -960), (110, -930), (190, -850), (120, -760)]), WHITE, w=9); draw(cv, rrect(-130, -790, 130, -715, 10), WHITE, w=9)


def catcost(cv, r, l, t):
    """Kenji's awful cat costume: ears on a band, drawn-on whiskers, oven mitts."""
    for sd in (-1, 1):
        cv.save(); cv.translate(sd * 100, -790); cv.rotate(sd * (12 + 5 * math.sin(t * 9))); draw(cv, poly([(-56, 30), (sd * 12, -110), (56, 30)]), CAT_C, w=9); draw(cv, poly([(-26, 20), (sd * 8, -62), (26, 20)]), (255, 175, 185), w=0); cv.restore()
        for dy in (-12, 14): cv.drawPath(poly([(sd * 74, -500 + dy), (sd * 170, -510 + dy * 2)], close=False), strokep(INK, 8))
    draw(cv, ell(0, -522, 20, 14), (255, 110, 140), w=6)
    for h in (r, l): draw(cv, ell(h[0], h[1], 50, 46), CAT_C, w=8)


def beak(cv, r, l, t):
    """Gerald as the pigeon: cardboard beak on an elastic."""
    cv.drawPath(poly([(-140, -560), (140, -560)], close=False), strokep(INK, 6)); draw(cv, poly([(-50, -575), (50, -575), (0, -470)]), GOLDY, w=9)
    for h in (r, l):
        for a in (-30, 0, 30): cv.save(); cv.translate(*h); cv.rotate(a + 10 * math.sin(t * 20)); draw(cv, blob([(-16, 0), (-22, -70), (0, -120), (22, -70), (16, 0)]), GREY_, w=6); cv.restore()


GREY_ = (152, 158, 175)


def camcorder(cv, t):
    draw(cv, rrect(-100, -60, 80, 60, 14), (60, 54, 80), w=9); draw(cv, ell(96, 0, 34, 46), (150, 210, 255), w=9); draw(cv, rrect(-80, -96, 20, -56, 8), (60, 54, 80), w=8)
    if int(t * 4) % 2: draw(cv, ell(-64, -26, 13, 13), RED, w=0)


def handcam(cv, r, l, t):
    cv.save(); cv.translate(r[0], r[1] - 40); camcorder(cv, t); cv.restore(); draw(cv, ell(r[0], r[1], 30, 30), MOM["skin"], w=6)


def rain(n, speed=900, seed=1):
    out = []
    for i in range(n):
        q = Prop(bread, x=(60, 960, 180, 880, 20, 1010, 560, 760)[i % 8], y=0, s=1.0 + .2 * (i % 2), z=8 if i % 3 == 0 else 2); y0 = 560 + (i * 263 * seed) % 800
        q.y.k = [(0, y0), (2.6, y0 + speed * 1.6)]; q.rot.k = [(0, i * 50), (2.6, i * 50 + (340 if i % 2 else -340))]; out.append(q)
    return out


def mug(cv, t):
    draw(cv, ell(62, -10, 34, 34), (90, 160, 255), w=8); draw(cv, rrect(-62, -70, 62, 60, 14), (90, 160, 255), w=9); text(cv, "BOSS", 0, -6, 50, WHITE)


# ---------------------------------------------------------------- scenes
def shop(expr="stare", hexpr="shock"):
    """Frame-1 framing: baker behind the counter, Mochi up front buried in bread."""
    h = Human(HANA, 250, 1865, .95, seed=.4); h.z = 2; h.at(-1, pose="panic", expr=hexpr, talk=9); h.prop.set(-1, chef)
    c = Cat(660, 1880, 1.12, hat="santa", seed=1.0); c.z = 6; c.acc = ("glasses",); c.at(-1, expr=expr); c.rot.k = [(i * .16, 2 if i % 2 else -2) for i in range(26)]
    pile = []
    for i in range(9): q = Prop(bread, x=390 + i * 68, y=1830 + 40 * (i % 2), s=1.5, z=7); q.rot.k = [(0, i * 37)]; pile.append(q)
    return [h, Prop(counter, x=0, y=0, z=3), c] + pile


def s0():
    return Scene(2.2, bg=[(.85, bakery)], actors=shop() + rain(9), vig=15, cam=Cam((490, 1160, 1.08), (500, 1150, 1.0), shake=(0, .35, 10)),
                 items=[dict(big("A CAT BOUGHT 40 BREADS.", 0, 385, 165), pop=False), dict(cap("(this is a TRUE CRIME.)", 0, 535, 66, bg=WHITE), pop=False)])


def s1():
    """The baker."""
    h = Human(HANA, 420, 1960, 1.12, seed=.4); h.z = 3; h.at(-1, pose="think", expr="worried", talk=1.2).at(1.2, pose="shrug", expr="shout", talk=1.5); h.prop.set(-1, chef)
    q = Prop(mug, x=790, y=1100, s=1.3, z=5); q.at(-1, hide=1.05); q.y.k = [(.05, 700), (.4, 1150), (.55, 1100)]; q.rot.k = [(0, -20), (.5, 12), (2.6, -8)]
    return Scene(2.7, bg=[(.6, studio((120, 24, 60), (60, 10, 50)))], actors=[h, q], fg=[rec, lower("THE BAKER", "still shaking", .15)], vig=60, cam=Cam((460, 1180, 1.0), (450, 1180, 1.1)),
                 items=[big("\"he paid in MUGS.\"", 0, 400, 165, until=1.3), big("\"...MY mugs.\"", 1.3, 400, 175, YELLOW)])


def s2():
    """The motive."""
    def board(cv, t):
        draw(cv, rrect(40, 740, 900, 1530, 10), (214, 154, 96), w=14)
        cv.save(); cv.translate(230, 960); cv.rotate(-6); cv.scale(1.35, 1.35); photo(cv, t); cv.restore()
        cv.save(); cv.translate(690, 1010); cv.rotate(5); draw(cv, rrect(-170, -150, 170, 170, 8), WHITE, w=8); cv.translate(-20, 150); cv.scale(.95, .95); BP.render(cv, t); cv.restore()
        cv.save(); cv.translate(460, 1385); cv.rotate(-2); draw(cv, rrect(-330, -90, 330, 90, 6), YELLOW, w=8); text(cv, "40 BREADS OR I TELL", 0, 0, 78, INK); cv.restore()
        k = smooth(t / .5)
        for a, b in (((230, 800), (690, 860)), ((690, 860), (460, 1300))):
            cv.drawPath(poly([a, (lerp(a[0], b[0], k), lerp(a[1], b[1], k))], close=False), strokep(RED, 11)); draw(cv, ell(*a, 16, 16), RED, w=6)
        draw(cv, ell(460, 1300, 16, 16), RED, w=6)
    return Scene(2.7, bg=[(.6, studio((14, 60, 70), (6, 30, 44)))], actors=[Prop(board, x=0, y=0, z=1)], fg=[rec], vig=50, cam=Cam((440, 1080, 1.0), (500, 1140, 1.14)),
                 items=[big("HE HUGS HIS HUMAN'S PHOTO.", 0, 385, 150, until=1.35), big("THE PIGEON KNOWS.", 1.35, 385, 175, YELLOW)])


BP = Bird(0, 0, .85); BP.expr.set(-1, "angry")


class Shade(Bird):
    """The anonymous witness: a black silhouette until the light turns on."""
    lit = 1e9

    def draw(self, cv, t):
        if t >= self.lit: return super().draw(cv, t)
        p = skia.Paint(ColorFilter=skia.ColorFilters.Blend(C((14, 10, 30)), skia.BlendMode.kSrcIn)); cv.saveLayer(None, p); super().draw(cv, t); cv.restore()


def s3():
    """The anonymous witness."""
    T = 1.55
    b = Shade(400, 1640, 2.1); b.lit = T; b.z = 3; b.talks = [(0, 3)]; b.rot.k = [(i * .18, 3 if i % 2 else -3) for i in range(9)] + [(T, 0), (2.9, 0)]; b.flap = [(T, T + .5)]
    def back(cv, t):
        if t < T: sky(cv, (60, 120, 240), (110, 190, 255), 300, 1700)
        else: rays((255, 150, 40), (255, 190, 80))(cv, t)
    q = Prop(bread, x=730, y=1560, s=1.9, z=4); q.at(-1, hide=1 + T); q.rot.k = [(0, -20), (3, 10)]
    q2 = Prop(bread, x=170, y=1600, s=1.7, z=4); q2.at(-1, hide=1 + T)
    return Scene(2.9, bg=[(.6, back)], actors=[b, q, q2, pow_(T, 470, 1150, 1.3)], fg=[rec, lambda cv, t: lower("ANONYMOUS", "NOT a pigeon", .15)(cv, t) if t < T else None], vig=30, cam=Cam((470, 1160, 1.0), (470, 1170, 1.06), shake=(T, T + .25, 14)),
                 items=[big("\"i saw NOTHING. coo.\"", 0, 385, 160, until=T), big("WHO HIT THE LIGHTS?!", T, 385, 165, YELLOW)])


def s4():
    """Reenactment with terrible actors."""
    T = 1.5
    k = Human(KENJI, 250, 1850, .88, seed=.9); k.z = 4; k.at(-1, pose="paws", expr="intense", talk=1.2, walk=.9).at(T, pose="paws", expr="joy", talk=1.2); k.prop.set(-1, catcost); k.x.k = [(0, 90), (.9, 270)]
    g = Human(GERALD, 720, 1850, .82, seed=.3); g.z = 3; g.at(-1, pose="cheer", expr="neutral").at(T, pose="cheer", expr="shout", talk=1.2); g.prop.set(-1, beak)
    P = []
    for i in range(6): q = Prop(bread, x=0, y=0, s=1.1, z=5); q.x.k = [(0, 300 + i * 24), (.9, 440 + i * 24)]; q.y.k = [(0, 1830 - i * 54)]; q.rot.k = [(0, (i % 3) * 14 - 14), (2.8, (i % 3) * -14 + 14)]; P.append(q)
    return Scene(2.9, bg=[(.9, plaza)], actors=[k, g] + P, vig=15, cam=Cam((470, 1180, 1.0), (450, 1220, 1.08)),
                 items=[cap("REENACTMENT (low budget)", 0, 620, 60, bg=WHITE), big("\"meow. i am a CAT.\"", 0, 385, 165, until=T), big("GERALD: \"...coo?\"", T, 385, 165, YELLOW)])


def s5():
    """He ate all 40 and sat on the proof."""
    T = 1.6
    def fat(cv, t):
        y = -max(0, 420 * math.sin(math.pi * min(1, max(0, (t - .95) / (T - .95))))) if t > .95 else 0
        sq = 1 + (.16 * math.exp(-(t - T) * 5) * math.cos((t - T) * 22) if t > T else .02 * math.sin(t * 8))
        cv.translate(0, y); cv.scale(sq, 2 - sq)
        for sd in (-1, 1): cv.drawPath(poly([(sd * 70, -30), (sd * 74, 0), (sd * 120, 0)], close=False), strokep((255, 140, 125), 16))
        draw(cv, ell(0, -290, 350, 285), GREY_, w=12); cv.drawOval(skia.Rect(-190, -330, 230, -30), fillp((196, 202, 218)))
        for sd in (-1, 1): a = 18 * math.sin(t * 18); draw(cv, blob([(sd * 320, -330), (sd * 420, -380 + a), (sd * 400, -270 + a), (sd * 310, -240)]), (118, 124, 142), w=9)
        draw(cv, ell(0, -560, 130, 110), GREY_, w=11)
        for sd in (-1, 1): draw(cv, ell(sd * 48, -580, 30, 32), (255, 140, 60), w=7); draw(cv, ell(sd * 48, -580, 11, 14), INK, w=0)
        draw(cv, poly([(-34, -556), (34, -556), (0, -500)]), (250, 205, 70), w=8); santahat(cv, t, 0, -665, .85)
        for i in range(5): cv.drawCircle(-150 + i * 80, -380 + (i * 53) % 90, 12, fillp((206, 132, 66)))
    cam_ = Prop(camcorder, x=470, y=1690, s=1.2, z=5); cam_.hidden = [(T, 9)]
    sh = []
    for i in range(10):
        a = math.pi * (1.05 + .1 * i); q = Prop(lambda cv, t, i=i: draw(cv, poly([(-34, 20), (0, -34), (36, 24)]), ((60, 54, 80), (150, 210, 255))[i % 2], w=7), x=470, y=1690, z=8); q.hidden = [(-9, T)]
        q.x.k = [(T, 470), (T + .9, 470 + 620 * math.cos(a))]; q.y.k = [(T, 1690), (T + .35, 1690 + 500 * math.sin(a)), (T + .9, 2100)]; q.rot.k = [(T, 0), (T + .9, 500)]; sh.append(q)
    from_l = Prop(fat, x=470, y=1720, s=1.0, z=6)
    return Scene(3.1, bg=[(.85, roof)], actors=[cam_, from_l, pow_(T, 470, 1640, 1.6)] + sh, vig=15, cam=Cam((470, 1190, 1.0), (470, 1200, 1.06), shake=(T, T + .4, 24)),
                 items=[big("HE ATE ALL 40.", 0, 385, 190, until=T), big("*CRUNCH*", T, 385, 230, YELLOW, until=T + .55), big("HE SAT ON THE PROOF.", T + .55, 385, 165)])


from ep59 import santahat


def s6():
    """The cat relaxes... and sees himself on TV."""
    T = 1.5
    c = Cat(300, 1870, 1.0, hat="santa", seed=1.0); c.z = 5; c.at(-1, expr="smug").at(T, expr="shock", talk=.8); c.look.k = [(0, (0, 0)), (T, (.9, -.6))]
    m = Human(MOM, 740, 2040, .86, seed=.2); m.z = 6; m.at(-1, hide=1 + T + .55); m.at(-1, pose="cam", expr="joy", talk=5); m.x.k = [(T + .55, 1120), (T + .85, 750)]; m.prop.set(-1, handcam)
    def tv(cv, t):
        draw(cv, rrect(390, 800, 900, 1180, 24), (50, 40, 70), w=12); cv.save(); cv.clipPath(rrect(420, 830, 870, 1150, 12), doAntiAlias=True)
        if t < T:
            rays((40, 170, 220), (90, 210, 250), 645, 990)(cv, t); text(cv, "CASE", 645, 930, 130, WHITE, stroke=16); text(cv, "CLOSED", 645, 1060, 130, YELLOW, stroke=16)
        else:
            cv.drawPaint(fillp((255, 92, 150))); cv.save(); cv.translate(540, 1170); cv.scale(.62, .62); SC.render(cv, t); cv.restore(); cv.save(); cv.translate(760, 1010); cv.rotate(8); cv.scale(.85, .85); photo(cv, t); cv.restore()
            draw(cv, rrect(420, 1092, 870, 1150, 0), RED, w=0); text(cv, "ON EVERY CHANNEL", 645, 1120, 46, WHITE)
        cv.restore(); draw(cv, rrect(600, 1180, 690, 1240, 4), (50, 40, 70), w=9); draw(cv, rrect(380, 1240, 910, 1600, 12), (190, 110, 70), w=10)
    return Scene(3.8, bg=[(.85, den)], actors=[Prop(tv, x=0, y=0, z=1), c, m], vig=30, cam=Cam((470, 1190, 1.0), (500, 1190, 1.07), shake=(T, T + .25, 12)),
                 items=[big("NO PROOF. NO CRIME.", 0, 385, 165, until=T), big("WAIT. WHO FILMED THIS?", T, 385, 155, until=T + .75), big("MOM: \"SEASON 2, honey?\"", T + .75, 385, 155, YELLOW)])


SC = Cat(0, 0, 1.0, hat="santa", seed=2.0); SC.at(-1, expr="sleep")


def s7():
    """Loop: back in the bakery. Now everybody knows."""
    def sign(cv, t): cv.rotate(3 * math.sin(t * 4)); draw(cv, rrect(-230, -70, 230, 70, 10), WHITE, w=9); text(cv, "4,000 PLEASE", 0, 0, 84, RED)
    q = Prop(sign, x=650, y=1690, s=1.0, z=9)
    return Scene(3.7, bg=[(.85, bakery)], actors=shop() + [q] + rain(9), vig=15, cam=Cam((500, 1150, 1.0), (490, 1160, 1.08)),
                 items=[big("NOW THE WHOLE TOWN KNOWS.", 0, 355, 150), CS(["your price to stay quiet?", "(his was 40 breads)"], .9, 540, 64, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def coo(m, t, g=.6, f0=430):
    d = .5; tt = np.arange(int(d * music.SR)) / music.SR; u = tt / d
    f = f0 * (1 + .12 * np.sin(np.pi * u) + .03 * np.sin(2 * np.pi * 24 * tt)); m._add(np.sin(2 * np.pi * np.cumsum(f) / music.SR) * np.sin(np.pi * u) * .45, t, g)


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("carol_of_the_bells", 0, s[1], style="triumph", bpm=204)
    m.cue("god_rest_ye", s[1], s[2], style="tension", bpm=150)
    m.cue("silent_night", s[2], s[3], style="sneaky", bpm=168, minor=True)
    m.cue("we_wish_you", s[3], s[3] + 1.55, style="musicbox", bpm=150, minor=True)
    m.cue("deck_the_halls", s[3] + 1.6, s[4], style="triumph", bpm=214)
    m.cue("jingle_bells", s[4], s[5], style="sneaky", bpm=184)
    m.cue("joy_to_the_world", s[5], s[5] + 1.6, style="jolly", bpm=190)
    m.cue("deck_the_halls", s[6], s[6] + 1.5, style="jolly", bpm=200)
    m.cue("carol_of_the_bells", s[6] + 1.6, s[7], style="tension", bpm=200)
    m.cue("carol_of_the_bells", s[7], end, style="triumph", bpm=204)
    for i in range(4): m.sfx("thud", .1 + i * .4, .35)
    m.sting(s[1] + .45, "ding", .5); m.sting(s[1] + 1.35, "sad", .6)
    m.sfx("thud", s[2] + .05, .6); m.sfx("boom", s[2] + 1.35, .7)
    coo(m, s[3] + .9, .9); m.sfx("slam", s[3] + 1.55, .9); coo(m, s[3] + 1.9, .8, 560)
    meow(m, s[4] + .3, .35); coo(m, s[4] + 1.7, .7, 250)
    coo(m, s[5] + .3, .8, 240); m.sfx("whoosh", s[5] + .95, .6); m.sfx("boom", s[5] + 1.6, 1.1); m.sfx("slam", s[5] + 1.61, .9); m.sting(s[5] + 2.2, "fanfare", .6)
    m.sfx("scratch", s[6] + 1.45, .7); meow(m, s[6] + 1.6, .7); m.sting(s[6] + 2.3, "chime", .7)
    meow(m, s[7] + .4, .4); m.sting(s[7] + 1.0, "question", .5)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep72", scenes, score, check="--check" in sys.argv)
