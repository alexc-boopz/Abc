import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle

# Part 113: MIDNIGHT IS AT 9 NOW. FORMAT: Against the clock (a clock-time badge, 8:00 PM -> 9:01 PM -> 12:00 AM).
# Pays off Part 112's tease (Kenji's New Year's Eve party, Mom wants everyone asleep by 9). Mom's rule: bed by 9 on
# New Year's Eve. So Kenji moves every clock: midnight is at 9 now. 8:30 the ball drop is the pigeon wrapped in foil,
# lowered on a string (Mochi swats it). 8:50 the confetti cannon test fires Kenji into the Christmas tree.
# 8:59:57 countdown 3-2-1, HAPPY NEW YEAR! (at 9 PM). 9:01 everyone asleep, Mom proud, she switches off the light.
# Loop: the frame-1 framing at the REAL midnight: Mom in a party hat, partying alone with the pigeon. The rule was so
# she could have the party to herself. Mom wins. Prompt: what time do you sleep on New Year's Eve?

D = [3.0, 3.2, 3.3, 3.2, 3.4, 3.0, 3.8]
ST = list(np.cumsum([0] + D[:-1]))
SNF = Snow(24, seed=1131, near=True)
EMER, CORAL, GOLD, PINK = (28, 112, 92), (226, 112, 92), (255, 205, 60), (255, 120, 190)
FLY = 1700
CONF = [GOLD, PINK, (120, 230, 255), WHITE, (150, 255, 120)]


def den(dark=0):
    """Emerald living room with gold diagonal stripes, a coral floor, a 2027 banner, the tree, lights, snowy window."""
    def f(cv, t):
        room(cv, t, wall=EMER, floor=CORAL, y=FLY - 100, window=True, night=True)
        for i in range(-6, 14):
            cv.drawPath(poly([(i * 120, 0), (i * 120 + 40, 0), (i * 120 + 640, FLY - 100), (i * 120 + 600, FLY - 100)]), fillp(GOLD, 38))
        draw(cv, rrect(600, 300, 940, 720, 8), (150, 110, 80), w=8)
        cv.save(); cv.clipPath(rrect(625, 325, 915, 695, 4), doAntiAlias=True)
        sky(cv, (20, 24, 60), (60, 50, 110), 325, 695); stars(cv, t, 20, 9, 700)
        for k in range(14):
            yy = 325 + ((t * 60 + k * 53) % 380); cv.drawCircle(640 + (k * 71) % 270, yy, 5, fillp(WHITE, 220))
        cv.restore()
        cv.drawPath(poly([(770, 325), (770, 695)], close=False), strokep((150, 110, 80), 10))
        string_lights(cv, t, [(30, 170), (540, 250), (1050, 170)], sag=36, n_per=7, seed=13)
        for k, ch in enumerate("2027"):            # banner of flags
            x = 120 + k * 110; y = 290 + 18 * abs(k - 1.5)
            draw(cv, poly([(x - 45, y - 40), (x + 45, y - 40), (x, y + 50)]), CONF[k], w=5)
            text(cv, ch, x, y - 8, 48, INK)
        xmas_tree(cv, t, 130, FLY - 110, .7)
        if dark:
            cv.drawRect(skia.Rect(-600, -600, W + 600, H + 600), fillp((10, 10, 30), dark))
    return f


def wall_clock(mins):
    """mins(t) = minutes past noon shown; hands follow it."""
    def f(cv, t):
        m = mins(t)
        draw(cv, ell(0, 0, 150, 150), (250, 245, 230), w=10)
        cv.drawPath(ell(0, 0, 150, 150), strokep(GOLD, 14))
        for k in range(12):
            a = k * math.pi / 6
            cv.drawPath(poly([(118 * math.sin(a), -118 * math.cos(a)), (135 * math.sin(a), -135 * math.cos(a))], close=False), strokep(INK, 8))
        ah = (m / 60.0) * math.pi / 6; am = (m % 60) / 60.0 * 2 * math.pi
        cv.drawPath(poly([(0, 0), (70 * math.sin(ah), -70 * math.cos(ah))], close=False), strokep(INK, 16))
        cv.drawPath(poly([(0, 0), (110 * math.sin(am), -110 * math.cos(am))], close=False), strokep((220, 40, 60), 9))
        cv.drawPath(ell(0, 0, 14, 14), fillp(INK))
    return f


def badge(label_fn, x=760, y=1250):
    def f(cv, t):
        lab = label_fn(t)
        draw(cv, rrect(-210, -66, 210, 66, 26), (20, 14, 36), w=10)
        draw(cv, ell(-150, 0, 40, 40), GOLD, w=8); a = t * 9
        cv.drawPath(poly([(-150, 0), (-150 + 28 * math.cos(a), 28 * math.sin(a))], close=False), strokep(INK, 8))
        text(cv, lab, 40, 4, 78 if len(lab) <= 7 else 62, (255, 230, 80) if int(t * 4) % 2 else (255, 90, 90))
    return Prop(f, x, y, z=9)


def party_hat(col):
    def f(cv, t):
        draw(cv, poly([(-70, 0), (0, -190), (70, 0)]), col, w=6)
        for k in range(3):
            cv.drawPath(poly([(-60 + k * 20, -25 - k * 50), (60 - k * 20, -25 - k * 50)], close=False), strokep(WHITE, 8))
        draw(cv, ell(0, -195, 24, 24), GOLD, w=5)
    return f


def horn_in_hand(cv, hr, hl, t):
    cv.save(); cv.translate(hr[0], hr[1]); cv.rotate(-25)
    L = 120 + 90 * (0.5 + 0.5 * math.sin(t * 14))
    draw(cv, poly([(0, -14), (L, -26), (L, 26), (0, 14)]), PINK, w=5)
    cv.restore()


def confetti(t0=0.0, n=60, seed=5, dur=99, x0=0, x1=1080):
    rn = __import__("random").Random(seed)
    ps = [(rn.uniform(x0, x1), rn.uniform(0, 1), rn.uniform(120, 260), rn.choice(CONF), rn.uniform(0, 6)) for _ in range(n)]
    def f(cv, t):
        if t < t0 or t > t0 + dur:
            return
        for x, ph, v, c, r in ps:
            y = (-100 + ((t - t0) * v + ph * 2100)) % 2100 - 100
            xx = x + 30 * math.sin(t * 3 + r)
            cv.save(); cv.translate(xx, y); cv.rotate(math.degrees(t * 4 + r))
            cv.drawRect(skia.Rect(-12, -6, 12, 6), fillp(c)); cv.restore()
    return Prop(f, 0, 0, z=8)


def foil_pigeon(cv, t):
    """The 'ball': a pigeon wrapped in tinfoil, angry eyes, beak and tail poking out."""
    draw(cv, poly([(-120, 10), (-190, -20), (-180, 40)]), (118, 124, 142), w=6)
    draw(cv, ell(0, 0, 130, 130), (205, 210, 220), w=8)
    for k in range(10):
        a = k * 0.63 + 0.3
        cv.drawPath(poly([(30 * math.cos(a), 30 * math.sin(a)), (120 * math.cos(a + .2), 120 * math.sin(a + .2))], close=False), strokep((150, 155, 170), 4))
    gl = int(120 + 120 * (0.5 + 0.5 * math.sin(t * 8)))
    cv.drawCircle(-50, -60, 20, fillp(WHITE, gl))
    for sd in (-1, 1):
        cv.drawPath(ell(sd * 36 + 30, -20, 18, 20), fillp(WHITE)); cv.drawPath(ell(sd * 36 + 34, -16, 8, 9), fillp(INK))
        cv.drawPath(poly([(sd * 36 + 10, -50), (sd * 36 + 50, -40 + sd * 8)], close=False), strokep(INK, 7))
    draw(cv, poly([(70, 6), (130, 18), (70, 30)]), (240, 170, 60), w=5)


def cannon(cv, t):
    draw(cv, rrect(-60, -60, 300, 60, 30), (220, 50, 70), w=7)
    for k in range(4):
        cv.drawRect(skia.Rect(-20 + k * 80, -60, 10 + k * 80, 60), fillp(GOLD))
    draw(cv, ell(300, 0, 30, 66), (150, 30, 50), w=6)
    cv.save(); cv.translate(120, 0); cv.rotate(180); text(cv, "PARTY", 0, 10, 50, WHITE); cv.restore()


def zzz(x, y, t0=0):
    def f(cv, t):
        if t < t0: return
        for k in range(3):
            u = ((t - t0) * .6 + k / 3) % 1
            text(cv, "z", x + 40 * u + k * 10, y - 160 * u, 50 + 30 * k, WHITE)
    return Prop(f, 0, 0, z=8)


def hat_on(h, col):
    """A party hat that follows a static Human's head (feet at h.x, h.y, scale h.s)."""
    p = Prop(party_hat(col), 0, 0, 1.0, z=h.z + 1)
    p.x.k = [(0, h.x(0) + 10 * h.s(0))]; p.y.k = [(0, h.y(0) - 770 * h.s(0))]; p.s.k = [(0, h.s(0) * 1.15)]
    return p


def s0():
    """Hook: Mom slams her finger at the wall clock (8:00), Kenji mid-jump with a party horn, confetti everywhere."""
    m = Human(MOM, 840, FLY + 40, .6, flip=True, seed=.6); m.z = 4
    m.at(-1, pose="point", expr="angry", talk=1.4); m.look.k = [(0, (-.9, -.2))]
    k = Human(KENJI, 0, 0, .62, seed=.4); k.z = 5
    k.x.k = [(0, 300), (D[0], 340)]; k.y.k = [(0, FLY - 60), (.35, FLY + 30), (.7, FLY - 40), (1.05, FLY + 30), (D[0], FLY + 30)]
    k.at(-1, pose="cheer", expr="joy", prop=horn_in_hand).at(.9, pose="panic", expr="shock", prop=None)
    k.look.k = [(0, (.9, -.3))]
    c = Cat(560, FLY + 60, .42, hat="santa", seed=.3); c.z = 6; c.at(-1, expr="stare"); c.look.k = [(0, (.7, -.5))]
    clk = Prop(wall_clock(lambda t: 480), 560, 1130, .62, z=2)
    return Scene(D[0], bg=[(.9, den())], actors=[clk, m, k, c, confetti(0, 50, 1), badge(lambda t: "8:00 PM", x=540, y=1830)], fg=[SNF], vig=40,
                 cam=Cam((540, 1300, 1.05), (540, 1310, 1.1), shake=(0, .5, 6)),
                 items=[dict(big("BED BY 9.", 0, 330, 190), pop=False),
                        dict(big("ON NEW YEAR'S.", 0, 510, 160, YELLOW), pop=False),
                        cap("(mom's rule. he's 27.)", .9, 680, 62, bg=WHITE)])


def s1():
    """Close-up: Kenji smugly spins the clock hands. Midnight is at 9 now."""
    T = 1.1
    k = Human(KENJI, 300, FLY + 500, 1.0, seed=.4); k.z = 4
    k.at(-1, pose="point", expr="smug", talk=1.0).at(T + 1.0, pose="cheer", expr="joy")
    k.look.k = [(0, (.9, -.6))]
    spin = lambda t: 480 + (0 if t < T else min(1.0, (t - T) / 1.4) ** 1.3 * 180) + (0 if t < T or t > T + 1.4 else 40 * math.sin(t * 30))
    clk = Prop(wall_clock(spin), 760, 1050, 1.25, z=3); clk.rot.k = [(0, 0), (T, 0), (T + .15, 8), (T + .3, -6), (T + .5, 0)]
    return Scene(D[1], bg=[(1.0, rays((200, 40, 140), (255, 120, 200), 760, 1050))], actors=[clk, k, pow_(T, 760, 1050, .6)], vig=30,
                 cam=Cam((540, 1300, 1.0), (560, 1290, 1.05), shake=(T, T + .3, 8)),
                 items=[big("THEN MIDNIGHT", 0, 330, 160), big("IS AT 9.", 0, 500, 200, YELLOW),
                        cap("(he moved every clock.)", T + .5, 680, 62, bg=WHITE)])


def s2():
    """8:30. The ball drop: the pigeon in foil lowered on a string. Mochi swats it, it spins."""
    T = 1.5
    b = Prop(foil_pigeon, 600, 0, .8, z=5)
    b.y.k = [(0, 500), (T, 1180), (T + .2, 1210), (D[2], 1180)]
    b.rot.k = [(0, 0), (T, 0), (T + .2, 30), (T + .6, -20), (T + 1.0, 14), (D[2], 0)]
    stringp = Prop(lambda cv, t: cv.drawPath(poly([(600, -200), (600, b.y(t) - 100)], close=False), strokep(WHITE, 5)), 0, 0, z=4)
    k = Human(KENJI, 260, FLY + 40, .6, seed=.4); k.z = 4
    k.at(-1, pose="present", expr="joy", talk=1.0).at(T + .2, pose="shrug", expr="worried")
    k.look.k = [(0, (.8, -.8))]
    c = Cat(0, 0, .46, flip=True, hat="santa", seed=.3); c.z = 6
    c.x.k = [(0, 880), (T - .2, 880), (T, 720), (T + .3, 860)]; c.y.k = [(0, FLY + 60), (T - .2, FLY + 60), (T, FLY - 500), (T + .3, FLY + 60)]
    c.at(-1, expr="stare").at(T - .2, expr="shock").at(T + .4, expr="smug"); c.look.k = [(0, (-.5, -.9))]
    return Scene(D[2], bg=[(.9, den())], actors=[stringp, b, k, c, pow_(T, 640, 1200, .45), badge(lambda t: "8:30 PM", x=540, y=1830)], fg=[SNF], vig=40,
                 cam=Cam((560, 1250, 1.04), (560, 1200, 1.1), shake=(T, T + .3, 10)),
                 items=[big("THE BALL DROP:", 0, 330, 165), big("THE PIGEON.", .6, 500, 190, YELLOW),
                        cap("(in foil. he did not agree.)", T + .3, 680, 60, bg=WHITE)])


def s3():
    """8:50. Confetti cannon test: it fires Kenji across the room into the Christmas tree."""
    T = 1.1
    cn = Prop(cannon, 620, FLY - 20, 1.0, z=3); cn.rot.k = [(0, 180), (T, 180), (T + .1, 170), (T + .3, 180)]
    k = Human(KENJI, 0, 0, .58, seed=.4); k.z = 5
    k.x.k = [(0, 360), (T, 360), (T + .7, 140)]; k.y.k = [(0, FLY + 30), (T, FLY + 30), (T + .35, FLY - 520), (T + .7, FLY - 260)]
    k.rot.k = [(0, 0), (T, 0), (T + .7, -340)]
    k.at(-1, pose="hold", expr="smug").at(T, pose="panic", expr="shock")
    k.look.k = [(0, (.8, .2))]
    c = Cat(900, FLY + 60, .44, flip=True, hat="santa", seed=.3); c.z = 6; c.at(-1, expr="neutral").at(T + .2, expr="happy")
    c.look.k = [(0, (-.9, 0))]
    return Scene(D[3], bg=[(.9, den())], actors=[cn, k, c, confetti(T, 70, 7), pow_(T, 400, FLY - 150, .6), pow_(T + .7, 160, FLY - 300, .5),
                                                 badge(lambda t: "8:50 PM", x=540, y=1830)], fg=[SNF], vig=40,
                 cam=Cam((540, 1300, 1.04), (440, 1280, 1.1), shake=(T, T + .9, 14)),
                 items=[big("CONFETTI TEST.", 0, 330, 175, until=T + .5), big("TOO MUCH", T + .5, 330, 190, YELLOW),
                        big("CONFETTI.", T + .5, 500, 200, YELLOW), cap("(he lives in the tree now.)", T + 1.2, 680, 60, bg=WHITE)])


def s4():
    """8:59:57. Countdown 3-2-1, HAPPY NEW YEAR! Everyone cheers, confetti rains. It's 9 PM."""
    k = Human(KENJI, 300, FLY + 40, .58, seed=.4); k.z = 4
    k.at(-1, pose="point", expr="intense", talk=1.8).at(1.8, pose="cheer", expr="joy", prop=horn_in_hand)
    k.y.k = [(0, FLY + 40), (1.8, FLY + 40), (2.05, FLY - 60), (2.3, FLY + 40), (2.55, FLY - 40), (2.8, FLY + 40)]
    m = Human(MOM, 800, FLY + 40, .56, flip=True, seed=.6); m.z = 4
    m.at(-1, pose="hips", expr="smug").at(1.8, pose="wave", expr="smile")
    c = Cat(560, FLY + 70, .42, hat="santa", seed=.3); c.z = 6; c.at(-1, expr="stare").at(1.8, expr="happy")
    p = Pigeon(560, FLY - 250, .5, seed=.2); p.z = 7; p.flap = [(1.8, 99)]
    p.y.k = [(0, FLY - 250), (1.8, FLY - 250), (2.4, FLY - 700), (D[4], FLY - 760)]
    it = [big("3", 0, 420, 320, YELLOW, until=.6), big("2", .6, 420, 320, YELLOW, until=1.2), big("1", 1.2, 420, 320, YELLOW, until=1.8),
          big("HAPPY", 1.8, 330, 200, YELLOW), big("NEW YEAR!!", 1.8, 520, 190), cap("(it's 9 pm.)", 2.3, 690, 64, bg=WHITE)]
    return Scene(D[4], bg=[(.9, den())], actors=[k, m, c, p, confetti(1.8, 90, 3), sparkle(1.8, 540, 900, seed=8),
                                                 badge(lambda t: "8:59 PM" if t < 1.8 else "12:00 AM", x=540, y=1830)], fg=[SNF], vig=40,
                 cam=Cam((540, 1300, 1.12), (540, 1300, 1.02), shake=(1.8, 2.3, 10)),
                 items=it)


def s5():
    """9:01. Everyone asleep on the couch-floor; Mom proudly tiptoes to the switch and the lights go off."""
    k = Human(KENJI, 360, FLY + 10, .6, seed=.4); k.z = 4; k.rot.k = [(0, 86)]; k.at(-1, pose="idle", expr="sleep")
    c = Cat(560, FLY - 80, .38, hat="santa", seed=.3, flip=True); c.z = 6; c.at(-1, expr="sleep")
    m = Human(MOM, 0, 0, .56, flip=True, seed=.6); m.z = 5
    m.x.k = [(0, 760), (1.6, 960)]; m.y.k = [(0, FLY + 40)]
    m.at(-1, pose="hips", expr="smug").at(.2, walk=1.4, expr="joy").at(1.7, pose="point", expr="smug")
    dark = Prop(lambda cv, t: cv.drawRect(skia.Rect(-600, -600, W + 600, H + 600), fillp((10, 10, 30), 0 if t < 2.0 else 150)), 0, 0, z=7)
    return Scene(D[5], bg=[(.9, den())], actors=[k, c, m, zzz(520, 1300, .2), dark, badge(lambda t: "9:01 PM", x=540, y=1830)], fg=[SNF], vig=40,
                 cam=Cam((560, 1300, 1.06), (600, 1310, 1.1)),
                 items=[big("ASLEEP BY 9:01.", 0, 330, 170), cap("(mom was so proud.)", .9, 520, 64, bg=WHITE)])


def s6():
    """Loop: the frame-1 framing at the REAL midnight. Mom in a party hat dances with the pigeon, alone."""
    m = Human(MOM, 840, FLY + 40, .6, flip=True, seed=.6); m.z = 4
    m.at(-1, pose="cheer", expr="joy", prop=horn_in_hand)
    m.y.k = [(j * .3, FLY + 40 - (60 if j % 2 else 0)) for j in range(14)]
    p = Pigeon(360, FLY + 20, .62, seed=.2); p.z = 5; p.flap = [(-1, 99)]
    p.y.k = [(j * .25, FLY + 20 - (90 if j % 2 else 0)) for j in range(16)]
    hat = Prop(party_hat(PINK), 0, 0, .7, z=6)
    hat.x.k = [(0, 850)]; hat.y.k = [(j * .3, FLY + 40 - 420 - (60 if j % 2 else 0)) for j in range(14)]
    zk = zzz(220, 1280, 0)
    clk = Prop(wall_clock(lambda t: 720), 560, 1130, .62, z=2)
    return Scene(D[6], bg=[(.9, den())], actors=[clk, m, hat, p, confetti(0, 60, 11), badge(lambda t: "12:00 AM", x=540, y=1830)], fg=[SNF], vig=40,
                 cam=Cam((540, 1310, 1.1), (540, 1300, 1.05)),
                 items=[big("REAL MIDNIGHT:", 0, 330, 170), big("MOM PARTIES ALONE.", .3, 500, 130, YELLOW),
                        dict(CS(["(the rule was", "for HER party.)"], .9, 660, 58, bg=WHITE), until=2.2),
                        CS(["WHAT TIME DO YOU", "SLEEP ON NYE?"], 2.2, 680, 64)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("god_rest_ye", 0, s[1], style="tension", bpm=238)
    m.cue("we_wish_you", s[1], s[2], style="sneaky", bpm=214)
    m.cue("carol_of_the_bells", s[2], s[3], style="tension", bpm=240)
    m.cue("deck_the_halls", s[3], s[4], style="jolly", bpm=236, minor=True)
    m.cue("jingle_bells", s[4], s[4] + 1.8, style="tension", bpm=180); m.cue("joy_to_the_world", s[4] + 1.8, s[5], style="triumph", bpm=200)
    m.cue("silent_night", s[5], s[6], style="musicbox", bpm=92)
    m.cue("we_wish_you", s[6], end, style="triumph", bpm=226)
    m.sfx("boom", .05, .45); m.sting(.9, "sad", .35)
    m.sfx("whoosh", s[1] + 1.1, .4); m.sting(s[1] + 1.2, "ding", .5); m.sting(s[1] + 1.8, "fanfare", .3)
    coo(m, s[2] + .8, .5); meow(m, s[2] + 1.4, .45); m.sfx("pop", s[2] + 1.5, .35); m.sting(s[2] + 1.9, "question", .3)
    m.sfx("boom", s[3] + 1.1, .6); m.sfx("whoosh", s[3] + 1.15, .4); m.sfx("thud", s[3] + 1.8, .45); meow(m, s[3] + 2.1, .35)
    for i in range(3): m.sting(s[4] + i * .6, "chime", .4)
    m.sting(s[4] + 1.8, "fanfare", .5); m.sfx("boom", s[4] + 1.8, .4); coo(m, s[4] + 2.2, .4)
    m.sting(s[5] + .9, "chime", .35); m.sfx("pop", s[5] + 2.0, .4)
    coo(m, s[6] + .5, .4); m.sting(s[6] + .4, "fanfare", .4); m.sting(s[6] + 2.2, "question", .35)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep113", scenes, score, check="--check" in sys.argv)
