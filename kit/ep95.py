import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, tree, YELLOW, RED
from ep89 import coo, sparkle
from ep94 import ShadesPigeon

# Part 95: MY HUMAN IS BRIBING ME. FORMAT: Mochi's POV. Pays off Part 94's tease (Kenji tries to find the perfect gift
# for a jealous Mochi). Told by Mochi: gift 1, a painting of me (it's a potato); gift 2, a robot mouse (it chose HIM);
# gift 3, matching sweaters (I have fur). The pigeon picks every gift out of the trash and resells it at a snowy stall,
# then sells Kenji the potato painting back for $50. Loop: Kenji slides in again with the potato. The pigeon wins.

D = [3.2, 3.3, 3.3, 3.2, 3.4, 3.2, 3.8]
SNB, SNF = Snow(100, seed=951), Snow(22, seed=952, near=True)
INDIGO, ORANGE, AQUA, PINK, MINT = (60, 40, 150), (255, 160, 50), (40, 200, 200), (255, 90, 160), (120, 230, 190)
CR = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
SWEATER = dict(KENJI, top=(210, 40, 50), top_sh=(170, 25, 40), hood=False)


def den(cv, t):
    sky(cv, INDIGO, (90, 60, 190), 0, 1500)
    for i in range(-40, 1200, 160):
        cv.drawRect(skia.Rect(i, 0, i + 60, 1500), fillp((80, 55, 175)))
    # window with snow
    draw(cv, rrect(640, 380, 1020, 860, 14), (40, 60, 120), w=12)
    cv.drawRect(skia.Rect(652, 392, 1008, 848), fillp((30, 40, 100)))
    for i in range(18):
        x = 660 + (i * 97) % 340; y = 400 + ((i * 131 + t * 90) % 440); cv.drawCircle(x, y, 6, fillp(WHITE, 220))
    cv.drawPath(poly([(830, 380), (830, 860)], close=False), strokep(INK, 10)); cv.drawPath(poly([(640, 620), (1020, 620)], close=False), strokep(INK, 10))
    string_lights(cv, t, [(-60, 240), (480, 320), (1120, 230)], sag=30)
    ground(cv, 1450, ORANGE, (230, 120, 30))
    draw(cv, ell(540, 1800, 600, 130), AQUA, w=10)


def gift_box(cv, t):
    box_prop("FOR MOCHI", "(love me)", 440, 300)(cv, t)
    draw(cv, rrect(-30, -300, 30, 0, 4), PINK, w=5)
    for d in (-1, 1): draw(cv, ell(d * 60, -330, 62, 34), PINK, w=6)


def bow(c):
    def f(cv, t):
        for d in (-1, 1): draw(cv, poly([(0, 0), (d * 50, -30), (d * 50, 30)]), c, w=5)
        draw(cv, ell(0, 0, 14, 14), shade(c, .8), w=4)
    return f


def potato_painting(cv, t):
    """An easel with Kenji's 'portrait' of Mochi: a potato with whiskers. Origin = easel feet centre."""
    for a, b in (((-150, 0), (-60, -700)), ((150, 0), (60, -700)), ((0, -40), (0, -720))):
        cv.drawPath(poly([a, b], close=False), strokep(INK, 26)); cv.drawPath(poly([a, b], close=False), strokep((170, 110, 60), 14))
    draw(cv, rrect(-230, -820, 230, -360, 10), (250, 200, 80), w=10)
    draw(cv, rrect(-205, -795, 205, -385, 4), (255, 252, 240), w=4)
    draw(cv, blob([(-140, -560), (-90, -680), (40, -700), (150, -620), (140, -500), (40, -440), (-100, -460)]), (190, 140, 80), w=7)
    for x, y in ((-60, -620), (70, -520), (-20, -490)): cv.drawCircle(x, y, 10, fillp((140, 95, 50)))
    cv.drawCircle(-30, -600, 12, fillp(INK)); cv.drawCircle(50, -600, 12, fillp(INK))
    for d in (-1, 1):
        for k in (-1, 0, 1): cv.drawPath(poly([(d * 70, -560 + k * 14), (d * 190, -575 + k * 30)], close=False), strokep(INK, 5))
    text(cv, "MOCHI", 0, -400, 34, INK, path=CR)


def small_potato(cv, t):
    draw(cv, rrect(-130, -260, 130, 0, 8), (250, 200, 80), w=8); draw(cv, rrect(-112, -242, 112, -18, 4), (255, 252, 240), w=3)
    draw(cv, blob([(-80, -120), (-50, -190), (20, -200), (85, -150), (80, -80), (20, -45), (-60, -55)]), (190, 140, 80), w=6)
    cv.drawCircle(-15, -140, 8, fillp(INK)); cv.drawCircle(30, -140, 8, fillp(INK))
    for d in (-1, 1): cv.drawPath(poly([(d * 40, -115), (d * 105, -125)], close=False), strokep(INK, 4))


def robot_mouse(cv, t):
    draw(cv, blob([(-120, 0), (-100, -80), (20, -110), (120, -40), (130, 0)]), (180, 190, 205), w=7)
    draw(cv, ell(10, -100, 40, 40), (200, 210, 225), w=6)
    glow(cv, 95, -45, 30, (255, 40, 40), 180); cv.drawCircle(95, -45, 12, fillp((255, 40, 40)))
    for x in (-70, 60): draw(cv, ell(x, 0, 26, 26), INK, w=0); cv.drawCircle(x + 8 * math.sin(t * 30), 0 + 8 * math.cos(t * 30), 6, fillp(WHITE))
    tp = skia.Path(); tp.moveTo(-120, -20)
    for i in range(8): tp.lineTo(-140 - i * 22, -20 - 20 * math.sin(t * 18 + i))
    cv.drawPath(tp, strokep(INK, 8))
    cv.drawPath(poly([(20, -140), (20, -200)], close=False), strokep(INK, 6)); glow(cv, 20, -205, 18, YELLOW, 200)


def market(cv, t):
    sky(cv, (20, 90, 80), (150, 60, 140), 0, 1500); stars(cv, t, 60, 9, 800); moon(cv, 870, 280, 70)
    skyline(cv, t, 1300, 11, (30, 60, 70), (255, 220, 140))
    lamp_post(cv, t, 140, 1560)
    ground(cv, 1520, (240, 248, 255), (190, 210, 240)); snow_piles(cv, 1520, seed=7)
    SNB(cv, t)


def stall(cv, t):
    """Pigeon's resale stall. Origin = counter front base centre."""
    for x in (-420, 420): draw(cv, rrect(x - 18, -700, x + 18, 0, 6), (120, 70, 40), w=6)
    for i in range(8):
        c = (MINT, PINK)[i % 2]; x0 = -460 + i * 115
        draw(cv, poly([(x0, -700), (x0 + 115, -700), (x0 + 115, -620), (x0 + 57, -590), (x0, -620)]), c, w=6)
    draw(cv, rrect(-330, -860, 330, -710, 12), WHITE, w=8)
    text(cv, "PIGEON'S", 0, -810, 52, INK, path=CR); text(cv, "PRE-LOVED GIFTS", 0, -740, 52, RED, path=CR)
    draw(cv, rrect(-470, -380, 470, 0, 10), (200, 120, 70), w=10)
    draw(cv, rrect(-470, -400, 470, -360, 8), (150, 85, 45), w=8)


def tag(label):
    def f(cv, t):
        cv.save(); cv.rotate(8 * math.sin(t * 3))
        draw(cv, rrect(-80, -40, 80, 40, 10), YELLOW, w=6); text(cv, label, 0, 16, 46, INK)
        cv.restore()
    return f


def coin(cv, t):
    draw(cv, ell(0, 0, 44, 44), (255, 200, 40), w=6); text(cv, "$", 0, 18, 54, (180, 120, 20))


def moth(cv, t):
    w = 30 * abs(math.sin(t * 20))
    for d in (-1, 1): draw(cv, ell(d * 26, -10, 26, 10 + w * .6), (230, 220, 200), w=4)
    draw(cv, ell(0, 0, 10, 22), (150, 130, 110), w=3)


def s0():
    """Hook: Kenji knee-slides in with a giant gift for Mochi, bows flying; Mochi stares in the foreground."""
    T = .9
    k = Human(KENJI, 1300, 1960, .95, flip=True, seed=.4); k.z = 3
    k.x.k = [(-.6, 1000), (T, 760)]; k.at(-1, pose="present", expr="joy", talk=1.4).at(T + 1.2, pose="beg", expr="worried")
    k.look.k = [(0, (-.9, -.2))]; k.rot.k = [(-.6, -10), (T, -10), (T + .2, 0)]
    gb = Prop(gift_box, 0, 0, 1.0, z=4); gb.x.k = [(-.6, 760), (T, 560)]; gb.y.k = [(0, 1930), (T, 1930), (T + .1, 1880), (T + .25, 1930)]
    bows = []
    for i, (c, dx, dy) in enumerate(((PINK, -260, -600), (YELLOW, 160, -760), (MINT, 380, -520), (AQUA, -60, -840))):
        b = Prop(bow(c), 0, 0, 1.0, z=5); b.x.k = [(-.4, 700), (T + 1.2, 700 + dx)]; b.y.k = [(-.4, 1500), (T + 1.2, 1500 + dy)]; b.rot.k = [(-.4, 0), (T + 1.2, 360 * (1 if i % 2 else -1))]
        bows.append(b)
    c = Cat(170, 2000, .8, hat="santa", seed=.3); c.z = 6; c.at(-1, expr="stare"); c.look.k = [(0, (.9, -.1))]
    return Scene(D[0], bg=[(.9, den)], actors=[k, gb, *bows, c, pow_(T, 560, 1650, .7)], vig=0, cam=Cam((480, 1230, 1.04), (480, 1225, 1.0), shake=(T, T + .3, 12)),
                 items=[dict(big("MY HUMAN IS", 0, 330, 210), pop=False), dict(big("BRIBING ME.", 0, 500, 230, YELLOW), pop=False),
                        cap("(I'm jealous of a pigeon. allegedly.)", T + .5, 690, 60, bg=WHITE)])


def s1():
    """Gift 1: a painting of me. It's a potato."""
    T = 1.5
    e = Prop(potato_painting, 700, 1700, 1.0, z=2); e.rot.k = [(0, -3), (T, -3), (T + .15, 2), (T + .4, 0)]
    k = Human(KENJI, 280, 1980, .9, seed=.4); k.z = 3
    k.at(-1, pose="present", expr="joy", talk=1.2).at(T, pose="point", expr="smug", talk=.4)
    k.look.k = [(0, (.9, -.4))]
    c = Cat(950, 2010, .6, flip=True, hat="santa", seed=.3); c.z = 4; c.at(-1, expr="neutral").at(T, expr="stare"); c.look.k = [(0, (-.9, -.6))]
    return Scene(D[1], bg=[(.85, den)], actors=[e, k, c], vig=0, cam=Cam((480, 1200, 1.0), (500, 1240, 1.06)),
                 items=[big("GIFT 1:", 0, 330, 190, until=T), big("A PAINTING. OF ME.", 0, 490, 150, YELLOW, until=T),
                        big("IT'S A POTATO.", T, 380, 210, YELLOW), cap("(with whiskers.)", T + .5, 560, 76, bg=WHITE)])


def s2():
    """Gift 2: a robot mouse. It chooses Kenji and chases him across the den."""
    T = 1.2
    m = Prop(robot_mouse, 0, 1950, 1.1, z=4); m.x.k = [(0, 500), (T, 560), (T + .2, 620), (D[2], 860)]
    k = Human(KENJI, 330, 1960, .85, seed=.4); k.z = 3
    k.at(-1, pose="present", expr="smile", talk=.8).at(T, pose="panic", expr="shock", talk=2)
    k.x.k = [(0, 330), (T, 330), (D[2], 1060)]; k.walks = [(T, 9)]; k.y.k = [(T, 1960), (T + .15, 1880), (T + .3, 1960)]
    k.look.k = [(0, (.3, .6)), (T, (-.9, .2))]
    c = Cat(170, 1990, .55, hat="santa", seed=.3); c.z = 5; c.at(-1, expr="smug"); c.look.k = [(0, (.9, 0))]
    return Scene(D[2], bg=[(.85, den)], actors=[k, m, c, pow_(T, 560, 1800, .5)], vig=0, cam=Cam((470, 1230, 1.03), (560, 1230, 1.0)),
                 items=[big("GIFT 2:", 0, 330, 190, until=T), big("A ROBOT MOUSE.", 0, 490, 170, YELLOW, until=T),
                        big("IT CHOSE HIM.", T, 380, 210, YELLOW), cap("(it's faster than him.)", T + .5, 560, 70, bg=WHITE)])


def s3():
    """Gift 3: matching sweaters. 'WE MATCH!!' / 'I have fur, Kenji.' Mochi walks off."""
    T = 1.4
    k = Human(SWEATER, 330, 1980, 1.0, seed=.4); k.z = 3
    k.at(-1, pose="cheer", expr="joy", talk=1.2).at(T + .3, pose="shrug", expr="sad")
    k.look.k = [(0, (.9, .3))]
    c = Cat(780, 2000, .75, flip=True, hat="santa", acc=("scarf",), seed=.3); c.z = 4
    c.at(-1, expr="stare").at(T, expr="smug").at(T + .9, flip=False, walk=2)
    c.x.k = [(0, 780), (T + .9, 780), (D[3], 1250)]; c.look.k = [(0, (-.9, -.5))]
    return Scene(D[3], bg=[(.85, den)], actors=[k, c, sparkle(.1, 560, 1400, seed=4)], vig=0, cam=Cam((480, 1240, 1.0), (480, 1220, 1.05)),
                 items=[big("GIFT 3: SWEATERS.", 0, 330, 160, until=T), big('"WE MATCH!!"', .3, 500, 220, YELLOW, until=T),
                        big('"I HAVE FUR,', T, 330, 200), big('KENJI."', T, 500, 230, YELLOW)])


def s4():
    """Snowy night market: the pigeon (in shades) resells every gift at his own stall."""
    T = 1.5
    st = Prop(stall, 470, 1900, 1.0, z=2)
    p = ShadesPigeon(480, 1520, .8, flip=True, seed=.2); p.z = 3.5; p.y.k = [(T, 1520), (T + .15, 1460), (T + .3, 1520)]
    pp = Prop(small_potato, 190, 1520, 1.0, z=3)
    rm = Prop(robot_mouse, 470, 2000, .8, z=6)
    sw = Prop(lambda cv, t: (draw(cv, rrect(-110, -170, 110, 0, 20), (210, 40, 50), w=7), draw(cv, rrect(-170, -170, -100, -60, 14), (210, 40, 50), w=6),
                             draw(cv, rrect(100, -170, 170, -60, 14), (210, 40, 50), w=6), [cv.drawCircle(-60 + 40 * i, -90, 9, fillp(WHITE)) for i in range(4)]), 780, 1520, 1.0, z=3)
    tags = [Prop(tag(s), x, 1590, 1.0, z=4) for s, x in (("$120", 190), ("$90", 780))] + [Prop(tag("$90"), 640, 1960, 1.0, z=7)]
    for i, tg in enumerate(tags): tg.s.k = [(0, 0.0), (.3 + i * .25, 0.0), (.5 + i * .25, 1.0)]
    coins = []
    for i in range(6):
        cn = Prop(coin, 0, 0, 1.0, z=5); cn.hidden = [(-9, T)]
        cn.x.k = [(T, 470), (T + .8, 150 + i * 140)]; cn.y.k = [(T, 1300), (T + .4, 900 - (i % 3) * 60), (T + 1.2, 1500)]
        coins.append(cn)
    return Scene(D[4], bg=[(.85, market)], actors=[p, st, pp, rm, sw, *tags, *coins], fg=[SNF], vig=0, cam=Cam((480, 1230, 1.05), (480, 1220, 1.0)),
                 items=[big("THE PIGEON", 0, 330, 210, until=T), big("RESOLD THEM.", 0, 500, 210, YELLOW, until=T),
                        big("$300 PROFIT.", T, 380, 220, YELLOW), cap("(tax free.)", T + .5, 560, 80, bg=WHITE)])


def s5():
    """Kenji at the stall, wallet empty (a moth flies out). The pigeon sells him the potato back for $50."""
    T = 1.5
    st = Prop(stall, 700, 1900, 1.0, z=2)
    p = ShadesPigeon(700, 1500, .75, flip=True, seed=.2); p.z = 1.5
    pp = Prop(small_potato, 640, 1500, 1.0, z=3); pp.x.k = [(T, 640), (T + .5, 330)]; pp.y.k = [(T, 1500), (T + .25, 1250), (T + .5, 1420)]
    tg = Prop(tag("$50"), 640, 1590, 1.0, z=4); tg.hidden = [(T + .1, 99)]
    mo = Prop(moth, 0, 0, 1.0, z=6); mo.x.k = [(0, 300), (1.2, 420), (2.4, 160)]; mo.y.k = [(0, 1500), (1.2, 1150), (2.4, 950)]
    k = Human(KENJI, 260, 1990, .9, seed=.4); k.z = 5
    k.at(-1, pose="beg", expr="sad", talk=1.0).at(T, pose="hold", expr="worried").at(T + .6, pose="hold", expr="sad")
    k.look.k = [(0, (.9, -.3))]
    return Scene(D[5], bg=[(.85, market)], actors=[p, st, pp, tg, k, mo], fg=[SNF], vig=0, cam=Cam((480, 1230, 1.0), (470, 1240, 1.05)),
                 items=[big('"I HAVE $0', 0, 330, 210, until=T), big('LEFT."', 0, 500, 230, YELLOW, until=T),
                        big("THE POTATO: $50.", T, 380, 170, YELLOW), cap("(he paid.)", T + .5, 560, 80, bg=WHITE)])


def s6():
    """Loop: same den, same framing as frame 1. Kenji slides in again, now with the potato painting."""
    T = .9
    k = Human(KENJI, 1300, 1960, .95, flip=True, seed=.4); k.z = 3
    k.x.k = [(-.6, 1000), (T, 760)]; k.at(-1, pose="present", expr="joy", talk=1.4).at(T + 1.2, pose="beg", expr="worried")
    k.look.k = [(0, (-.9, -.2))]; k.rot.k = [(-.6, -10), (T, -10), (T + .2, 0)]
    pp = Prop(small_potato, 0, 0, 1.4, z=4); pp.x.k = [(-.6, 700), (T, 480)]; pp.y.k = [(0, 1880), (T, 1880), (T + .1, 1830), (T + .25, 1880)]
    c = Cat(170, 2000, .8, hat="santa", seed=.3); c.z = 6; c.at(-1, expr="stare"); c.look.k = [(0, (.9, -.1))]
    return Scene(D[6], bg=[(.9, den)], actors=[k, pp, c], vig=0, cam=Cam((480, 1225, 1.0), (480, 1230, 1.04), shake=(T, T + .3, 10)),
                 items=[big("GIFT 4:", 0, 330, 210), big("THE POTATO. AGAIN.", 0, 500, 160, YELLOW),
                        cap("(the pigeon wins. again.)", .6, 660, 64, bg=WHITE),
                        CS(["WORST GIFT YOU", "EVER GOT?"], 1.4, 830, 78)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("jingle_bells", 0, s[1], style="jolly", bpm=226)
    m.cue("deck_the_halls", s[1], s[1] + 1.5, style="musicbox", bpm=150); m.cue("deck_the_halls", s[1] + 1.5, s[2], style="sneaky", bpm=170, minor=True)
    m.cue("carol_of_the_bells", s[2], s[2] + 1.2, style="sneaky", bpm=200); m.cue("carol_of_the_bells", s[2] + 1.2, s[3], style="tension", bpm=250)
    m.cue("we_wish_you", s[3], s[3] + 1.4, style="triumph", bpm=210); m.cue("silent_night", s[3] + 1.4, s[4], style="musicbox", bpm=130, minor=True)
    m.cue("god_rest_ye", s[4], s[4] + 1.5, style="sneaky", bpm=200); m.cue("joy_to_the_world", s[4] + 1.5, s[5], style="triumph", bpm=214)
    m.cue("silent_night", s[5], s[5] + 1.5, style="sneaky", bpm=140, minor=True); m.cue("god_rest_ye", s[5] + 1.5, s[6], style="triumph", bpm=200)
    m.cue("jingle_bells", s[6], end, style="jolly", bpm=226)
    m.sfx("whoosh", 0, .6); m.sfx("boom", .9, .6); m.sting(1.4, "chime", .5); meow(m, 2.2, .5)
    m.sting(s[1] + 1.5, "sad", .5); meow(m, s[1] + 2.1, .5)
    m.sfx("pop", s[2] + 1.2, .7); m.sting(s[2] + 1.3, "question", .4)
    m.sting(s[3] + .3, "fanfare", .5); m.sting(s[3] + 1.4, "sad", .4); meow(m, s[3] + 1.6, .55)
    coo(m, s[4] + .5, .6); m.sfx("pop", s[4] + .5, .4); m.sfx("pop", s[4] + .75, .4); m.sfx("pop", s[4] + 1.0, .4); m.sting(s[4] + 1.5, "ding", .6)
    m.sting(s[5] + .4, "sad", .5); coo(m, s[5] + 1.4, .6, 420); m.sfx("whoosh", s[5] + 1.5, .5); m.sting(s[5] + 1.9, "ding", .4)
    m.sfx("whoosh", s[6], .6); m.sfx("boom", s[6] + .9, .5); meow(m, s[6] + 1.6, .5); m.sting(s[6] + 1.5, "question", .4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep95", scenes, score, check="--check" in sys.argv)
