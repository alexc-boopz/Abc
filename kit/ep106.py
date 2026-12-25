import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle

# Part 106: THE PERFECT GIFT. 10 MINUTES. FORMAT: Against the clock. The Dec 25 special, paying off Part 105's tease
# ("Kenji gives Mochi the perfect gift, feel-good"). Christmas morning: Kenji has 10 minutes before Mom's brunch to
# give Mochi the perfect gift. GIFT 1: a fish, the pigeon swoops in and takes it. GIFT 2: a laser pointer, the dot
# lands on Kenji's own face and Mochi pounces on him. GIFT 3: a $500 cat bed, Mom lies down in it. 00:05, out of
# gifts, Kenji flops on the rug, and Mochi walks past every gift and curls up on his chest: THE GIFT WAS HIM.
# Loop: the frame-1 room and framing, now everyone asleep; the pigeon still has the fish. Prompt: what gift does
# your pet love?

D = [3.0, 3.2, 3.3, 3.1, 3.6, 3.8]
ST = list(np.cumsum([0] + D[:-1]))
SNF = Snow(26, seed=1061, near=True)
COBALT, ORANGE, RUG, GOLD = (52, 66, 150), (236, 150, 64), (200, 40, 70), (255, 205, 60)
FLY = 1700
POSES["throw"] = ((300, -700), (120, -330))


def left_at(si, t):
    return max(5.0, 600 - (ST[si] + t) * (595 / (ST[4] + 1.0)))


def timer(si, late=None, x=760, y=1130):
    def f(cv, t):
        left = left_at(si, t); m, s = int(left // 60), int(left % 60); blink = int(t * 6) % 2
        draw(cv, rrect(-190, -70, 190, 70, 26), (20, 14, 36), w=10)
        draw(cv, ell(-130, 0, 44, 44), GOLD, w=8); a = t * 9
        cv.drawPath(poly([(-130, 0), (-130 + 32 * math.cos(a), 32 * math.sin(a))], close=False), strokep(INK, 9))
        lab = late if late else f"{m:02d}:{s:02d}"
        text(cv, lab, 45, 4, 96 if len(lab) <= 5 else 70, (255, 230, 80) if late or (left < 60 and blink) else (255, 70, 80))
    return Prop(f, x, y, z=9)


def den(cv, t):
    """Cobalt living room with gold stars, orange floor, red rug, tree, lights, snowy window."""
    room(cv, t, wall=COBALT, floor=ORANGE, y=FLY - 100, window=True, night=False)
    for i in range(8):
        for j in range(5):
            x, y = 70 + i * 140 + (j % 2) * 70, 140 + j * 170
            pts = [(x + (34 if k % 2 == 0 else 14) * math.cos(-math.pi / 2 + k * math.pi / 5),
                    y + (34 if k % 2 == 0 else 14) * math.sin(-math.pi / 2 + k * math.pi / 5)) for k in range(10)]
            draw(cv, poly(pts), GOLD, w=0, a=120)
    string_lights(cv, t, [(30, 170), (540, 240), (1050, 170)], sag=36, n_per=7, seed=11)
    xmas_tree(cv, t, 140, FLY - 110, .7)
    draw(cv, ell(560, FLY + 40, 430, 70), RUG, w=6)
    draw(cv, ell(560, FLY + 40, 360, 50), (240, 90, 110), w=0)


def fish(cv, t):
    w = 8 * math.sin(t * 10)
    draw(cv, poly([(-100, 0), (-160, -50 + w), (-160, 50 + w)]), (90, 170, 230), w=6)
    draw(cv, ell(0, 0, 120, 60), (120, 200, 250), w=7)
    cv.drawPath(ell(60, -12, 12, 12), fillp(INK)); cv.drawCircle(64, -16, 4, fillp(WHITE))
    for k in range(3):
        cv.drawPath(poly([(-40 + k * 30, -30), (-55 + k * 30, 0), (-40 + k * 30, 30)], close=False), strokep((60, 120, 190), 5))


def fish_in_hand(cv, hr, hl, t):
    cv.save(); cv.translate(hr[0] + 40, hr[1] - 20); cv.scale(.9, .9); fish(cv, t); cv.restore()


def laser_in_hand(cv, hr, hl, t):
    cv.save(); cv.translate(hr[0], hr[1]); cv.rotate(-30)
    draw(cv, rrect(-20, -14, 120, 14, 10), (60, 60, 70), w=5)
    cv.drawPath(ell(122, 0, 9, 9), fillp((255, 40, 40))); cv.restore()


def dot(cv, t):
    glow(cv, 0, 0, 50, (255, 30, 40), 160)
    cv.drawPath(ell(0, 0, 16, 16), fillp((255, 60, 60)))


def bed(cv, t):
    draw(cv, ell(0, -60, 260, 90), (250, 120, 180), w=7)
    draw(cv, ell(0, -80, 190, 54), (255, 200, 225), w=5)
    draw(cv, rrect(150, -230, 330, -150, 14), WHITE, w=5)
    text(cv, "$500", 240, -175, 58, (220, 40, 60))


def gift(label, col):
    def f(cv, t):
        draw(cv, rrect(-90, -150, 90, 0, 8), col, w=6)
        draw(cv, rrect(-18, -150, 18, 0, 0), GOLD, w=4)
        draw(cv, ell(-30, -160, 30, 18), GOLD, w=4); draw(cv, ell(30, -160, 30, 18), GOLD, w=4)
        text(cv, label, 0, -60, 40, WHITE)
    return f


def zzz(x, y, t0=0):
    def f(cv, t):
        for k in range(3):
            u = ((t - t0) * .6 + k / 3) % 1
            text(cv, "z", x + 40 * u + k * 10, y - 160 * u, 50 + 30 * k, WHITE)
    return Prop(f, 0, 0, z=8)


def s0():
    """Hook: Kenji sprints in mid-air with gifts flying around him, Mochi stares, timer ticking."""
    k = Human(KENJI, 0, 0, .62, seed=.4); k.z = 4
    k.x.k = [(0, 230), (D[0], 560)]; k.y.k = [(0, FLY + 20), (.3, FLY - 80), (.6, FLY + 20), (D[0], FLY + 20)]
    k.at(-1, pose="panic", expr="shout", talk=1.0, walk=9).at(1.6, pose="present", expr="intense")
    k.look.k = [(0, (.9, -.2))]
    gs = []
    for i, (lab, col, x0, ph) in enumerate((("?", (220, 50, 60), 160, 0), ("?", (40, 160, 90), 360, 1.3), ("?", (150, 70, 200), 520, 2.4))):
        g = Prop(gift(lab, col), 0, 0, .7, z=5)
        g.x.k = [(0, x0), (D[0], x0 + 300)]
        g.y.k = [(j * .25, FLY - 400 - (120 if (j + i) % 2 else 0)) for j in range(13)]
        g.rot.k = [(0, -20 + 15 * i), (D[0], 40 - 20 * i)]
        gs.append(g)
    c = Cat(900, FLY + 60, .5, flip=True, hat="santa", seed=.3); c.z = 6
    c.at(-1, expr="stare"); c.look.k = [(0, (-.9, -.3))]
    return Scene(D[0], bg=[(.9, den)], actors=[k, c, timer(0, x=740, y=1250)] + gs, fg=[SNF], vig=40,
                 cam=Cam((540, 1300, 1.05), (540, 1310, 1.1), shake=(0, D[0], 4)),
                 items=[dict(big("THE PERFECT GIFT.", 0, 330, 170), pop=False),
                        dict(big("10 MINUTES.", 0, 510, 170, YELLOW), pop=False),
                        dict(cap("(for a cat. on christmas.)", 0, 680, 62, bg=WHITE), pop=False)])


def s1():
    """GIFT 1: A FISH. The pigeon swoops in and grabs it."""
    T = 1.3
    k = Human(KENJI, 330, FLY + 40, .66, seed=.4); k.z = 4
    k.at(-1, pose="present", expr="joy", talk=.8, prop=fish_in_hand).at(T + .1, pose="shrug", expr="shock", prop=None)
    k.look.k = [(0, (.9, 0)), (T, (.6, -.8))]
    f = Prop(fish, 0, 0, .9, z=6); f.at(-1, hide=T + 1.1)
    f.x.k = [(0, 640), (T + .1, 640), (T + .6, 1000), (D[1], 1300)]; f.y.k = [(0, 1140), (T + .1, 1140), (T + .6, 900), (D[1], 700)]
    p = Pigeon(0, 0, .7, flip=True, seed=.2); p.z = 7; p.flap = [(-1, 99)]
    p.x.k = [(0, 1400), (T, 700), (T + .6, 1060), (D[1], 1360)]; p.y.k = [(0, 500), (T, 1190), (T + .6, 960), (D[1], 760)]
    c = Cat(860, FLY + 40, .5, flip=True, hat="santa", seed=.3); c.z = 5
    c.at(-1, expr="happy").at(T + .2, expr="shock"); c.look.k = [(0, (-.6, -.3)), (T + .2, (.5, -.9))]
    return Scene(D[1], bg=[(1.0, rays((40, 170, 200), (120, 225, 245), 540, 1300))], actors=[k, c, f, p, timer(1, x=760, y=1250), pow_(T, 660, 1150, .5)], vig=30,
                 cam=Cam((540, 1300, 1.0), (560, 1290, 1.05), shake=(T, T + .3, 10)),
                 items=[big("GIFT 1: A FISH.", 0, 330, 180, until=T + .2), big("THE PIGEON", T + .2, 330, 170, YELLOW),
                        big("SAID THANKS.", T + .2, 500, 170, YELLOW), cap("(he wasn't invited.)", T + 1.0, 670, 62, bg=WHITE)])


def s2():
    """GIFT 2: A LASER. The dot wanders onto Kenji's own forehead and Mochi pounces on his face."""
    T = 1.5
    k = Human(KENJI, 330, FLY + 40, .66, seed=.4); k.z = 4
    k.at(-1, pose="point", expr="smug", prop=laser_in_hand).at(T - .4, expr="worried").at(T + .3, pose="panic", expr="shock", prop=None)
    k.look.k = [(0, (.9, .3)), (T - .5, (0, -.9))]
    d = Prop(dot, 0, 0, 1.0, z=6); d.at(-1, hide=0).at(T + .3, hide=9)
    d.x.k = [(0, 760), (.5, 860), (.9, 640), (T - .3, 380), (T, 350)]; d.y.k = [(0, FLY + 20), (.5, FLY - 40), (.9, FLY - 200), (T - .3, FLY - 420), (T, FLY - 440)]
    c = Cat(0, 0, .5, flip=True, hat="santa", seed=.3); c.z = 7
    c.x.k = [(0, 860), (T, 860), (T + .35, 380)]; c.y.k = [(0, FLY + 40), (T, FLY + 40), (T + .18, FLY - 640), (T + .35, FLY - 300)]
    c.at(-1, expr="stare").at(T, expr="shock"); c.look.k = [(0, (-.5, .4)), (.9, (-.6, -.6)), (T - .3, (-.9, -.5))]
    return Scene(D[2], bg=[(.9, den)], actors=[k, d, c, timer(2, x=760, y=1250), pow_(T + .35, 380, FLY - 420, .5)], vig=40,
                 cam=Cam((560, 1300, 1.04), (480, 1290, 1.1), shake=(T + .35, T + .7, 12)),
                 items=[big("GIFT 2: A LASER.", 0, 330, 175, until=T + .35), big("HE BECAME", T + .35, 330, 180, YELLOW),
                        big("THE TOY.", T + .35, 500, 190, YELLOW), cap("(face first.)", T + 1.0, 670, 64, bg=WHITE)])


def s3():
    """GIFT 3: A $500 CAT BED. Mom walks in and lies down in it."""
    T = 1.1
    b = Prop(bed, 560, FLY + 60, 1.0, z=3)
    m = Human(MOM, 0, 0, .62, seed=.6); m.z = 4
    m.x.k = [(0, 1250), (T, 600)]; m.y.k = [(0, FLY + 40), (T, FLY + 40), (T + .3, FLY - 10)]
    m.rot.k = [(0, 0), (T, 0), (T + .3, -80)]
    m.at(-1, pose="idle", expr="neutral", walk=T, flip=True).at(T, expr="sleep")
    k = Human(KENJI, 170, FLY + 40, .58, seed=.4); k.z = 5; k.at(-1, pose="present", expr="joy").at(T + .3, pose="facepalm", expr="sad")
    k.look.k = [(0, (.9, 0))]
    c = Cat(900, FLY + 60, .44, flip=True, hat="santa", seed=.3); c.z = 5; c.at(-1, expr="stare"); c.look.k = [(0, (-.9, 0))]
    return Scene(D[3], bg=[(1.0, rays((240, 110, 160), (255, 180, 210), 540, 1300))], actors=[b, m, k, c, zzz(560, 1300, T + .4), timer(3, x=540, y=1250)], vig=30,
                 cam=Cam((540, 1290, 1.0), (540, 1290, 1.05)),
                 items=[big("GIFT 3: A $500 BED.", 0, 330, 160, until=T + .4), big("MOM TOOK IT.", T + .4, 330, 190, YELLOW),
                        cap("(she earned it.)", T + 1.1, 520, 64, bg=WHITE)])


def s4():
    """00:05. Out of gifts, Kenji flops on the rug. Mochi walks past every gift and curls up on his chest."""
    T = 1.4
    k = Human(KENJI, 0, 0, .62, seed=.4); k.z = 4
    k.x.k = [(0, 400), (.6, 320)]; k.y.k = [(0, FLY + 30), (.6, FLY - 10)]; k.rot.k = [(0, 0), (.4, 0), (.8, 88)]
    k.at(-1, pose="shrug", expr="sad").at(.8, pose="idle", expr="sad").at(T + 1.0, expr="joy")
    gs = [Prop(gift("?", col), x, FLY + 60, .65, z=3) for x, col in ((700, (220, 50, 60)), (860, (40, 160, 90)), (1000, (150, 70, 200)))]
    c = Cat(0, 0, .4, hat="santa", seed=.3, flip=True); c.z = 6
    c.x.k = [(0, 1100), (.6, 1100), (T, 560)]; c.y.k = [(0, FLY + 60), (T - .2, FLY + 60), (T, FLY - 120), (T + .2, FLY - 90)]
    c.at(.6, walk=T - .8).at(-1, expr="neutral").at(T + .2, expr="sleep")
    return Scene(D[4], bg=[(.9, den)], actors=gs + [k, c, timer(4, late="00:05", x=330, y=1290), sparkle(T + .3, 540, FLY - 300, seed=6)], fg=[SNF], vig=40,
                 cam=Cam((560, 1300, 1.04), (540, 1320, 1.12)),
                 items=[big("00:05. NO GIFTS.", 0, 330, 175, until=T + .3), big("THE GIFT", T + .3, 330, 200, YELLOW),
                        big("WAS HIM.", T + .3, 510, 200, YELLOW), cap("(warm. free. no returns.)", T + 1.0, 690, 62, bg=WHITE)])


def s5():
    """Loop: the frame-1 room and framing. Everyone asleep; the pigeon on the gifts with the fish."""
    k = Human(KENJI, 360, FLY + 10, .62, seed=.4); k.z = 4; k.rot.k = [(0, 88)]; k.at(-1, pose="idle", expr="sleep")
    c = Cat(560, FLY - 90, .4, hat="santa", seed=.3, flip=True); c.z = 6; c.at(-1, expr="sleep")
    gs = [Prop(gift("?", col), x, FLY + 60, .65, z=3) for x, col in ((700, (220, 50, 60)), (860, (40, 160, 90)))]
    p = Pigeon(870, FLY - 50, .5, flip=True, seed=.2); p.z = 5
    f = Prop(fish, 770, FLY - 70, .5, z=6); f.rot.k = [(0, -20)]
    return Scene(D[5], bg=[(.9, den)], actors=gs + [p, f, k, c, zzz(560, 1300, 0), timer(5, late="MERRY", x=330, y=1290)], fg=[SNF], vig=40,
                 cam=Cam((540, 1310, 1.1), (540, 1300, 1.05)),
                 items=[big("PERFECT GIFT.", 0, 330, 190), dict(CS(["(the pigeon kept", "the fish.)"], .5, 510, 62, bg=WHITE)),
                        CS(["WHAT GIFT DOES", "YOUR PET LOVE?"], 1.6, 680, 66)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("jingle_bells", 0, s[1], style="tension", bpm=250)
    m.cue("deck_the_halls", s[1], s[2], style="jolly", bpm=224)
    m.cue("god_rest_ye", s[2], s[3], style="sneaky", bpm=210)
    m.cue("we_wish_you", s[3], s[4], style="jolly", bpm=200, minor=True)
    m.cue("silent_night", s[4], s[4] + 1.6, style="musicbox", bpm=96, minor=True); m.cue("silent_night", s[4] + 1.6, s[5], style="musicbox", bpm=100)
    m.cue("joy_to_the_world", s[5], s[5] + 2.0, style="triumph", bpm=180); m.cue("jingle_bells", s[5] + 2.0, end, style="tension", bpm=250)
    m.sting(.05, "ding", .6); m.sfx("whoosh", .4, .3); m.sfx("pop", 1.2, .3); meow(m, 2.0, .4)
    m.sting(s[1] + .1, "chime", .4); coo(m, s[1] + 1.2, .5); m.sfx("whoosh", s[1] + 1.3, .4); m.sting(s[1] + 1.6, "sad", .4)
    m.sfx("pop", s[2] + .5, .25); m.sfx("pop", s[2] + 1.0, .25); meow(m, s[2] + 1.5, .5); m.sfx("boom", s[2] + 1.85, .45)
    m.sting(s[3] + .1, "fanfare", .35); m.sfx("thud", s[3] + 1.4, .4); m.sting(s[3] + 1.6, "question", .35)
    m.sting(s[4] + .3, "sad", .4); m.sfx("thud", s[4] + .8, .35); meow(m, s[4] + 1.6, .35); m.sting(s[4] + 1.8, "chime", .55)
    coo(m, s[5] + .8, .35); m.sting(s[5] + 1.6, "question", .35)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep106", scenes, score, check="--check" in sys.argv)
