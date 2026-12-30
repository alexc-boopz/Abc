import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo
from ep38 import trophy, trophy_in_hands
import ep119  # registers "entertainer"
import ep115  # registers "mountain_king"

# Part 125: ROUND 2: SPELLING BEE. FORMAT: Kenji actually wins. Pays off Part 124's tease (round 2 vs the pigeon):
# the rematch is a spelling bee on a navy school stage, judged by Gerald. The pigeon gets "CAT": "...COO." (buzz).
# Kenji gets "BATH": B-A-T-H (ding, "he's had practice."). FINAL WORD for the pigeon: "COO" (his ONLY word!) ->
# he goes "C-O-O-O-O-O-O-O..." and can't stop: TOO MANY O's. Back to the frame-1 stage framing (loops): a trophy,
# confetti, KENJI WINS, no twist; Mochi is jealous. Series tied 1-1. Prompt: ROUND 3? pick the game.

music.CAROLS["yankee"] = dict(meter=4, tonic=0, melody=music.mel(   # "Yankee Doodle" (traditional, 18th century)
    "C5:.5 C5:.5 D5:.5 E5:.5 C5:.5 E5:.5 D5:1 C5:.5 C5:.5 D5:.5 E5:.5 C5:1 B4:1 "
    "C5:.5 C5:.5 D5:.5 E5:.5 F5:.5 E5:.5 D5:.5 C5:.5 B4:.5 G4:.5 A4:.5 B4:.5 C5:1 C5:1"),
    chords=music.chords("C:4 C:2 G:2 C:2 F:2 G:2 C:2"))

D = [3.2, 3.4, 3.4, 3.0, 3.2, 4.6]
FLY = 1660
NAVY, NAVY2, GOLD2, TEAL = (40, 50, 110), (28, 34, 80), (255, 200, 70), (60, 200, 200)
BKENJI = dict(KENJI, top=(250, 120, 60), top_sh=(220, 90, 40))      # orange contest sweater
MICX = 500


# ---------------------------------------------------------------- set + props
def hall(cv, t):
    """Navy school stage: pleated curtains, a gold SPELLING BEE banner, sweeping spotlights, wood floor."""
    sky(cv, NAVY, NAVY2, 0, FLY - 100)
    for i in range(0, W + 120, 70):                                          # curtain pleats
        cv.drawPath(rrect(i - 30, -50, i + 30, FLY - 100, 30), fillp(shade(NAVY, .85 + .15 * ((i // 70) % 2))))
    for sd in (-1, 1):                                                       # gold drapes
        x0 = 0 if sd < 0 else W
        draw(cv, poly([(x0, 0), (x0 - sd * 260, 0), (x0 - sd * 120, 600), (x0, 760)]), (180, 40, 60), w=7)
        cv.drawPath(poly([(x0 - sd * 120, 600), (x0 - sd * 30, 680)], close=False), strokep(GOLD2, 12))
    for k, b in enumerate((-1, 1)):                                          # spotlights
        sw = 160 * math.sin(t * 1.3 + k * 2.2)
        p = poly([(540 + b * 420, -40), (540 + b * 470, -40), (540 + sw + 200, FLY + 40), (540 + sw - 200, FLY + 40)])
        cv.drawPath(p, fillp((255, 250, 210), 38))
    ground(cv, FLY - 100, (205, 140, 80), (160, 100, 55))
    for i in range(-200, W + 300, 140):
        cv.drawPath(poly([(i, FLY - 100), (i - 160, H)], close=False), strokep((175, 115, 62), 5))
    cv.drawRect(skia.Rect(-600, FLY - 112, W + 600, FLY - 92), fillp((120, 70, 40)))


def crowd(cv, t):
    """Audience heads in front (screen space, bottom of frame)."""
    for i, x in enumerate(range(-40, W + 80, 150)):
        y = 1890 + 14 * abs(math.sin(t * 3 + i * 1.7))
        cv.drawPath(ell(x, y, 92, 100), fillp((20, 22, 45)))


def mic(cv, t):
    """Mic stand, origin at the floor."""
    cv.drawPath(ell(0, 0, 70, 16), fillp((50, 50, 60)))
    cv.drawPath(poly([(0, 0), (0, -380)], close=False), strokep((70, 70, 82), 14))
    cv.drawPath(poly([(0, -380), (40, -420)], close=False), strokep((70, 70, 82), 10))
    draw(cv, ell(50, -440, 26, 34), (200, 200, 215), w=5)


def judge_desk(cv, t):
    draw(cv, rrect(-260, -300, 260, -260, 10), (250, 245, 235), w=7)
    draw(cv, rrect(-240, -260, 240, 0, 8), (170, 40, 60), w=7)
    text(cv, "JUDGE", 0, -120, 80, GOLD2, stroke=8)


def bell(t0):
    def f(cv, t):
        draw(cv, rrect(-60, -20, 60, 0, 6), (90, 60, 40), w=5)
        draw(cv, blob([(-50, -20), (-40, -70), (0, -95), (40, -70), (50, -20)]), GOLD2, w=5)
        u = t - t0
        if 0 <= u < .5:
            for k in range(3):
                a = -2.4 + k * .8
                cv.drawPath(poly([(70 * math.cos(a), -60 + 70 * math.sin(a)), (110 * math.cos(a), -60 + 110 * math.sin(a))],
                                 close=False), strokep(GOLD2, 8))
    return f


def falling_trophy(t0, x, y1):
    p = Prop(trophy, 0, 0, 1.0, z=9)
    p.x.k = [(t0, x)]; p.y.k = [(t0, -300), (t0 + .5, y1)]; p.rot.k = [(t0, -30), (t0 + .5, 0)]
    p.hidden = [(-9, t0), (t0 + .5, 99)]
    return p


def confetti(t0, n=70, seed=4):
    rn = random.Random(seed)
    cols = [GOLD2, TEAL, (255, 90, 120), (140, 170, 255), WHITE]
    ps = [(rn.uniform(0, W), rn.uniform(-900, -50), rn.uniform(260, 520), rn.uniform(0, 6.3), cols[i % 5]) for i in range(n)]

    def f(cv, t):
        if t < t0: return
        u = t - t0
        for x, y, v, r, c in ps:
            yy = y + u * v
            if yy > H: continue
            cv.save(); cv.translate(x + 30 * math.sin(u * 3 + r), yy); cv.rotate(math.degrees(u * 4 + r))
            cv.drawRect(skia.Rect(-12, -6, 12, 6), fillp(c)); cv.restore()
    return Prop(f, 0, 0, z=10)


def red_x(t0, x, y):
    def f(cv, t):
        u = (t - t0) / .25
        if u < 0: return
        r = 130 * min(1, u)
        for a, b in (((-1, -1), (1, 1)), ((1, -1), (-1, 1))):
            cv.drawPath(poly([(x + a[0] * r, y + a[1] * r), (x + b[0] * r, y + b[1] * r)], close=False), strokep(INK, 46))
            cv.drawPath(poly([(x + a[0] * r, y + a[1] * r), (x + b[0] * r, y + b[1] * r)], close=False), strokep(RED, 30))
    return Prop(f, 0, 0, z=9)


BG = [(.9, hall)]


# ---------------------------------------------------------------- scenes
def s0(loop=False):
    """Hook: Kenji at the mic, fists up, the pigeon flapping at him across the stage, Mochi watching.
    Loop: same framing, Kenji holds the trophy under confetti, the pigeon sulks, Mochi glares."""
    m = Prop(mic, MICX, FLY + 60, 1.0, z=2)
    k = Human(BKENJI, 320, FLY + 80, .76, seed=.4); k.z = 4
    k.look.k = [(0, (.9, -.2))]
    p = Pigeon(830, FLY + 40, .72, flip=True, seed=.2); p.z = 5
    c = Cat(200, FLY + 270, .5, seed=.3); c.z = 8
    c.look.k = [(0, (.9, -.6))]
    cam = Cam((540, 1330, 1.12), (540, 1340, 1.17))
    if not loop:
        k.at(-1, pose="cheer", expr="shout", talk=.8).at(1.4, pose="point", expr="smug", talk=.6)
        k.rot.k = [(i * .3, 4 if i % 2 else -4) for i in range(12)]
        p.expr = Steps("angry"); p.flap = [(-1, 1.0), (2.0, 2.8)]
        c.at(-1, expr="stare").at(2.0, expr="smug")
        items = [dict(big("ROUND 2:", 0, 300, 190), pop=False), dict(big("SPELLING BEE.", 0, 480, 170, YELLOW), pop=False),
                 cap("(the pigeon can't spell.)", .8, 680, 60, bg=WHITE, until=2.0),
                 cap("(he signed up anyway.)", 2.0, 680, 60, bg=(160, 240, 220))]
        return Scene(D[0], bg=BG, actors=[m, k, p, c], fg=[crowd], vig=40, items=items,
                     cam=Cam((540, 1330, 1.12), (540, 1340, 1.17), shake=(0, .3, 6)))
    T = .3
    k.at(-1, pose="cheer", expr="joy", prop=trophy_in_hands, talk=.8)
    k.rot.k = [(i * .3, 5 if i % 2 else -5) for i in range(16)]
    p.at(-1, expr="angry")
    c.at(-1, expr="stare").at(2.6, expr="smug")
    items = [big("KENJI WINS.", 0, 300, 210, YELLOW, until=2.1),
             cap("(no twist. he just won.)", .6, 500, 60, bg=WHITE, until=2.1),
             cap("(mochi: jealous.)", 1.3, 640, 60, bg=(160, 240, 220), until=2.1),
             big("ROUND 3?", 2.1, 280, 220), CS(["PICK THE GAME", "COMMENT BELOW"], 2.5, 470, 66)]
    return Scene(D[5], bg=BG, actors=[m, k, p, c, confetti(T)], fg=[crowd], vig=40, items=items, cam=cam)


def s1():
    """Gerald at the judge desk: 'SPELL CAT.' The pigeon at the mic: ...COO. Big red X, buzz."""
    T = 1.4
    d = Prop(judge_desk, 790, FLY + 60, 1.05, z=4)
    g = Human(GERALD, 810, FLY - 60, .7, flip=True, seed=.7); g.z = 3
    g.at(-1, pose="point", expr="smug", talk=1.1).at(T + .3, pose="facepalm", expr="sad")
    g.look.k = [(0, (-.8, 0))]
    m = Prop(mic, 330, FLY + 60, 1.0, z=2)
    p = Pigeon(290, FLY + 60, .75, seed=.2); p.z = 5
    p.at(-1, x=230, move=.01).at(.2, x=300, move=.8, walk=.8)
    p.flap = [(T, T + .4)]
    return Scene(D[1], bg=BG, actors=[d, g, m, p, red_x(T + .3, 300, 1200)], fg=[crowd], vig=40,
                 cam=Cam((540, 1340, 1.12), (560, 1350, 1.18), shake=(T + .3, T + .5, 10)),
                 items=[big("\"SPELL 'CAT'.\"", 0, 300, 180, until=T), big("\"...COO.\"", T, 300, 240, YELLOW),
                        cap("(close.)", T + .8, 500, 64, bg=WHITE)])


def s2():
    """Kenji at the mic spells B-A-T-H; ding on the bell, he cheers."""
    T = 1.5
    m = Prop(mic, MICX, FLY + 60, 1.0, z=2)
    k = Human(BKENJI, 320, FLY + 80, .76, seed=.4); k.z = 4
    k.at(-1, pose="think", expr="smug", talk=1.4).at(T, pose="cheer", expr="joy")
    k.look.k = [(0, (.9, -.3))]
    bl = Prop(bell(T), 830, FLY - 240, 1.3, z=3)
    tb = Prop(lambda cv, t: draw(cv, rrect(-150, -200, 150, 0, 10), (170, 40, 60), w=7), 830, FLY + 60, 1.0, z=2)
    p = Pigeon(870, FLY + 200, .6, flip=True, seed=.2); p.z = 6
    p.expr = Steps("angry"); p.flap = [(T + .3, T + .9)]
    return Scene(D[2], bg=BG, actors=[m, k, tb, bl, p], fg=[crowd], vig=40,
                 cam=Cam((520, 1340, 1.14), (520, 1340, 1.2)),
                 items=[big("\"SPELL 'BATH'.\"", 0, 300, 180, until=T - .1), big("B-A-T-H.", .3, 480, 200, until=T - .1),
                        big("DING!", T, 300, 240, YELLOW), cap("(he's had practice.)", T + .7, 500, 64, bg=WHITE)])


def s3():
    """Close-up on teal rays: the pigeon's FINAL WORD is 'COO'. His ONLY word. He puffs up smugly; Kenji panics."""
    p = Pigeon(700, 2050, 1.0, flip=True, seed=.2); p.z = 4
    p.flap = [(1.4, 2.2)]
    k = Human(BKENJI, 200, 2300, .9, seed=.4); k.z = 3
    k.at(-1, pose="idle", expr="worried").at(1.3, pose="panic", expr="shock")
    k.look.k = [(0, (.9, -.2))]
    return Scene(D[3], bg=[(1.0, rays((20, 110, 130), TEAL, 540, 1350))], actors=[k, p], vig=30,
                 cam=Cam((540, 1300, 1.0), (540, 1310, 1.07), shake=(1.3, 1.5, 10)),
                 items=[big("FINAL WORD:", 0, 300, 190), big("\"COO.\"", .5, 480, 260, YELLOW),
                        cap("(his ONLY word.)", 1.3, 700, 64, bg=WHITE)])


def s4():
    """The pigeon at the mic: C-O-O-O-O-O... he can't stop. Gerald slams the buzzer: TOO MANY O's."""
    T = 2.0
    m = Prop(mic, 330, FLY + 60, 1.0, z=2)
    p = Pigeon(290, FLY + 60, .75, seed=.2); p.z = 5
    p.flap = [(.3, T)]
    d = Prop(judge_desk, 790, FLY + 60, 1.05, z=4)
    g = Human(GERALD, 810, FLY - 60, .7, flip=True, seed=.7); g.z = 3
    g.at(-1, pose="think", expr="worried").at(T, pose="point", expr="shout", talk=.6)
    g.look.k = [(0, (-.8, 0))]
    return Scene(D[4], bg=BG, actors=[d, g, m, p, red_x(T, 300, 1200)], fg=[crowd], vig=40,
                 cam=Cam((540, 1340, 1.12), (540, 1340, 1.2), shake=(T, T + .25, 12)),
                 items=[big("\"C-O-O-O...\"", 0, 300, 170, until=.9), big("\"C-O-O-O-O-O-O...\"", .9, 300, 150, until=T),
                        big("TOO MANY O's.", T, 300, 190, YELLOW), cap("(disqualified.)", T + .5, 500, 64, bg=WHITE)])


scenes = [s0(), s1(), s2(), s3(), s4(), s0(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("yankee", 0, s[1], style="jolly", bpm=220)
    m.cue("entertainer", s[1], s[2], style="sneaky", bpm=190)
    m.cue("yankee", s[2], s[3], style="musicbox", bpm=170)
    m.cue("mountain_king", s[3], s[4], style="tension", bpm=200, minor=True)
    m.cue("mountain_king", s[4], s[5], style="tension", bpm=250, minor=True)
    m.cue("yankee", s[5], end, style="triumph", bpm=224)
    m.sfx("whoosh", 0, .3); m.sfx("pop", .1, .3); coo(m, .4, .45); m.sting(.8, "ding", .3); meow(m, 2.0, .4)
    m.sfx("pop", s[1] + .2, .25); coo(m, s[1] + 1.4, .55, f0=300); m.sfx("slam", s[1] + 1.7, .5); m.sting(s[1] + 1.8, "sad", .35)
    m.sting(s[2] + 1.5, "ding", .5); m.sting(s[2] + 1.6, "chime", .3); coo(m, s[2] + 2.0, .35, f0=420)
    m.sting(s[3] + .5, "question", .35); m.sfx("boom", s[3] + 1.3, .4); coo(m, s[3] + 1.6, .45)
    for i in range(6): coo(m, s[4] + .2 + i * .3, .35, f0=340 + i * 20)
    m.sfx("slam", s[4] + 2.0, .55); m.sting(s[4] + 2.1, "sad", .4)
    m.sting(s[5] + .05, "fanfare", .5); m.sfx("pop", s[5] + .3, .3); meow(m, s[5] + 1.4, .45)
    m.sting(s[5] + 2.5, "question", .35)
    for t in s[1:]: m.sfx("whoosh", t - .12, .2)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep125", scenes, score, check="--check" in sys.argv)
