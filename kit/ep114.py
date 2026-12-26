import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle
from ep104 import puppy_draw

# Part 114: MOM PARTIED. I CLEAN. FORMAT: Kenji actually wins.
# Pays off Part 113's tease (New Year's Day: Mom's party wrecked the house / the pigeon wants his foil back).
# Jan 1, 7 AM: the house is buried in confetti, cake and streamers. Kenji cleans it with three lazy tricks that
# all WORK: the puppy eats the cake off the floor, the ceiling fan spins the pigeon out of his foil (he gets it
# back), and Mochi rolls through the streamers like a lint roller. Mom wakes up: "...WHO CLEANED?" She gives Kenji
# the gold KEY to the house (he's the boss of NYE 2028). Small twist: Mochi is jealous and a glitter ball.
# Loop: frame-1 framing, now spotless; Kenji slides across the shiny floor on purpose. Prompt: who cleans at your house?

D = [3.0, 2.8, 3.2, 3.2, 3.2, 3.4, 3.6]
SNF = Snow(18, seed=1141, near=True)
SKY, CREAM, TEAL, PINK, GOLD = (120, 190, 235), (250, 236, 200), (30, 150, 150), (255, 120, 190), (255, 205, 60)
CONF = [GOLD, PINK, (120, 230, 255), WHITE, (150, 255, 120)]
FLY = 1700


def lounge(mess=1.0):
    """Morning living room: sky-blue wall with cream polka dots, teal floor, a sunny window, the fan, the tree."""
    def f(cv, t):
        room(cv, t, wall=SKY, floor=TEAL, y=FLY - 100, window=True, night=False)
        for i in range(9):
            for j in range(12):
                cv.drawCircle(60 + i * 130 + (65 if j % 2 else 0), 80 + j * 130, 16, fillp(CREAM, 120))
        draw(cv, rrect(600, 300, 940, 720, 8), (180, 120, 80), w=8)
        cv.save(); cv.clipPath(rrect(625, 325, 915, 695, 4), doAntiAlias=True)
        sky(cv, (255, 200, 120), (255, 240, 200), 325, 695)
        cv.drawCircle(820, 450, 60, fillp((255, 240, 120))); cv.restore()
        cv.drawPath(poly([(770, 325), (770, 695)], close=False), strokep((180, 120, 80), 10))
        string_lights(cv, t, [(30, 170), (540, 240), (1050, 170)], sag=30, n_per=7, seed=21)
        xmas_tree(cv, t, 130, FLY - 110, .66)
        if mess > 0:
            rn = __import__("random").Random(14)
            for _ in range(int(140 * mess)):
                x = rn.uniform(-100, 1180); y = rn.uniform(FLY - 90, FLY + 220)
                cv.save(); cv.translate(x, y); cv.rotate(rn.uniform(0, 180))
                cv.drawRect(skia.Rect(-12, -6, 12, 6), fillp(rn.choice(CONF))); cv.restore()
            for k in range(5):   # streamers hanging off everything
                x = 220 + k * 190
                cv.drawPath(poly([(x, 0), (x + 30, 300), (x - 20, 600), (x + 15, 800 + 40 * math.sin(t * 2 + k))], close=False),
                            strokep(CONF[k], 14))
        else:
            for k in range(6):   # shine on the clean floor
                x = 100 + k * 180
                cv.drawPath(poly([(x, FLY - 60), (x + 60, FLY - 60), (x + 10, FLY + 200), (x - 50, FLY + 200)]), fillp(WHITE, 60))
    return f


def fan(spin):
    def f(cv, t):
        cv.drawPath(poly([(0, -400), (0, -40)], close=False), strokep(INK, 12))
        a = spin(t)
        for k in range(4):
            cv.save(); cv.rotate(a + k * 90)
            draw(cv, ell(0, -150, 46, 130), (200, 140, 90), w=6); cv.restore()
        draw(cv, ell(0, 0, 50, 40), GOLD, w=6)
    return f


def cake_mess(eaten):
    def f(cv, t):
        e = eaten(t)
        if e >= 1: return
        r = 1 - e
        draw(cv, ell(0, 0, 230 * r + 20, 60 * r + 10), (250, 245, 240), w=6)
        draw(cv, ell(-60, -20, 90 * r + 5, 40 * r + 5), (140, 80, 50), w=5)
        for k in range(int(8 * r)):
            cv.drawCircle(-150 + k * 42, -10 + 12 * math.sin(k), 12, fillp((240, 80, 100)))
    return f


def foil_ball(cv, t):
    draw(cv, ell(0, 0, 110, 110), (205, 210, 220), w=8)
    for k in range(9):
        a = k * .7
        cv.drawPath(poly([(25 * math.cos(a), 25 * math.sin(a)), (100 * math.cos(a + .2), 100 * math.sin(a + .2))], close=False), strokep((150, 155, 170), 4))
    cv.drawCircle(-40, -45, 16, fillp(WHITE, 200))


def key(cv, t):
    glow(cv, 0, 0, 200, GOLD, 90)
    draw(cv, ell(-120, 0, 70, 70), GOLD, w=8); cv.drawPath(ell(-120, 0, 30, 30), fillp(SKY))
    draw(cv, rrect(-60, -20, 170, 20, 10), GOLD, w=8)
    for x in (110, 150):
        draw(cv, rrect(x - 14, 10, x + 14, 70, 6), GOLD, w=6)


def glitter_cat(c):
    """Sparkles that follow a cat prop/actor."""
    def f(cv, t):
        for k in range(14):
            a = k * .9 + t * 3; r = 120 + 50 * math.sin(t * 5 + k)
            cv.drawCircle(c.x(t) + r * math.cos(a), c.y(t) - 120 + r * .7 * math.sin(a), 9 + 5 * math.sin(t * 9 + k), fillp(CONF[k % 5]))
    return Prop(f, 0, 0, z=c.z + 1)


def pup(x, y, s, flip=False):
    p = Prop(lambda cv, t: puppy_draw(cv, t, 1.6), x, y, s)
    if flip: p.flip.set(-1, True)
    return p


def s0(clean=False):
    """Hook: Kenji in pajamas mid-slide on confetti, arms flailing, a mop flying; the foil pigeon spins on the fan."""
    k = Human(KENJI, 0, 0, .62, seed=.4); k.z = 5
    if not clean:
        k.x.k = [(0, 340), (D[0], 620)]; k.rot.k = [(0, -14), (.6, 10), (1.2, -12), (1.8, 8), (D[0], 0)]
        k.at(-1, pose="panic", expr="shock").at(1.6, pose="facepalm", expr="worried")
    else:
        k.x.k = [(0, 340), (D[6], 600)]; k.rot.k = [(0, -8), (D[6], -8)]
        k.at(-1, pose="cheer", expr="joy")
    k.y.k = [(0, FLY + 30)]; k.look.k = [(0, (.6, -.6))]
    c = Cat(900, FLY + 60, .42, flip=True, hat="santa", seed=.3); c.z = 6; c.at(-1, expr="stare" if not clean else "smug")
    sp = (lambda t: t * 700) if not clean else (lambda t: t * 120)
    fn = Prop(fan(sp), 800, 860, .7, z=3)
    acts = [fn, k, c]
    if not clean:
        b = Prop(foil_ball, 0, 0, .6, z=4)
        b.x.k = [(0, 560 + 150)]; b.y.k = [(0, 560)]
        b.x.k = [(j * .1, 800 + 130 * math.cos(j * 1.2)) for j in range(32)]
        b.y.k = [(j * .1, 860 + 50 * math.sin(j * 1.2)) for j in range(32)]
        mop = Prop(lambda cv, t: (cv.drawPath(poly([(0, -260), (0, 120)], close=False), strokep((170, 110, 60), 16)),
                                  draw(cv, ell(0, 150, 80, 50), (240, 240, 220), w=6)), 0, 0, .9, z=7)
        mop.x.k = [(0, 380), (D[0], 900)]; mop.y.k = [(0, 1300), (1.0, 1000), (2.0, 1250), (D[0], 1350)]
        mop.rot.k = [(0, -30), (D[0], 400)]
        acts += [b, mop]
        items = [dict(big("MOM PARTIED.", 0, 330, 190), pop=False),
                 dict(big("I CLEAN.", 0, 510, 200, YELLOW), pop=False),
                 cap("(jan 1. 7 AM. he's 27.)", .9, 680, 60, bg=WHITE)]
        return Scene(D[0], bg=[(.9, lounge(1.0))], actors=acts, fg=[SNF], vig=40,
                     cam=Cam((540, 1300, 1.06), (560, 1310, 1.1), shake=(0, .5, 6)), items=items)
    pg = Pigeon(800, 800, .45, seed=.2); pg.z = 4
    acts += [pg, glitter_cat(c)]
    items = [big("SPOTLESS.", 0, 330, 200, YELLOW), big("HE ACTUALLY WON.", .3, 510, 140),
             dict(CS(["(the cat is", "still glitter.)"], .9, 660, 58, bg=WHITE), until=2.0),
             CS(["WHO CLEANS AT", "YOUR HOUSE?"], 2.0, 680, 66)]
    return Scene(D[6], bg=[(.9, lounge(0))], actors=acts, fg=[SNF], vig=40,
                 cam=Cam((540, 1300, 1.06), (560, 1310, 1.1)), items=items)


def s1():
    """Close-up: Kenji, smug, holds up three fingers: 3 tricks. 0 effort."""
    k = Human(KENJI, 360, FLY + 500, 1.0, seed=.4); k.z = 4
    k.at(-1, pose="think", expr="smug", talk=1.0).at(1.0, pose="point", expr="joy", talk=.8)
    k.look.k = [(0, (.9, -.5))]
    return Scene(D[1], bg=[(1.0, rays((255, 140, 40), (255, 200, 90), 760, 1000))], actors=[k, pow_(1.0, 760, 1000, .5)], vig=30,
                 cam=Cam((540, 1300, 1.0), (560, 1280, 1.06), shake=(1.0, 1.3, 6)),
                 items=[big("3 LAZY TRICKS.", 0, 330, 170), big("0 EFFORT.", .9, 510, 200, YELLOW),
                        cap("(he has a plan. finally.)", 1.4, 680, 60, bg=WHITE)])


def s2():
    """Trick 1: the dog. The puppy dives into the cake mess on the floor and eats it all."""
    T = .8
    pp = pup(0, 0, .8); pp.z = 5
    pp.x.k = [(0, 980), (T, 600), (D[2], 560)]; pp.y.k = [(0, FLY + 60), (T - .3, FLY - 160), (T, FLY + 60)]
    pp.rot.k = [(j * .15 + T, 6 if j % 2 else -6) for j in range(14)]
    cake = Prop(cake_mess(lambda t: max(0, min(1, (t - T) / 1.4))), 560, FLY + 70, 1.0, z=4)
    k = Human(KENJI, 220, FLY + 40, .58, seed=.4); k.z = 3
    k.at(-1, pose="present", expr="smug", talk=.8).at(2.2, pose="cheer", expr="joy")
    return Scene(D[2], bg=[(.9, lounge(1.0))], actors=[k, cake, pp, pow_(T, 600, FLY - 50, .5)], fg=[SNF], vig=40,
                 cam=Cam((480, 1320, 1.05), (520, 1330, 1.12), shake=(T, T + .3, 8)),
                 items=[big("TRICK 1: THE DOG.", 0, 330, 160), big("FLOOR: CLEAN.", 2.2, 500, 180, YELLOW),
                        cap("(the dog: very full.)", 2.5, 680, 60, bg=WHITE)])


def s3():
    """Trick 2: the fan. Kenji cranks it to MAX, the foil unwraps off the pigeon, who catches his foil."""
    T = 1.0
    spin = lambda t: (t * 200 if t < T else T * 200 + (t - T) ** 2 * 1400)
    fn = Prop(fan(spin), 700, 900, .9, z=3)
    p = Pigeon(0, 0, .55, seed=.2); p.z = 5; p.flap = [(T + .6, 99)]
    p.x.k = [(0, 700 + 150), (T + .6, 700 + 150), (D[3], 330)]; p.y.k = [(0, 900), (T + .6, 900), (D[3], 1250)]
    foil = Prop(foil_ball, 0, 0, .7, z=6)
    foil.x.k = [(j * .08, 700 + 150 * math.cos(j * (0.8 if j * .08 < T else 1.6))) for j in range(20)] + [(T + .6, 1000), (D[3], 360)]
    foil.y.k = [(j * .08, 900 + 60 * math.sin(j * (0.8 if j * .08 < T else 1.6))) for j in range(20)] + [(T + .6, 1150), (D[3], 1330)]
    foil.s.k = [(0, .7), (T + .6, .7), (D[3], .35)]
    k = Human(KENJI, 860, FLY + 40, .58, flip=True, seed=.4); k.z = 4
    k.at(-1, pose="point", expr="intense", talk=.8).at(T, pose="cheer", expr="joy")
    return Scene(D[3], bg=[(.9, lounge(1.0))], actors=[fn, p, foil, k, pow_(T + .6, 850, 950, .5)], fg=[SNF], vig=40,
                 cam=Cam((560, 1150, 1.0), (520, 1200, 1.06), shake=(T, T + 1.0, 6)),
                 items=[big("TRICK 2: THE FAN.", 0, 330, 160), big("PIGEON: UNWRAPPED.", T + .6, 500, 135, YELLOW),
                        cap("(he got his foil back.)", T + 1.2, 680, 60, bg=WHITE)])


def s4():
    """Trick 3: the cat. Mochi rolls across the floor through the streamers like a lint roller."""
    c = Cat(0, 0, .5, hat="santa", seed=.3); c.z = 5
    c.x.k = [(0, 950), (D[4], 180)]; c.y.k = [(0, FLY + 60)]; c.rot.k = [(0, 0), (D[4], -720)]
    c.at(-1, expr="shock").at(1.4, expr="stare")
    cleaner = Prop(lambda cv, t: cv.drawRect(skia.Rect(c.x(t) + 80, FLY - 90, 1400, H + 600), fillp(TEAL)), 0, 0, z=4)
    k = Human(KENJI, 200, FLY + 40, .56, seed=.4); k.z = 3
    k.at(-1, pose="present", expr="smug").at(2.0, pose="cheer", expr="joy")
    return Scene(D[4], bg=[(.9, lounge(1.0))], actors=[k, cleaner, c, glitter_cat(c)], fg=[SNF], vig=40,
                 cam=Cam((620, 1320, 1.06), (420, 1330, 1.1)),
                 items=[big("TRICK 3: THE CAT.", 0, 330, 160), big("A LINT ROLLER.", 1.0, 500, 180, YELLOW),
                        cap("(he did not agree.)", 1.8, 680, 60, bg=WHITE)])


def s5():
    """Mom wakes up in a robe: '...WHO CLEANED?' She hands Kenji the gold key to the house."""
    T = 1.5
    m = Human(MOM, 0, 0, .6, flip=True, seed=.6); m.z = 4
    m.x.k = [(0, 1000), (1.0, 800)]; m.y.k = [(0, FLY + 40)]
    m.at(-1, walk=1.0, expr="sleep").at(1.0, pose="hold", expr="shock", talk=.6).at(T, pose="present", expr="joy")
    k = Human(KENJI, 300, FLY + 40, .6, seed=.4); k.z = 4
    k.at(-1, pose="hips", expr="smug").at(T + .4, pose="cheer", expr="joy")
    ky = Prop(key, 0, 0, .7, z=6)
    ky.x.k = [(0, 760), (T, 760), (T + .5, 420)]; ky.y.k = [(0, 1250), (T, 1250), (T + .3, 1000), (T + .5, 1050)]
    ky.s.k = [(0, 0), (T - .05, 0), (T, .7)]; ky.rot.k = [(0, -20), (T + .5, 340)]
    return Scene(D[5], bg=[(.9, lounge(0))], actors=[m, k, ky, sparkle(T + .5, 420, 1050, seed=4)], fg=[SNF], vig=40,
                 cam=Cam((560, 1300, 1.08), (520, 1290, 1.04), shake=(T + .5, T + .8, 6)),
                 items=[big("\"...WHO CLEANED?\"", 0, 330, 150, until=T), big("THE KEY TO", T, 330, 180),
                        big("THE HOUSE.", T, 500, 200, YELLOW), cap("(he hosts 2028 now.)", T + .7, 680, 60, bg=WHITE)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s0(clean=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("jingle_bells", 0, s[1], style="tension", bpm=244)
    m.cue("god_rest_ye", s[1], s[2], style="sneaky", bpm=210, minor=True)
    m.cue("deck_the_halls", s[2], s[3], style="jolly", bpm=228)
    m.cue("carol_of_the_bells", s[3], s[4], style="tension", bpm=242)
    m.cue("we_wish_you", s[4], s[5], style="sneaky", bpm=218)
    m.cue("silent_night", s[5], s[5] + 1.5, style="musicbox", bpm=96); m.cue("joy_to_the_world", s[5] + 1.5, s[6], style="triumph", bpm=204)
    m.cue("jingle_bells", s[6], end, style="triumph", bpm=236)
    m.sfx("scratch", .05, .4); m.sfx("whoosh", .5, .3); coo(m, .9, .35); m.sting(.9, "sad", .3)
    m.sting(s[1] + 1.0, "ding", .5)
    m.sfx("pop", s[2] + .8, .4); coo(m, s[2] + 1.2, .45, f0=520); m.sting(s[2] + 2.2, "fanfare", .35)
    m.sfx("wind", s[3] + 1.0, .4); m.sfx("pop", s[3] + 1.6, .4); coo(m, s[3] + 1.8, .45); m.sting(s[3] + 2.2, "ding", .4)
    meow(m, s[4] + .3, .45); m.sfx("whoosh", s[4] + 1.0, .3); m.sting(s[4] + 1.8, "chime", .4)
    m.sting(s[5] + 1.0, "question", .3); m.sting(s[5] + 1.5, "fanfare", .5); m.sting(s[5] + 1.6, "chime", .4)
    meow(m, s[6] + .9, .35); m.sting(s[6] + 2.0, "question", .35)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep114", scenes, score, check="--check" in sys.argv)
