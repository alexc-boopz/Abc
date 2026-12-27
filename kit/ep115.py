import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle

# Part 115: MY KEY. MY RULES. FORMAT: Pigeon rivalry. First normal (non-holiday) episode after the season.
# Pays off Part 114's tease (Kenji uses the house key to make house rules / Mochi wants revenge for the lint roller).
# Kenji hammers up KENJI'S RULES. Every rule backfires on the pigeon: RULE 1 NO BIRDS -> the pigeon steals the key;
# RULE 2 THE COUCH IS MINE -> the pigeon, Mochi and (somehow) Gerald already own the couch; RULE 3 WE VOTE ->
# Mochi votes pigeon (revenge for the lint roller), Gerald too. NEW RULE: NO KENJI. The pigeon flaps him out the door.
# Loop: frame-1 framing, the board now says PIGEON'S RULES, the pigeon pecks it like a hammer, Kenji knocks outside.

music.CAROLS["mountain_king"] = dict(meter=4, tonic=9, melody=music.mel(   # Grieg, "In the Hall of the Mountain King" (1875)
    "A3:.5 B3:.5 C4:.5 D4:.5 E4:.5 C4:.5 E4:1 D#4:.5 B3:.5 D#4:1 D4:.5 Bb3:.5 D4:1 "
    "A3:.5 B3:.5 C4:.5 D4:.5 E4:.5 C4:.5 E4:.5 A4:.5 G4:.5 E4:.5 C4:.5 E4:.5 G4:1.5"),
    chords=music.chords("Am:4 E7:2 Dm:2 Am:4 C:2 E7:2"))
music.CAROLS["can_can"] = dict(meter=4, tonic=0, melody=music.mel(          # Offenbach, "Galop infernal" (1858)
    "G4:1.5 G4:.5 A4:.5 C5:.5 B4:.5 A4:.5 D5:1 D5:1 D5:.5 E5:.5 B4:.5 C5:.5 A4:1 A4:1 A4:.5 C5:.5 B4:.5 A4:.5 "
    "G4:.5 G5:.5 F#5:.5 E5:.5 D5:.5 C5:.5 B4:.5 A4:.5 G4:2"),
    chords=music.chords("C:4 G:4 G:2 C:2 C:2 G:2 C:2"))
music.CAROLS["march"] = dict(meter=4, tonic=5, melody=music.mel(           # original: a pompous little march
    "F4:.5 F4:.5 A4:.5 C5:.5 F5:1 C5:1 D5:.5 C5:.5 Bb4:.5 A4:.5 G4:2 "
    "E4:.5 G4:.5 Bb4:.5 C5:.5 E5:1 C5:1 D5:.5 C5:.5 Bb4:.5 G4:.5 F4:2"),
    chords=music.chords("F:4 Bb:2 C7:2 C:4 C7:2 F:2"))

D = [3.0, 3.2, 3.4, 3.4, 3.0, 3.8]
MINT, LEMON, WOOD, PLUM, ROSE = (120, 215, 180), (255, 240, 150), (190, 125, 70), (150, 50, 120), (255, 110, 160)
FLY = 1640
CORK, PAPER = (205, 150, 95), (252, 250, 240)


def board(lines, title, tcol=RED, tally=None):
    """Cork board with a paper sheet: title + rule lines; tally=(t)->(k, p) draws a vote count instead."""
    def f(cv, t):
        draw(cv, rrect(-240, -330, 240, 0, 16), CORK, w=8)
        for i in range(14):
            cv.drawCircle(-210 + (i * 67) % 420, -300 + (i * 41) % 290, 5, fillp(shade(CORK, .8)))
        draw(cv, rrect(-200, -310, 200, -20, 6), PAPER, w=5)
        text(cv, title, 0, -235, 62, tcol)
        if tally is None:
            for i, s in enumerate(lines):
                text(cv, s, 0, -160 + i * 60, 46, INK, path=ARCH)
        else:
            kv, pv = tally(t)
            text(cv, "KENJI", -95, -165, 44, INK, path=ARCH); text(cv, "PIGEON", 95, -165, 44, INK, path=ARCH)
            cv.drawPath(poly([(0, -195), (0, -40)], close=False), strokep(INK, 5))
            for side, n in ((-1, kv), (1, pv)):
                for j in range(n):
                    x = side * 95 - 50 + j * 26
                    cv.drawPath(poly([(x, -125), (x - 6, -55)], close=False), strokep(RED if side > 0 else INK, 9))
        for x in (-170, 170):
            draw(cv, ell(x, -300, 16, 16), RED, w=4)
    return f


def door_draw(open_k=lambda t: 0.0, knock=None):
    """Front door with a round window; open_k(t) 0..1 swings it open onto a sunny street."""
    def f(cv, t):
        draw(cv, rrect(-160, -820, 160, 0, 10), (90, 60, 40), w=8)
        cv.drawPath(rrect(-140, -800, 140, 0, 6), fillp((150, 210, 255)))
        cv.drawPath(rrect(-140, -300, 140, 0, 0), fillp((120, 200, 110)))
        cv.drawCircle(80, -640, 50, fillp((255, 240, 120)))
        k = open_k(t)
        dx = 0
        if knock:
            for kt in knock:
                if 0 <= t - kt < .25: dx = 10 * math.sin((t - kt) * 90)
        w = 280 * (1 - .85 * k)
        cv.save(); cv.translate(dx, 0)
        draw(cv, rrect(-140, -800, -140 + w, 0, 6), (220, 70, 70), w=7)
        if k < .5:
            cx = -140 + w / 2
            draw(cv, ell(cx, -600, 60 * (1 - k), 60), (190, 230, 255), w=6)
            draw(cv, rrect(cx - 80 * (1 - k), -440, cx + 80 * (1 - k), -200, 10), shade((220, 70, 70), .85), w=5)
            draw(cv, ell(-140 + w - 30 * (1 - k), -380, 14, 14), (255, 205, 60), w=4)
        cv.restore()
    return f


def hallway(cv, t):
    """Mint hallway with lemon stripes and a wood floor."""
    sky(cv, MINT, shade(MINT, .9), 0, FLY)
    for i in range(12):
        cv.drawRect(skia.Rect(i * 110, 0, i * 110 + 46, FLY), fillp(LEMON, 120))
    draw(cv, rrect(-200, FLY - 60, 1300, FLY, 0), (250, 250, 245), w=5)
    ground(cv, FLY, WOOD, shade(WOOD, .8))
    for i in range(10):
        cv.drawPath(poly([(i * 140 - 100, FLY), (i * 200 - 500, H + 400)], close=False), strokep(shade(WOOD, .7), 5))
    for x in (90, 1010):   # wall lamps
        glow(cv, x, 640, 120, (255, 240, 180), 90)
        draw(cv, poly([(x - 50, 680), (x + 50, 680), (x + 30, 600), (x - 30, 600)]), (255, 230, 140), w=6)


def lounge(cv, t):
    """Plum living room with rose diamonds, a big sunny window and a rug."""
    room(cv, t, wall=PLUM, floor=(70, 140, 160), y=FLY - 60, window=False, night=False)
    for i in range(8):
        for j in range(12):
            x = 70 + i * 140 + (70 if j % 2 else 0); y = 60 + j * 130
            cv.drawPath(poly([(x, y - 30), (x + 22, y), (x, y + 30), (x - 22, y)]), fillp(ROSE, 110))
    draw(cv, rrect(330, 430, 760, 860, 8), (250, 240, 220), w=8)
    cv.save(); cv.clipPath(rrect(350, 450, 740, 840, 4), doAntiAlias=True)
    sky(cv, (130, 200, 255), (220, 240, 255), 450, 840); clouds(cv, t, y=560, a=200, speed=20)
    cv.restore()
    draw(cv, ell(540, FLY + 120, 520, 90), (255, 200, 90), w=6)


def couch_back(cv, t):
    draw(cv, rrect(-420, -470, 420, -120, 60), shade((60, 170, 220), .8), w=10)


def couch_front(cv, t):
    c = (60, 170, 220)
    draw(cv, rrect(-380, -240, 380, -40, 34), c, w=10)
    for sd in (-1, 1): draw(cv, rrect(sd * 430 - 70, -330, sd * 430 + 70, -20, 46), c, w=10)
    for x in (-330, 330): draw(cv, rrect(x - 16, -40, x + 16, 10, 6), (90, 60, 40), w=5)


def gold_key(cv, t):
    glow(cv, 0, 0, 160, YELLOW, 80)
    draw(cv, ell(-110, 0, 64, 64), (255, 205, 60), w=8); cv.drawPath(ell(-110, 0, 26, 26), fillp(MINT))
    draw(cv, rrect(-55, -18, 150, 18, 9), (255, 205, 60), w=8)
    for x in (95, 132): draw(cv, rrect(x - 12, 8, x + 12, 62, 5), (255, 205, 60), w=6)


def remote(cv, t):
    draw(cv, rrect(-30, -90, 30, 90, 14), (50, 50, 60), w=5)
    cv.drawCircle(0, -55, 12, fillp(RED))
    for j in range(3): cv.drawCircle(0, -10 + j * 30, 9, fillp((200, 200, 210)))


def hammer_swing(fast=7.0):
    def f(cv, hr, hl, t):
        x, y = hr
        ang = -50 + 75 * abs(math.sin(t * fast))
        cv.save(); cv.translate(x, y); cv.rotate(ang)
        draw(cv, rrect(-12, -230, 12, 40, 7), (200, 140, 80), w=6)
        draw(cv, rrect(-90, -300, 90, -205, 14), (150, 160, 184), w=8)
        cv.restore()
    return f


def tuna_vote(cv, t):
    draw(cv, rrect(-70, -45, 70, 45, 8), PAPER, w=5)
    text(cv, "PIGEON", 0, 14, 34, RED, path=ARCH)


def s0(loop=False):
    """Hook: Kenji mid-hammer nailing KENJI'S RULES to the cork board; the pigeon lands on his head."""
    bd = Prop(board(["1. NO BIRDS", "2. COUCH = MINE", "3. WE VOTE"], "KENJI'S RULES") if not loop else
              board(["1. NO KENJI", "2. NO KENJI", "3. SEE RULE 1"], "PIGEON'S RULES"), 600, 1460, 1.0, z=2)
    dr = Prop(door_draw(knock=[1.4, 1.7, 2.0] if loop else None), 1010, FLY + 10, .95, z=1)
    c = Cat(840, FLY + 70, .42, flip=True, seed=.3); c.z = 6
    acts = [bd, dr, c]
    if not loop:
        k = Human(KENJI, 250, FLY + 80, .6, seed=.4); k.z = 5
        k.prop = Steps(hammer_swing())
        k.at(-1, pose="point", expr="intense", talk=1.2).at(1.9, pose="panic", expr="shock")
        k.look.k = [(0, (.8, -.3))]
        k.rot.k = [(j * .2, 3 if j % 2 else -3) for j in range(16)]
        c.at(-1, expr="stare")
        p = Pigeon(0, 0, .42, flip=True, seed=.2); p.z = 7; p.flap = [(0, 1.9)]
        p.x.k = [(0, 980), (1.9, 290)]; p.y.k = [(0, 800), (1.2, 1000), (1.9, 1270)]
        p.at(1.9, expr="angry")
        acts += [k, p, pow_(1.9, 290, 1250, .4)]
        items = [dict(big("MY KEY.", 0, 330, 200), pop=False),
                 dict(big("MY RULES.", 0, 510, 200, YELLOW), pop=False),
                 cap("(mom gave him the house.)", .7, 680, 58, bg=WHITE, until=1.9),
                 cap("(the pigeon also lives here.)", 1.95, 680, 58, bg=WHITE)]
        return Scene(D[0], bg=[(.9, hallway)], actors=acts, vig=40,
                     cam=Cam((500, 1340, 1.18), (480, 1350, 1.24), shake=(1.9, 2.2, 7)), items=items)
    c.at(-1, expr="smug")
    p = Pigeon(0, 0, .42, seed=.2); p.z = 7
    p.x.k = [(0, 430)]; p.y.k = [(0, 1140)]
    p.at(-1, walk=99)
    g = Human(GERALD, 260, FLY + 80, .56, seed=.7); g.z = 5
    g.at(-1, pose="hold", expr="smile", talk=.6)
    acts += [p, g]
    items = [big("PIGEON'S RULES.", 0, 330, 150, YELLOW),
             dict(cap("(knock knock.)", 1.3, 520, 58, bg=WHITE), until=2.2),
             dict(big("\"...CAN I COME IN?\"", 1.3, 600, 92), until=2.3),
             CS(["WHOSE RULES WIN", "AT YOUR HOUSE?"], 2.3, 560, 70)]
    return Scene(D[5], bg=[(.9, hallway)], actors=acts, vig=40,
                 cam=Cam((500, 1340, 1.18), (480, 1350, 1.24)), items=items)


def s1():
    """Close-up: Kenji points: RULE 1: NO BIRDS! The pigeon swoops through and snatches the key from his hand."""
    T = 1.5
    k = Human(KENJI, 380, FLY + 520, 1.0, seed=.4); k.z = 4
    k.at(-1, pose="point", expr="shout", talk=1.2).at(T + .2, pose="panic", expr="shock")
    k.look.k = [(0, (.9, -.4))]
    ky = Prop(gold_key, 0, 0, .7, z=6)
    ky.x.k = [(0, 640), (T, 640), (T + .6, 1250)]; ky.y.k = [(0, 1050), (T, 1050), (T + .6, 600)]
    ky.rot.k = [(0, -30), (T, -20), (T + .6, 200)]
    p = Pigeon(0, 0, .7, seed=.2); p.z = 7; p.flap = [(0, 9)]
    p.x.k = [(0, -300), (T, 560), (T + .6, 1180)]; p.y.k = [(0, 1500), (T, 1150), (T + .6, 680)]
    return Scene(D[1], bg=[(1.0, rays((60, 200, 170), (200, 255, 220), 700, 1100))], actors=[k, ky, p, pow_(T, 640, 1050, .5)], vig=30,
                 cam=Cam((540, 1300, 1.0), (560, 1280, 1.06), shake=(T, T + .3, 8)),
                 items=[big("RULE 1:", 0, 330, 170), big("NO BIRDS!", .3, 500, 200, YELLOW, until=T),
                        big("KEY: GONE.", T + .1, 500, 200, YELLOW),
                        cap("(rule 1 lasted 2 seconds.)", T + .6, 680, 58, bg=WHITE)])


def s2():
    """RULE 2: THE COUCH IS MINE. The couch is already full: the pigeon with the remote, Mochi, and Gerald."""
    cb = Prop(couch_back, 540, FLY + 40, 1.0, z=1)
    cf = Prop(couch_front, 540, FLY + 40, 1.0, z=6)
    g = Human(GERALD, 260, FLY - 90, .52, seed=.7); g.z = 3
    g.at(-1, pose="idle", expr="smile").at(1.6, pose="wave", expr="joy", talk=.8)
    p = Pigeon(560, FLY - 210, .45, seed=.2); p.z = 4
    rm = Prop(remote, 690, FLY - 330, .6, z=5); rm.rot.k = [(0, 20)]
    c = Cat(800, FLY - 190, .4, flip=True, seed=.3); c.z = 4; c.at(-1, expr="smug")
    k = Human(KENJI, 0, 0, .62, seed=.4); k.z = 7
    k.x.k = [(0, -150), (.9, 150), (D[2], 170)]; k.y.k = [(0, FLY + 230)]
    k.at(-1, walk=.9, expr="joy").at(.9, pose="shrug", expr="shock").at(2.2, pose="facepalm", expr="sad")
    return Scene(D[2], bg=[(.9, lounge)], actors=[cb, g, p, rm, c, cf, k], vig=40,
                 cam=Cam((520, 1300, 1.05), (560, 1290, 1.1)),
                 items=[big("RULE 2:", 0, 330, 170), big("THE COUCH IS MINE.", .3, 500, 130, YELLOW, until=1.6),
                        big("COUCH: FULL.", 1.6, 500, 180, YELLOW),
                        cap("(why is gerald here??)", 2.1, 680, 58, bg=WHITE)])


def s3():
    """RULE 3: WE VOTE. Mochi drops a PIGEON vote (revenge for the lint roller), Gerald too. PIGEON 3, KENJI 1."""
    def tally(t):
        return 1, (1 if t < 1.1 else 2 if t < 1.8 else 3)
    bd = Prop(board([], "THE VOTE", tcol=PLUM, tally=tally), 560, 1460, 1.0, z=2)
    dr = Prop(door_draw(), 1010, FLY + 10, .95, z=1)
    k = Human(KENJI, 220, FLY + 80, .56, seed=.4); k.z = 5
    k.at(-1, pose="cheer", expr="smug").at(1.2, pose="shrug", expr="worried").at(2.0, pose="facepalm", expr="sad")
    c = Cat(0, 0, .42, flip=True, seed=.3); c.z = 6
    c.x.k = [(0, 1000), (.9, 760)]; c.y.k = [(0, FLY + 70)]; c.at(-1, walk=.9, expr="smug")
    v = Prop(tuna_vote, 0, 0, .9, z=7)
    v.x.k = [(0, 760), (.6, 760), (1.1, 640)]; v.y.k = [(0, FLY - 40), (.6, FLY - 40), (1.1, 1340)]
    v.s.k = [(0, 0), (.55, 0), (.6, .9), (1.1, .3)]
    g = Human(GERALD, 0, 0, .5, flip=True, seed=.7); g.z = 4
    g.x.k = [(0, 1300), (1.6, 900)]; g.y.k = [(0, FLY + 60)]
    g.at(-1, walk=1.6, pose="hold", expr="smile").at(1.6, pose="point", expr="joy")
    return Scene(D[3], bg=[(.9, hallway)], actors=[bd, dr, g, k, c, v, pow_(1.8, 650, 1350, .35)], vig=40,
                 cam=Cam((520, 1350, 1.22), (520, 1340, 1.16)),
                 items=[big("RULE 3:", 0, 330, 170), big("WE VOTE!", .3, 500, 200, YELLOW, until=1.8),
                        big("PIGEON WINS.", 1.8, 500, 180, YELLOW),
                        cap("(mochi: revenge for the lint roller.)", 2.2, 680, 52, bg=WHITE)])


def s4():
    """The pigeon's first rule: NO KENJI. He flaps at Kenji, who flies backwards out the front door. SLAM."""
    T = 1.0
    op = lambda t: 0.0 if t < .4 else min(1, (t - .4) / .3) if t < 1.8 else max(0, 1 - (t - 1.8) / .15)
    dr = Prop(door_draw(open_k=op), 900, FLY + 10, 1.05, z=1)
    k = Human(KENJI, 0, 0, .58, flip=True, seed=.4); k.z = 4
    k.x.k = [(0, 420), (T, 420), (T + .7, 930)]; k.y.k = [(0, FLY + 80), (T, FLY + 80), (T + .4, FLY - 80), (T + .7, FLY - 20)]
    k.s.k = [(0, .58), (T, .58), (T + .7, .3)]; k.rot.k = [(0, 0), (T, 0), (T + .7, -300)]
    k.at(-1, pose="beg", expr="worried").at(T, pose="panic", expr="shock").at(T + .72, hide=9)
    p = Pigeon(130, FLY + 40, .7, seed=.2); p.z = 5; p.flap = [(.3, 1.6)]; p.at(-1, expr="angry")
    p.x.k = [(0, 120), (T, 260)]; p.y.k = [(0, FLY + 40), (T, FLY - 60), (1.6, FLY + 40)]
    hall = lambda cv, t: hallway(cv, t)
    return Scene(D[4], bg=[(.9, hall)], actors=[dr, k, p, pow_(T, 420, FLY - 250, .5), pow_(1.95, 900, FLY - 400, .6)], vig=40,
                 cam=Cam((520, 1340, 1.16), (580, 1340, 1.2), shake=(1.9, 2.3, 10)),
                 items=[big("NEW RULE:", 0, 330, 170, YELLOW), big("NO KENJI.", .3, 500, 200),
                        cap("(effective immediately.)", 2.0, 680, 58, bg=WHITE)])


scenes = [s0(), s1(), s2(), s3(), s4(), s0(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("march", 0, s[1], style="jolly", bpm=150)
    m.cue("mountain_king", s[1], s[2], style="sneaky", bpm=200)
    m.cue("march", s[2], s[3], style="sneaky", bpm=170, minor=True)
    m.cue("mountain_king", s[3], s[4], style="tension", bpm=240)
    m.cue("can_can", s[4], s[5], style="triumph", bpm=220)
    m.cue("march", s[5], end, style="jolly", bpm=150)
    for j in range(5): m.sfx("thud", .1 + j * .45, .35)
    coo(m, 1.9, .5); m.sting(2.0, "sad", .3)
    m.sting(s[1] + .3, "ding", .4); m.sfx("whoosh", s[1] + 1.4, .4); coo(m, s[1] + 1.6, .45, f0=480)
    m.sting(s[2] + 1.6, "question", .35); m.sting(s[2] + 2.2, "sad", .3)
    meow(m, s[3] + .5, .4); m.sfx("pop", s[3] + 1.1, .4); m.sfx("pop", s[3] + 1.8, .4); m.sting(s[3] + 1.9, "fanfare", .4)
    coo(m, s[4] + .4, .5, f0=300); m.sfx("whoosh", s[4] + 1.0, .5); m.sfx("slam", s[4] + 1.9, .7)
    for kt in (1.4, 1.7, 2.0): m.sfx("thud", s[5] + kt, .5)
    m.sting(s[5] + 2.3, "question", .35)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep115", scenes, score, check="--check" in sys.argv)
