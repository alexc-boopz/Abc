import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import pow_, meow, rays, YELLOW, RED
from ep89 import coo, sparkle
import ep116  # registers "ode" (Beethoven, 1824)
import ep122  # registers "weasel" (Pop! Goes the Weasel, 1850s)
import ep125  # registers "yankee" (Yankee Doodle, traditional)
from ep131 import toilet, handle, swirl, newspaper, towel_hand

# Part 133: I BUILT MY OWN BATHROOM. FORMAT: Kenji actually wins. Pays off Part 132's tease with both options:
# the pigeons start charging admission ($5) for Gerald's bathroom, so Kenji builds his own bathroom on the roof.
# Hook: noon rooftop, Kenji mid-hammer swing next to a toilet, a nail flying. The walls fold up on a rope, it has a
# door with a star, it FLUSHES. Now Gerald and the pigeon queue with $5 each: Kenji charges admission. Small last
# twist: Mochi is already inside with CAT NEWS; Kenji starts building a second one. Loop: the frame-1 rooftop.

D = [3.2, 3.0, 3.4, 3.4, 3.4, 3.8]
FLY = 1700
SKY1, SKY2 = (110, 200, 250), (190, 235, 255)
TAR, TAR2 = (250, 190, 70), (225, 160, 50)
TEALC, PLANK, PLANK2 = (30, 130, 140), (200, 140, 80), (165, 105, 60)
GREEN = (80, 190, 100)
TX = 620   # toilet x on the roof


# ---------------------------------------------------------------- props
def hammer_hand(cv, hr, hl, t):
    x, y = hr
    a = -40 + 70 * max(0, math.sin(t * 9))
    cv.save(); cv.translate(x, y); cv.rotate(a)
    cv.drawPath(poly([(0, 20), (0, -200)], close=False), strokep(INK, 24)); cv.drawPath(poly([(0, 20), (0, -200)], close=False), strokep(PLANK, 15))
    draw(cv, rrect(-60, -250, 70, -190, 8), (150, 160, 175), w=6)
    cv.restore()


def sign_hand(label, col=YELLOW):
    def f(cv, hr, hl, t):
        x, y = hr
        cv.save(); cv.translate(x, y); cv.rotate(4 * math.sin(t * 3)); cv.scale(-1, 1)
        cv.drawPath(poly([(0, 30), (0, -160)], close=False), strokep(INK, 18)); cv.drawPath(poly([(0, 30), (0, -160)], close=False), strokep(PLANK, 10))
        draw(cv, rrect(-130, -300, 130, -150, 12), col, w=6)
        text(cv, label, 0, -195, 86, INK)
        cv.restore()
    return f


def dollar_hand(cv, hr, hl, t):
    x, y = hr
    cv.save(); cv.translate(x, y - 30); cv.rotate(-8 + 6 * math.sin(t * 6)); cv.scale(-1, 1)
    draw(cv, rrect(-80, -40, 80, 40, 6), (150, 220, 140), w=5)
    text(cv, "$5", 0, 24, 60, (30, 100, 40))
    cv.restore()


def nail(t0, a, b):
    def f(cv, t):
        u = (t - t0) / .8
        if not 0 <= u < 1: return
        x = a[0] + (b[0] - a[0]) * u; y = a[1] + (b[1] - a[1]) * u - 260 * math.sin(math.pi * u)
        cv.save(); cv.translate(x, y); cv.rotate(u * 900)
        cv.drawPath(poly([(0, -40), (0, 40)], close=False), strokep(INK, 12)); cv.drawPath(poly([(0, -40), (0, 40)], close=False), strokep((200, 205, 215), 6))
        cv.drawPath(poly([(-16, -40), (16, -40)], close=False), strokep(INK, 10))
        cv.restore()
    return Prop(f, 0, 0, z=12)


def walls(t_up=-1, door_open=99, full=False):
    """Plank walls that swing up from the roof at t_up, with a door (gold star) that opens at door_open.
    Origin at the floor under the toilet; 460 wide, 820 tall."""
    def f(cv, t):
        k = 1.0 if full else smooth(min(1, max(0, (t - t_up) / .6)))
        if k <= 0:
            for i in range(4):   # planks lying flat
                draw(cv, rrect(-300 + i * 30, -30 - i * 24, 300 + i * 30, -6 - i * 24, 4), PLANK, w=5)
            return
        h = 820 * k
        # side walls
        for sx in (-250, 210):
            draw(cv, rrect(sx, -h, sx + 40, 0, 4), PLANK2, w=5)
        # roof slab
        draw(cv, poly([(-290, -h), (290, -h), (250, -h - 70 * k), (-250, -h - 70 * k)]), (220, 80, 70), w=6)
        # door
        d = smooth(min(1, max(0, (t - door_open) / .35)))
        w = 460 * (1 - d) + 40 * d
        draw(cv, poly([(-230, -h + 40 * k), (-230 + w, -h + 40 * k + 20 * d), (-230 + w, -10 - 20 * d), (-230, -10)]), PLANK, w=6)
        if d < .4:
            for i in range(1, 5):
                cv.drawPath(poly([(-230 + i * 92, -h + 50), (-230 + i * 92, -14)], close=False), strokep(PLANK2, 5))
            cy = -h + 170 * k
            pts = []
            for i in range(10):
                r = 60 if i % 2 == 0 else 26
                q = -math.pi / 2 + i * math.pi / 5
                pts.append((r * math.cos(q), cy + r * math.sin(q)))
            draw(cv, poly(pts), YELLOW, w=5)
            cv.drawCircle(170, -h * .45, 18, fillp(YELLOW)); cv.drawPath(ell(170, -h * .45, 18, 18), strokep(INK, 4))
    return f


# ---------------------------------------------------------------- sets
def roof(cv, t):
    """Noon rooftop: bright cyan sky, fat clouds, a teal skyline, a green water tower, a sunflower-yellow roof."""
    sky(cv, SKY1, SKY2, 0, FLY)
    glow(cv, 180, 380, 200, (255, 255, 210), a=190)
    cv.drawCircle(180, 380, 90, fillp((255, 250, 200)))
    clouds(cv, t, y=520, col=WHITE, a=200, speed=22, seed=3)
    skyline(cv, t, base=1520, seed=21, col=TEALC, lit=(200, 240, 240))
    # water tower, right
    for lx in (860, 1010):
        cv.drawPath(poly([(lx, FLY - 40), (lx + (40 if lx < 900 else -40), 1260)], close=False), strokep(INK, 12))
    draw(cv, rrect(840, 1040, 1040, 1270, 20), GREEN, w=7)
    draw(cv, poly([(830, 1045), (940, 960), (1050, 1045)]), (60, 150, 80), w=7)
    for k in range(3):
        cv.drawPath(poly([(840, 1100 + k * 60), (1040, 1100 + k * 60)], close=False), strokep((60, 150, 80), 5))
    # low parapet
    draw(cv, rrect(-300, FLY - 50, W + 300, FLY + 20, 6), (240, 240, 235), w=7)
    ground(cv, FLY + 20, TAR, TAR2)
    for i in range(-4, 16):
        cv.drawPath(poly([(i * 120, FLY + 20), (i * 120 - 90, H + 300)], close=False), strokep(TAR2, 5))


def queue_bg(cv, t):
    """Same roof, lower camera: the line for the bathroom."""
    roof(cv, t)


# ---------------------------------------------------------------- scenes
def build(loop=False):
    """Kenji hammering beside the toilet on the roof (frame 1 and the loop)."""
    k = Human(KENJI, 300, FLY + 190, .64, seed=.4); k.z = 5
    k.at(-1, pose="hold", expr="intense", prop=hammer_hand); k.look.k = [(0, (1, .3))]
    k.rot.k = [(0, -6), (.3, 4), (.6, -6), (.9, 4), (1.2, -6), (1.5, 4), (1.8, -6), (2.1, 4), (2.4, -6), (2.7, 4), (3.0, -6), (3.6, 4)]
    wl = Prop(walls(t_up=99, full=loop, door_open=99), TX + 20, FLY + 160, .8, z=3)
    tl = Prop(toilet, TX - 80, FLY + 160, .8, z=4)
    return k, wl, tl


def s0(loop=False):
    if not loop:
        k, wl, tl = build()
        c = Cat(960, FLY + 160, .36, flip=True, seed=.3); c.z = 6
        c.at(-1, expr="stare"); c.look.k = [(0, (-1, -.2))]
        items = [dict(big("I BUILT MY OWN", 0, 300, 150), pop=False), dict(big("BATHROOM.", 0, 470, 200, YELLOW), pop=False),
                 cap("(on the roof.)", 1.2, 660, 60, bg=WHITE)]
        return Scene(D[0], bg=[(.5, roof)], actors=[wl, tl, k, c, nail(0, (420, 1300), (900, 1000)), nail(1.4, (420, 1300), (100, 1100))],
                     vig=25, items=items, cam=Cam((540, 1340, 1.02), (530, 1330, 1.08)))
    k, wl, tl = build(loop=True)
    wl = Prop(walls(full=True, door_open=-1), 800, FLY + 160, .62, z=1)
    t_in = Prop(toilet, 760, FLY + 150, .55, z=2)
    tl = Prop(toilet, 200, FLY + 160, .8, z=4)   # the second toilet, open air
    k.x.k = [(0, 430)]; k.at(-1, pose="hold", expr="smile", prop=hammer_hand)
    c = Cat(840, FLY - 20, .3, flip=True, acc=("glasses",), seed=.3); c.z = 3
    c.at(-1, expr="smug")
    c.look.k = [(0, (-.5, 0))]
    np_ = Prop(newspaper, 760, FLY - 20, .55, z=4)
    items = [big("BUILDING", 0, 300, 160), big("A SECOND ONE.", .2, 470, 160, YELLOW),
             cap("(the cat got the first one.)", .9, 650, 54, bg=WHITE, until=2.2),
             CS(["WOULD YOU PAY $5?", "COMMENT BELOW"], 2.2, 650, 58, bg=WHITE)]
    return Scene(D[5], bg=[(.5, roof)], actors=[wl, t_in, c, np_, tl, k, nail(.4, (500, 1300), (900, 1000))], vig=25, items=items,
                 cam=Cam((540, 1340, 1.02), (530, 1330, 1.08)))


def s1():
    """Close-up: the pigeon in a visor at Gerald's bathroom, ADMISSION $5 sign. Kenji: 'NOT ANYMORE.'"""
    p = Pigeon(560, 1480, 1.05, flip=True, seed=.2); p.z = 4
    p.flap = [(1.6, 2.0)]
    sg = Prop(lambda cv, t: (draw(cv, rrect(-200, -160, 200, 160, 14), WHITE, w=7), text(cv, "ADMISSION", 0, -60, 70, INK),
                              text(cv, "$5", 0, 110, 150, RED)), 300, 1180, .8, z=6)
    sg.rot.k = [(0, -8), (3, 6)]
    return Scene(D[1], bg=[(1.0, rays((170, 230, 90), (230, 255, 160)))], actors=[p, sg], vig=30,
                 cam=Cam((540, 1250, 1.0), (540, 1230, 1.08)),
                 items=[big("THE PIGEONS", 0, 300, 160, until=1.6), big("CHARGE $5 NOW.", .2, 470, 150, YELLOW, until=1.6),
                        big("NOT ANYMORE.", 1.6, 300, 170, YELLOW),
                        cap("(kenji has a hammer.)", 2.0, 480, 60, bg=WHITE)])


def s2():
    """Roof: Kenji yanks a rope, the walls swing up around the toilet. It has a door. With a star."""
    k = Human(KENJI, 220, FLY + 190, .62, seed=.4); k.z = 5
    k.at(-1, pose="hold", expr="intense").at(.8, pose="cheer", expr="joy").at(2.2, pose="present", expr="smug")
    k.rot.k = [(0, 0), (.6, -14), (.9, 6), (1.2, 0)]
    k.look.k = [(0, (1, 0))]
    wl = Prop(walls(t_up=.7), TX + 20, FLY + 160, .8, z=3)
    tl = Prop(toilet, TX - 80, FLY + 160, .8, z=4); tl.hidden = [(1.1, 9)]
    rope = Prop(lambda cv, t: cv.drawPath(poly([(340, 1430), (TX - 150, 1500 - (60 if t > .7 else 0))], close=False), strokep((120, 80, 50), 10)), 0, 0, z=6)
    rope.hidden = [(1.0, 9)]
    return Scene(D[2], bg=[(.5, roof)], actors=[wl, tl, rope, k, pow_(.75, TX, FLY - 600, .6), sparkle(1.3, TX, FLY - 450, d=1.0)],
                 vig=25, cam=Cam((540, 1320, 1.08), (560, 1300, 1.0), shake=(.7, 1.0, 10)),
                 items=[big("IT HAS WALLS.", .2, 300, 170, until=1.9), big("AND A DOOR.", 1.9, 300, 170, YELLOW),
                        cap("(with a star.)", 2.4, 480, 60, bg=WHITE)])


def s3():
    """Inside: the flush test. It FLUSHES. Kenji cheers. Mochi, jealous, in the doorway."""
    fl = [1.0]
    tl = Prop(toilet, 450, FLY + 150, 1.15, z=4)
    hd = Prop(handle(fl), 450, FLY + 150, 1.15, z=5)
    k = Human(KENJI, 930, FLY + 190, .66, flip=True, seed=.4); k.z = 6
    k.at(-1, pose="point", expr="worried").at(1.4, pose="cheer", expr="joy")
    k.rot.k = [(0, 0), (1.4, 0), (1.6, -8), (1.8, 6), (2.0, 0)]
    k.look.k = [(0, (-1, .3)), (1.4, (0, -.5))]
    c = Cat(120, FLY + 160, .38, seed=.3); c.z = 7
    c.at(-1, expr="stare").at(2.4, expr="shock"); c.look.k = [(0, (1, -.2))]
    return Scene(D[3], bg=[(.9, lambda cv, t: (sky(cv, (255, 235, 200), (240, 210, 170), 0, FLY),
                                              [cv.drawPath(poly([(i * 120, 0), (i * 120, FLY)], close=False), strokep(PLANK2, 8)) for i in range(-3, 14)],
                                              ground(cv, FLY, PLANK, PLANK2)))],
                 actors=[tl, hd, swirl(fl, 640, FLY - 240), k, c, sparkle(1.35, 620, FLY - 450, d=1.0)], vig=30,
                 cam=Cam((540, 1300, 1.0), (540, 1320, 1.06)),
                 items=[big("THE FLUSH TEST.", 0, 300, 160, until=1.35), big("IT FLUSHES.", 1.35, 300, 180, YELLOW),
                        cap("(it actually works.)", 1.8, 480, 60, bg=WHITE, until=2.6),
                        cap("(mochi: jealous.)", 2.6, 480, 58, bg=(255, 170, 200))])


def s4():
    """Roof: a line forms. Gerald in a towel and the pigeon each hold $5. Kenji holds the $5 sign now."""
    k = Human(KENJI, 860, FLY + 190, .6, flip=True, seed=.4); k.z = 6
    k.at(-1, pose="hold", expr="smug", prop=sign_hand("$5"))
    g = Human(GERALD, 470, FLY + 170, .6, flip=True, seed=.7); g.z = 5
    g.x.k = [(0, 260), (.8, 470)]; g.at(-1, pose="beg", expr="worried", walk=.8, prop=dollar_hand)
    p = Pigeon(140, FLY - 20, .5, flip=True, seed=.2); p.z = 7
    p.x.k = [(0, -100), (1.0, 150)]; p.flap = [(0, 1.0)]
    d5 = Prop(lambda cv, t: (draw(cv, rrect(-60, -30, 60, 30, 6), (150, 220, 140), w=4), text(cv, "$5", 0, 20, 46, (30, 100, 40))), 0, 0, .9, z=8)
    d5.x.k = [(0, -100 + 150), (1.0, 300)]; d5.y.k = [(0, FLY - 150)]
    return Scene(D[4], bg=[(.5, roof)], actors=[Prop(walls(full=True), 1000, FLY + 160, .6, z=2), g, k, p, d5], vig=25,
                 cam=Cam((540, 1330, 1.0), (540, 1320, 1.05)),
                 items=[big("NOW THERE'S", 0, 300, 160, until=1.8), big("A LINE.", .2, 470, 190, YELLOW, until=1.8),
                        big("KENJI: 1.", 1.8, 300, 180, YELLOW), big("PIGEONS: 0.", 2.2, 480, 160),
                        dict(BS(["COO..."], 2.6, (260, 700), 64, tail="left"), until=9)])


scenes = [s0(), s1(), s2(), s3(), s4(), s0(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("yankee", 0, s[1], style="jolly", bpm=210)
    m.cue("weasel", s[1], s[2], style="sneaky", bpm=170, minor=True)
    m.cue("yankee", s[2], s[3], style="tension", bpm=230)
    m.cue("ode", s[3], s[4], style="triumph", bpm=170)
    m.cue("weasel", s[4], s[5], style="musicbox", bpm=180)
    m.cue("yankee", s[5], end, style="jolly", bpm=210)
    for a in (.0, .6, 1.2, 1.8, 2.4): m.sfx("thud", a + .05, .25)
    m.sting(1.2, "ding", .3)
    coo(m, s[1] + .3, .45); m.sting(s[1] + .9, "sad", .3); m.sfx("slam", s[1] + 1.6, .4)
    m.sfx("whoosh", s[2] + .6, .35); m.sfx("boom", s[2] + .8, .5); m.sting(s[2] + 1.3, "chime", .4); m.sting(s[2] + 2.4, "ding", .3)
    m.sfx("whoosh", s[3] + 1.0, .45); m.sting(s[3] + 1.4, "fanfare", .45); meow(m, s[3] + 2.6, .35)
    coo(m, s[4] + .5, .4); m.sting(s[4] + 1.8, "fanfare", .35); coo(m, s[4] + 2.7, .5, f0=300)
    for a in (.4, 1.0, 1.6): m.sfx("thud", s[5] + a, .25)
    meow(m, s[5] + 1.0, .3); m.sting(s[5] + 2.2, "question", .3)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep133", scenes, score, check="--check" in sys.argv)
