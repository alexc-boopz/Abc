import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, YELLOW, RED
from ep65 import lump, GOLD
from ep62 import Crab
from ep66 import gem, hold

# Part 67: THE CAT SOLD HIS FRIEND. FORMAT: Kenji actually wins. Mochi auctions Cole the diamond. Gerald and Hana bid
# millions, the crab bids 5 shrimp, Kenji has $4, and Mom keeps bidding by waving hello. Then an "expert" (Kenji in a
# cotton beard) calls it plastic, the room empties, and Kenji buys his friend for $4. Lot 2 is Kenji.

COAT = dict(KENJI, top=(244, 248, 252), top_sh=(206, 216, 232), hood=False)
POSES["bid"] = ((200, -720), (150, -270))
POSES["hug"] = ((146, -285), (146, -285))
POSES["tied"] = ((118, -250), (118, -250))
BERRY, BERRY2 = (214, 44, 110), (176, 28, 92)


# ---------------------------------------------------------------- sets
def stage(cv, t):
    """Raspberry auction room, cream arches, gold frames, turquoise floor."""
    sky(cv, BERRY, BERRY2, 0, 1700)
    for i in range(4):
        x = -90 + i * 330; draw(cv, rrect(x, 800, x + 240, 1560, 120), (255, 238, 214), w=10); draw(cv, rrect(x + 30, 850, x + 210, 1540, 90), (255, 206, 178), w=7)
    draw(cv, rrect(-200, 1560, 1300, 1600, 4), (255, 200, 60), w=9)
    ground(cv, 1600, (40, 196, 190), (20, 140, 150))
    string_lights(cv, t, [(-60, 520), (460, 560), (1140, 520)], sag=40, n_per=8)


def hall(cv, t):
    """The audience side: apricot wall, snowy windows, turquoise floor."""
    sky(cv, (255, 176, 110), (255, 206, 150), 0, 1700)
    for i in range(3):
        x = -20 + i * 390; draw(cv, rrect(x, 860, x + 270, 1380, 130), WHITE, w=10); draw(cv, rrect(x + 24, 886, x + 246, 1356, 110), (70, 130, 230), w=7)
        for j in range(9): cv.drawCircle(x + 50 + (j * 71) % 170 + 8 * math.sin(t * 2 + j), 930 + (j * 97 + t * 140) % 400, 9, fillp(WHITE))
        draw(cv, rrect(x + 128, 886, x + 142, 1356, 2), WHITE, w=0)
    ground(cv, 1560, (40, 196, 190), (20, 140, 150))


def chairs(y, s=1.0, off=0, n=5, c=(120, 60, 190)):
    def f(cv, t):
        for i in range(n):
            x = off + i * 250 * s
            for q in (-70, 70): cv.drawPath(poly([(x + q * s, y - 60 * s), (x + q * s, y + 80 * s)], close=False), strokep(INK, 26 * s))
            draw(cv, rrect(x - 100 * s, y - 250 * s, x + 100 * s, y - 40 * s, 44 * s), c, w=9); draw(cv, rrect(x - 70 * s, y - 220 * s, x + 70 * s, y - 80 * s, 30 * s), shade(c, 1.3), w=5)
    return f


def podium(cv, t):
    draw(cv, rrect(-250, 0, 250, 46, 10), (255, 200, 60), w=10); draw(cv, poly([(-220, 46), (220, 46), (190, 620), (-190, 620)]), (120, 60, 190), w=10)
    text(cv, "XMAS AUCTION", 0, 86, 62, GOLD); cv.translate(0, 34)
    draw(cv, ell(0, 210, 92, 92), (255, 238, 214), w=8)
    for dx, dy, r in ((-46, -20, 20), (-16, -48, 22), (20, -48, 22), (50, -20, 20)): cv.drawCircle(dx, 210 + dy, r, fillp((120, 60, 190)))
    cv.drawOval(skia.Rect(-40, 205, 44, 262), fillp((120, 60, 190)))


def gavel(hits):
    """Swings down at each time in hits."""
    def f(cv, t):
        a = 62
        for h in hits:
            if h - .16 <= t < h: a = 62 * (1 - smooth((t - h + .16) / .16)) - 4
            elif h <= t < h + .25: a = -4 + 66 * smooth((t - h) / .25)
        cv.save(); cv.rotate(a); draw(cv, rrect(-230, -14, 0, 14, 10), (214, 140, 70), w=8); draw(cv, rrect(-300, -74, -196, 74, 16), (160, 84, 44), w=9)
        for q in (-50, 34): cv.drawRect(skia.Rect(-296, q, -200, q + 14), fillp(GOLD))
        cv.restore(); draw(cv, ell(0, 0, 40, 34), WHITE, w=7)
    return f


def board(val):
    """Price board: val(t) -> text."""
    def f(cv, t):
        draw(cv, rrect(-330, -84, 330, 84, 18), (34, 26, 60), w=11); draw(cv, rrect(-310, -64, 310, 64, 10), None, GOLD, w=6); text(cv, val(t), 0, 0, 104, (120, 255, 150))
    return f


def paddle(s, c=WHITE, k=1.0, size=74):
    def f(cv, r, l, t):
        cv.save(); cv.translate(*r); cv.rotate(7 * math.sin(t * 13)); cv.scale(k, k)
        draw(cv, rrect(-13, -120, 13, 30, 8), (214, 140, 70), w=7); draw(cv, ell(0, -200, 108, 100), c, w=9); text(cv, s, 0, -200, size, INK); cv.restore()
        draw(cv, ell(r[0], r[1], 30, 30), KENJI["skin"], w=6)
    return f


def confetti(t0):
    def f(cv, t):
        u = t - t0
        if u < 0: return
        for i in range(44):
            x = (i * 173) % 1080 + 30 * math.sin(t * 4 + i); y = 560 + ((i * 241) % 900) * .9 + u * (330 + (i % 5) * 70) - 420
            cv.save(); cv.translate(x, y); cv.rotate(i * 40 + t * 260); cv.drawRect(skia.Rect(-17, -9, 17, 9), fillp((GOLD, WHITE, (60, 220, 210), (255, 110, 160))[i % 4])); cv.restore()
    return f


class Expert(Human):
    """Kenji in a lab coat and a cotton beard. off(t) = 0..1 peels the beard."""
    off = None
    def _head(self, cv, t, e):
        super()._head(cv, t, e); u = self.off(t) if self.off else 0
        for sd in (-1, 1): cv.drawPath(ell(sd * 62, -8, 56, 54), strokep(INK, 20)); cv.drawPath(ell(sd * 62, -8, 56, 54), strokep(GOLD, 9))
        cv.save(); cv.translate(120 * u, 60 * u); cv.rotate(-48 * u)
        j = 5 * math.sin(t * 15) if self.talking(t) else 0
        draw(cv, blob([(-140, 30), (-80, 66), (0, 56), (80, 66), (140, 30), (150, 130), (96, 230 + j), (0, 280 + j), (-96, 230 + j), (-150, 130)]), WHITE, w=8)
        draw(cv, ell(0, 100 + j, 34, 10 + abs(j) * 2.5), (130, 40, 55), w=6)
        for x, y in ((-80, 150), (-30, 200), (44, 190), (86, 140)): cv.drawPath(ell(x, y, 22, 16), strokep((200, 208, 224), 6))
        cv.restore()


def mochi(x, y, s, seed=1.0):
    c = Cat(x=x, y=y, s=s, hat="santa", seed=seed); c.acc = ("tie",); return c


# ---------------------------------------------------------------- scenes
def s0():
    k = Human(KENJI, 275, 2040, 1.12, seed=.9); k.z = 6; k.at(-1, pose="panic", expr="shout", talk=3.4); k.rot.k = [(i * .22, 5 if i % 2 else -4) for i in range(14)]; k.look.k = [(0, (.8, -.1)), (9, (.8, -.1))]
    c = mochi(850, 1480, .72); c.z = 3; c.at(-1, expr="smug")
    g = Prop(lambda cv, t: gem(cv, t), x=610, y=1395, s=1.15, z=5); g.y.k = [(0, 1395), (.2, 1395), (.3, 1330), (.42, 1395), (1.1, 1395), (1.2, 1330), (1.32, 1395)]
    return Scene(2.1, bg=[(.85, stage)], actors=[Prop(podium, x=780, y=1470, z=4), c, g, Prop(gavel((.18, .68, 1.18, 1.68)), x=985, y=1435, s=.58, z=7), k], vig=20, cam=Cam((480, 1240, 1.08), (500, 1230, 1.0), shake=(.0, .4, 14)),
                 items=[dict(big("THE CAT SOLD HIS FRIEND.", 0, 385, 150), pop=False), cap("(the friend is a ROCK.)", .6, 530, 68, bg=WHITE)])


def s1():
    """Three bids, three hits."""
    T, U = .95, 1.9
    R = [rays((40, 150, 240), (90, 190, 255)), rays((255, 150, 30), (255, 186, 80)), rays((20, 170, 130), (70, 206, 160))]
    bg = lambda cv, t: R[0 if t < T else 1 if t < U else 2](cv, t)
    a = Human(GERALD, 420, 2060, 1.15, seed=.3); a.at(-1, pose="bid", expr="shout", talk=1.9).at(T, hide=9); a.prop.set(-1, paddle("$2M", size=84))
    b = Human(HANA, 430, 2060, 1.15, seed=.5); b.at(0, hide=T).at(0, pose="idle", expr="intense").at(T, pose="bid", talk=.9, expr="joy").at(U, hide=9); b.prop.set(0, paddle("$3M", size=84))
    def tiny(cv, t):
        draw(cv, rrect(130, 1660, 690, 1960, 30), (120, 60, 190), w=11); draw(cv, rrect(170, 1700, 650, 1960, 24), (170, 110, 230), w=6)
        x, y = 800, 1560; cv.save(); cv.translate(x, y); cv.rotate(8 * math.sin(t * 13)); draw(cv, rrect(-12, 0, 12, 170, 8), (214, 140, 70), w=8); draw(cv, ell(0, -60, 116, 100), WHITE, w=9)
        for i in range(5):
            q = -64 + i * 32; cv.drawPath(ell(q, -60 + (i % 2) * 14, 17, 21), strokep((255, 120, 100), 11)); cv.drawCircle(q + 10, -76 + (i % 2) * 14, 4, fillp(INK))
        cv.restore()
    cr = Crab(410, 1670, 1.95, z=3); cr.at(0, hide=U); cr.snap = [(U, 9)]; cr.y.k = [(U, 1670), (U + .12, 1560), (U + .26, 1670)]
    ch = Prop(tiny, x=0, y=0, z=4); ch.at(0, hide=U)
    return Scene(3.0, bg=[(.6, bg)], actors=[a, b, ch, cr], vig=15, cam=Cam((460, 1220, 1.0), (470, 1230, 1.07), shake=(T, T + .15, 10)),
                 items=[big("\"2 MILLION!\"", 0, 385, 200, until=T), big("\"3 MILLION!\"", T, 385, 200, until=U), big("\"5 SHRIMP.\"", U, 385, 200), cap("(he is 4 inches tall.)", U + .4, 560, 66, bg=WHITE)])


def s2():
    c = mochi(440, 1800, 1.5, seed=1.7); c.z = 3; c.at(-1, expr="shock").at(1.0, expr="stare", talk=.8); c.rot.k = [(i * .12, 2 if i % 2 else -2) for i in range(9)] + [(1.1, 0)]
    def drool(cv, t):
        u = smooth(t / 1.1); draw(cv, blob([(462, 1430), (486, 1430), (492, 1450 + 190 * u), (474, 1480 + 210 * u), (456, 1450 + 190 * u)]), (150, 226, 255), w=6)
    return Scene(1.9, bg=[(.6, rays((240, 60, 130), (255, 110, 160)))], actors=[c, Prop(drool, x=0, y=0, z=4), Prop(gavel((.95, 1.35)), x=840, y=1650, s=1.15, z=6), pow_(.95, 520, 1650, .8)], vig=15, cam=Cam((450, 1270, 1.0), (450, 1300, 1.1), shake=(.95, 1.2, 14)),
                 items=[big("SHRIMP?!", 0, 385, 210, until=.95), big("GOING ONCE!", .95, 385, 195), cap("(he'd do it for 4.)", 1.15, 560, 70, bg=WHITE)])


def s3():
    """Kenji's budget."""
    T = 1.0
    k = Human(KENJI, 400, 1960, 1.08, seed=.9); k.z = 3; k.at(0, pose="hold", expr="intense").at(T, pose="shrug", expr="worried", talk=1.2)
    def wallet(cv, r, l, t):
        if t < T:
            cv.save(); cv.translate(0, -335); cv.rotate(6 * math.sin(t * 26)); draw(cv, poly([(-110, -60), (0, -26), (110, -60), (110, 40), (0, 74), (-110, 40)]), (150, 84, 50), w=8); cv.drawPath(poly([(0, -26), (0, 74)], close=False), strokep(INK, 6)); cv.restore()
            for h in (r, l): draw(cv, ell(h[0] * 1.3, h[1], 30, 30), KENJI["skin"], w=6)
    k.prop.set(0, wallet)
    def stuff(cv, t):
        u = t - T
        for i in range(4):     # four $1 bills
            v = u - i * .07
            if v < 0: continue
            x = 180 + i * 180 + 40 * math.sin(v * 7 + i); y = min(1760 + (i % 2) * 60, 1350 + 420 * v); cv.save(); cv.translate(x, y); cv.rotate(14 * math.sin(v * 8 + i)); draw(cv, rrect(-84, -42, 84, 42, 6), (130, 210, 130), w=8); text(cv, "$1", 0, 0, 62, INK); cv.restore()
        if u > -.5:            # the moth that lives there
            v = u + .5; x, y = 420 + 330 * smooth(v / 1.4) + 30 * math.sin(v * 9), 1500 - 420 * smooth(v / 1.2) + 26 * math.sin(v * 13); f = abs(math.sin(t * 30))
            for sd in (-1, 1): draw(cv, blob([(x, y), (x + sd * (20 + 62 * f), y - 56), (x + sd * (26 + 70 * f), y + 14), (x + sd * 22, y + 34)]), (236, 214, 170), w=6)
            draw(cv, ell(x, y, 12, 32), (170, 130, 90), w=6)
    return Scene(2.5, bg=[(.8, hall)], actors=[k, Prop(stuff, x=0, y=0, z=5)], vig=15, cam=Cam((460, 1230, 1.06), (470, 1230, 1.0)),
                 items=[big("KENJI'S BUDGET:", 0, 385, 170, until=T), big("$4.", T, 400, 250), cap("(and a moth.)", T + .45, 640, 74, bg=WHITE)])


def s4():
    """Mom waves hello. Every wave is a bid."""
    H = [.55, 1.15, 1.75]; V = ["$3,000,000", "$10,000,000", "$20,000,000", "$40,000,000"]
    val = lambda t: V[sum(t >= h for h in H)]
    m = Human(MOM, 560, 1850, .92, seed=.4); m.z = 3; m.at(-1, pose="wave", expr="joy", talk=5); m.y.k = [(0, 1850)] + [kv for h in H for kv in ((h - .12, 1850), (h, 1790), (h + .12, 1850))]
    k = Human(KENJI, 190, 2060, .86, seed=.9); k.z = 6; k.at(0, pose="idle", expr="shock").at(1.2, pose="panic", expr="shout", talk=3); k.look.k = [(0, (.8, -.3)), (9, (.8, -.3))]
    b = Prop(board(val), x=470, y=890, s=1.0, z=8); b.s.k = [(0, 1)] + [kv for h in H for kv in ((h - .01, 1), (h + .06, 1.16), (h + .2, 1))]
    return Scene(3.7, bg=[(.8, hall)], actors=[Prop(chairs(1860, .9, 60), x=0, y=0, z=2), m, b, k, Prop(chairs(2010, 1.1, 480, 3, (230, 70, 110)), x=0, y=0, z=5)], vig=15, cam=Cam((470, 1230, 1.0), (500, 1240, 1.08), shake=(1.75, 2.0, 12)),
                 items=[big("MOM: \"HI, HONEY!\"", 0, 385, 170, until=1.95), big("MOM. STOP. WAVING.", 1.95, 385, 160), cap("(every wave is a BID.)", .75, 1490, 62, bg=WHITE)])


def s5():
    T = 1.35
    e = Expert(COAT, -260, 1950, 1.05, seed=.9); e.z = 4; e.x.k = [(0, -260), (.55, 380), (9, 380)]; e.at(0, pose="point", expr="intense", walk=.55, talk=1.3).at(T, hide=9)
    c = mochi(880, 1480, .62); c.z = 2; c.at(0, expr="stare").at(T, hide=9); pd = Prop(podium, x=800, y=1470, s=.92, z=3); pd.at(T, hide=9)
    gm = Prop(lambda cv, t: gem(cv, t, (-.8, 0)), x=680, y=1400, s=1.0, z=4); gm.at(T, hide=9)
    def lens(cv, t):
        if t < T: return
        rays((50, 70, 210), (84, 110, 240))(cv, t)
        cv.save(); cv.translate(460, 1250); cv.rotate(5 * math.sin(t * 5)); draw(cv, rrect(-40, 400, 40, 900, 30), (160, 84, 44), w=11)
        cv.drawCircle(0, 0, 420, fillp((214, 244, 255))); cv.save(); cv.clipPath(ell(0, 0, 420, 420), doAntiAlias=True); cv.translate(10 * math.sin(t * 40), 30); cv.scale(3.8, 3.8); gem(cv, t, (math.sin(t * 22) * .5, -.8)); cv.restore()
        for i in range(2):   # nervous sweat
            u = (t * 1.3 + i * .5) % 1; draw(cv, blob([(-250 + i * 480, -210 + 260 * u), (-222 + i * 480, -160 + 260 * u), (-250 + i * 480, -136 + 260 * u), (-278 + i * 480, -160 + 260 * u)]), (90, 190, 255), w=7)
        cv.drawCircle(0, 0, 420, strokep(INK, 56)); cv.drawCircle(0, 0, 420, strokep(GOLD, 34)); cv.restore()
    return Scene(3.4, bg=[(.85, stage)], actors=[c, pd, gm, e, Prop(lens, x=0, y=0, z=8)], vig=15, cam=Cam((470, 1230, 1.0), (470, 1240, 1.06), shake=(T, T + .2, 10)),
                 items=[big("\"STOP! I'M AN EXPERT.\"", .2, 385, 150, until=T), big("\"IT'S PLASTIC.\"", T, 385, 185), cap("\"worth: 3 dollars.\"", T + .85, 560, 78, bg=WHITE)])


def s6():
    T = 1.25
    e = Expert(COAT, 330, 1990, 1.0, seed=.9); e.z = 4; e.at(0, pose="idle", expr="neutral").at(T, pose="bid", expr="smug", talk=1.2); e.look.k = [(0, (-.8, 0)), (.5, (.9, 0)), (T, (0, 0))]
    e.off = lambda t: smooth((t - T) / .3); pd = paddle("$4", size=110); e.prop.set(0, lambda cv, r, l, t: pd(cv, r, l, t) if t > T + .1 else None)
    def roll(cv, t):   # a tumbleweed of tinsel
        x = 1150 - 560 * t; y = 1800 - 70 * abs(math.sin(t * 6)); cv.save(); cv.translate(x, y); cv.rotate(-t * 320)
        for i in range(9): cv.drawPath(ell(12 * math.cos(i * 2), 12 * math.sin(i * 3), 92 - i * 6, 40 + i * 6), strokep(INK if i == 0 else ((60, 190, 110), (250, 210, 70), (40, 150, 90))[i % 3], 9)); cv.rotate(40)
        cv.restore()
    return Scene(2.9, bg=[(.8, hall)], actors=[Prop(chairs(1780, .95, 80, 5), x=0, y=0, z=1), e, Prop(roll, x=0, y=0, z=3)], vig=15, cam=Cam((480, 1230, 1.0), (430, 1250, 1.12)),
                 items=[big("EVERYONE LEFT.", 0, 385, 180, until=T), big("\"FOUR DOLLARS.\"", T, 385, 185), cap("(the expert was KENJI.)", T + .5, 560, 68, bg=GOLD)])


def s7():
    k = Human(KENJI, 340, 1980, 1.08, seed=.9); k.z = 5; k.at(-1, pose="hug", expr="joy", talk=3); k.prop.set(-1, hold(gem, 2.0, 10)); k.y.k = [(i * .2, 1980 - (50 if i % 2 else 0)) for i in range(14)]
    c = mochi(850, 1480, .72); c.z = 3; c.at(-1, expr="shock")
    def stamp(cv, t):
        u = min(1, t / .14); cv.save(); cv.translate(770, 1660); cv.rotate(-12); cv.scale(2.4 - 1.4 * u, 2.4 - 1.4 * u); draw(cv, rrect(-220, -82, 220, 82, 14), WHITE, w=10); draw(cv, rrect(-202, -64, 202, 64, 8), None, RED, w=9); text(cv, "SOLD $4", 0, 2, 108, RED); cv.restore()
    return Scene(2.4, bg=[(.85, stage)], actors=[Prop(podium, x=800, y=1470, z=4), c, k, Prop(stamp, x=0, y=0, z=7)], fg=[confetti(-.6)], vig=15, cam=Cam((480, 1240, 1.07), (480, 1240, 1.0), shake=(.1, .4, 18)),
                 items=[big("KENJI ACTUALLY WON.", 0, 385, 160), cap("(it was a REAL diamond.)", .85, 535, 68, bg=GOLD)])


def s8():
    """Loop: the same podium, a new lot."""
    k = Human(KENJI, 275, 2040, 1.12, seed=.9); k.z = 6; k.at(-1, pose="tied", expr="shock").at(.5, expr="shout", talk=3.4); k.rot.k = [(i * .22, 5 if i % 2 else -4) for i in range(20)]; k.look.k = [(0, (.8, -.1)), (9, (.8, -.1))]
    def ribbon(cv, r, l, t):
        for y in (-400, -318, -236):
            p = skia.Path(); p.moveTo(-158, y); p.quadTo(0, y + 46, 158, y); cv.drawPath(p, strokep(INK, 48)); cv.drawPath(p, strokep(RED, 32))
        for sd in (-1, 1): draw(cv, blob([(0, -372), (sd * 96, -440), (sd * 128, -372), (sd * 96, -312)]), RED, w=8)
        draw(cv, ell(0, -374, 32, 32), (255, 96, 110), w=7)
    k.prop.set(-1, ribbon)
    c = mochi(850, 1480, .72); c.z = 3; c.at(-1, expr="smug")
    def tag(cv, t): cv.save(); cv.rotate(5 * math.sin(t * 5)); draw(cv, rrect(-130, -78, 130, 78, 12), (255, 250, 230), w=9); text(cv, "LOT 2", 0, -26, 66, RED); text(cv, "1 HUMAN", 0, 36, 54, INK); cv.restore()
    return Scene(4.0, bg=[(.85, stage)], actors=[Prop(podium, x=780, y=1470, z=4), c, Prop(tag, x=650, y=1385, z=5), Prop(gavel((.18, .68, 1.18, 2.2, 2.7, 3.2, 3.7)), x=985, y=1435, s=.58, z=7), k], vig=20, cam=Cam((480, 1230, 1.0), (480, 1240, 1.08)),
                 items=[big("NEXT: THE HUMAN.", 0, 385, 175), CS(["how much for him?", "BID in the comments"], .95, 570, 70, bg=GOLD)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7(), s8()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("deck_the_halls", 0, s[1], style="jolly", bpm=204)
    m.cue("god_rest_ye", s[1], s[1] + 1.9, style="triumph", bpm=196)
    m.cue("jingle_bells", s[1] + 1.9, s[2], style="sneaky", bpm=170)
    m.cue("carol_of_the_bells", s[2], s[3], style="tension", bpm=208)
    m.cue("silent_night", s[3], s[4], style="musicbox", bpm=120, minor=True)
    m.cue("we_wish_you", s[4], s[5], style="jolly", bpm=216)
    m.cue("god_rest_ye", s[5], s[5] + 1.35, style="sneaky", bpm=190)
    m.cue("carol_of_the_bells", s[5] + 1.35, s[6], style="tension", bpm=184)
    m.cue("jingle_bells", s[6] + 1.25, s[7], style="sneaky", bpm=184)
    m.cue("joy_to_the_world", s[7], s[8], style="triumph", bpm=200)
    m.cue("deck_the_halls", s[8], end, style="jolly", bpm=204)
    for a, hs in ((0, (.18, .68, 1.18, 1.68)), (s[2], (.95, 1.35)), (s[8], (.18, .68, 1.18, 2.2, 2.7, 3.2, 3.7))):
        for h in hs: m.sfx("slam", a + h, .55)
    m.sting(.65, "question", .5)
    for q in (0, .95): m.sfx("pop", s[1] + q, .9)
    m.sting(s[1] + 1.95, "ding", .8)
    m.sting(s[3] + 1.05, "sad", .7)
    for q in (.55, 1.15, 1.75): m.sting(s[4] + q, "ding", .8); m.sfx("pop", s[4] + q, .7)
    m.sfx("scratch", s[4] + 1.95, .6)
    m.sfx("slam", s[5] + .2, .7); m.sfx("boom", s[5] + 1.35, .7); m.sting(s[5] + 2.2, "sad", .6)
    m.bed("wind", s[6], s[6] + 1.25, .8); m.sfx("pop", s[6] + 1.3, 1.0); m.sting(s[6] + 1.75, "chime", .7)
    m.sfx("slam", s[7] + .12, 1.0); m.sting(s[7] + .15, "fanfare", .8); m.sting(s[8] + 1.0, "question", .5)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep67", scenes, score, check="--check" in sys.argv)
