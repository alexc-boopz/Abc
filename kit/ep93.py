import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, tree, YELLOW, RED
from ep69 import bread
from ep88 import wall
from ep89 import coo, sparkle
from ep92 import DogPigeon

# Part 93: MAKE THIS PIGEON A DOG. FORMAT: Against the clock. Pays off Part 92's tease: the pigeon moved in as "the dog"
# and Mom says it stays only if it is a real dog by the time she is home, in 60 minutes. Dog school in the snow:
# SIT (it sits on Kenji), SPEAK (it coos, the CAT barks to show off), FETCH (300 breads from the neighbours).
# Mochi does not want a dog: he moves the clock to 00:01. Mom walks in, the pigeon is gone, Kenji panics: "...woof."
# "GOOD BOY." Mom wins; Kenji is the dog now, the pigeon gets his room.

D = [2.9, 3.1, 3.2, 3.2, 2.9, 3.6, 3.6]
ST = list(np.cumsum([0] + D[:-1]))
JUMP = 1.35                      # in s4 the cat moves the clock
POSES["throw"] = ((300, -700), (120, -330))
POSES["pet"] = ((330, -560), (150, -270))
SNB, SNF = Snow(90, seed=931), Snow(22, seed=932, near=True)
MINT, BERRY, TANGER = (60, 205, 180), (230, 50, 120), (255, 140, 50)


def left_at(scene_i, t):
    """Seconds left on the 60-minute countdown (shared across scenes)."""
    if scene_i < 4:
        return max(0.0, 3600 - (ST[scene_i] + t) * 150)
    if scene_i == 4:
        return 3600 - (ST[4] + min(t, JUMP)) * 150 if t < JUMP else 1
    return 0


def timer(si, late=False):
    def f(cv, t):
        left = left_at(si, t); m, s = int(left // 60), int(left % 60); blink = int(t * 6) % 2
        draw(cv, rrect(-190, -70, 190, 70, 26), (20, 14, 36), w=10)
        draw(cv, ell(-130, 0, 44, 44), YELLOW, w=8); a = t * 9
        cv.drawPath(poly([(-130, 0), (-130 + 32 * math.cos(a), 32 * math.sin(a))], close=False), strokep(INK, 9))
        lab = ((late if blink else "00:00") if late else f"{m:02d}:{s:02d}")
        text(cv, lab, 45, 4, 100, (255, 230, 80) if (left < 120 and blink) or late else (255, 70, 80))
    return Prop(f, 700, 1150, z=9)


def dog_ears(cv, t, x=0, y=0, s=1.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    for d in (-1, 1):
        sw = 12 * math.sin(t * 11 + d)
        draw(cv, blob([(d * 120, -150), (d * 190, -120), (d * 215 + sw, 30), (d * 175 + sw, 90), (d * 130, -20)]), (150, 95, 50), w=7)
        draw(cv, blob([(d * 145, -110), (d * 180, -90), (d * 190 + sw, 20), (d * 165 + sw, 50), (d * 145, -10)]), (200, 140, 90), w=0)
    cv.restore()


class DogKenji(Human):
    """Kenji with floppy dog ears and a red collar: the new dog."""
    def _head(self, cv, t, expr):
        super()._head(cv, t, expr); dog_ears(cv, t)


def stick(cv, t):
    draw(cv, rrect(-120, -16, 120, 16, 14), (160, 100, 50), w=8); cv.drawPath(poly([(40, -12), (80, -50)], close=False), strokep(INK, 10))


def den(cv, t):
    wall(MINT, (90, 225, 200), TANGER, kind="zig")(cv, t)
    draw(cv, rrect(90, 700, 420, 1100, 18), WHITE, w=11); cv.save(); cv.clipPath(rrect(116, 726, 394, 1074, 6), doAntiAlias=True)
    sky(cv, (40, 50, 140), (120, 140, 230), 700, 1100); r = random.Random(3)
    for i in range(18): cv.drawCircle(r.uniform(120, 390) + 10 * math.sin(t * 2 + i), 720 + (r.uniform(0, 360) + t * r.uniform(60, 120)) % 360, r.uniform(5, 10), fillp(WHITE))
    cv.restore(); cv.drawPath(poly([(255, 726), (255, 1074)], close=False), strokep(WHITE, 14))
    string_lights(cv, t, [(-60, 600), (480, 660), (1120, 590)], sag=30)
    # couch
    draw(cv, rrect(480, 1250, 1180, 1640, 60), BERRY, w=12); draw(cv, rrect(440, 1440, 1220, 1700, 46), (255, 90, 150), w=12)
    for x in (640, 900): cv.drawCircle(x, 1350, 13, fillp((170, 30, 90)))
    draw(cv, ell(420, 1880, 520, 110), (120, 80, 220), w=10)


def yard(cv, t):
    sky(cv, (200, 150, 255), (255, 200, 220), 0, 1500); clouds(cv, t, 320, a=110, speed=24)
    skyline(cv, t, 1300, 9, (150, 110, 200), (255, 230, 150))
    for i, x in enumerate((-40, 360, 760)):
        cv.drawPath(poly([(x, 1500), (x, 1360)], close=False), strokep(INK, 14))
    for x in range(-60, 1200, 120): cv.drawRect(skia.Rect(x, 1360, x + 60, 1500), fillp((255, 255, 255)))
    cv.drawRect(skia.Rect(-60, 1380, 1200, 1400), fillp((230, 230, 245)))
    # sign
    cv.drawPath(poly([(880, 1500), (880, 950)], close=False), strokep(INK, 18))
    draw(cv, rrect(700, 800, 1060, 980, 16), (255, 210, 60), w=10); text(cv, "DOG", 880, 870, 80, INK); text(cv, "SCHOOL", 880, 950, 64, INK)
    ground(cv, 1500, (245, 250, 255), (205, 220, 245)); snow_piles(cv, 1500, seed=9)
    for x in (150, 450):
        draw(cv, poly([(x - 40, 1560), (x + 40, 1560), (x, 1440)]), (255, 120, 40), w=7); cv.drawRect(skia.Rect(x - 24, 1490, x + 24, 1506), fillp(WHITE))
    SNB(cv, t)


def kitchen(cv, t):
    sky(cv, (255, 220, 70), (255, 220, 70), 0, 1560)
    for j in range(9):
        for i in range(8): cv.drawPath(rrect(-40 + i * 160, 20 + j * 160, 100 + i * 160, 160 + j * 160, 10), fillp((255, 200, 40)))
    ground(cv, 1560, (220, 40, 60), (170, 30, 50))
    draw(cv, rrect(-100, 1380, 1200, 1460, 10), (240, 240, 250), w=10); draw(cv, rrect(-100, 1460, 1200, 2200, 6), (60, 160, 220), w=10)
    for x in (100, 500, 900): draw(cv, rrect(x - 160, 1520, x + 160, 1900, 12), (90, 190, 240), w=8); cv.drawCircle(x + 120, 1700, 14, fillp(INK))


def wall_clock(cv, t):
    """Big wall clock; the cat drags the minute hand at JUMP."""
    draw(cv, ell(0, 0, 230, 230), WHITE, w=14); draw(cv, ell(0, 0, 200, 200), (250, 250, 255), w=0)
    for i in range(12):
        a = i * math.pi / 6; cv.drawPath(poly([(170 * math.cos(a), 170 * math.sin(a)), (195 * math.cos(a), 195 * math.sin(a))], close=False), strokep(INK, 10))
    k = smooth(min(1, max(0, (t - JUMP + .35) / .35)))
    am = -math.pi / 2 + (math.pi * 1.0) * (1 - k) + 2 * math.pi * k * 0 + (t * .05)
    ah = -math.pi / 2 + .5
    cv.drawPath(poly([(0, 0), (90 * math.cos(ah), 90 * math.sin(ah))], close=False), strokep(INK, 16))
    cv.drawPath(poly([(0, 0), (160 * math.cos(am), 160 * math.sin(am))], close=False), strokep(RED, 11)); cv.drawCircle(0, 0, 18, fillp(INK))


def s0():
    """Hook: Kenji throws the stick, the 'dog' (pigeon in ears) flaps off the other way, timer ticking."""
    k = Human(KENJI, 260, 1960, 1.0, seed=.4); k.z = 3; k.at(-1, pose="throw", expr="shout", talk=1.0).at(.5, pose="point", expr="intense", talk=.8).at(1.6, pose="panic", expr="shock", talk=1.0)
    k.look.k = [(0, (.9, -.6)), (1.0, (.9, 0)), (1.6, (-.2, -.6))]
    st = Prop(stick, 0, 0, z=5); st.x.k = [(-.3, 420), (1.0, 1250)]; st.y.k = [(-.3, 1150), (.4, 800), (1.0, 1500)]; st.rot.k = [(-.3, 0), (1.0, 720)]
    p = DogPigeon(640, 1500, .95, flip=True, seed=.2); p.z = 6; p.flap = [(-1, 9)]
    p.x.k = [(0, 720), (1.2, 600), (D[0], -150)]; p.y.k = [(0, 1020), (.8, 940), (1.6, 880), (D[0], 620)]; p.rot.k = [(i * .15, 8 if i % 2 else -8) for i in range(24)]
    c = Cat(820, 1660, .62, hat="santa", seed=.3); c.z = 4; c.at(-1, expr="stare"); c.look.k = [(0, (-.9, -.4)), (1.6, (-.9, -.9))]; c.tailspeed.k = [(0, 2.5)]
    t0 = tree(990, 1560, .8)
    return Scene(D[0], bg=[(.9, den)], actors=[t0, k, c, st, p, timer(0)], fg=[], vig=0, cam=Cam((480, 1230, 1.05), (480, 1225, 1.0), shake=(0, .4, 12)),
                 items=[dict(big("MAKE THIS PIGEON", 0, 330, 205), pop=False), dict(big("A DOG.", 0, 500, 270, YELLOW), pop=False),
                        cap("(Mom's home in 60 min.)", 1.0, 690, 70, bg=WHITE)])


def s1():
    """SIT: it sits. On him."""
    T = 1.3
    k = Human(KENJI, 330, 1990, 1.05, seed=.4); k.z = 3; k.at(-1, pose="point", expr="intense", talk=.8).at(T, pose="facepalm", expr="sad")
    k.look.k = [(0, (.9, .3)), (T - .5, (.4, -.9))]
    p = DogPigeon(780, 1990, .85, flip=True, seed=.2); p.z = 5; p.flap = [(.5, T + .1)]
    p.x.k = [(.5, 780), (T, 300)]; p.y.k = [(.5, 1990), (.9, 1000), (T, 1200), (T + .15, 1215)]
    p.at(T + .2, flip=False)
    c = Cat(110, 2010, .55, hat="santa", seed=.3); c.z = 4; c.at(-1, expr="smug").at(T, expr="happy"); c.look.k = [(0, (.9, -.6))]
    return Scene(D[1], bg=[(.75, yard)], actors=[k, c, p, pow_(T, 330, 1200, 1.0), timer(1)], fg=[SNF], vig=0, cam=Cam((480, 1220, 1.0), (490, 1235, 1.05), shake=(T, T + .3, 12)),
                 items=[big('TRICK 1: "SIT!"', 0, 385, 230, until=T), big("IT SAT.", T, 385, 270, YELLOW), cap("(on him.)", T + .55, 570, 82, bg=WHITE)])


def s2():
    """SPEAK: it coos. The cat barks to show off."""
    T, U = .9, 1.9
    p = DogPigeon(330, 2020, 1.7, seed=.2); p.z = 3; p.at(-1, expr="neutral"); p.rot.k = [(T, 0), (T + .1, -6), (T + .3, 4), (T + .5, 0)]
    c = Cat(1300, 2030, .95, flip=True, hat="santa", seed=.3); c.z = 4; c.at(-1, expr="smug").at(U, expr="happy")
    c.x.k = [(0, 1300), (U - .45, 1300), (U - .1, 800)]; c.walks = [(U - .45, U - .1)]; c.y.k = [(U, 2030), (U + .1, 1990), (U + .25, 2030)]
    return Scene(D[2], bg=[(.7, rays((40, 120, 255), (90, 160, 255), 480, 1250))], actors=[p, c, sparkle(U, 800, 1600), timer(2)], vig=0, cam=Cam((480, 1230, 1.0), (480, 1240, 1.06), shake=(U, U + .3, 14)),
                 items=[big('TRICK 2: "SPEAK!"', 0, 385, 215, until=U), big('"...coo."', T, 560, 170, YELLOW, until=U),
                        big('CAT: "WOOF."', U, 385, 240, YELLOW), cap("(just to show off.)", U + .5, 570, 72, bg=WHITE)])


def s3():
    """FETCH: 300 breads from the neighbours. Kenji is buried."""
    T = 1.2
    rn = random.Random(93); breads = [(rn.uniform(-40, 960), rn.uniform(0, 1.6), rn.uniform(.8, 1.4), rn.uniform(0, 360)) for _ in range(60)]
    def rain(cv, t):
        for x, d, s, a in breads:
            u = t - T - d * .9
            if u < 0: continue
            y = min(1960 - 30 * (x % 3), 600 + 2600 * u * u + 400 * u)
            cv.save(); cv.translate(x, y); cv.rotate(a + 200 * min(u, .4)); cv.scale(s, s); bread(cv, t); cv.restore()
    def pile(cv, t):
        k = max(0, min(1, (t - T - .3) / 1.6)); h = 520 * smooth(k)
        if h > 2:
            draw(cv, blob([(-40, 2100), (60, 2000 - h * .5), (300, 1990 - h), (520, 2000 - h * .9), (760, 1990 - h * .7), (1000, 2050 - h * .4), (1000, 2200), (-40, 2200)]), (206, 132, 66), w=9)
            rr = random.Random(4)
            for i in range(26):
                x = rr.uniform(0, 960); cv.save(); cv.translate(x, 2000 - h * (1 - abs(x - 360) / 900) + rr.uniform(0, 160)); cv.rotate(rr.uniform(0, 360)); bread(cv, t); cv.restore()
    k = Human(KENJI, 360, 1990, 1.05, seed=.4); k.z = 3; k.at(-1, pose="throw", expr="joy", talk=.7).at(.5, pose="cheer", expr="smile").at(T + .2, pose="panic", expr="shock", talk=1.6)
    k.look.k = [(0, (.9, -.6)), (T, (.2, -.9))]
    p = DogPigeon(780, 1700, .8, flip=True, seed=.2); p.z = 6; p.flap = [(-1, 9)]
    p.x.k = [(0, 780), (.6, 1300), (T - .2, 1300), (T + .4, 640)]; p.y.k = [(0, 1700), (.6, 900), (T + .4, 900), (D[3], 860)]
    ball = Prop(lambda cv, t: (draw(cv, ell(0, 0, 40, 40), (255, 70, 90), w=7), cv.drawPath(poly([(-38, -8), (38, 8)], close=False), strokep(WHITE, 8))), 0, 0, z=5)
    ball.x.k = [(-.2, 480), (.8, 1250)]; ball.y.k = [(-.2, 1250), (.3, 900), (.8, 1500)]
    c = Cat(820, 2010, .55, hat="santa", seed=.3); c.z = 8; c.at(-1, expr="stare").at(T + 1, expr="smug")
    return Scene(D[3], bg=[(.75, yard)], actors=[k, ball, c, p, Prop(rain, 0, 0, z=7), Prop(pile, 0, 0, z=7.5), timer(3)], fg=[SNF], vig=0, cam=Cam((480, 1230, 1.0), (480, 1250, 1.07), shake=(T + .4, T + 1.6, 8)),
                 items=[big('TRICK 3: "FETCH!"', 0, 385, 215, until=T), big("IT FETCHED 300 BREADS.", T, 385, 190, YELLOW), cap("(from the neighbors.)", T + .7, 570, 70, bg=WHITE)])


def s4():
    """The cat does not want a dog. It moves the clock."""
    clk = Prop(wall_clock, 560, 830, .95, z=2)
    c = Cat(760, 1400, .85, flip=True, hat="santa", seed=.3); c.z = 4; c.at(-1, expr="smug").at(JUMP, expr="happy")
    c.y.k = [(0, 1400), (JUMP - .5, 1400), (JUMP - .3, 1250), (JUMP, 1400)]; c.rot.k = [(JUMP - .5, 0), (JUMP - .3, -18), (JUMP, 0)]
    k = Human(KENJI, 200, 2120, .85, seed=.4); k.z = 6; k.hidden = [(-9, JUMP + .2)]; k.at(-1, pose="panic", expr="shock", talk=1.2)
    tm = timer(4); tm.s.k = [(0, 1.0), (JUMP, 1.0), (JUMP + .15, 1.3), (JUMP + .35, 1.0), (JUMP + .55, 1.3), (JUMP + .75, 1.0)]; tm.x.k = [(0, 560)]; tm.y.k = [(0, 1200)]
    return Scene(D[4], bg=[(.85, kitchen)], actors=[clk, c, k, tm, pow_(JUMP, 560, 1200, 1.0)], vig=0, cam=Cam((480, 1200, 1.04), (480, 1230, 1.0), shake=(JUMP, JUMP + .4, 16)),
                 items=[big("THE CAT", 0, 330, 220, until=JUMP), big("HAS A PLAN.", 0, 500, 220, YELLOW, until=JUMP), big('"00:01?!"', JUMP + .2, 500, 230, YELLOW)])


def s5():
    """Mom is home. The dog is gone. Kenji panics: '...woof.'"""
    T1, T2 = 1.35, 2.5
    m = Human(MOM, 1250, 2000, 1.0, flip=True, seed=.3); m.z = 3; m.x.k = [(0, 1250), (.8, 760)]; m.walks = [(0, .8)]
    m.at(-1, pose="hips", expr="smug", talk=1.0).at(T2, pose="pet", expr="joy", talk=.7); m.look.k = [(0, (-.8, 0))]
    k = Human(KENJI, 300, 1990, 1.0, seed=.4); k.z = 4; k.at(-1, pose="panic", expr="worried").at(T1, pose="beg", expr="intense", talk=.6).at(T2, pose="beg", expr="joy")
    k.look.k = [(0, (.9, 0))]; k.y.k = [(T1, 1990), (T1 + .2, 1900), (T1 + .4, 1990)]
    c = Cat(820, 1660, .6, hat="santa", seed=.3); c.z = 2; c.at(-1, expr="smug").at(T2, expr="shock")
    t0 = tree(990, 1560, .8)
    return Scene(D[5], bg=[(.9, den)], actors=[t0, c, m, k, timer(5, late="HOME"), sparkle(T2, 360, 1400, seed=6)], vig=0, cam=Cam((480, 1230, 1.0), (470, 1240, 1.06)),
                 items=[big('MOM: "WHERE\'S', 0, 330, 205, until=T1), big('THE DOG?"', 0, 500, 230, until=T1),
                        big('"...WOOF."', T1, 385, 270, YELLOW, until=T2), cap("(he panicked.)", T1 + .4, 570, 76, bg=WHITE, until=T2),
                        big('"GOOD BOY!"', T2, 385, 270, YELLOW)])


def s6():
    """Loop: the same den and framing as frame 1. Mom throws, Kenji (in dog ears) fetches; the pigeon has his spot."""
    k = DogKenji(KENJI, 260, 1960, 1.0, seed=.4); k.z = 3; k.at(-1, pose="panic", expr="joy", talk=1.0, walk=9).at(1.6, expr="shout", talk=1.0)
    k.x.k = [(0, 300), (D[6], 470)]; k.look.k = [(0, (.9, -.6))]
    st = Prop(stick, 0, 0, z=5); st.x.k = [(-.3, 420), (1.0, 1250)]; st.y.k = [(-.3, 1150), (.4, 800), (1.0, 1500)]; st.rot.k = [(-.3, 0), (1.0, 720)]
    m = Human(MOM, 80, 2010, .95, seed=.3); m.z = 4; m.at(-1, pose="throw", expr="joy", talk=.7).at(.6, pose="hips", expr="smug")
    p = DogPigeon(860, 1460, .7, flip=True, seed=.2); p.z = 2; p.at(-1, expr="neutral")
    c = Cat(1060, 1470, .5, flip=True, hat="santa", seed=.3); c.z = 2; c.at(-1, expr="stare"); c.look.k = [(0, (-.9, 0))]
    t0 = tree(990, 1560, .8)
    return Scene(D[6], bg=[(.9, den)], actors=[t0, p, c, k, m, st, timer(6, late="WOOF")], vig=0, cam=Cam((480, 1225, 1.0), (480, 1230, 1.05)),
                 items=[big("NOW HE'S THE DOG.", 0, 330, 205, YELLOW), cap("(the pigeon got his room.)", .7, 500, 64, bg=WHITE),
                        CS(["WHAT TRICK CAN", "YOUR PET DO?"], 1.6, 640, 86)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6()]


def woof(m, t, g=.7, f0=300):
    np = music.np; d = .28; tt = np.arange(int(d * music.SR)) / music.SR; u = tt / d
    f = f0 * (1.15 - .5 * u); ph = 2 * np.pi * np.cumsum(f) / music.SR
    s = np.sin(ph) * .5 + np.sin(2 * ph) * .35 + np.sin(3 * ph) * .2 + np.random.default_rng(3).standard_normal(len(tt)) * .12
    m._add(np.tanh(2.2 * s) * np.minimum(1, u * 20) * (1 - u) ** 1.5 * .45, t, g)


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("god_rest_ye", 0, s[1], style="tension", bpm=226)
    m.cue("jingle_bells", s[1], s[1] + 1.3, style="jolly", bpm=210); m.cue("jingle_bells", s[1] + 1.3, s[2], style="musicbox", bpm=150, minor=True)
    m.cue("we_wish_you", s[2], s[2] + 1.9, style="sneaky", bpm=170); m.cue("joy_to_the_world", s[2] + 1.9, s[3], style="triumph", bpm=210)
    m.cue("deck_the_halls", s[3], s[3] + 1.2, style="jolly", bpm=216); m.cue("carol_of_the_bells", s[3] + 1.2, s[4], style="tension", bpm=232)
    m.cue("silent_night", s[4], s[4] + JUMP, style="sneaky", bpm=140); m.cue("carol_of_the_bells", s[4] + JUMP, s[5], style="tension", bpm=250)
    m.cue("silent_night", s[5], s[5] + 2.5, style="musicbox", bpm=110, minor=True); m.cue("joy_to_the_world", s[5] + 2.5, s[6], style="triumph", bpm=214)
    m.cue("god_rest_ye", s[6], end, style="jolly", bpm=226)
    for t in np.arange(0, s[5], .5): m.sfx("pop", t, .15)
    m.sfx("whoosh", .02, .7); coo(m, .5, .6); m.sting(1.0, "question", .4)
    m.sfx("whoosh", s[1] + .5, .6); m.sfx("boom", s[1] + 1.3, .7); coo(m, s[1] + 1.4, .7); m.sting(s[1] + 1.9, "sad", .4)
    coo(m, s[2] + .9, .9, 330); woof(m, s[2] + 1.9, .9); woof(m, s[2] + 2.25, .7, 330); m.sting(s[2] + 2.4, "ding", .5)
    m.sfx("whoosh", s[3] + .05, .6); m.sting(s[3] + 1.2, "fanfare", .5)
    for i in range(10): m.sfx("pop", s[3] + 1.4 + i * .17, .4)
    m.sfx("slam", s[3] + 2.0, .6)
    m.sfx("scratch", s[4] + JUMP - .3, .7); m.sfx("boom", s[4] + JUMP, .8); meow(m, s[4] + JUMP + .3, .5)
    m.sfx("slam", s[5] + .1, .5); m.sting(s[5] + .9, "question", .5); woof(m, s[5] + 1.4, .8, 220); m.sting(s[5] + 2.5, "chime", .6)
    m.sfx("whoosh", s[6] + .05, .6); woof(m, s[6] + 1.0, .6, 240); coo(m, s[6] + 2.0, .5)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep93", scenes, score, check="--check" in sys.argv)
