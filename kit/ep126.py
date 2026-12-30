import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import pow_, meow, YELLOW, RED
from ep89 import coo

# Part 126: STARING CONTEST. DAY 3. FORMAT: Interview / documentary (a nature-doc style mockumentary, "THE STARE-OFF").
# Pays off Part 125's tease (the jealous cat challenges Kenji himself): Mochi challenges Kenji to a staring contest.
# Hook: nose to nose, sweat flying, DAY 3. Mom's talking head: "THEY HAVEN'T BLINKED SINCE MONDAY." (worried about the
# cat). The pigeon's talking head holds the odds board: CAT 9 : 1 KENJI ("he bet on the cat"). Cutaway: the pigeon
# cheats, flapping feathers into Kenji's face; Kenji holds. Gerald, referee: "I HAVEN'T SLEPT EITHER." -> falls asleep.
# Then Mom turns off the lights: two pairs of eyes in the dark... BOTH BLINK. Nobody wins. Loop: frame-1 close-up,
# DAY 1. AGAIN. Prompt: could you outstare a cat?

music.CAROLS["morning"] = dict(meter=3, tonic=0, melody=music.mel(   # Grieg, "Morning Mood" (Peer Gynt, 1875)
    "G4:.5 E4:.5 D4:.5 C4:.5 D4:.5 E4:.5 G4:.5 E4:.5 D4:.5 C4:.5 D4:.25 E4:.25 D4:.25 E4:.25 "
    "G4:.5 E4:.5 G4:.5 A4:.5 E4:.5 A4:.5 B4:.5 G4:.5 E4:.5 D4:.5 C4:1.5"),
    chords=music.chords("C:3 C:3 C:3 G:3 C:3 Am:3 G:3 C:3"))
import ep115  # registers "mountain_king"

D = [3.2, 3.2, 3.4, 3.3, 3.4, 3.8, 3.6]
FLY = 1680
MUST, BROWN, TEAL2, CREAM2, ROSE, FOREST, STEEL = (232, 178, 60), (150, 90, 45), (40, 150, 150), (255, 240, 210), \
    (230, 120, 140), (40, 90, 60), (80, 100, 140)
REF = dict(GERALD, top=(35, 35, 40), top_sh=(20, 20, 24), tie=(255, 255, 255), sash=False)
KEN = dict(KENJI, top=(90, 170, 230), top_sh=(60, 130, 190))     # blue hoodie


# ---------------------------------------------------------------- sets + props
def den(cv, t):
    """70s den: mustard wall with brown wavy stripes, a sunny window, teal shag floor, a little round table."""
    sky(cv, MUST, shade(MUST, .82), 0, FLY)
    for i in range(-1, 10):
        pts = [(i * 130 + 30 * math.sin(j * .5), j * 60) for j in range(0, 30)]
        cv.drawPath(poly(pts, close=False), strokep(shade(MUST, .7), 16))
    draw(cv, rrect(640, 760, 980, 1180, 12), CREAM2, w=8)                            # window
    cv.save(); cv.clipPath(rrect(660, 780, 960, 1160, 4), doAntiAlias=True)
    sky(cv, (120, 200, 250), (220, 245, 255), 780, 1160)
    cv.drawCircle(880, 860, 50, fillp((255, 230, 120)))
    cv.restore()
    cv.drawPath(poly([(810, 780), (810, 1160)], close=False), strokep(CREAM2, 10))
    draw(cv, rrect(60, 900, 330, 1100, 8), BROWN, w=7)                               # framed "cat"
    cv.drawRect(skia.Rect(80, 920, 310, 1080), fillp((250, 220, 160)))
    text(cv, "EMPLOYEE", 195, 1015, 44, BROWN, stroke=0)
    ground(cv, FLY, TEAL2, shade(TEAL2, .7))
    for i in range(-300, W + 300, 36):
        cv.drawPath(poly([(i, FLY + 10), (i + 8, FLY - 4)], close=False), strokep(shade(TEAL2, 1.15), 5))


def table(cv, t):
    draw(cv, ell(0, -330, 230, 46), (200, 110, 60), w=7)
    draw(cv, rrect(-26, -300, 26, 0, 8), (160, 85, 45), w=6)
    draw(cv, ell(0, 0, 110, 22), (160, 85, 45), w=6)


def interview(wall, glow_c, shelf=True):
    """Soft talking-head backdrop: gradient, a glow, a bookshelf and a plant."""
    def f(cv, t):
        sky(cv, wall, shade(wall, .55), 0, 1920)
        glow(cv, 520, 1000, 600, glow_c, 90)
        if shelf:
            draw(cv, rrect(700, 640, 1060, 1180, 8), shade(wall, .45), w=7)
            for j, y in enumerate((800, 980, 1160)):
                cv.drawRect(skia.Rect(700, y - 8, 1060, y + 8), fillp(shade(wall, .3)))
                for i in range(6):
                    c = [(240, 120, 100), (120, 190, 230), (250, 220, 120), (170, 220, 160)][(i + j) % 4]
                    h = 110 + 25 * ((i * 7 + j) % 3)
                    draw(cv, rrect(720 + i * 52, y - 8 - h, 760 + i * 52, y - 8, 4), c, w=4)
        draw(cv, rrect(60, 1180, 200, 1320, 10), (200, 110, 70), w=6)                   # plant
        for a in (-50, -20, 10, 40):
            cv.save(); cv.translate(130, 1180); cv.rotate(a + 4 * math.sin(t * 2 + a))
            draw(cv, ell(0, -110, 30, 110), (90, 170, 90), w=5); cv.restore()
    return f


def rec(cv, t):
    if int(t * 2) % 2 == 0: cv.drawCircle(95, 130, 20, fillp(RED))
    text(cv, "THE STARE-OFF", 128, 132, 40, WHITE, stroke=5, align="l")
    text(cv, "a documentary", 128, 180, 32, WHITE, stroke=4, align="l")


def tape(name, role, c):
    """Lower third, slides in from the left."""
    def f(cv, t):
        if t < .2: return
        k = smooth(min(1, (t - .2) / .3))
        cv.save(); cv.translate(-400 + 760 * k, 1460)
        draw(cv, rrect(-330, -62, 330, 20, 8), c, w=6)
        text(cv, name, 0, -20, 60, WHITE, stroke=5)
        draw(cv, rrect(-300, 24, 300, 78, 8), WHITE, w=5)
        text(cv, role, 0, 52, 36, INK)
        cv.restore()
    return f


def sweat(t0, x, y, dx=-160, seed=0):
    """A sweat drop that flies off a head, repeating every 1.1 s."""
    def f(cv, t):
        u = ((t - t0) % 1.1) / .7
        if t < t0 or u > 1: return
        cv.save(); cv.translate(x + dx * u, y - 120 * u + 260 * u * u)
        draw(cv, blob([(0, -34), (18, 0), (0, 18), (-18, 0)]), (140, 210, 255), w=4)
        cv.restore()
    return Prop(f, 0, 0, z=9)


def odds(cv, hr, hl, t):
    """Chalk odds board held in both hands."""
    x, y = (hr[0] + hl[0]) / 2, (hr[1] + hl[1]) / 2 - 60
    draw(cv, rrect(x - 230, y - 150, x + 230, y + 120, 10), (40, 60, 50), w=8)
    text(cv, "ODDS", x, y - 80, 52, YELLOW)
    text(cv, "CAT 9 : 1 KENJI", x, y + 10, 50, WHITE)
    cv.drawPath(poly([(x - 150, y + 60), (x + 150, y + 60)], close=False), strokep(WHITE, 5))


def odds_prop(cv, t):
    draw(cv, rrect(-250, -160, 250, 130, 10), (40, 60, 50), w=8)
    text(cv, "ODDS", 0, -85, 58, YELLOW)
    text(cv, "CAT 9 : 1 KENJI", 0, 15, 56, WHITE)
    cv.drawPath(poly([(-170, 70), (170, 70)], close=False), strokep(WHITE, 5))


def feathers(t0, x, y, n=14, seed=7):
    rn = random.Random(seed)
    ps = [(rn.uniform(-1, 1), rn.uniform(-1.2, .2), rn.uniform(0, 6)) for _ in range(n)]

    def f(cv, t):
        if t < t0: return
        u = t - t0
        for vx, vy, r in ps:
            px, py = x + vx * 420 * u, y + vy * 300 * u + 120 * u * u
            cv.save(); cv.translate(px, py); cv.rotate(math.degrees(r + u * 3))
            draw(cv, ell(0, 0, 34, 12), (235, 235, 245), w=3); cv.restore()
    return Prop(f, 0, 0, z=10)


def zzz(t0, x, y):
    def f(cv, t):
        if t < t0: return
        for i in range(3):
            u = ((t - t0) * .8 + i / 3) % 1
            text(cv, "Z", x + 60 * u + i * 10, y - 200 * u, 50 + 40 * u, WHITE, stroke=6)
    return Prop(f, 0, 0, z=9)


def eyes_dark(tb):
    """Blackout: two pairs of eyes (Kenji's round, Mochi's green slits), darting; both blink at tb."""
    def pair(cv, t, x, y, r, iris, slit):
        k = 1.0
        if tb <= t < tb + .35: k = max(.04, abs(math.cos((t - tb) / .35 * math.pi)))
        dx = 10 * math.sin(t * 7)
        for sx in (-1, 1):
            cv.save(); cv.translate(x + sx * r * 1.4, y); cv.scale(1, k)
            cv.drawPath(ell(0, 0, r, r * 1.05), fillp(WHITE))
            cv.drawPath(ell(dx, 0, r * .55 if not slit else r * .5, r * .6), fillp(iris))
            cv.drawPath(ell(dx, 0, r * .22 if not slit else r * .1, r * .45), fillp(INK))
            cv.restore()

    def f(cv, t):
        cv.drawRect(skia.Rect(-200, -200, W + 200, H + 200), fillp((8, 8, 16)))
        pair(cv, t, 300, 1180, 62, (60, 100, 190), False)
        pair(cv, t, 780, 1200, 50, (150, 220, 90), True)
    return f


def light_switch(cv, t):
    draw(cv, rrect(-60, -100, 60, 100, 12), CREAM2, w=6)
    draw(cv, rrect(-18, -50, 18, 20 if t > 1.0 else -20, 6), (200, 200, 200), w=4)


# ---------------------------------------------------------------- scenes
def closeup(loop=False):
    """Nose to nose: Kenji (left) and Mochi on the table (right), camera pushes in, sweat flies off Kenji."""
    k = Human(KEN, 250, 2250, 1.05, seed=.4); k.z = 3
    k.at(-1, pose="hold", expr="intense"); k.noblink = True
    k.look.k = [(0, (1, 0))]
    k.rot.k = [(i * .15, 1.5 if i % 2 else -1.5) for i in range(40)]
    tb = Prop(table, 790, 2230, 1.3, z=2)
    c = Cat(790, 1800, .9, flip=True, seed=.3); c.z = 4
    c.at(-1, expr="stare"); c.noblink = True
    c.look.k = [(0, (-1, 0))]
    acts = [tb, k, c, sweat(.3, 330, 1250), sweat(.85, 360, 1220, dx=-220)]
    if not loop:
        items = [dict(big("STARING CONTEST.", 0, 300, 150), pop=False), dict(big("DAY 3.", 0, 470, 210, YELLOW), pop=False),
                 cap("(the cat challenged him.)", 1.2, 650, 58, bg=WHITE)]
        return Scene(D[0], bg=[(1.0, den)], actors=acts, fg=[rec], vig=60, items=items,
                     cam=Cam((540, 1250, 1.0), (540, 1260, 1.08), shake=(0, .25, 5)))
    items = [big("DAY 1.", 0, 300, 210, YELLOW, until=1.9), big("AGAIN.", .4, 480, 200, until=1.9),
             cap("(rematch. nobody won.)", .9, 650, 58, bg=WHITE, until=1.9),
             CS(["COULD YOU OUTSTARE", "A CAT? COMMENT"], 1.9, 520, 72)]
    return Scene(D[6], bg=[(1.0, den)], actors=acts, fg=[rec], vig=60, items=items,
                 cam=Cam((540, 1250, 1.0), (540, 1260, 1.08), shake=(0, .25, 5)))


def s1():
    """Mom's talking head, cup of tea: 'THEY HAVEN'T BLINKED SINCE MONDAY.' -> worried (about the cat)."""
    T = 1.6
    m = Human(MOM, 470, 1880, 1.12, seed=.7)
    m.at(-1, pose="think", expr="worried", talk=1.4).at(T, pose="facepalm", expr="sad", talk=.6)
    m.look.k = [(0, (.4, 0))]
    return Scene(D[1], bg=[(1.0, interview(ROSE, (255, 220, 200)))], actors=[m],
                 fg=[rec, tape("HIS MOM", "brought snacks.", (150, 60, 110))], vig=90,
                 cam=Cam((540, 980, 1.0), (540, 990, 1.05)),
                 items=[big('"THEY HAVEN\'T BLINKED', 0, 320, 120), big('SINCE MONDAY."', 0, 470, 170, YELLOW),
                        cap("(she's worried. about the cat.)", T, 640, 54, bg=WHITE)])


def s2():
    """The pigeon's talking head with the odds board: 'COO.' (translation: I bet on the cat.)"""
    T = 1.3
    p = Pigeon(470, 1560, 1.6, flip=True, seed=.2); p.flap = [(T, T + .5)]
    bd = Prop(odds_prop, 720, 0, .8, z=6)
    bd.y.k = [(0, 3200), (.4, 3200), (.7, 1180), (.8, 1200)]
    bd.rot.k = [(0, 20), (.7, -5), (.9, 3)]
    return Scene(D[2], bg=[(1.0, interview(FOREST, (190, 255, 200)))], actors=[p, bd, pow_(.7, 720, 1180, .5)],
                 fg=[rec, tape("THE PIGEON", "bookie.", STEEL)], vig=90,
                 cam=Cam((540, 1000, 1.0), (540, 1010, 1.06), shake=(.7, .9, 8)),
                 items=[big('"COO."', 0, 320, 230, YELLOW),
                        cap("(translation: i bet on the cat.)", T, 560, 54, bg=WHITE)])


def s3():
    """Cutaway, den wide: the pigeon flaps feathers into Kenji's face. Kenji does NOT blink."""
    T = 1.1
    tb = Prop(table, 760, FLY + 40, .8, z=2)
    c = Cat(760, FLY - 220, .5, flip=True, seed=.3); c.z = 3; c.at(-1, expr="stare"); c.noblink = True
    c.look.k = [(0, (-1, 0))]
    k = Human(KEN, 300, FLY + 140, .78, seed=.4); k.z = 4
    k.noblink = True
    k.at(-1, pose="hold", expr="intense").at(T + .9, pose="hips", expr="smug")
    k.look.k = [(0, (1, 0))]
    p = Pigeon(0, 0, .6, flip=True, seed=.2); p.z = 6
    p.x.k = [(0, 1250), (T - .3, 500)]; p.y.k = [(0, 800), (T - .3, 1250), (T, 1230), (T + .3, 1260), (T + .6, 1230), (T + .9, 1250)]
    p.flap = [(0, 2.6)]; p.expr = Steps("angry")
    return Scene(D[3], bg=[(1.0, den)], actors=[tb, c, k, p, feathers(T, 420, 1200)], fg=[rec], vig=60,
                 cam=Cam((560, 1300, 1.05), (520, 1290, 1.12), shake=(T, T + .6, 6)),
                 items=[big("HE'S CHEATING.", .2, 320, 160, YELLOW), cap("(kenji didn't blink.)", T + .9, 500, 58, bg=WHITE)])


def s4():
    """Gerald, the referee: 'I HAVEN'T SLEPT EITHER.' ...and falls asleep mid-interview. ZZZ."""
    T = 1.9
    g = Human(REF, 470, 1880, 1.12, seed=.7)
    g.at(-1, pose="present", expr="intense", talk=1.5).at(T, pose="idle", expr="sleep", rot=-8, move=.5)
    g.look.k = [(0, (.4, 0))]
    return Scene(D[4], bg=[(1.0, interview(STEEL, (210, 225, 255)))], actors=[g, zzz(T + .3, 560, 880)],
                 fg=[rec, tape("GERALD", "referee. ex-mayor.", RED)], vig=90,
                 cam=Cam((540, 980, 1.0), (540, 990, 1.05)),
                 items=[big('"I HAVEN\'T SLEPT', 0, 320, 140, until=T), big('EITHER."', 0, 480, 190, YELLOW, until=T),
                        big("(he's asleep.)", T + .2, 360, 130, YELLOW)])


def s5():
    """Mom flips the light switch: blackout. Two pairs of eyes in the dark... both blink. NOBODY WINS."""
    TB = 2.0
    sw = Prop(light_switch, 760, 1250, 1.6, z=5); sw.hidden = [(1.0, 99)]
    hand = Prop(lambda cv, t: draw(cv, ell(0, 0, 70, 56), (255, 222, 196), w=6), 0, 0, 1.0, z=6)
    hand.x.k = [(0, 1150), (.6, 820)]; hand.y.k = [(0, 1350), (.6, 1260)]; hand.hidden = [(1.0, 99)]
    dark = Prop(lambda cv, t: eyes_dark(TB)(cv, t) if t >= 1.0 else None, 0, 0, z=8)
    return Scene(D[5], bg=[(1.0, den)], actors=[sw, hand, dark], fg=[rec], vig=60,
                 cam=Cam((540, 1250, 1.0), (540, 1250, 1.06)),
                 items=[big("THEN MOM", 0, 320, 170, until=1.0), big("TURNED OFF", 0, 480, 170, YELLOW, until=1.0),
                        big("THE LIGHTS.", 0, 640, 170, YELLOW, until=1.0),
                        big("...", 1.0, 360, 200, until=TB),
                        big("BOTH BLINKED.", TB + .3, 360, 150, YELLOW), cap("(nobody wins.)", TB + .8, 540, 60, bg=WHITE)])


scenes = [closeup(), s1(), s2(), s3(), s4(), s5(), closeup(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("mountain_king", 0, s[1], style="tension", bpm=200, minor=True)
    m.cue("morning", s[1], s[2], style="musicbox", bpm=150)
    m.cue("morning", s[2], s[3], style="sneaky", bpm=170)
    m.cue("mountain_king", s[3], s[4], style="tension", bpm=240, minor=True)
    m.cue("morning", s[4], s[5], style="musicbox", bpm=90)
    m.cue("mountain_king", s[5], s[6], style="sneaky", bpm=150, minor=True)
    m.cue("mountain_king", s[6], end, style="tension", bpm=200, minor=True)
    m.sfx("whoosh", 0, .3); m.sting(1.2, "question", .3); meow(m, 2.4, .3)
    m.sting(s[1] + 1.6, "sad", .35)
    m.sfx("slam", s[2] + .7, .5); coo(m, s[2] + .2, .6); coo(m, s[2] + 1.3, .5, f0=300); m.sting(s[2] + 1.5, "ding", .3)
    for i in range(5): m.sfx("whoosh", s[3] + .9 + i * .3, .3)
    coo(m, s[3] + 1.0, .5, f0=420); m.sting(s[3] + 2.0, "chime", .35)
    m.sting(s[4] + 1.9, "sad", .3)
    m.sfx("pop", s[5] + 1.0, .5); m.sfx("boom", s[5] + 1.02, .3)
    m.sting(s[5] + 2.0, "ding", .4); m.sting(s[5] + 2.3, "sad", .45); meow(m, s[5] + 2.6, .4)
    m.sfx("slam", s[6] + .4, .4); m.sting(s[6] + 1.9, "question", .35)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep126", scenes, score, check="--check" in sys.argv)
