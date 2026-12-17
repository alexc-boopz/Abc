import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import Chick, rays, pow_, chirp, meow, YELLOW, RED
from ep60 import timer, gift
from ep62 import Crab
from ep65 import lump

# Part 68: NOBODY WANTS TO BUY HIM. FORMAT: Against the clock. Kenji is a boxed toy on a shop shelf, 60 seconds before
# closing. The price falls to FREE, Mom already has one, a plain ROCK sells out. The baby chick buys him with its only
# crumb... and gives him to the cat, who returns him.

GOLD = (255, 214, 70); MINT, MINT2 = (96, 222, 190), (54, 190, 176); CRIM = (232, 48, 78)
POSES["glass"] = ((150, -560), (150, -560)); POSES["sit"] = ((90, -300), (90, -300))


# ---------------------------------------------------------------- sets
def shop(dark=0.0, shelf=True):
    """Mint toy shop with lemon stripes and a red shelf."""
    def f(cv, t):
        d = dark(t) if callable(dark) else dark; q = lambda c: tuple(int(lerp(a, b, d)) for a, b in zip(c, (28, 34, 84)))
        sky(cv, q(MINT), q(MINT2), 0, 1920)
        for i in range(-3, 12): cv.drawRect(skia.Rect(i * 150, -200, i * 150 + 70, 1900), fillp(q((255, 244, 170)), 120))
        draw(cv, rrect(-300, 655, 1500, 690, 4), q((255, 250, 235)), w=8)
        for i in range(8):     # balls and blocks on the back shelf
            x = -80 + i * 170; c = q(((255, 120, 80), (90, 120, 250), (250, 200, 50), (230, 80, 150))[i % 4])
            if i % 2: draw(cv, ell(x, 600, 52, 52), c, w=8); cv.drawPath(ell(x, 600, 20, 50), strokep(INK, 6))
            else: draw(cv, rrect(x - 50, 552, x + 50, 654, 10), c, w=8)
        if d < .5: string_lights(cv, t, [(-60, 740), (460, 790), (1140, 740)], sag=36, n_per=8)
    return f


def counter(y=1610, c=CRIM):
    return Prop(lambda cv, t: (draw(cv, rrect(-300, y, 1500, 2300, 4), shade(c, .8), w=10), draw(cv, rrect(-300, y - 14, 1500, y + 52, 8), c, w=10)), x=0, y=0, z=7)


def home(cv, t):
    """Violet living room, gold dots, orange rug."""
    sky(cv, (120, 84, 220), (164, 110, 236), 0, 1700)
    for i in range(12):
        for j in range(9): cv.drawCircle(-60 + i * 110 + (j % 2) * 55, 120 + j * 180, 13, fillp(GOLD, 150))
    ground(cv, 1600, (255, 160, 84), (226, 108, 66)); xmas_tree(cv, t, 800, 1640, 1.55)


# ---------------------------------------------------------------- props
def teddy(cv, t, c=(206, 140, 84)):
    for sd in (-1, 1): draw(cv, ell(sd * 62, -300, 36, 36), c, w=8); draw(cv, ell(sd * 84, -110, 34, 54), c, w=8); draw(cv, ell(sd * 54, -24, 46, 34), c, w=8)
    draw(cv, ell(0, -110, 92, 100), c, w=9); draw(cv, ell(0, -232, 92, 82), c, w=9); draw(cv, ell(0, -206, 40, 32), (250, 222, 180), w=6); draw(cv, ell(0, -220, 14, 10), INK, w=0)
    for sd in (-1, 1): cv.drawCircle(sd * 36, -250, 11, fillp(INK))


def robot(cv, t):
    draw(cv, rrect(-84, -190, 84, -20, 14), (110, 140, 250), w=9); draw(cv, rrect(-70, -320, 70, -200, 18), (170, 190, 255), w=9); draw(cv, rrect(-40, -150, 40, -80, 8), GOLD, w=6)
    for sd in (-1, 1): draw(cv, ell(sd * 30, -264, 17, 17), WHITE, w=6); cv.drawCircle(sd * 30 + 5, -264, 7, fillp(INK)); draw(cv, rrect(sd * 44 - 26, -24, sd * 44 + 26, 0, 6), (70, 80, 140), w=7)
    cv.drawPath(poly([(0, -320), (0, -364)], close=False), strokep(INK, 8)); draw(cv, ell(0, -372, 16, 16), CRIM, w=6)


def rock(cv, t):
    """The bestseller: coal with googly eyes."""
    lump(cv)
    for sd in (-1, 1): draw(cv, ell(sd * 22, -10, 19, 19), WHITE, w=5); cv.drawCircle(sd * 22 + 6 * math.sin(t * 9), -10 + 6 * math.cos(t * 9), 8, fillp(INK))


def tag(val, hits=()):
    def f(cv, t):
        cv.save(); cv.rotate(5 * math.sin(t * 6)); draw(cv, poly([(-150, 0), (-100, -84), (160, -84), (160, 84), (-100, 84)]), GOLD, w=10); draw(cv, ell(-104, 0, 15, 15), WHITE, w=6)
        s = val(t) if callable(val) else val; text(cv, s, 28, 0, 118 if len(s) < 4 else 84, CRIM); cv.restore()
    return f


class Boxed(Actor):
    """Kenji as a boxed doll: card back, doll, plastic window, labels. Origin at the bottom centre."""
    def __init__(self, x, y, s, z=5, low="NO JOB INCLUDED"):
        super().__init__(x, y, s); self.z = z; self.low = low; self.k = Human(KENJI, 0, 200, 1.1, seed=.9); self.sticker = None

    def draw(self, cv, t):
        draw(cv, rrect(-330, -900, 330, 0, 18), (70, 70, 210), w=12)
        cv.save(); cv.clipPath(rrect(-296, -775, 296, -118, 16), doAntiAlias=True); rays((84, 96, 236), (120, 140, 255), 0, -460)(cv, t); self.k.render(cv, t)
        for x in (-250, -180): cv.drawPath(poly([(x, -110), (x + 260, -790), (x + 290, -790), (x + 30, -110)]), fillp(WHITE, 46))
        cv.restore(); cv.drawPath(rrect(-296, -775, 296, -118, 16), strokep(INK, 11))
        draw(cv, rrect(-330, -900, 330, -785, 18), CRIM, w=10); text(cv, "KENJI", 0, -842, 96, WHITE, stroke=12)
        draw(cv, rrect(-330, -108, 330, 0, 12), GOLD, w=10); text(cv, self.low, 0, -54, 64, INK)
        if self.sticker: self.sticker(cv, t)


def shelfset(b, dark=0.0):
    return dict(bg=[(.85, shop(dark))])


def fist(k):  # banging on the window
    k.at(-1, pose="glass", expr="shout", talk=5); k.rot.k = [(i * .17, 5 if i % 2 else -5) for i in range(26)]; k.y.k = [(i * .17, 200 - (26 if i % 2 else 0)) for i in range(26)]


# ---------------------------------------------------------------- scenes
def s0():
    b = Boxed(410, 1610, 1.0); fist(b.k)
    td = Prop(teddy, x=860, y=1600, s=1.0, z=6); td.x.k = [(0, 860), (.35, 860), (.8, 1500)]; td.y.k = [(0, 1600), (.35, 1600), (.55, 1420), (.8, 1380)]; td.rot.k = [(.35, 0), (.8, 70)]
    rb = Prop(robot, x=860, y=1600, s=.95, z=6); rb.y.k = [(0, 700), (.9, 700), (1.15, 1600)]; rb.hidden = [(-1, .9)]; rb.x.k = [(0, 860), (1.6, 860), (2.0, 1500)]
    return Scene(2.2, bg=[(.85, shop())], actors=[b, td, rb, Prop(tag("$99"), x=760, y=1060, s=.95, z=8), counter()], fg=[timer(60, 54, 2.2)], vig=20, cam=Cam((480, 1000, 1.07), (490, 975, 1.0), shake=(0, .5, 10)),
                 items=[dict(big("NOBODY WANTS HIM.", 0, 385, 175), pop=False), dict(cap("the shop closes in 60 seconds.", 0, 530, 60, bg=WHITE), pop=False)])


def s1():
    """Pull the string: he talks."""
    T = 1.15
    b = Boxed(330, 1610, .92); b.k.at(-1, pose="idle", expr="neutral").at(.45, pose="cheer", expr="joy", talk=.7).at(T, pose="beg", expr="smile", talk=.6).at(T + .75, expr="shock")
    g = Human(GERALD, 840, 1960, 1.0, seed=.3, flip=True); g.z = 8; g.at(-1, pose="point", expr="neutral").at(T + .55, pose="shrug", expr="angry", talk=.8); g.x.k = [(0, 840), (.2, 840), (.4, 890), (.6, 840), (T, 840), (T + .2, 890), (T + .4, 840)]
    def string(cv, t):
        a = (590, 1400); e = (g.x(t) - 230, 1490); p = poly([a, e], close=False); cv.drawPath(p, strokep(INK, 16)); cv.drawPath(p, strokep(WHITE, 7)); draw(cv, ell(*e, 30, 30), None, GOLD, w=13)
    st = Prop(string, x=0, y=0, z=9); st.at(T + .5, hide=9)
    return Scene(2.9, bg=[(.85, shop())], actors=[b, counter(), g, st], fg=[timer(54, 46, 2.9)], vig=20, cam=Cam((480, 975, 1.0), (500, 1000, 1.06)),
                 items=[cap("PULL THE STRING, HE TALKS!", 0, 385, 66, until=.45), big("\"I HAVE A PLAN!\"", .45, 385, 180, until=T), big("\"LEND ME $5!\"", T, 385, 190, until=T + .75), big("GERALD: \"NO.\"", T + .75, 385, 190, YELLOW)])


def s2():
    """The price drops."""
    H = [.5, 1.0, 1.5]; V = ["$99", "$9", "9¢", "FREE"]
    val = lambda t: V[sum(t >= h for h in H)]
    b = Boxed(330, 1840, 1.0, z=3); b.k.at(-1, pose="sit", expr="worried").at(H[1], expr="shock").at(H[2], pose="panic", expr="shout", talk=2)
    g = Prop(tag(val), x=690, y=1540, s=1.7, z=8); g.s.k = [(0, 1.7)] + [kv for h in H for kv in ((h - .01, 1.7), (h + .07, 2.15), (h + .2, 1.7))]
    return Scene(2.9, bg=[(.6, rays((250, 90, 60), (255, 130, 80)))], actors=[b, g] + [pow_(h, 690, 1540, 1.5) for h in H], fg=[timer(46, 38, 2.9)], vig=20, cam=Cam((480, 1180, 1.0), (500, 1180, 1.08), shake=(1.5, 1.75, 16)),
                 items=[big("SALE!", 0, 385, 230, until=H[2]), big("HE'S FREE NOW.", H[2], 385, 190), cap("(plus a $20 gift card. please.)", 1.95, 545, 58, bg=WHITE)])


def s3():
    """His own mom walks in."""
    T = 1.25
    b = Boxed(310, 1610, .9); b.k.at(-1, pose="glass", expr="joy", talk=1.1).at(T, pose="sit", expr="sad"); b.k.look.k = [(0, (.9, 0)), (9, (.9, 0))]
    m = Human(MOM, 800, 1960, 1.02, seed=.4, flip=True); m.z = 8; m.x.k = [(0, 1400), (.5, 800), (T + 1.15, 800), (T + 1.6, 1500)]; m.walks = [(0, .5), (T + 1.15, T + 1.6)]; m.at(-1, pose="think", expr="neutral").at(T, pose="shrug", expr="smile", talk=1.1)
    return Scene(2.9, bg=[(.85, shop())], actors=[b, counter(), m], fg=[timer(38, 30, 2.9)], vig=20, cam=Cam((500, 975, 1.0), (480, 1000, 1.07)),
                 items=[big("\"MOM! BUY ME!\"", .1, 385, 185, until=T), cap("\"no thanks, honey.\"", T, 385, 76, bg=WHITE), big("\"I HAVE ONE AT HOME.\"", T + .6, 535, 125, YELLOW)])


def s4():
    """The toy next to him sells out: it's a rock."""
    T = 1.3
    h = Human(HANA, 250, 1960, .95, seed=.5); p = Pigeon(560, 1840, .85); c = Crab(835, 1850, 1.1)
    h.z, p.z, c.z = 4, 5, 6; h.at(-1, pose="cheer", expr="joy", talk=5); h.y.k = [(i * .2, 1960 - (60 if i % 2 else 0)) for i in range(16)]; p.y.k = [(i * .2, 1840 - (0 if i % 2 else 60)) for i in range(16)]; c.y.k = [(i * .16, 1850 - (50 if i % 2 else 0)) for i in range(19)]; c.snap = [(0, 9)]
    def rocks(cv, t):
        for x, y, s in ((250, h.y(t) - 840, 1.35), (560, p.y(t) - 350, 1.2), (835, c.y(t) - 330, 1.1)): cv.save(); cv.translate(x, y); cv.rotate(10 * math.sin(t * 10 + x)); cv.scale(s, s); rock(cv, t); cv.restore()
    b = Boxed(470, 1840, 1.0, z=3); b.at(-1, hide=1 + T); b.k.at(-1, expr="shock", pose="sit").at(T + .25, pose="facepalm", expr="shout", talk=2)
    R = [rays((20, 150, 220), (60, 190, 250)), rays((150, 70, 200), (186, 110, 236))]
    for a in (h, p, c): a.at(T, hide=9)
    rk = Prop(rocks, x=0, y=0, z=7); rk.at(T, hide=9)
    sg = Prop(lambda cv, t: (draw(cv, rrect(-190, -74, 190, 74, 12), WHITE, w=10), text(cv, "ROCKS:", 0, -32, 56, INK), text(cv, "SOLD OUT", 0, 30, 66, CRIM)), x=770, y=1400, s=1.0, z=8); sg.rot.k = [(0, -8), (9, -8)]; sg.at(-1, hide=1 + T)
    return Scene(2.8, bg=[(.6, lambda cv, t: R[t >= T](cv, t))], actors=[h, p, c, rk, b, sg], fg=[timer(30, 12, 2.8)], vig=20, cam=Cam((500, 1210, 1.0), (500, 1210, 1.06), shake=(T, T + .2, 10)),
                 items=[big("THEY BOUGHT ROCKS.", 0, 385, 165, until=T), big("\"I LOST TO A ROCK?!\"", T, 385, 160)])


def s5():
    """Lights out."""
    b = Boxed(410, 1610, 1.0); b.k.at(-1, pose="sit", expr="sad").at(1.0, talk=.6); b.k.look.k = [(0, (-.6, .3)), (.8, (.8, .2)), (9, (.8, .2))]
    dk = lambda t: .82 if t > .3 else 0
    def night(cv, t):
        if t > .3:
            cv.drawRect(skia.Rect(0, 0, W, H), fillp((14, 18, 60), 110)); cv.drawPath(poly([(300, 0), (560, 0), (900, 1920), (-40, 1920)]), fillp((255, 240, 180), 46))
    return Scene(2.5, bg=[(.85, shop(dk))], actors=[b, counter()], fg=[night, timer(12, 5, 2.5)], vig=70, cam=Cam((480, 975, 1.0), (430, 1060, 1.16)),
                 items=[cap("\"...anyone?\"", .95, 385, 92, bg=WHITE)])


def s6():
    """The chick pays with everything it has."""
    T = 1.45
    ch = Chick(470, 1640, 2.6, z=8); ch.x.k = [(0, -200), (.6, 330), (9, 330)]; ch.walks = [(0, .6)]; ch.at(.65, talk=.75).at(T, expr="happy"); ch.y.k = [(T, 1640), (T + .2, 1500), (T + .4, 1640), (T + .6, 1520), (T + .8, 1640), (9, 1640)]
    b = Boxed(780, 1610, .72, z=3, low="...HELLO?"); b.k.at(-1, pose="sit", expr="sad").at(.65, expr="shock").at(T, pose="cheer", expr="joy", talk=2); b.k.look.k = [(0, (-.9, .5)), (9, (-.9, .5))]
    def crumb(cv, t):
        if t < T - .35: return
        u = min(1, (t - T + .35) / .3); cv.save(); cv.translate(545, lerp(1300, 1560, u)); cv.scale(1.2, 1.2); draw(cv, blob([(-34, 8), (-20, -24), (16, -28), (36, 2), (14, 26), (-18, 26)]), (226, 164, 92), w=7); cv.restore()
        if u >= 1:
            for i in range(6): a = i * 1.047 + t * 2; cv.drawPath(poly([(545 + 60 * math.cos(a), 1560 + 60 * math.sin(a)), (545 + 88 * math.cos(a), 1560 + 88 * math.sin(a))], close=False), strokep(GOLD, 9))
    return Scene(3.2, bg=[(.85, shop(.35))], actors=[b, counter(1620), ch, Prop(crumb, x=0, y=0, z=9), pow_(T, 330, 1450, 1.2)], fg=[timer(5, 1, 3.2)], vig=40, cam=Cam((500, 985, 1.0), (505, 1040, 1.08)),
                 items=[big("\"MAMA?\"", .65, 385, 230, until=T), big("SOLD! 1 CRUMB.", T, 385, 190, YELLOW), cap("(it was his whole dinner.)", T + .6, 540, 66, bg=WHITE)])


def s7():
    """The present is for the cat."""
    T = 1.2
    c = Cat(x=250, y=1800, s=1.05, hat="santa", seed=1.0); c.z = 6; c.at(-1, expr="happy").at(T, expr="shock").at(T + .6, expr="stare", talk=.8); c.look.k = [(0, (.8, 0)), (T + .5, (.8, 0)), (T + .7, (0, 0))]
    g = Prop(lambda cv, t: gift(cv, t, 220, 330, GOLD, CRIM), x=690, y=1800, s=1.15, z=5); g.rot.k = [(i * .12, 4 if i % 2 else -4) for i in range(11)]; g.at(T, hide=9)
    b = Boxed(690, 1800, .84, z=5, low="TO: THE CAT"); b.at(-1, hide=1 + T); b.k.at(-1, pose="cheer", expr="joy", talk=9)
    ch = Chick(465, 1840, 1.2, z=8); ch.at(0, talk=.8).at(T, talk=1.6)
    return Scene(2.9, bg=[(.85, home)], actors=[c, g, b, ch, pow_(T, 690, 1400, 1.6)], vig=20, cam=Cam((490, 1200, 1.0), (470, 1220, 1.07), shake=(T, T + .25, 12)),
                 items=[big("A GIFT FOR THE CAT!", 0, 385, 165, until=T), big("\"I JUST SOLD HIM.\"", T + .5, 385, 170)])


def s8():
    """Loop: same shelf, same box, now with a sticker and a roommate."""
    b = Boxed(410, 1610, 1.0); fist(b.k)
    def st(cv, t):
        u = min(1, max(0, (t - .15) / .14))
        if u <= 0: return
        cv.save(); cv.translate(60, -215); cv.rotate(-11); cv.scale(2.2 - 1.2 * u, 2.2 - 1.2 * u); draw(cv, rrect(-240, -66, 240, 66, 12), WHITE, w=9); draw(cv, rrect(-224, -50, 224, 50, 8), None, CRIM, w=8); text(cv, "RETURNED", 0, 2, 92, CRIM); cv.restore()
    b.sticker = st
    ch = Chick(875, 1600, 1.5, z=6); ch.at(-1, talk=9); ch.rot.k = [(i * .2, 8 if i % 2 else -8) for i in range(22)]
    return Scene(3.8, bg=[(.85, shop())], actors=[b, ch, Prop(tag("$99"), x=760, y=1060, s=.95, z=8), counter()], fg=[timer(60, 60, 3.8)], vig=20, cam=Cam((490, 975, 1.0), (480, 1000, 1.07), shake=(.28, .5, 14)),
                 items=[big("THE CAT RETURNED HIM.", 0, 385, 150), CS(["be honest:", "BUY HIM or LEAVE HIM?"], .9, 560, 66, bg=GOLD)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7(), s8()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("jingle_bells", 0, s[1], style="jolly", bpm=208)
    m.cue("we_wish_you", s[1], s[2], style="sneaky", bpm=188)
    m.cue("carol_of_the_bells", s[2], s[3], style="tension", bpm=204)
    m.cue("deck_the_halls", s[3], s[3] + 1.25, style="jolly", bpm=200)
    m.cue("deck_the_halls", s[3] + 1.3, s[4], style="musicbox", bpm=124, minor=True)
    m.cue("joy_to_the_world", s[4], s[4] + 1.3, style="triumph", bpm=206)
    m.cue("god_rest_ye", s[4] + 1.3, s[5] + .3, style="tension", bpm=200)
    m.cue("silent_night", s[5] + .5, s[6] + 1.4, style="musicbox", bpm=92)
    m.cue("joy_to_the_world", s[6] + 1.45, s[7], style="triumph", bpm=188)
    m.cue("we_wish_you", s[7], s[7] + 1.2, style="jolly", bpm=208)
    m.cue("god_rest_ye", s[7] + 1.5, s[8], style="sneaky", bpm=176)
    m.cue("jingle_bells", s[8], end, style="jolly", bpm=208)
    for t in np.arange(0, s[7] - .2, .5): m.sfx("scratch", float(t), .08)
    for a, d in ((0, 2.1), (s[8], 3.6)):
        for i in range(int(d / .34)): m.sfx("thud", a + .08 + i * .34, .4)
    m.sfx("whoosh", .4, .6); m.sfx("pop", 1.15, .6)
    m.sfx("pop", s[1] + .45, .8); m.sfx("pop", s[1] + 1.15, .8); m.sting(s[1] + 1.9, "sad", .6)
    for q in (.5, 1.0, 1.5): m.sfx("slam", s[2] + q, .8); m.sting(s[2] + q, "ding", .6)
    m.sting(s[3] + 1.85, "sad", .7)
    m.sfx("boom", s[4] + 1.3, .6)
    m.sfx("slam", s[5] + .3, .9); m.bed("wind", s[5] + .3, s[6], .7)
    chirp(m, s[6] + .68, .8, 1900); chirp(m, s[6] + .95, .8, 1900); m.sfx("pop", s[6] + 1.4, .8); m.sting(s[6] + 1.5, "fanfare", .8); m.sting(s[6] + 2.1, "chime", .6)
    for i in range(3): chirp(m, s[7] + .1 + i * .22, .4)
    m.sfx("boom", s[7] + 1.2, .7); meow(m, s[7] + 1.8, .7)
    m.sfx("slam", s[8] + .28, 1.0); m.sting(s[8] + .95, "question", .5)
    for i in range(10): chirp(m, s[8] + .5 + i * .32, .18)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep68", scenes, score, check="--check" in sys.argv)
