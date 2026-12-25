import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle
from ep84 import slap, jig
from ep104 import puppy_draw

# Part 108: MY 2027 RESOLUTIONS, RANKED. FORMAT: Tier list / ranking. Pays off Part 107's tease (Kenji's New Year's
# resolutions). Christmas night: Kenji pins his resolutions on a whiteboard tier list; Mochi's paw re-ranks them.
# #1 GET FIT: he lifts a barbell, the cat lands on it, 0 reps -> Kenji puts it in S, the paw swipes it to F.
# #2 SPEND LESS: it's 12:01 and he already ordered 40 cat beds (boxes rain on him) -> the paw puts it in S (more beds).
# #3 WAKE UP AT 6 AM: the new puppy jumps on him... at 4 AM. Then the puppy grabs the whole board and runs: THE DOG
# ATE THE LIST. Loop: the frame-1 bedroom, Kenji throws a new card at an empty wall while the puppy chews the board.
# Ending: the puppy wins. Comment prompt: what's your 2027 resolution?

D = [2.8, 3.0, 2.6, 3.0, 2.5, 3.0, 3.1, 3.4]
SNF = Snow(22, seed=1081, near=True)
SUN, MAGF, TANG, AQUA, DAWN = (250, 205, 80), (175, 55, 120), (255, 140, 50), (60, 210, 200), (60, 50, 120)
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
SWEAT = dict(KENJI, top=(40, 150, 90), top_sh=(25, 115, 70), hood=False)
TIERS = [("S", (240, 60, 70)), ("A", (255, 150, 40)), ("B", (60, 170, 240)), ("F", (130, 130, 150))]
BX, BY, BS = 470, 1450, .82


def bedroom(cv, t):
    """Sunshine-yellow bedroom with teal confetti dots, magenta floor, a 2027 banner, the tree and snowy window."""
    room(cv, t, wall=SUN, floor=MAGF, y=1720, window=True, night=True)
    rn = __import__("random").Random(108)
    for _ in range(40):
        x, y = rn.uniform(0, 1080), rn.uniform(150, 1650)
        cv.drawCircle(x, y, rn.uniform(8, 16), fillp(rn.choice(((40, 170, 170), (240, 90, 140), (255, 255, 255))), 160))
    string_lights(cv, t, [(-40, 640), (360, 690), (720, 650), (1120, 690)], sag=45)
    xmas_tree(cv, t, 960, 1760, .8)


def board(cv, t):
    """Whiteboard tier list on an easel."""
    for sx in (-1, 1):
        draw(cv, poly([(sx * 300, 380), (sx * 330, 560), (sx * 300, 560), (sx * 270, 380)]), (150, 100, 60), w=5)
    draw(cv, rrect(-440, -470, 440, 420, 16), (245, 248, 252), w=10)
    text(cv, "2027 RESOLUTIONS", 0, -420, 54, (40, 60, 160), path=CB)
    for i, (l, c) in enumerate(TIERS):
        y = -300 + i * 190
        draw(cv, rrect(-420, y - 85, -280, y + 85, 10), c, w=6); text(cv, l, -350, y + 2, 110, WHITE, stroke=8)
        cv.drawPath(poly([(-270, y + 92), (420, y + 92)], close=False), strokep((190, 195, 210), 4))


def slot(row, col=0):
    return BX + (-80 + col * 330) * BS, BY + (-300 + row * 190) * BS


def card(l, c=(255, 250, 170)):
    def f(cv, t):
        draw(cv, rrect(-150, -64, 150, 64, 8), c, w=6)
        cv.drawCircle(0, -58, 12, fillp(RED))
        ls = l.split("|")
        for i, line in enumerate(ls): text(cv, line, 0, (i - (len(ls) - 1) / 2) * 50, 46, INK, path=CB)
    return f


def paw(cv, t):
    draw(cv, rrect(-520, -66, 20, 66, 66), (70, 70, 80), w=8)       # Mochi's dark paw (grey arm)
    draw(cv, ell(40, 0, 105, 92), (250, 250, 252), w=8)
    cv.drawCircle(58, 10, 36, fillp((245, 150, 170)))
    for dx, dy in ((98, -52), (122, 0), (98, 52)): cv.drawCircle(dx, dy, 17, fillp((245, 150, 170)))


def barbell(cv, hr, hl, t):
    y = (hr[1] + hl[1]) / 2
    cv.drawRect(skia.Rect(hl[0] - 200, y - 10, hr[0] + 200, y + 10), fillp((90, 90, 100)))
    for x in (hl[0] - 190, hr[0] + 150):
        draw(cv, rrect(x, y - 90, x + 40, y + 90, 10), (40, 40, 50), w=5)
    text(cv, "1 KG", (hr[0] + hl[0]) / 2, y - 40, 40, WHITE, stroke=6)


def phone(cv, t):
    glow(cv, 0, 0, 380, (150, 220, 255), 110)
    draw(cv, rrect(-220, -400, 220, 400, 40), (30, 30, 40), w=8)
    cv.drawPath(rrect(-190, -360, 190, 360, 24), fillp((235, 245, 255)))
    draw(cv, rrect(-160, -320, 160, -220, 14), (60, 200, 110), w=4); text(cv, "ORDER PLACED", 0, -270, 40, WHITE, path=CB)
    text(cv, "40x", 0, -110, 120, INK); text(cv, "CAT BED", 0, 10, 70, INK, path=CB)
    text(cv, "12:01 AM", 0, 140, 56, RED, path=CB); text(cv, "Jan 1", 0, 210, 44, (90, 90, 110), path=CB)


def clock(label):
    def f(cv, t):
        draw(cv, ell(0, 0, 135, 135), (250, 245, 235), w=10)
        for sd in (-1, 1): draw(cv, ell(sd * 95, -125, 40, 40), (240, 200, 60), w=6)
        text(cv, label, 0, 0, 84, RED); text(cv, "AM", 0, 72, 40, INK)
    return f


def bed(cv, t):
    draw(cv, rrect(-380, -60, 380, 60, 20), (90, 120, 220), w=8)
    draw(cv, rrect(-400, -170, -330, 120, 14), (130, 80, 50), w=6)
    draw(cv, ell(-250, -80, 90, 50), WHITE, w=6)


def puppy(x, y, s, flip=False):
    p = Prop(lambda cv, t: puppy_draw(cv, t, 1.6), x, y, s)
    if flip: p.flip.set(-1, True)
    return p


def full_board(cv, t):
    board(cv, t)
    for row, l, c in ((0, "40 CAT|BEDS", (255, 200, 230)), (3, "GET|FIT", (255, 250, 170))):
        cv.save(); cv.translate(-80, -300 + row * 190); cv.rotate(-8); card(l, c)(cv, t); cv.restore()


def mini_board(cv, t):
    cv.save(); cv.scale(.32, .32); full_board(cv, t); cv.restore()


def s0():
    """Hook: Kenji throws a GET FIT card at the board's S row; the paw shoots in from the left to meet it."""
    T = .5
    bd = Prop(board, BX, BY, BS, z=1)
    sx, sy = slot(0)
    cd = Prop(card("GET|FIT"), 0, 0, BS, z=5)
    cd.x.k = [(-.6, 900), (T, sx), (99, sx)]; cd.y.k = [(-.6, 1250), (T * .4, 1000), (T, sy), (99, sy)]
    cd.rot.k = [(-.6, 200), (T, -6), (99, -6)]
    k = Human(SWEAT, 930, 2050, .72, flip=True, seed=.4); k.z = 4
    k.at(-1, pose="point", expr="shout", talk=T + .3).at(T + .9, pose="cheer", expr="joy")
    k.look.k = [(0, (-.9, -.5))]
    pw = Prop(paw, 0, 0, .8, z=6); pw.x.k = [(0, -380), (T + 1.0, -380), (T + 1.3, sx - 170), (T + 1.7, -380)]
    pw.y.k = [(0, sy + 40)]
    c = Cat(140, 2020, .5, hat="santa", seed=.3); c.z = 7; c.at(-1, expr="stare").at(T + 1.1, expr="smug")
    return Scene(D[0], bg=[(.9, bedroom)], actors=[bd, cd, k, pw, c, pow_(T, sx, sy, .5)], fg=[SNF], vig=0,
                 cam=Cam((540, 1260, 1.0), (550, 1250, 1.04), shake=(T, T + .25, 10)),
                 items=[dict(big("MY 2027", 0, 320, 200), pop=False), dict(big("RESOLUTIONS.", 0, 500, 190, YELLOW), pop=False),
                        cap("(ranked by my cat.)", 1.0, 680, 58, bg=WHITE)])


def s1():
    """#1 GET FIT: Kenji lifts a 1 kg barbell; the cat lands on it; he folds to the floor."""
    T = 1.3
    k = Human(SWEAT, 540, 2000, .85, seed=.4); k.z = 3
    k.prop.set(-1, barbell)
    k.at(-1, pose="cheer", expr="intense").at(T, pose="cheer", expr="shock").at(T + .3, pose="panic", expr="sad")
    k.y.k = [(0, 2000), (T, 2000), (T + .35, 2250), (99, 2250)]
    c = Cat(0, 0, .45, hat="santa", seed=.3); c.z = 5; c.at(-1, expr="happy").at(T, expr="smug")
    c.x.k = [(0, -250), (T - .5, -250), (T, 540), (99, 540)]
    c.y.k = [(0, 1100), (T - .5, 1100), (T - .25, 1000), (T, 1370), (T + .35, 1620), (99, 1620)]
    return Scene(D[1], bg=[(1.0, rays(TANG, (255, 200, 120), cy=1500))], actors=[k, c, pow_(T, 540, 1200, .7)], fg=[SNF], vig=0,
                 cam=Cam((540, 1260, 1.0), (540, 1280, 1.07), shake=(T, T + .3, 14)),
                 items=[big("#1: GET FIT.", 0, 330, 190, until=T),
                        big("+1 CAT.", T, 330, 220, YELLOW), cap("(0 reps. day 1.)", T + .4, 520, 62, bg=WHITE)])


def s2():
    """Kenji pins GET FIT in S anyway. The paw swipes it down to F."""
    T, P = .25, 1.2
    bd = Prop(board, BX, BY, BS, z=1)
    (sx, sy), (fx, fy) = slot(0), slot(3)
    cd = slap(Prop(card("GET|FIT"), sx, sy, BS, z=5), T)
    cd.x.k = [(0, sx), (P + .2, sx), (P + .5, fx), (99, fx)]; cd.y.k = [(0, sy), (P + .2, sy), (P + .5, fy), (99, fy)]
    pw = Prop(paw, 0, 0, .8, z=6); pw.x.k = [(0, -700), (P, -700), (P + .2, sx - 170), (P + .5, fx - 170), (P + .9, -700)]
    pw.y.k = [(0, sy), (P + .2, sy), (P + .5, fy), (99, fy)]
    k = Human(SWEAT, 930, 2050, .72, flip=True, seed=.4); k.z = 4
    k.at(-1, pose="hips", expr="smug", talk=.8).at(P + .4, pose="panic", expr="shock").at(P + 1.0, pose="facepalm", expr="sad")
    k.look.k = [(0, (-.9, -.5)), (P + .3, (-.9, .4))]
    return Scene(D[2], bg=[(.9, bedroom)], actors=[bd, cd, pw, k, pow_(P + .5, fx, fy, .5)], vig=40,
                 cam=Cam((540, 1250, 1.0), (520, 1250, 1.04), shake=(P + .45, P + .7, 10)),
                 items=[big('"S TIER."', 0, 330, 230, until=P + .4),
                        big("THE CAT:", P + .4, 320, 180), big("F.", P + .4, 500, 260, YELLOW)])


def s3():
    """#2 SPEND LESS: a giant phone: 40 cat beds ordered at 12:01. Boxes rain down on Kenji."""
    T = 1.4
    ph = Prop(phone, 470, 1180, .8, z=2); jig(ph, 3, .25)
    ph.y.k = [(0, 1350), (.3, 1180), (99, 1180)]
    k = Human(SWEAT, 830, 2080, .7, flip=True, seed=.4); k.z = 4
    k.at(-1, pose="shrug", expr="smile", talk=.8).at(T + .2, pose="panic", expr="shock")
    k.look.k = [(0, (-.9, -.6))]
    bxs = []
    for i, (x, dt) in enumerate(((690, 0), (930, .15), (800, .3))):
        b = Prop(box_prop("BED", None, 300, 180), x, 0, 1.0, z=5 + i)
        b.y.k = [(0, -300), (T + dt, -300), (T + dt + .35, 1700 - i * 150), (99, 1700 - i * 150)]
        b.rot.k = [(0, (-1) ** i * 20), (T + dt + .35, (-1) ** i * 4)]
        bxs.append(b)
    return Scene(D[3], bg=[(1.0, rays(AQUA, (190, 255, 245), cy=1300))], actors=[ph, k] + bxs + [pow_(T + .35, 690, 1700, .6)],
                 fg=[SNF], vig=0, cam=Cam((540, 1250, 1.03), (540, 1260, 1.0), shake=(T + .35, T + .7, 14)),
                 items=[big("#2: SPEND LESS.", 0, 320, 170), cap("(it's 12:01.)", .6, 480, 62, bg=WHITE)])


def s4():
    """Board: the paw slaps SPEND LESS... wait, 40 BEDS straight into S. Sparkles."""
    T = .35
    bd = Prop(board, BX, BY, BS, z=1)
    f = Prop(card("GET|FIT"), *slot(3), BS, z=5)
    b = slap(Prop(card("40 CAT|BEDS", (255, 200, 230)), *slot(0), BS, z=5), T + .3)
    sx, sy = slot(0)
    pw = Prop(paw, 0, 0, .8, z=6); pw.x.k = [(0, -700), (T, sx - 170), (T + .7, sx - 170), (T + 1.0, -700)]
    pw.y.k = [(0, sy)]
    c = Cat(140, 2020, .5, hat="santa", seed=.3); c.z = 7; c.at(-1, expr="happy")
    k = Human(SWEAT, 930, 2050, .72, flip=True, seed=.4); k.z = 4
    k.at(-1, pose="shrug", expr="worried").at(T + .8, pose="cheer", expr="joy")
    k.look.k = [(0, (-.9, -.6))]
    return Scene(D[4], bg=[(.9, bedroom)], actors=[bd, f, b, pw, k, c, sparkle(T + .3, sx, sy, seed=10)], vig=40,
                 cam=Cam((540, 1240, 1.04), (540, 1250, 1.0)),
                 items=[big("THE CAT:", 0, 320, 180), big("S TIER.", 0, 490, 220, YELLOW),
                        cap("(more beds.)", T + .6, 670, 66, bg=WHITE)])


def s5():
    """#3 WAKE UP AT 6 AM: Kenji asleep; the puppy leaps on him. It worked! ...the clock says 4:00."""
    T = 1.0
    def dawn(cv, t): room(cv, t, wall=DAWN, floor=(110, 70, 140), y=1520, window=True, night=True)
    bd_ = Prop(bed, 560, 1640, 1.0, z=1)
    k = Human(SWEAT, 200, 1600, .85, seed=.4); k.z = 2
    k.rot.k = [(0, 90), (T, 90), (T + .2, 70), (99, 70)]
    k.at(-1, pose="idle", expr="sleep").at(T, pose="panic", expr="shock"); k.look.k = [(0, (0, -.9))]
    p = puppy(0, 0, .8); p.z = 4
    p.x.k = [(0, 1350), (T - .5, 1350), (T, 600), (99, 600)]
    p.y.k = [(0, 1600), (T - .5, 1600), (T - .25, 1250), (T, 1560), (T + .2, 1520), (T + .4, 1560), (T + .6, 1520), (T + .8, 1560), (99, 1560)]
    ck = Prop(clock("4:00"), 860, 1060, 1.0, z=1); jig(ck, 6, .08, 60)
    return Scene(D[5], bg=[(.9, dawn)], actors=[bd_, ck, k, p, pow_(T, 600, 1450, .6)], vig=80,
                 cam=Cam((540, 1260, 1.0), (540, 1260, 1.06), shake=(T, T + .3, 12)),
                 items=[big("#3: UP AT 6 AM.", 0, 320, 170, until=T + .3),
                        big("IT WORKED!", T + .3, 320, 190, YELLOW),
                        cap("(the dog woke him. at 4.)", T + .8, 500, 58, bg=WHITE)])


def s6():
    """The puppy jumps, bites the whole tier board and runs off with it. The paw swipes at nothing."""
    T = 1.1
    bd = Prop(full_board, BX, BY, BS, z=2)
    bd.x.k = [(0, BX), (T, BX), (T + 1.2, -900)]; bd.y.k = [(0, BY), (T, BY), (T + .2, BY + 80), (99, BY + 80)]
    bd.rot.k = [(0, 0), (T, 0), (T + .2, -10), (T + .5, 8), (T + .8, -10), (T + 1.1, 6)]
    p = puppy(0, 0, .75, flip=True); p.z = 3
    p.x.k = [(0, 1350), (T - .5, 1350), (T, 700), (T + 1.2, -650)]
    p.y.k = [(0, 2000), (T - .5, 2000), (T - .2, 1700), (T, 1960), (99, 1960)]
    k = Human(SWEAT, 930, 2050, .72, flip=True, seed=.4); k.z = 4
    k.at(-1, pose="point", expr="smug", talk=.6).at(T, pose="panic", expr="shock")
    k.look.k = [(0, (-.9, -.5))]
    pw = Prop(paw, 0, 0, .8, z=6); pw.x.k = [(0, -700), (T + .6, -700), (T + .9, 200), (T + 1.4, -700)]
    pw.y.k = [(0, 1300)]
    return Scene(D[6], bg=[(.9, bedroom)], actors=[bd, p, k, pw, pow_(T, 500, 1500, .7)], fg=[SNF], vig=0,
                 cam=Cam((540, 1250, 1.0), (530, 1250, 1.03), shake=(T, T + .3, 12)),
                 items=[big("THE DOG ATE", T, 320, 190), big("THE LIST.", T, 490, 220, YELLOW),
                        cap("(even S tier.)", T + .6, 670, 62, bg=WHITE)])


def s7():
    """Loop: frame-1 framing, empty wall. Kenji throws a new card; it bounces off; the puppy chews the board below."""
    T = .5
    sx, sy = slot(0)
    cd = Prop(card("NEW|LIST"), 0, 0, BS, z=5)
    cd.x.k = [(-.6, 900), (T, sx), (T + .8, sx - 60)]; cd.y.k = [(-.6, 1250), (T * .4, 1000), (T, sy), (T + .8, 1980), (99, 1980)]
    cd.rot.k = [(-.6, 200), (T, -6), (T + .8, 80)]
    k = Human(SWEAT, 930, 2050, .72, flip=True, seed=.4); k.z = 4
    k.at(-1, pose="point", expr="shout", talk=T + .3).at(T + .9, pose="shrug", expr="sad")
    k.look.k = [(0, (-.9, -.5))]
    mb = Prop(mini_board, 420, 1900, 1.0, z=6); jig(mb, 6, .12, 40)
    p = puppy(320, 2030, .6); p.z = 7
    c = Cat(140, 2020, .5, hat="santa", seed=.3); c.z = 8; c.at(-1, expr="stare")
    return Scene(D[7], bg=[(.9, bedroom)], actors=[cd, k, mb, p, c, pow_(T, sx, sy, .5)], fg=[SNF], vig=0,
                 cam=Cam((540, 1260, 1.0), (550, 1250, 1.04), shake=(T, T + .25, 10)),
                 items=[big("THE DOG", 0, 320, 200), big("RANKS THEM NOW.", 0, 490, 160, YELLOW),
                        cap("(day 1 of 2027. 0 for 3.)", .9, 670, 56, bg=WHITE),
                        CS(["WHAT'S YOUR", "2027 RESOLUTION?"], 1.7, 850, 72)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def woof(m, t, g=.5):
    coo(m, t, g, f0=520)


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("joy_to_the_world", 0, s[1], style="jolly", bpm=204)
    m.cue("deck_the_halls", s[1], s[2], style="tension", bpm=244)
    m.cue("god_rest_ye", s[2], s[3], style="sneaky", bpm=196, minor=True)
    m.cue("jingle_bells", s[3], s[4], style="jolly", bpm=230)
    m.cue("we_wish_you", s[4], s[5], style="triumph", bpm=206)
    m.cue("silent_night", s[5], s[5] + 1.3, style="musicbox", bpm=80); m.cue("carol_of_the_bells", s[5] + 1.3, s[6], style="tension", bpm=240)
    m.cue("jingle_bells", s[6], s[7], style="tension", bpm=252, minor=True)
    m.cue("joy_to_the_world", s[7], end, style="jolly", bpm=204)
    m.sfx("whoosh", 0, .4); m.sfx("slam", .5, .6); m.sfx("whoosh", 1.5, .4); meow(m, 1.7, .35); m.sting(1.0, "ding", .4)
    meow(m, s[1] + 1.0, .4); m.sfx("boom", s[1] + 1.3, .6); m.sting(s[1] + 1.5, "sad", .4)
    m.sfx("pop", s[2] + .25, .6); m.sfx("whoosh", s[2] + 1.2, .5); m.sfx("slam", s[2] + 1.7, .5); m.sting(s[2] + 1.8, "question", .4)
    m.sting(s[3] + .4, "chime", .4); [m.sfx("boom", s[3] + 1.75 + d, .45) for d in (0, .15, .3)]
    m.sfx("pop", s[4] + .65, .6); m.sting(s[4] + .7, "fanfare", .5); meow(m, s[4] + 1.2, .4)
    woof(m, s[5] + .5, .5); m.sfx("boom", s[5] + 1.0, .5); woof(m, s[5] + 1.2, .5); m.sting(s[5] + 1.3, "ding", .4)
    woof(m, s[6] + .7, .5); m.sfx("whoosh", s[6] + 1.1, .6); m.sting(s[6] + 1.2, "sad", .4); woof(m, s[6] + 1.8, .4)
    m.sfx("whoosh", s[7], .4); m.sfx("slam", s[7] + .5, .6); woof(m, s[7] + 1.0, .4); m.sting(s[7] + 1.7, "question", .4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep108", scenes, score, check="--check" in sys.argv)
