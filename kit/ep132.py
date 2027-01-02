import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import pow_, meow, YELLOW, RED
from ep89 import coo, sparkle
import ep119  # registers "tell" (Rossini, 1829) and "entertainer" (Joplin, 1902)
import ep126  # registers "morning" (Grieg, 1875)
from ep131 import bath_door, towel_hand, DX0, DX1, DY0

# Part 132: THE PIGEON HAS A KEY. FORMAT: Pigeon rivalry. Pays off Part 131's vote (nobody voted, so Mochi picked
# B: Gerald gets the bathroom first, and the pigeon has the other key). Hook: dawn rooftop, the pigeon flaps past
# with a gold key in its beak, Kenji leaping after it. Gerald is already in the bath (ETA 3 hours). Kenji vs the
# pigeon on the roof ledge, first to the key: the pigeon flies (pigeons can fly). The other key is the bathroom
# WINDOW key: the pigeon lets itself in, then two friends. Gerald is kicked out in a towel. PIGEONS 3, HUMANS 0.
# Mochi is the lifeguard. Ending: the pigeon wins. Loop: the frame-1 rooftop chase.

D = [3.0, 3.2, 3.4, 3.6, 3.2, 3.6]
FLY = 1700
PEACH, CORAL, NAVY, GOLD = (255, 196, 160), (240, 120, 110), (40, 50, 90), (255, 205, 60)
SAFF, SAFF2, TILEY = (255, 220, 120), (240, 196, 90), (255, 236, 170)


# ---------------------------------------------------------------- props
def key(cv, t, s=1.0):
    cv.save(); cv.scale(s, s)
    glow(cv, 0, 0, 110, YELLOW, 70)
    draw(cv, ell(-70, 0, 42, 42), GOLD, w=7); cv.drawPath(ell(-70, 0, 16, 16), fillp(NAVY))
    draw(cv, rrect(-35, -12, 100, 12, 6), GOLD, w=6)
    for x in (62, 88): draw(cv, rrect(x - 9, 6, x + 9, 40, 4), GOLD, w=5)
    cv.restore()


def beak_key(p, s, flip):
    """A key that rides in pigeon p's beak (same keyframes, offset to the beak)."""
    ox = (-185 if flip else 185) * s
    def f(cv, t):
        cv.save(); cv.rotate(10 * math.sin(t * 9)); key(cv, t, .8); cv.restore()
    k = Prop(f, p.x.k[0][1] + ox if p.x.k else 540, 0, s * 1.2, z=p.z + 1)
    k.x.k = [(a, v + ox) for a, v in p.x.k]
    k.y.k = [(a, v - 215 * s) for a, v in p.y.k]
    return k


def duck(cv, t):
    bob = 6 * math.sin(t * 3)
    draw(cv, blob([(-60, bob), (-55, -50 + bob), (40, -55 + bob), (60, bob)]), YELLOW, w=5)
    draw(cv, ell(30, -80 + bob, 34, 32), YELLOW, w=5)
    draw(cv, poly([(58, -86 + bob), (92, -78 + bob), (58, -68 + bob)]), (255, 140, 40), w=4)
    cv.drawCircle(38, -88 + bob, 6, fillp(INK))


# ---------------------------------------------------------------- sets
def rooftop(cv, t):
    """Dawn rooftop: peach-to-coral sky, a low sun, a navy skyline, a brick parapet, chimney and TV antenna."""
    sky(cv, (255, 150, 120), PEACH, 0, FLY)
    glow(cv, 820, 1130, 260, (255, 240, 170), a=200)
    cv.drawCircle(820, 1130, 110, fillp((255, 236, 160)))
    clouds(cv, t, y=600, col=(255, 230, 220), a=120, speed=18)
    skyline(cv, t, base=1500, seed=11, col=NAVY, lit=(255, 200, 120))
    # chimney + antenna (background, left)
    draw(cv, rrect(60, 1240, 220, FLY, 4), (180, 80, 70), w=6)
    draw(cv, rrect(40, 1220, 240, 1270, 4), (150, 66, 60), w=6)
    cv.drawPath(poly([(960, FLY), (960, 1250)], close=False), strokep(INK, 10))
    for k in range(3):
        cv.drawPath(poly([(900 + k * 15, 1290 + k * 50), (1020 - k * 15, 1290 + k * 50)], close=False), strokep(INK, 8))
    # brick parapet (the ledge)
    draw(cv, rrect(-300, FLY - 60, W + 300, FLY + 40, 6), (200, 100, 80), w=7)
    for r in range(2):
        for i in range(-3, 14):
            x = i * 120 + (60 if r else 0)
            cv.drawPath(poly([(x, FLY - 60 + r * 50), (x, FLY - 10 + r * 50)], close=False), strokep((150, 66, 60), 5))
    cv.drawPath(poly([(-300, FLY - 10), (W + 300, FLY - 10)], close=False), strokep((150, 66, 60), 5))
    ground(cv, FLY + 40, (120, 110, 120), (90, 80, 95))


def hall2(cv, t):
    """Gerald's upstairs landing: teal wall with cream polka dots, a navy dado, a fern, a checked floor."""
    sky(cv, (70, 160, 165), (55, 135, 145), 0, FLY - 100)
    for j in range(0, 18):
        for i in range(-2, 14):
            cv.drawCircle(i * 100 + (50 if j % 2 else 0), j * 90, 14, fillp((240, 232, 205), 150))
    cv.drawRect(skia.Rect(-400, 1300, W + 400, FLY - 100), fillp(NAVY))
    cv.drawRect(skia.Rect(-400, 1290, W + 400, 1306), fillp(GOLD))
    cv.drawRect(skia.Rect(DX0 - 30, DY0 - 30, DX1 + 30, FLY - 96), fillp((240, 232, 205)))
    cv.drawPath(rrect(DX0 - 30, DY0 - 30, DX1 + 30, FLY - 96, 4), strokep(INK, 5))
    cv.drawRect(skia.Rect(DX0, DY0, DX1, FLY - 100), fillp((30, 35, 50)))
    # fern in a pot (right)
    draw(cv, rrect(860, 1440, 1000, FLY - 100, 10), CORAL, w=6)
    for k in range(7):
        a = -1.2 + k * .4 + .05 * math.sin(t * 2 + k)
        cv.drawPath(poly([(930, 1440), (930 + 190 * math.sin(a), 1440 - 220 * math.cos(a))], close=False), strokep((60, 150, 80), 16))
    # a framed egg picture (left)
    draw(cv, rrect(90, 900, 250, 1090, 6), GOLD, w=6); draw(cv, rrect(106, 916, 234, 1074, 3), (255, 240, 230), w=3)
    draw(cv, ell(170, 1000, 36, 48), WHITE, w=4)
    ground(cv, FLY - 100, (235, 225, 210), (200, 190, 175))
    for j in range(4):
        for i in range(-2, 14):
            if (i + j) % 2 == 0:
                cv.drawRect(skia.Rect(i * 110, FLY - 100 + j * 110, i * 110 + 110, FLY + 10 + j * 110), fillp(INK, 60))


def bath2(cv, t):
    """Saffron tile bathroom: a high round window (sunny), a shelf with shampoo, steam."""
    sky(cv, SAFF, SAFF2, 0, FLY)
    for j in range(0, 20):
        cv.drawPath(poly([(-300, 900 + j * 70), (W + 300, 900 + j * 70)], close=False), strokep(TILEY, 4))
    for i in range(-3, 16):
        for j in range(0, 20):
            x = i * 110 + (55 if j % 2 else 0)
            cv.drawPath(poly([(x, 900 + j * 70), (x, 970 + j * 70)], close=False), strokep(TILEY, 4))
    # round window, top right
    draw(cv, ell(780, 900, 150, 150), (180, 225, 255), w=10)
    glow(cv, 780, 900, 120, (255, 255, 220), a=130)
    cv.drawPath(poly([(630, 900), (930, 900)], close=False), strokep(WHITE, 12))
    cv.drawPath(poly([(780, 750), (780, 1050)], close=False), strokep(WHITE, 12))
    # shelf with bottles
    draw(cv, rrect(60, 1000, 380, 1024, 4), (150, 100, 70), w=5)
    for k, c in enumerate([(120, 200, 255), (255, 140, 180), (140, 220, 140)]):
        draw(cv, rrect(90 + k * 95, 880 - k * 20, 150 + k * 95, 1000, 10), c, w=5)
    for k in range(4):
        y = 1200 - ((t * 60 + k * 90) % 360)
        cv.drawCircle(300 + k * 140 + 30 * math.sin(t + k), y, 50, fillp(WHITE, 60))
    ground(cv, FLY, (120, 170, 200), (90, 140, 170))


def tub(cv, t):
    """Clawfoot tub front with bubbles (origin at floor centre). Rim at about -430."""
    for k in range(14):
        x = -420 + k * 64; y = -440 + 14 * math.sin(k * 1.7 + t * 2)
        cv.drawCircle(x, y, 46 + 10 * math.sin(k), fillp(WHITE)); cv.drawPath(ell(x, y, 46 + 10 * math.sin(k), 46 + 10 * math.sin(k)), strokep((200, 220, 240), 4))
    draw(cv, blob([(-470, -430), (470, -430), (440, -140), (300, -60), (-300, -60), (-440, -140)]), (250, 250, 255), w=8)
    cv.drawPath(poly([(-470, -410), (470, -410)], close=False), strokep(GOLD, 10))
    for sx in (-300, 300):
        draw(cv, ell(sx, -40, 40, 40), GOLD, w=6)


# ---------------------------------------------------------------- scenes
def chase(t_end, loop=False):
    p = Pigeon(980, 1250, .68, flip=True, seed=.2); p.z = 6
    p.x.k = [(0, 1000), (t_end, 160)]; p.y.k = [(0, 1270), (t_end * .5, 1200), (t_end, 1270)]
    p.flap = [(0, t_end + 1)]
    k = Human(KENJI, 900, FLY + 170, .62, flip=True, seed=.4); k.z = 5
    k.x.k = [(0, 900), (t_end, 380)]
    k.rot.k = [(0, -14)]
    k.at(-1, pose="panic", expr="shout", walk=t_end); k.look.k = [(0, (-.7, -.7))]
    return p, k, beak_key(p, .68, True)


def s0(loop=False):
    """Hook: dawn rooftop, the pigeon flaps past with a gold key, Kenji sprinting after it."""
    if not loop:
        p, k, ky = chase(D[0] + .4)
        c = Cat(130, FLY - 60, .34, seed=.3); c.z = 4
        c.at(-1, expr="smug"); c.look.k = [(0, (.8, -.5))]
        items = [dict(big("THE PIGEON", 0, 300, 180), pop=False), dict(big("HAS A KEY.", 0, 480, 190, YELLOW), pop=False),
                 cap("(nobody voted. mochi picked B.)", 1.3, 660, 54, bg=WHITE)]
        return Scene(D[0], bg=[(.5, rooftop)], actors=[p, k, ky, c], vig=30, items=items,
                     cam=Cam((540, 1330, 1.0), (520, 1320, 1.06)))
    p, k, ky = chase(D[5] + .4)
    c = Cat(130, FLY - 60, .34, seed=.3); c.z = 4
    c.at(-1, expr="happy"); c.look.k = [(0, (.8, -.5))]
    items = [big("WHO GETS THE KEY", 0, 300, 150), big("NEXT?", .2, 470, 170, YELLOW),
             CS(["KENJI, GERALD OR PIGEON?"], .7, 640, 60, bg=WHITE)]
    return Scene(D[5], bg=[(.5, rooftop)], actors=[p, k, ky, c], vig=30, items=items,
                 cam=Cam((540, 1330, 1.0), (520, 1320, 1.06)))


def s1():
    """Landing: Gerald, towel over his arm, steps into the bathroom first. Kenji skids in too late."""
    door = bath_door(occ=False, t_open=-1)
    door2 = bath_door(occ=True); door2.hidden = [(-9, 1.15)]
    g = Human(GERALD, 700, FLY + 110, .7, flip=True, seed=.7); g.z = 2
    g.x.k = [(0, 760), (.9, 540)]; g.at(-1, pose="wave", expr="smug", walk=.9, prop=towel_hand); g.at(1.15, hide=9)
    k = Human(KENJI, -200, FLY + 130, .72, seed=.4); k.z = 5
    k.x.k = [(0, -250), (1.0, -250), (1.6, 250)]; k.rot.k = [(0, 0), (1.0, 14), (1.6, -8), (1.9, 0)]
    k.at(1.0, pose="panic", expr="shout", walk=.6).at(1.6, pose="beg", expr="sad")
    k.look.k = [(0, (1, 0))]
    return Scene(D[1], bg=[(.9, hall2)], actors=[door, door2, g, k, Prop(duck, 1000, FLY + 60, 1.0, z=3)], vig=30,
                 cam=Cam((540, 1300, 1.02), (520, 1290, 1.08)),
                 items=[big("GERALD GOT IN", 0, 300, 160, until=1.5), big("FIRST.", .2, 470, 180, YELLOW, until=1.5),
                        dict(BS(["ETA: 3 HOURS."], 1.5, (470, 470), 60, tail="left"), until=2.3),
                        cap("(bubble bath.)", 2.2, 470, 62, bg=WHITE)])


def s2():
    """Rooftop face-off on the ledge: Kenji vs the pigeon, first to the key. The pigeon flies."""
    k = Human(KENJI, 260, FLY + 170, .66, seed=.4); k.z = 5
    k.at(-1, pose="point", expr="intense").at(1.7, pose="panic", expr="shout").at(2.2, pose="facepalm", expr="sad")
    k.rot.k = [(0, 0), (1.7, 0), (1.9, 28), (2.2, 60)]
    k.x.k = [(0, 260), (1.7, 260), (2.2, 560)]; k.y.k = [(0, FLY + 170), (1.7, FLY + 170), (2.2, FLY + 230)]
    k.look.k = [(0, (1, -.2)), (1.9, (.4, -1))]
    p = Pigeon(820, FLY - 60, .55, flip=True, seed=.2); p.z = 6
    p.x.k = [(0, 820), (1.7, 820), (1.9, 640), (3.4, 700)]; p.y.k = [(0, FLY - 60), (1.7, FLY - 60), (1.9, FLY - 160), (3.4, 1050)]
    p.flap = [(1.7, 9)]
    ky0 = Prop(lambda cv, t: key(cv, t, .9), 540, FLY - 90, 1.0, z=7); ky0.hidden = [(1.85, 9)]
    ky = beak_key(p, .55, True); ky.hidden = [(-9, 1.85)]
    return Scene(D[2], bg=[(.5, rooftop)], actors=[k, p, ky0, ky, pow_(2.2, 600, FLY - 250, .5)], vig=30,
                 cam=Cam((540, 1330, 1.1), (540, 1300, 1.0), shake=(2.2, 2.5, 10)),
                 items=[big("KENJI VS PIGEON.", 0, 300, 150, until=1.8), cap("(first to the key.)", .5, 470, 60, bg=WHITE, until=1.8),
                        big("PIGEONS CAN FLY.", 1.9, 300, 150, YELLOW)])


def s3():
    """Bathroom: Gerald in the bubble bath. The window unlocks: it's the WINDOW key. Pigeon 1, 2, 3 drop in."""
    g = Human(GERALD, 470, FLY - 170, .78, seed=.7); g.z = 2
    g.at(-1, pose="idle", expr="smile").at(1.2, pose="panic", expr="shock")
    g.look.k = [(0, (0, 0)), (1.0, (.8, -.8))]
    t_ = Prop(tub, 520, FLY + 60, 1.0, z=4)
    c = Cat(900, FLY + 60, .4, flip=True, acc=("glasses",), seed=.3); c.z = 6
    c.at(-1, expr="stare").at(2.6, expr="smug"); c.look.k = [(0, (-.8, -.3))]
    birds = []
    for i, (t0, xe) in enumerate([(1.0, 360), (1.9, 560), (2.4, 700)]):
        p = Pigeon(780, 980, .42, flip=True, seed=.2 + i); p.z = 5 + (i == 0)
        p.hidden = [(-9, t0)]; p.flap = [(t0, t0 + .7)]
        p.x.k = [(0, 780), (t0, 780), (t0 + .6, xe)]; p.y.k = [(0, 980), (t0, 980), (t0 + .3, 1050), (t0 + .6, FLY - 350)]
        birds.append(p)
    ky = Prop(lambda cv, t: key(cv, t, .7), 780, 900, 1.0, z=8); ky.hidden = [(1.0, 9)]
    ky.rot.k = [(0, 0), (.8, 0), (1.0, 90)]
    return Scene(D[3], bg=[(.9, bath2)], actors=[g, t_, c, ky, sparkle(.85, 780, 900, d=.6)] + birds, vig=30,
                 cam=Cam((560, 1280, 1.0), (560, 1300, 1.05)),
                 items=[big("THE OTHER KEY...", 0, 300, 160, until=1.0), big("IS THE WINDOW.", 1.0, 300, 160, YELLOW),
                        cap("(he brought friends.)", 2.0, 480, 60, bg=WHITE, until=3.0),
                        cap("(mochi is the lifeguard.)", 3.0, 480, 56, bg=(255, 170, 200))])


def s4():
    """Landing: the door flies open, Gerald in a towel is booted out next to Kenji. PIGEONS 3, HUMANS 0."""
    door = bath_door(t_open=.3, occ=True)
    g = Human(GERALD, 540, FLY + 110, .72, seed=.7); g.z = 6
    g.x.k = [(0, 540), (.3, 540), (.8, 760)]; g.rot.k = [(0, 0), (.3, 0), (.5, 20), (.9, 0)]
    g.at(-1, pose="panic", expr="shock", prop=towel_hand).at(1.0, pose="facepalm", expr="sad", prop=towel_hand)
    g.hidden = [(-9, .3)]; g.look.k = [(0, (-1, 0))]
    k = Human(KENJI, 260, FLY + 130, .72, seed=.4); k.z = 5
    k.at(-1, pose="beg", expr="sad").at(1.0, pose="shrug", expr="worried"); k.look.k = [(0, (1, 0)), (1.0, (1, -.3))]
    p = Pigeon(545, FLY - 100, .42, flip=False, seed=.9); p.z = 7; p.hidden = [(-9, .45)]
    p.x.k = [(0, 545)]; p.y.k = [(0, FLY - 100)]
    return Scene(D[4], bg=[(.9, hall2)], actors=[door, g, k, p, Prop(duck, 1000, FLY + 60, 1.0, z=3), pow_(.35, 540, FLY - 500, .45)],
                 vig=30, cam=Cam((540, 1300, 1.06), (540, 1320, 1.0), shake=(.3, .55, 9)),
                 items=[big("PIGEONS: 3.", .3, 300, 190, YELLOW), big("HUMANS: 0.", .8, 490, 170),
                        dict(BS(["COO."], 1.6, (560, 700), 70, tail="left"), until=9)])


scenes = [s0(), s1(), s2(), s3(), s4(), s0(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("tell", 0, s[1], style="jolly", bpm=200)
    m.cue("entertainer", s[1], s[2], style="sneaky", bpm=150)
    m.cue("tell", s[2], s[3], style="tension", bpm=190, minor=True)
    m.cue("morning", s[3], s[4], style="musicbox", bpm=110)
    m.cue("entertainer", s[4], s[5], style="triumph", bpm=160)
    m.cue("tell", s[5], end, style="jolly", bpm=200)
    m.sfx("whoosh", .0, .3); coo(m, .6, .4); m.sting(1.3, "question", .3)
    m.sfx("slam", s[1] + 1.15, .4); m.sfx("whoosh", s[1] + 1.0, .3); m.sting(s[1] + 1.6, "sad", .35); m.sting(s[1] + 2.2, "ding", .3)
    m.sfx("whoosh", s[2] + 1.75, .35); m.sfx("boom", s[2] + 2.2, .5); m.sting(s[2] + 2.3, "sad", .3); coo(m, s[2] + 2.0, .45)
    m.sting(s[3] + .85, "chime", .4)
    for a in (1.0, 1.9, 2.4): coo(m, s[3] + a + .3, .4)
    m.sting(s[3] + 2.0, "ding", .3); meow(m, s[3] + 3.1, .3)
    m.sfx("slam", s[4] + .3, .45); m.sting(s[4] + .4, "fanfare", .35); coo(m, s[4] + 1.6, .5)
    coo(m, s[5] + .4, .4); m.sting(s[5] + .8, "question", .3)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep132", scenes, score, check="--check" in sys.argv)
