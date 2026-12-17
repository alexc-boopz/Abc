import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, santahat, meow, YELLOW, RED
from ep62 import Crab

# Part 69: A PIGEON ADOPTED HIM. FORMAT: Pigeon rivalry. The box went to the wrong address: Kenji is the pigeon's pet.
# Bread, tricks, walkies, a human show he loses to a mop. The pigeon finally opens the cage... and he won't leave.

GOLD = (255, 206, 70); CORAL, CORAL2 = (255, 124, 104), (236, 84, 92); CREAM = (255, 244, 220)
POSES["bars"] = ((150, -400), (150, -400)); POSES["lounge"] = ((205, -560), (205, -560)); POSES["pull"] = ((200, -300), (120, -300))
SN = Snow(90, seed=4)


# ---------------------------------------------------------------- sets
def loft(dark=0.0):
    """The pigeon's rooftop flat: coral wall, round night window, giant bread loaf art, mustard floor."""
    def f(cv, t):
        q = lambda c: tuple(int(lerp(a, b, dark)) for a, b in zip(c, (40, 30, 90)))
        sky(cv, q(CORAL), q(CORAL2), 0, 1650)
        for i in range(-2, 10): draw(cv, rrect(i * 170, 1330, i * 170 + 130, 1620, 10), q((214, 64, 84)), w=0)
        cv.drawRect(skia.Rect(-600, 1300, 1700, 1330), fillp(q(CREAM)))
        draw(cv, ell(850, 900, 200, 200), q(CREAM), w=10)
        cv.save(); cv.clipPath(ell(850, 900, 168, 168), doAntiAlias=True)
        sky(cv, (36, 40, 120), (110, 90, 190), 720, 1070); moon(cv, 910, 810, 28); skyline(cv, t, base=1090); SN(cv, t); cv.restore()
        cv.drawPath(ell(850, 900, 168, 168), strokep(INK, 8)); cv.drawPath(poly([(850, 735), (850, 1065)], close=False), strokep(q(CREAM), 12))
        string_lights(cv, t, [(-60, 640), (460, 690), (1140, 630)], sag=36, n_per=8)
        ground(cv, 1640, q((255, 196, 84)), q((224, 146, 60))); draw(cv, ell(420, 1780, 520, 110), q((40, 170, 176)), w=9); cv.drawPath(ell(420, 1776, 440, 82), strokep(q(CREAM), 10))
    return f


def park(cv, t):
    """Lilac snowy park scrolling by."""
    sky(cv, (150, 170, 255), (255, 214, 240), 0, 1500)
    for i in range(9):
        x = (i * 260 - t * 60) % 2100 - 400; draw(cv, poly([(x, 1000 - 60 * (i % 3)), (x - 130, 1450), (x + 130, 1450)]), (40, 160, 150), w=8)
        draw(cv, poly([(x, 1000 - 60 * (i % 3)), (x - 46, 1160 - 40 * (i % 3)), (x, 1135 - 40 * (i % 3)), (x + 46, 1160 - 40 * (i % 3))]), WHITE, w=6)
    ground(cv, 1430, WHITE, (204, 222, 250)); cv.drawRect(skia.Rect(-600, 1640, 1700, 1900), fillp((176, 196, 236)))


def stage(cv, t):
    sky(cv, (44, 70, 200), (70, 110, 236), 0, 1700)
    for i in range(-3, 12): cv.drawRect(skia.Rect(i * 130, -200, i * 130 + 60, 1650), fillp((30, 50, 160), 130))
    for x in (120, 820): cv.drawPath(poly([(x - 60, -100), (x + 60, -100), (x + 330, 1700), (x - 330, 1700)]), fillp((255, 240, 170), 44))
    string_lights(cv, t, [(-60, 640), (460, 700), (1140, 640)], sag=36, n_per=8)
    ground(cv, 1640, (250, 200, 80), (220, 150, 60))


# ---------------------------------------------------------------- cast and props
class Bird(Pigeon):
    """The pigeon in a Santa hat."""
    def draw(self, cv, t):
        super().draw(cv, t); santahat(cv, t, 72, -284 + 2 * math.sin((t + self.seed) * 2.4), .5)


def coll(cv, hand_r, hand_l, t):      # red pet collar with a bell
    cv.drawPath(poly([(-70, -412), (0, -398), (70, -412)], close=False), strokep(INK, 34)); cv.drawPath(poly([(-70, -412), (0, -398), (70, -412)], close=False), strokep(RED, 21)); draw(cv, ell(0, -376, 20, 20), GOLD, w=6)


class Cage(Actor):
    """Golden birdcage with a human inside. Origin at the bottom centre."""
    def __init__(self, x, y, s, who=KENJI, z=5, name="KENJI", seed=.9, shades=False):
        super().__init__(x, y, s); self.z = z; self.name = name; self.open = Track(0.0); self.k = Human(who, 0, -50, .98, seed=seed); self.k.prop.set(-9, coll); self.shades = shades

    def bar(self, cv, pts, w=15):
        p = poly(pts, close=False); cv.drawPath(p, strokep(INK, w + 12)); cv.drawPath(p, strokep(GOLD, w))

    def dome(self, cv, k, w=13):
        p = skia.Path(); p.moveTo(k * 330, -640); p.cubicTo(k * 330, -860, k * 150, -960, 0, -985); cv.drawPath(p, strokep(INK, w + 11)); cv.drawPath(p, strokep(GOLD, w))

    def draw(self, cv, t):
        shadow(cv, 0, 6, 380, a=90)
        bk = skia.Path(); bk.moveTo(-330, -20); bk.lineTo(-330, -640); bk.cubicTo(-330, -860, -150, -960, 0, -985); bk.cubicTo(150, -960, 330, -860, 330, -640); bk.lineTo(330, -20); bk.close()
        cv.drawPath(bk, fillp((90, 30, 80), 80))
        for k in (-.66, -.33, 0, .33, .66): self.dome(cv, k, 9); self.bar(cv, [(k * 330, -640), (k * 330, -30)], 9)
        draw(cv, rrect(-350, -62, 350, 0, 16), shade(GOLD, .86), w=10)
        self.k.render(cv, t)
        if self.shades:
            cv.save(); cv.translate(0, -50 - 560 * .98 - 14)
            for sd in (-1, 1): draw(cv, rrect(sd * 72 - 56, -46, sd * 72 + 56, 40, 20), INK, w=0); cv.drawPath(poly([(sd * 72 - 30, 16), (sd * 72 + 4, -22)], close=False), strokep(WHITE, 8, 170))
            cv.drawPath(poly([(-30, -18), (30, -18)], close=False), strokep(INK, 14)); cv.restore()
        for k in (-1, 1): self.dome(cv, k, 17); self.bar(cv, [(k * 330, -640), (k * 330, -20)], 17); self.bar(cv, [(k * 262, -700), (k * 262, -20)], 13)
        self.bar(cv, [(-330, -700), (-262, -700)], 12); self.bar(cv, [(262, -700), (330, -700)], 12)
        cv.save(); cv.translate(196, 0); cv.scale(lerp(1, -.45, self.open(t)), 1)
        for x in (0, -98, -196, -294, -392): self.bar(cv, [(x, -300), (x, -40)], 13)
        self.bar(cv, [(6, -306), (-398, -306)], 15); self.bar(cv, [(6, -40), (-398, -40)], 13); cv.restore()
        draw(cv, rrect(-366, -30, 366, 30, 16), GOLD, w=10)
        draw(cv, rrect(-170, -24, 170, 86, 14), CREAM, w=9); text(cv, self.name, 0, 32, 84, INK)
        cv.drawPath(ell(0, -1020, 34, 36), strokep(INK, 26)); cv.drawPath(ell(0, -1020, 34, 36), strokep(GOLD, 13))


def bread(cv, t):
    draw(cv, blob([(-60, 20), (-64, -22), (-20, -46), (44, -38), (66, 4), (34, 40), (-24, 42)]), (206, 132, 66), w=8)
    for x in (-26, 8): cv.drawPath(poly([(x, -26), (x + 18, 14)], close=False), strokep((255, 220, 150), 9))


def crumbs(throws, gx, gy, x0, y0, dur=.5):
    """Bread arcs from (x0, y0) to (gx, gy), then bounces off."""
    def f(cv, t):
        for i, a in enumerate(throws):
            u = (t - a) / dur
            if not 0 <= u <= 2: continue
            if u <= 1: x, y = lerp(x0, gx, u), lerp(y0, gy, u) - 300 * u * (1 - u)
            else: v = u - 1; x, y = gx + 170 * v * (1 if i % 2 else -1), gy - 220 * v + 900 * v * v
            cv.save(); cv.translate(x, y); cv.rotate(u * 420); cv.scale(1.15, 1.15); bread(cv, t); cv.restore()
    return Prop(f, x=0, y=0, z=9)


def leash(a, b, c=RED):
    def f(cv, t):
        p0, p1 = a(t), b(t); p = skia.Path(); p.moveTo(*p0); p.quadTo((p0[0] + p1[0]) / 2, max(p0[1], p1[1]) + 70, *p1); cv.drawPath(p, strokep(INK, 20)); cv.drawPath(p, strokep(c, 10))
    return Prop(f, x=0, y=0, z=9)


def mop(cv, t):
    draw(cv, rrect(-13, -560, 13, -200, 8), (190, 120, 70), w=8)
    for i in range(-5, 6): cv.drawPath(poly([(i * 7, -220), (i * 19 + 5 * math.sin(t * 4 + i), -6)], close=False), strokep(INK, 32))
    for i in range(-5, 6): cv.drawPath(poly([(i * 7, -220), (i * 19 + 5 * math.sin(t * 4 + i), -6)], close=False), strokep(CREAM if i % 2 else WHITE, 21))
    for sd in (-1, 1): draw(cv, poly([(0, -232), (sd * 62, -268), (sd * 62, -196)]), RED, w=7)
    draw(cv, ell(0, -232, 18, 18), shade(RED, .8), w=6)


def hop(a, y, h, p, n=24):
    a.y.k = [(i * p, y - (h if i % 2 else 0)) for i in range(n)]


# ---------------------------------------------------------------- scenes
def s0():
    c = Cage(350, 1700, 1.0); c.k.at(-1, pose="bars", expr="shout", talk=5); c.rot.k = [(i * .16, 2.2 if i % 2 else -2.2) for i in range(18)]
    b = Bird(835, 1830, 1.15, flip=True); b.z = 8; b.flap = [(0, 5)]
    return Scene(2.2, bg=[(.85, loft())], actors=[c, b, crumbs([-.3, .25, .8, 1.35], 420, 1080, 740, 1500)], vig=20, cam=Cam((480, 1010, 1.07), (490, 985, 1.0), shake=(0, .5, 10)),
                 items=[dict(big("A PIGEON ADOPTED HIM.", 0, 385, 165), pop=False), dict(cap("(wrong address. he was in the box.)", 0, 530, 58, bg=WHITE), pop=False)])


def s1():
    """Feeding time."""
    T = 1.3
    k = Human(KENJI, 400, 2080, 1.35, seed=.9); k.prop.set(-9, coll); k.at(-1, pose="shrug", expr="angry", talk=1.1).at(.45, expr="shock").at(.75, expr="angry").at(T, pose="hold", expr="neutral").at(T + .55, pose="cheer", expr="joy", talk=.8)
    def chew(cv, t):
        if t < T - .05: return
        cv.save(); cv.translate(400, 1770 if t < T + .55 else 1000); cv.scale(1.5, 1.5)
        if t < T + .55: cv.rotate(8 * math.sin(t * 40)); bread(cv, t)
        cv.restore()
    b = Bird(850, 1860, 1.05, flip=True); b.z = 8; b.flap = [(0, .5), (.7, 1.1)]
    return Scene(2.7, bg=[(.6, rays((40, 170, 110), (84, 206, 140), 420, 1200))], actors=[k, Prop(chew, x=0, y=0, z=8), b, crumbs([0.0, .5], 430, 1230, 780, 1560, .4)], vig=20, cam=Cam((480, 1190, 1.0), (470, 1180, 1.08), shake=(.4, .6, 12)),
                 items=[big("\"STOP THROWING BREAD!\"", 0, 385, 150, until=T), big("\"...IS THAT SOURDOUGH?\"", T, 385, 148, YELLOW)])


def s2():
    """He learned a trick."""
    T = 1.35
    c = Cage(330, 1780, .95); c.k.at(-1, pose="idle", expr="neutral").at(.75, expr="worried", talk=.45, pose="wave").at(T, expr="shock")
    h = Human(HANA, 830, 1980, .92, seed=.4, flip=True); h.z = 7; h.at(-1, hide=1 + T).at(T, pose="panic", expr="joy", talk=2); hop(h, 1980, 50, .17)
    b = Bird(820, 1800, 1.15, flip=True); b.z = 8; b.at(T, hide=9)
    cr = Prop(lambda cv, t: (draw(cv, rrect(-60, -60, 60, 60, 16), (250, 200, 110), w=9), [cv.drawCircle(x, y, 6, fillp(INK)) for x in (-26, 26) for y in (-26, 26)]), x=640, y=1370, s=1.0, z=9); cr.rot.k = [(i * .2, 10 if i % 2 else -10) for i in range(9)]; cr.at(T, hide=9)
    return Scene(2.7, bg=[(.6, rays((20, 170, 200), (70, 206, 226), 480, 1250))], actors=[c, h, b, cr, pow_(T, 830, 1200, 1.2)], vig=20, cam=Cam((480, 1130, 1.0), (500, 1130, 1.07), shake=(T, T + .2, 10)),
                 items=[cap("pigeon: \"say hello.\"", 0, 385, 78, bg=WHITE, until=.75), big("\"...hello.\"", .75, 385, 200, until=T), big("\"IT TALKS!!\"", T, 385, 215, YELLOW)])


def s3():
    """The other pet."""
    T = 1.4
    c = Cage(330, 1760, .92); c.k.at(-1, pose="bars", expr="worried", talk=.9).at(.75, expr="shock"); c.k.look.k = [(0, (.9, 0)), (9, (.9, 0))]
    g = Cage(800, 1860, .92, GERALD, z=7, name="GERALD", seed=.2); g.y.k = [(0, 2900), (.5, 2900), (.75, 1860)]; g.k.at(-1, pose="idle", expr="smile").at(T, pose="shrug", expr="joy", talk=1.1); g.k.look.k = [(0, (-.9, 0)), (9, (-.9, 0))]
    return Scene(2.8, bg=[(.6, rays((250, 170, 40), (255, 200, 80), 520, 1250))], actors=[c, g, pow_(.72, 800, 1300, 1.1)], vig=20, cam=Cam((480, 1140, 1.0), (560, 1150, 1.06), shake=(.72, .95, 14)),
                 items=[cap("\"I have to ESCAPE!\"", 0, 385, 76, bg=WHITE, until=.75), big("\"GERALD?!\"", .75, 385, 210, until=T), big("\"8 YEARS. GREAT SNACKS.\"", T, 385, 145, YELLOW)])


def s4():
    """Walkies, and he isn't the only one."""
    T = 1.25
    k = Human(KENJI, 205, 1800, .78, seed=.9); k.prop.set(-9, coll); k.walks = [(0, T)]; k.at(-1, pose="hips", expr="angry").at(T + .15, pose="point", expr="shock", talk=.7)
    b = Bird(470, 1810, .85); b.z = 7; b.walks = [(0, T)]
    c = Cat(690, 1850, .58, hat="santa"); c.z = 7; c.x.k = [(0, 1300), (T - .25, 1300), (T + .15, 690)]; c.at(-1, expr="smug")
    m = Human(MOM, 910, 1800, .78, seed=.4, flip=True); m.prop.set(-9, coll); m.x.k = [(0, 1520), (T - .25, 1520), (T + .15, 910)]; m.walks = [(0, T + .15)]; m.at(-1, pose="idle", expr="smile").at(T + .6, pose="wave", expr="joy", talk=1.1)
    bg = lambda cv, t: park(cv, min(t, T) * 4)
    return Scene(2.9, bg=[(.85, bg)], actors=[k, b, c, m, leash(lambda t: (215, 1505), lambda t: (500, 1665)), leash(lambda t: (m.x(t) - 8, 1505), lambda t: (c.x(t), 1690), (70, 110, 240))], fg=[Snow(50, seed=3, near=True)], vig=20,
                 cam=Cam((470, 1240, 1.12), (540, 1230, 1.08)),
                 items=[big("WALKIES.", 0, 385, 230, until=T), big("\"MOM?!\"", T, 385, 220, until=T + .6), big("\"HI, HONEY!\"", T + .6, 385, 200, YELLOW)])


def s5():
    """The human show."""
    T = 1.35
    def pod(cv, t):
        for x, h, w, n, c in ((800, 120, 150, "3", (255, 150, 90)), (160, 210, 150, "2", (200, 214, 236)), (480, 330, 175, "1", GOLD)):
            draw(cv, rrect(x - w, 1760 - h, x + w, 1960, 10), c, w=10); text(cv, n, x, 1760 - h + 92, 140, INK)
    g = Human(GERALD, 480, 1440, .8, seed=.2); g.z = 6; g.prop.set(-9, coll); g.at(-1, pose="cheer", expr="joy", talk=1.2); hop(g, 1440, 44, .18)
    mp = Prop(mop, x=160, y=1552, s=.95, z=6); mp.rot.k = [(i * .24, 5 if i % 2 else -5) for i in range(14)]
    k = Human(KENJI, 800, 1645, .8, seed=.9); k.z = 6; k.prop.set(-9, coll); k.at(-1, pose="idle", expr="worried").at(T, pose="panic", expr="shout", talk=2); k.look.k = [(0, (-.9, 0)), (9, (-.9, 0))]
    cr = Crab(480, 1900, .9, z=8); cr.snap = [(0, 9)]
    return Scene(2.8, bg=[(.85, stage)], actors=[Prop(pod, x=0, y=0, z=5), g, mp, k, cr], vig=20, cam=Cam((480, 1180, 1.0), (520, 1200, 1.08), shake=(T, T + .25, 14)),
                 items=[cap("THE HUMAN SHOW. 1st: GERALD", 0, 385, 64, until=T), big("HE LOST TO A MOP.", T, 385, 180)])


def s6():
    """Freedom."""
    T, U = .95, 2.2
    c = Cage(380, 1700, 1.0); c.open.k = [(0, 0), (.15, 0), (.5, 1), (U, 1), (U + .18, 0)]
    c.k.at(-1, pose="bars", expr="shock").at(T, pose="think", expr="neutral", talk=1.0).at(U - .1, pose="pull", expr="smug")
    b = Bird(850, 1830, 1.1, flip=True); b.z = 8
    return Scene(3.4, bg=[(.85, loft(.45))], actors=[c, b], vig=40, cam=Cam((500, 1000, 1.0), (440, 1080, 1.12), shake=(U + .16, U + .4, 16)),
                 items=[cap("pigeon: \"go. be free.\"", 0, 385, 76, bg=WHITE, until=T), big("\"...WHAT'S THE RENT?\"", T, 385, 155, until=1.65), big("$0.", 1.65, 385, 260, YELLOW, until=U), big("HE LOCKED HIMSELF IN.", U, 385, 155)])


def s7():
    """Loop: same loft, same shot; now he throws the bread."""
    c = Cage(350, 1700, 1.0, shades=True); c.k.at(-1, pose="lounge", expr="joy", talk=1.0).at(1.3, expr="smug")
    b = Bird(835, 1830, 1.15, flip=True); b.z = 8; b.expr.set(-1, "angry"); b.flap = [(.5, .8), (1.15, 1.5), (1.85, 2.2), (2.5, 2.9), (3.2, 3.6)]; b.rot.k = [(0, 0), (.48, 0), (.6, 12), (.9, 0), (1.13, 0), (1.25, 12), (1.6, 0)]
    return Scene(3.9, bg=[(.85, loft())], actors=[c, b, crumbs([.05, .7, 1.4, 2.1, 2.8], 780, 1540, 540, 1140, .45)], vig=20, cam=Cam((490, 985, 1.0), (480, 1010, 1.07)),
                 items=[big("\"MORE SOURDOUGH!\"", 0, 350, 175), CS(["free rent. but it's a CAGE.", "YES or NO?"], .9, 560, 64, bg=GOLD)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    def coo(t, g=.6, f0=430):
        for d, f in ((0, f0), (.17, f0 * .84)):
            tt = np.arange(int(.2 * music.SR)) / music.SR; m._add(np.sin(2 * np.pi * f * tt + 3 * np.sin(2 * np.pi * 24 * tt)) * np.sin(np.pi * tt / .2) * .3, t + d, g)
    m.cue("deck_the_halls", 0, s[1], style="jolly", bpm=210)
    m.cue("god_rest_ye", s[1], s[1] + 1.25, style="tension", bpm=200)
    m.cue("silent_night", s[1] + 1.3, s[2], style="musicbox", bpm=120)
    m.cue("jingle_bells", s[2], s[2] + 1.3, style="sneaky", bpm=180)
    m.cue("joy_to_the_world", s[2] + 1.35, s[3], style="triumph", bpm=208)
    m.cue("carol_of_the_bells", s[3], s[3] + 1.35, style="tension", bpm=206)
    m.cue("we_wish_you", s[3] + 1.4, s[4], style="jolly", bpm=196)
    m.cue("jingle_bells", s[4], s[5], style="jolly", bpm=190, transpose=2)
    m.cue("joy_to_the_world", s[5], s[5] + 1.3, style="triumph", bpm=196)
    m.cue("we_wish_you", s[5] + 1.4, s[6], style="sneaky", bpm=200, minor=True)
    m.cue("silent_night", s[6], s[6] + 2.15, style="musicbox", bpm=96)
    m.cue("deck_the_halls", s[7], end, style="jolly", bpm=210)
    for q in (.2, .75, 1.3): m.sfx("thud", q, .5)
    coo(.35); coo(1.2)
    m.sfx("pop", s[1] + .4, .8); m.sfx("pop", s[1] + .9, .8); m.sfx("scratch", s[1] + 1.3, .5); m.sting(s[1] + 1.85, "chime", .7)
    coo(s[2] + .1); m.sting(s[2] + .78, "question", .6); m.sfx("boom", s[2] + 1.35, .5)
    m.sfx("slam", s[3] + .72, 1.0); m.sting(s[3] + 1.45, "ding", .6)
    for i in range(6): m.sleigh(s[4] + .1 + i * .2, .8)
    m.sfx("whoosh", s[4] + 1.05, .7); meow(m, s[4] + 1.3, .5); m.sting(s[4] + 1.85, "ding", .6)
    m.sting(s[5] + .05, "fanfare", .8); m.sfx("boom", s[5] + 1.35, .8)
    m.sfx("scratch", s[6] + .2, .4); coo(s[6] + .1); m.sting(s[6] + 1.65, "chime", .8); m.sfx("slam", s[6] + 2.36, 1.1); m.sting(s[6] + 2.5, "fanfare", .6)
    for q in (.05, .7, 1.4, 2.1, 2.8): m.sfx("pop", s[7] + q + .45, .6)
    coo(s[7] + .55, .7, 360); coo(s[7] + 1.2, .7, 340); m.sting(s[7] + .95, "question", .5)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep69", scenes, score, check="--check" in sys.argv)
