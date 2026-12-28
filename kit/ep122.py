import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, shards, YELLOW, RED
from ep89 import sparkle
from ep121 import EarKenji

# Part 122: MY HUMAN THINKS HE'S A CAT. FORMAT: Mochi's POV. Pays off Part 121's tease ("Mom visits and finds
# Kenji wearing cat ears"). Told by Mochi in first-person captions, camera at cat height. Day 1 of Kenji being a
# cat: he pushes Mochi's mug off the counter (that's MY move). Ding-dong: Mom. Kenji answers the door: "MEOW."
# Mom: "GET A JOB." Kenji: "CATS DON'T WORK." Mom, close-up, lifts a pet carrier: "FINE. CATS GO TO... THE VET."
# Kenji rips the ears off and runs: "I'M HUMAN!" Back in the kitchen (frame-1 framing, loops): Mom points the
# carrier at Mochi: "YOUR TURN." The door clicks shut on the cat. Mom wins, the cat loses. Comment prompt:
# Kenji or Mochi, who's the better cat?

music.CAROLS["weasel"] = dict(meter=3, tonic=0, melody=music.mel(   # "Pop! Goes the Weasel", traditional (1850s)
    "C5:1 C5:.5 D5:1 D5:.5 E5:.5 G5:.5 E5:.5 C5:1.5 C5:1 C5:.5 D5:1 D5:.5 E5:1.5 C5:1.5 "
    "C5:1 C5:.5 D5:1 D5:.5 E5:.5 G5:.5 E5:.5 C5:1.5 A5:1.5 D5:1 F5:.5 E5:1.5 C5:1.5"),
    chords=music.chords("C:3 C:3 C:3 G:3 C:3 C:3 G7:3 C:3"))
music.CAROLS["elise"] = dict(meter=3, tonic=9, melody=music.mel(   # Beethoven, "Fur Elise" WoO 59 (1810)
    "E5:.5 D#5:.5 E5:.5 D#5:.5 E5:.5 B4:.5 D5:.5 C5:.5 A4:1.5 C4:.5 E4:.5 A4:.5 B4:1.5 E4:.5 G#4:.5 B4:.5 C5:1.5 E4:.5"),
    chords=music.chords("Am:3 Am:3 E:3 Am:3"))

D = [3.2, 3.0, 3.2, 3.0, 3.0, 4.0]
FLY = 1700
PEACH, TEAL, BUTTER, SKY, GRASS = (250, 190, 160), (40, 150, 150), (250, 225, 130), (140, 205, 255), (110, 190, 90)


# ---------------------------------------------------------------- sets
def kitchen(cv, t):
    """Peach kitchen: teal upper cabinets, a sunny window, a checker floor."""
    sky(cv, PEACH, shade(PEACH, .9), 0, FLY - 100)
    for i in range(0, W + 140, 140): cv.drawRect(skia.Rect(i, 0, i + 6, FLY - 100), fillp(WHITE, 70))
    for i in range(3):
        draw(cv, rrect(40 + i * 230, 170, 250 + i * 230, 520, 14), TEAL, w=8)
        cv.drawCircle(220 + i * 230, 470, 12, fillp((250, 210, 80)))
    draw(cv, rrect(760, 260, 1060, 640, 8), WHITE, w=8)
    cv.save(); cv.clipPath(rrect(780, 280, 1040, 620, 4), doAntiAlias=True)
    sky(cv, SKY, (210, 240, 255), 280, 620); clouds(cv, t, y=380, a=200, speed=20)
    cv.drawPath(ell(980, 340, 40, 40), fillp((255, 230, 120))); cv.restore()
    cv.drawPath(poly([(910, 280), (910, 620)], close=False), strokep(WHITE, 10))
    ground(cv, FLY - 100, (245, 245, 240), (215, 215, 210))
    for j in range(6):
        for i in range(12):
            if (i + j) % 2:
                y0 = FLY - 100 + j * 70; x0 = i * 100 - 60 + j * 14
                cv.drawPath(poly([(x0, y0), (x0 + 100, y0), (x0 + 114, y0 + 70), (x0 + 14, y0 + 70)]), fillp((60, 60, 90), 200))


def counter(cv, t):
    """Counter seen from cat height (origin at the floor)."""
    draw(cv, rrect(-520, -380, 520, -330, 10), (250, 250, 245), w=8)
    draw(cv, rrect(-500, -330, 500, 0, 6), TEAL, w=8)
    for x in (-250, 0, 250):
        cv.drawPath(rrect(x - 110, -300, x + 110, -30, 10), strokep(shade(TEAL, .75), 6))
        cv.drawCircle(x + 80, -170, 10, fillp((250, 210, 80)))


def hall(cv, t):
    """Butter-yellow front hall with the front door open onto a sunny street."""
    sky(cv, BUTTER, shade(BUTTER, .9), 0, FLY - 100)
    for i in range(0, W + 160, 160):
        cv.drawPath(poly([(i, 0), (i, FLY - 100)], close=False), strokep(shade(BUTTER, .93), 30))
    cv.save(); cv.clipPath(rrect(380, 640, 760, FLY - 100, 4), doAntiAlias=True)
    sky(cv, SKY, (220, 240, 255), 640, FLY - 100); clouds(cv, t, y=760, a=220, speed=25)
    skyline(cv, t, base=FLY - 300, col=(250, 170, 150), lit=(255, 240, 200))
    ground(cv, FLY - 300, GRASS, shade(GRASS, .8)); cv.restore()
    draw(cv, rrect(360, 620, 780, FLY - 90, 6), None, w=14)
    cv.drawPath(rrect(360, 620, 780, FLY - 90, 6), strokep((150, 90, 60), 16))
    draw(cv, rrect(90, 820, 250, 1010, 8), (240, 120, 110), w=8)                    # framed cat portrait
    cv.drawPath(ell(170, 930, 50, 46), fillp((250, 238, 218)))
    for sd in (-1, 1): cv.drawPath(poly([(170 + sd * 44, 905), (170 + sd * 30, 860), (170 + sd * 10, 895)]), fillp((250, 238, 218)))
    ground(cv, FLY - 100, (170, 110, 80), (120, 80, 60))
    draw(cv, ell(560, FLY + 30, 330, 50), (90, 130, 220), w=6)
    text(cv, "HOME", 560, FLY + 34, 50, WHITE)


def door(t_open):
    """The front door panel swinging open (its hinge on the left of the doorway)."""
    def f(cv, t):
        k = smooth(min(1, max(0, (t - t_open) / .35)))
        w = 420 * (1 - k) + 70 * k
        draw(cv, poly([(0, 0), (w, 30 * k), (w, 1010 - 30 * k), (0, 1040)]), (210, 70, 80), w=8)
        if k < .6: cv.drawCircle(w - 40, 520, 16, fillp((250, 210, 80)))
    return Prop(f, 360, 620, 1.0, z=6)


def ding_dong(t0, x=640, y=560):
    def f(cv, t):
        u = t - t0
        if 0 <= u < 1.0:
            for i, s in enumerate(("DING", "DONG")):
                if u > i * .35: text(cv, s, x + i * 120 - 60, y - 40 * (u - i * .35) + i * 80, 90, (255, 90, 90), stroke=12, scol=WHITE)
    return Prop(f, 0, 0, z=10)


# ---------------------------------------------------------------- props
def mug(cv, t):
    draw(cv, ell(60, -60, 34, 38), None, w=20); cv.drawPath(ell(60, -60, 34, 38), strokep((240, 110, 170), 12))
    draw(cv, rrect(-60, -126, 60, 0, 16), (240, 110, 170), w=8)
    cv.drawPath(ell(0, -64, 26, 22), fillp(WHITE)); text(cv, "M", 0, -60, 36, (240, 110, 170))


def carrier(front_t=99):
    """Grey pet carrier, origin at its base; the grid door shuts from front_t."""
    def f(cv, t):
        draw(cv, rrect(-200, -270, 200, 0, 40), (150, 160, 175), w=8)
        draw(cv, rrect(-200, -290, 200, -240, 20), (110, 120, 140), w=6)
        draw(cv, rrect(-60, -340, 60, -290, 18), None, w=10)
        k = smooth(min(1, max(0, (t - front_t) / .2)))
        if k <= 0:
            cv.drawPath(rrect(-150, -220, 150, -20, 20), fillp((40, 40, 60)))
        else:
            cv.drawPath(rrect(-150, -220, 150, -20, 20), fillp((40, 40, 60), int(140 * k)))
            for i in range(7):
                x = -150 + i * 50
                cv.drawPath(poly([(x, -220), (x, -220 + 200 * k)], close=False), strokep((230, 230, 235), 10))
            cv.drawPath(poly([(-150, -220 + 100 * k), (150, -220 + 100 * k)], close=False), strokep((230, 230, 235), 10))
        text(cv, "VET", 0, -248, 40, WHITE, stroke=8)
    return f


def carrier_in_hand(cv, hr, hl, t):
    x, y = (hr[0] + hl[0]) / 2, (hr[1] + hl[1]) / 2
    cv.save(); cv.translate(x, y + 300); cv.scale(.85, .85); carrier()(cv, t); cv.restore()


def ears(cv, t):
    """A loose cat-ear headband (for flying off)."""
    cv.drawPath(poly([(-175, 0), (-90, -150), (0, -170), (90, -150), (175, 0)], close=False), strokep((240, 110, 170), 22))
    for sd in (-1, 1):
        draw(cv, poly([(sd * 70, -150), (sd * 170, -300), (sd * 175, -100)]), (240, 110, 170), w=8)


# ---------------------------------------------------------------- scenes
def s0(loop=False):
    """Hook: Kenji (cat ears) behind the counter swipes Mochi's mug off; it shatters. Mochi watches from the floor.
    Loop: Mom points the carrier at Mochi; the cat ends up inside."""
    ct = Prop(counter, 560, FLY + 60, 1.0, z=5)
    c = Cat(0, 0, .62, hat=None, seed=.3); c.z = 8
    if not loop:
        T = .45
        m = Prop(mug, 0, 0, 1.0, z=6)
        m.x.k = [(0, 700), (T, 700), (T + .5, 900)]; m.y.k = [(0, FLY - 260), (T, FLY - 260), (T + .15, FLY - 340), (T + .5, FLY + 80)]
        m.rot.k = [(0, 0), (T, 0), (T + .5, 200)]; m.hidden = [(T + .5, 99)]
        k = EarKenji(0, 0, .62, seed=.4, ears_t=-1); k.z = 4
        k.x.k = [(0, 360), (T, 420)]; k.y.k = [(0, FLY - 60)]
        k.at(-1, pose="think", expr="smug").at(T - .15, pose="point", expr="joy", talk=.5).at(T + 1.2, pose="cheer", expr="smug")
        k.look.k = [(0, (.9, .2)), (T + .3, (.8, .7))]
        c.x.k = [(0, 170)]; c.y.k = [(0, FLY + 200)]
        c.at(-1, expr="stare").at(T + .6, expr="shock").at(T + 1.4, expr="stare")
        c.look.k = [(0, (.8, -.6)), (T + .5, (.9, -.1))]
        acts = [k, ct, m, shards(900, FLY + 80, T + .5), pow_(T + .5, 900, FLY + 20, .5), c]
        items = [dict(big("MY HUMAN THINKS", 0, 310, 170), pop=False), dict(big("HE'S A CAT.", 0, 490, 210, YELLOW), pop=False),
                 cap("(he pushed my mug.)", T + .7, 680, 60, bg=WHITE, until=2.0),
                 cap("(that's MY move.)", 2.0, 680, 64, bg=(255, 170, 200))]
        cam = Cam((540, 1300, 1.0), (545, 1310, 1.05), shake=(T + .5, T + .75, 10))
        return Scene(D[0], bg=[(.9, kitchen)], actors=acts, vig=30, items=items, cam=cam)
    T = 1.1
    cr = Prop(carrier(front_t=T + .2), 820, FLY + 140, .9, z=7)
    mom = Human(MOM, 0, 0, .6, flip=True, seed=.6); mom.z = 4
    mom.x.k = [(0, 700)]; mom.y.k = [(0, FLY - 60)]
    mom.at(-1, pose="point", expr="smug", talk=.9).at(T + .4, pose="hips", expr="joy")
    mom.look.k = [(0, (-.8, .6))]
    k = EarKenji(0, 0, .62, seed=.4, ears_t=2.3); k.z = 3
    k.x.k = [(0, 250)]; k.y.k = [(0, FLY + 400), (2.1, FLY + 400), (2.4, FLY - 60)]; k.hidden = [(-9, 2.1)]
    k.at(-1, pose="think", expr="smug").at(2.4, expr="smug", talk=.4)
    k.look.k = [(0, (.9, .3))]
    c.x.k = [(0, 170), (T, 170), (T + .2, 820)]; c.y.k = [(0, FLY + 200), (T, FLY + 200), (T + .1, FLY - 40), (T + .2, FLY + 110)]
    c.s.k = [(0, .62), (T, .62), (T + .2, .38)]
    c.at(-1, expr="shock").at(T + .3, expr="stare")
    c.look.k = [(0, (.9, -.5)), (T + .3, (-.9, .2))]
    acts = [k, mom, ct, c, cr, pow_(T + .2, 820, FLY - 20, .5)]
    items = [big("\"YOUR TURN.\"", 0, 310, 210, YELLOW, until=2.2), cap("(click.)", T + .3, 500, 64, bg=WHITE, until=2.2),
             CS(["KENJI OR MOCHI:", "WHO'S THE BETTER CAT?"], 2.2, 360, 80)]
    return Scene(D[5], bg=[(.9, kitchen)], actors=acts, vig=30, items=items,
                 cam=Cam((540, 1300, 1.0), (545, 1310, 1.05), shake=(T + .2, T + .4, 8)))


def s1():
    """DING DONG. The front door swings open: Mom. Kenji, in cat ears: MEOW."""
    T = .5
    mom = Human(MOM, 0, 0, .6, flip=True, seed=.6); mom.z = 2
    mom.x.k = [(0, 640)]; mom.y.k = [(0, FLY - 110)]
    mom.at(-1, pose="wave", expr="smile").at(1.5, pose="facepalm", expr="shock", talk=.4)
    mom.look.k = [(0, (-.6, 0))]
    k = EarKenji(0, 0, .62, seed=.4, ears_t=-1); k.z = 7
    k.x.k = [(0, -150), (1.1, 230)]; k.y.k = [(0, FLY + 40)]
    k.at(-1, pose="idle", expr="smug", walk=1.1).at(1.1, pose="hips", expr="smug", talk=.6)
    k.look.k = [(0, (.9, -.1))]
    c = Cat(960, FLY + 220, .5, flip=True, seed=.3); c.z = 8; c.at(-1, expr="stare").at(1.6, expr="smug")
    c.look.k = [(0, (-.9, -.5))]
    return Scene(D[1], bg=[(.9, hall)], actors=[mom, door(T), k, c, ding_dong(0, 600, 480)], vig=30,
                 cam=Cam((540, 1300, 1.0), (550, 1300, 1.06)),
                 items=[big("THEN MOM VISITED.", 0, 310, 160, until=1.1), big("\"MEOW.\"", 1.1, 310, 240, YELLOW),
                        cap("(he committed.)", 1.8, 520, 62, bg=WHITE)])


def s2():
    """Mom, hands on hips: GET A JOB. Kenji shrugs: CATS DON'T WORK. Mochi nods from the floor."""
    T = 1.4
    mom = Human(MOM, 0, 0, .62, flip=True, seed=.6); mom.z = 2
    mom.x.k = [(0, 700)]; mom.y.k = [(0, FLY - 60)]
    mom.at(-1, pose="point", expr="angry", talk=1.0).at(T, pose="hips", expr="shock")
    mom.look.k = [(0, (-.7, 0))]
    k = EarKenji(0, 0, .62, seed=.4, ears_t=-1); k.z = 5
    k.x.k = [(0, 290)]; k.y.k = [(0, FLY + 20)]
    k.at(-1, pose="facepalm", expr="worried").at(T, pose="shrug", expr="smug", talk=.9)
    k.look.k = [(0, (.9, -.2))]
    c = Cat(130, FLY + 230, .5, seed=.3); c.z = 8; c.at(-1, expr="stare").at(T + .8, expr="happy")
    c.look.k = [(0, (.9, -.5))]
    return Scene(D[2], bg=[(.9, hall)], actors=[mom, k, c], vig=30,
                 cam=Cam((560, 1300, 1.05), (540, 1300, 1.12)),
                 items=[big("\"GET A JOB.\"", 0, 310, 200, until=T), big("\"CATS DON'T", T, 310, 180, YELLOW),
                        big("WORK.\"", T, 490, 180, YELLOW), cap("(he's... not wrong.)", T + .8, 660, 60, bg=WHITE)])


def s3():
    """Close-up on orange rays: Mom lifts a pet carrier. FINE. CATS GO TO... THE VET."""
    T = 1.2
    mom = Human(MOM, 430, 2200, 1.0, seed=.6); mom.z = 4
    mom.at(-1, pose="think", expr="smug", talk=.9).at(T - .2, pose="present", expr="intense", prop=carrier_in_hand, talk=.5)
    mom.look.k = [(0, (.5, -.2))]
    c = Cat(900, 2000, .5, flip=True, seed=.3); c.z = 5
    c.at(-1, expr="stare").at(T, expr="shock")
    c.y.k = [(0, 2000), (T, 2000), (T + .15, 1940), (T + .3, 2000)]
    c.look.k = [(0, (-.9, -.3))]
    return Scene(D[3], bg=[(1.0, rays((240, 120, 50), (255, 180, 90), 470, 1300))], actors=[mom, c], vig=30,
                 cam=Cam((540, 1300, 1.0), (540, 1310, 1.08), shake=(T, T + .25, 10)),
                 items=[big("\"FINE. CATS", 0, 310, 180, until=T), big("GO TO...\"", 0, 490, 180, until=T),
                        big("THE VET.", T, 310, 250, YELLOW), cap("(she said the word.)", T + .6, 520, 60, bg=WHITE)])


def s4():
    """Kenji rips the ears off and sprints for the door: I'M HUMAN! Mom follows with the carrier."""
    T = .5
    k = Human(KENJI, 0, 0, .62, flip=True, seed=.4); k.z = 5
    k.x.k = [(0, 860), (2.6, -250)]; k.y.k = [(0, FLY + 20)]
    k.at(-1, pose="panic", expr="shout", walk=3.0, talk=1.5)
    e = Prop(ears, 0, 0, .62, z=7)
    e.x.k = [(0, 860), (T, 800), (T + .7, 980)]; e.y.k = [(0, FLY - 400), (T, FLY - 420), (T + .3, FLY - 700), (T + .7, FLY + 60)]
    e.rot.k = [(0, 0), (T, 0), (T + .7, 300)]
    mom = Human(MOM, 0, 0, .6, flip=True, seed=.6); mom.z = 4
    mom.x.k = [(0, 1300), (1.0, 1300), (3.0, 640)]; mom.y.k = [(0, FLY - 20)]
    mom.at(-1, pose="present", expr="smug", walk=3.0, prop=carrier_in_hand)
    c = Cat(980, FLY + 230, .5, flip=True, seed=.3); c.z = 8; c.at(-1, expr="shock").at(1.4, expr="stare")
    c.look.k = [(0, (-.9, -.3))]
    return Scene(D[4], bg=[(.9, hall)], actors=[mom, k, e, c, pow_(T, 820, FLY - 420, .5)], vig=30,
                 cam=Cam((560, 1300, 1.04), (500, 1300, 1.04), shake=(T, T + .2, 8)),
                 items=[big("\"I'M HUMAN!", T, 310, 200, YELLOW), big("I'M HUMAN!\"", T + .3, 490, 180),
                        cap("(cured in 0.5 seconds.)", 1.4, 660, 58, bg=WHITE)])


scenes = [s0(), s1(), s2(), s3(), s4(), s0(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("weasel", 0, s[1], style="sneaky", bpm=170)
    m.cue("weasel", s[1], s[3], style="jolly", bpm=180)
    m.cue("elise", s[3], s[4], style="tension", bpm=150, minor=True)
    m.cue("weasel", s[4], s[5], style="jolly", bpm=230)
    m.cue("elise", s[5], s[5] + 2.2, style="musicbox", bpm=140, minor=True); m.cue("weasel", s[5] + 2.2, end, style="sneaky", bpm=170)
    m.sfx("whoosh", .4, .35); m.sfx("boom", .95, .35); m.sting(1.0, "sad", .3); meow(m, 1.3, .45); m.sting(2.0, "ding", .3)
    m.sting(s[1] + .05, "chime", .5); m.sting(s[1] + .4, "chime", .4); m.sfx("whoosh", s[1] + .5, .3); meow(m, s[1] + 1.15, .5); m.sting(s[1] + 1.8, "ding", .3)
    m.sfx("slam", s[2] + .1, .25); m.sting(s[2] + 1.4, "question", .35); meow(m, s[2] + 2.3, .35)
    m.sting(s[3] + 1.2, "sad", .45); m.sfx("boom", s[3] + 1.2, .35); m.sfx("scratch", s[3] + 1.25, .3)
    m.sfx("pop", s[4] + .5, .4); m.sfx("whoosh", s[4] + .6, .35); m.sting(s[4] + 1.4, "fanfare", .3)
    m.sfx("whoosh", s[5] + 1.1, .35); m.sfx("slam", s[5] + 1.3, .4); meow(m, s[5] + 1.5, .5); m.sting(s[5] + 2.2, "question", .35)
    for t in s[1:]: m.sfx("whoosh", t - .12, .2)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep122", scenes, score, check="--check" in sys.argv)
