import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle
from ep100 import bread, GOLD
from ep101 import KingPigeon
from ep55 import cookie
from ep40 import coal

# Part 102: COOKIES FOR SANTA ARE ILLEGAL. FORMAT: Classic (scheme, PLAN badges, fail, twist). Pays off Part 101's
# tease: on Christmas Eve Kenji tries to smuggle cookies for Santa past King Pigeon's LAW 2 (COOKIES TOO).
# PLAN 1: hide them in a stocking (the pigeon checks the stocking first). PLAN 2: a bread decoy (the pigeon ignores
# it: bread is SO last law). PLAN 3: Mom carries them (nobody stops Mom; she eats 11 as "tax"). The last cookie: Mochi
# swipes it off the table, it rolls into the fireplace, a Santa sleeve takes it and drops a gift FOR: MOCHI, then a
# coal lump for Kenji. Loop: the frame-1 cranberry living room, Kenji tiptoes again with a giant stack for next year.
# Ending: Mochi accidentally wins.

D = [2.8, 3.0, 2.9, 3.1, 2.9, 3.6, 3.3]
ST = list(np.cumsum([0] + D[:-1]))
SNB = Snow(40, seed=1021)
CRAN, CRAN2, NAVY, NAVY2 = (150, 30, 60), (175, 45, 75), (30, 40, 95), (20, 28, 70)
BRICK, BRICK2, CREAM = (210, 120, 70), (170, 85, 50), (255, 240, 210)
SANTA = (220, 30, 40)
FX, FY = 560, 1560        # fireplace centre x, floor y
POSES["throw"] = ((300, -700), (120, -330))


def badge(lab, x=330, y=1150):
    def f(cv, t):
        a = 4 * math.sin(t * 5)
        cv.save(); cv.rotate(a)
        draw(cv, rrect(-180, -66, 180, 66, 30), (255, 220, 60), w=10)
        text(cv, lab, 0, 30, 84, INK)
        cv.restore()
    return Prop(f, x, y, z=9)


def plate(n=6, big_stack=False):
    def f(cv, t):
        draw(cv, ell(0, 0, 150, 40), WHITE, w=7)
        if big_stack:
            for i in range(12):
                cookie(cv, 230 + 8 * math.sin(i * 1.7 + t * 6), -30 - i * 40, 62)
            return
        pos = [(-70, -20), (0, -30), (70, -20), (-35, -70), (35, -70), (0, -110)]
        for x, y in pos[:n]: cookie(cv, x, y, 44)
    return f


def plate_in_hands(n=6, big_stack=False):
    pf = plate(n, big_stack)
    def f(cv, hr, hl, t):
        cv.save(); cv.translate((hr[0] + hl[0]) / 2, (hr[1] + hl[1]) / 2 - 10); cv.scale(.9, .9); pf(cv, t); cv.restore()
    return f


def stocking(cv, t, sx=0, sy=0, col=(40, 150, 80), lab="KENJI", sc=1.0, wob=0):
    cv.save(); cv.translate(sx, sy); cv.rotate(wob); cv.scale(sc, sc)
    draw(cv, poly([(-40, 0), (40, 0), (40, 150), (100, 190), (85, 240), (-20, 215), (-40, 170)]), col, w=6)
    draw(cv, rrect(-50, -10, 50, 36, 10), WHITE, w=5)
    text(cv, lab, 0, 28, 30, INK)
    cv.restore()


def fireplace(cv, t, x=FX, y=FY, fire=True):
    x0, x1 = x - 260, x + 260
    draw(cv, rrect(x0, y - 560, x1, y, 6), BRICK, w=8)
    for r in range(8):
        for c in range(6):
            off = 45 if r % 2 else 0
            cv.drawPath(rrect(x0 + c * 90 + off - 40, y - 550 + r * 66, x0 + c * 90 + off + 40, y - 494 + r * 66, 4), strokep(BRICK2, 4))
    draw(cv, rrect(x0 + 90, y - 330, x1 - 90, y, 60), (30, 16, 20), w=7)
    if fire:
        fl = 1 + .15 * math.sin(t * 13) + .1 * math.sin(t * 7.3)
        glow(cv, x, y - 80, 220 * fl, (255, 140, 40), 160)
        for i, (c, h) in enumerate([((255, 120, 40), 160), ((255, 210, 70), 100)]):
            draw(cv, blob([(x - 80 + i * 25, y - 10), (x, y - 10 - h * fl), (x + 80 - i * 25, y - 10)]), c, w=0 if i else 4)
    draw(cv, rrect(x0 - 50, y - 600, x1 + 50, y - 550, 10), (120, 70, 40), w=7)
    string_lights(cv, t, [(x0 - 40, y - 600), (x, y - 560), (x1 + 40, y - 600)], sag=30, n_per=5, seed=7)


def living(stock=True):
    def f(cv, t):
        """Cranberry striped living room, navy floor, snowy window, tree, brick fireplace."""
        sky(cv, CRAN, shade(CRAN, .85), 0, FY)
        for i in range(0, W + 200, 120):
            cv.drawRect(skia.Rect(i, 0, i + 46, FY), fillp(CRAN2))
            for j in range(0, FY, 160): cv.drawCircle(i + 23, j + 40, 9, fillp(GOLD, 160))
        draw(cv, rrect(60, 420, 360, 820, 16), CREAM, w=10)
        cv.save(); cv.clipPath(rrect(84, 444, 336, 796, 6), doAntiAlias=True)
        sky(cv, (20, 25, 70), (80, 60, 140), 440, 800); moon(cv, 280, 520, 40)
        r = random.Random(4)
        for i in range(12): cv.drawCircle(r.uniform(90, 330) + 8 * math.sin(t * 2 + i), 440 + (r.uniform(0, 360) + t * r.uniform(50, 110)) % 360, r.uniform(4, 8), fillp(WHITE))
        cv.restore(); cv.drawPath(poly([(210, 444), (210, 796)], close=False), strokep(CREAM, 10))
        ground(cv, FY, NAVY, NAVY2)
        for k in range(12): cv.drawPath(poly([(k * 110 - 60, FY), (k * 160 - 400, H + 100)], close=False), strokep(shade(NAVY, .8), 4))
        cv.drawRect(skia.Rect(-600, FY - 20, W + 600, FY + 6), fillp(shade(CRAN, .55)))
        fireplace(cv, t)
        if stock:
            stocking(cv, t, FX - 150, FY - 545, (40, 150, 80), "KENJI", wob=3 * math.sin(t * 2))
            stocking(cv, t, FX + 120, FY - 545, (60, 110, 210), "MOCHI", .8, wob=3 * math.sin(t * 2 + 1))
        xmas_tree(cv, t, 1000, FY + 40, 1.05)
    return f


def gift_box(lab="FOR: MOCHI"):
    def f(cv, t):
        draw(cv, rrect(-130, -200, 130, 0, 10), (60, 200, 140), w=8)
        cv.drawRect(skia.Rect(-20, -200, 20, 0), fillp(GOLD))
        for sd in (-1, 1): draw(cv, ell(sd * 50, -225, 55, 32), GOLD, w=6)
        draw(cv, rrect(-120, -120, 120, -70, 10), WHITE, w=4); text(cv, lab, 0, -82, 38, INK)
    return f


def sleeve(cv, t):
    """Santa's red sleeve with a white cuff and a black glove, reaching down from above (origin = glove)."""
    draw(cv, rrect(-55, -700, 55, -90, 40), SANTA, w=8)
    draw(cv, rrect(-70, -130, 70, -60, 30), WHITE, w=7)
    draw(cv, ell(0, -10, 62, 58), (30, 30, 34), w=7)
    draw(cv, ell(-55, -30, 22, 32), (30, 30, 34), w=6)


def s0():
    """Hook: Kenji tiptoes with a plate of cookies, King Pigeon swoops in, Mochi stares."""
    k = Human(KENJI, 340, 1990, 1.0, seed=.4); k.z = 4
    k.at(-1, pose="hold", expr="worried", prop=plate_in_hands(), walk=9).at(1.5, expr="shock", talk=.7)
    k.x.k = [(0, 250), (D[0], 360)]; k.look.k = [(0, (.9, -.6))]
    p = KingPigeon(800, 1100, .85, flip=True, seed=.2); p.z = 6; p.flap = [(-1, 9)]
    p.x.k = [(0, 1250), (1.3, 760), (D[0], 700)]; p.y.k = [(0, 900), (1.3, 1250), (2.0, 1190), (D[0], 1240)]
    p.at(1.4, talk=.6)
    c = Cat(900, 1680, .5, flip=True, hat="santa", seed=.3); c.z = 3; c.at(-1, expr="stare"); c.look.k = [(0, (-.9, -.3))]
    return Scene(D[0], bg=[(.9, living())], actors=[c, k, p], fg=[], vig=0,
                 cam=Cam((480, 1230, 1.05), (480, 1225, 1.0), shake=(1.3, 1.6, 8)),
                 items=[dict(big("COOKIES FOR SANTA", 0, 330, 170), pop=False), dict(big("ARE ILLEGAL.", 0, 500, 220, YELLOW), pop=False),
                        cap("(the pigeon is king now.)", .9, 690, 64, bg=WHITE)])


def s1():
    """PLAN 1: hide them in the stocking. The pigeon dives in head first, cookies fly out."""
    T = 1.2
    k = Human(KENJI, 220, 2000, .95, seed=.4); k.z = 4
    k.at(-1, pose="point", expr="smug", talk=.8).at(T + .3, pose="panic", expr="shock", talk=.6)
    k.look.k = [(0, (.9, -.6))]
    p = KingPigeon(0, 0, .6, flip=True, seed=.2); p.z = 6; p.flap = [(-1, T)]
    p.x.k = [(0, 1250), (T, 430), (99, 430)]; p.y.k = [(0, 700), (T, 1000), (99, 1000)]
    p.rot.k = [(T, 0), (T + .2, -60), (T + .5, -50)]
    acts = [k, p]
    rn = random.Random(3)
    for i in range(5):
        ck = Prop(lambda cv, t: cookie(cv, 0, 0, 44), 0, 0, 1.0, z=7)
        ex, ey = rn.uniform(150, 900), rn.uniform(700, 1100)
        ck.x.k = [(0, 410), (T + .2, 410), (T + .9, ex)]; ck.y.k = [(0, -200), (T + .2, 1040), (T + .9, ey), (T + 1.6, 1700)]
        ck.rot.k = [(T, 0), (T + 1.6, rn.uniform(-300, 300))]
        acts.append(ck)
    acts.append(pow_(T + .2, 430, 1100, .6))
    return Scene(D[1], bg=[(.9, living())], actors=acts, vig=0,
                 cam=Cam((480, 1230, 1.0), (480, 1240, 1.05), shake=(T + .2, T + .5, 10)),
                 items=[big("PLAN 1:", 0, 330, 200), big("THE STOCKING.", 0, 500, 200, YELLOW),
                        cap("(he checked it first.)", T + .5, 690, 70, bg=WHITE)])


def s2():
    """PLAN 2: a bread decoy. The pigeon ignores it."""
    T = 1.0
    k = Human(KENJI, 300, 2380, 1.3, seed=.4); k.z = 4
    k.at(-1, pose="throw", expr="intense").at(T, pose="cheer", expr="smug").at(T + .8, pose="facepalm", expr="sad")
    br = Prop(bread, 0, 0, .9, z=5); br.x.k = [(0, 420), (T, 420), (T + .8, -300)]; br.y.k = [(0, 1150), (T, 1150), (T + .4, 800), (T + .8, 900)]
    br.rot.k = [(T, 0), (T + .8, -360)]
    p = KingPigeon(780, 1650, .75, flip=True, seed=.2); p.z = 3; p.at(-1, expr="smug")
    p.at(T + .3, talk=.5)
    return Scene(D[2], bg=[(1.0, rays((140, 200, 40), (190, 235, 90), 480, 1250))], actors=[br, p, k], vig=20,
                 cam=Cam((480, 1250, 1.04), (480, 1240, 1.0)),
                 items=[big("PLAN 2:", 0, 330, 200), big("A DECOY.", 0, 500, 220, YELLOW, until=T + .7),
                        big("IT DIDN'T LOOK.", T + .7, 500, 180, YELLOW), cap("(bread is SO last law.)", T + 1.0, 690, 64, bg=WHITE)])


def s3():
    """PLAN 3: Mom carries the plate. The pigeon bows. Mom eats them: tax."""
    T = 1.4
    m = Human(MOM, 360, 2000, 1.0, seed=.6); m.z = 4
    m.at(-1, pose="hold", expr="smile", prop=plate_in_hands(6), walk=T).at(T, pose="hold", expr="joy", prop=plate_in_hands(1), talk=1.2)
    m.x.k = [(0, 220), (T, 380)]; m.look.k = [(0, (.9, -.3))]
    p = KingPigeon(840, 1700, .7, flip=True, seed=.2); p.z = 3
    p.rot.k = [(0, 0), (.6, 0), (.9, -25), (1.6, -25), (1.9, 0)]
    return Scene(D[3], bg=[(.9, living())], actors=[p, m], vig=0,
                 cam=Cam((480, 1240, 1.0), (480, 1250, 1.05)),
                 items=[big("PLAN 3: MOM.", 0, 330, 200), big("NOBODY STOPS MOM.", .6, 500, 150, YELLOW, until=T),
                        big("SHE ATE 5.", T, 500, 220, YELLOW), cap('("tax, honey.")', T + .5, 690, 72, bg=WHITE)])


def s4():
    """1 cookie left: Kenji sets it down, Mochi swipes it off the table, it rolls into the fireplace."""
    T = 1.3
    tb = Prop(lambda cv, t: (draw(cv, rrect(-200, -30, 200, 10, 10), (120, 70, 40), w=8),
                             draw(cv, rrect(-170, 10, -140, 360, 6), (100, 55, 30), w=6), draw(cv, rrect(140, 10, 170, 360, 6), (100, 55, 30), w=6)), 560, 1360, 1.0, z=2)
    pl = Prop(lambda cv, t: draw(cv, ell(0, 0, 110, 28), WHITE, w=6), 470, 1325, 1.0, z=3)
    ck = Prop(lambda cv, t: cookie(cv, 0, 0, 50), 0, 0, 1.0, z=5)
    ck.x.k = [(0, 470), (T, 470), (T + .5, 860), (T + 1.4, 1250)]; ck.y.k = [(0, 1280), (T, 1280), (T + .25, 1220), (T + .5, 1700), (T + 1.4, 1720)]
    ck.rot.k = [(T, 0), (T + 1.4, 720)]
    k = Human(KENJI, 170, 2000, .95, seed=.4); k.z = 4
    k.at(-1, pose="present", expr="joy", talk=.8).at(T + .2, pose="panic", expr="shock", talk=.7)
    k.look.k = [(0, (.9, 0)), (T + .3, (.9, .6))]
    c = Cat(700, 1340, .55, flip=True, hat="santa", seed=.3); c.z = 4; c.at(-1, expr="stare").at(T, expr="smug")
    c.rot.k = [(0, 0), (T - .2, 0), (T, 14), (T + .3, -6), (T + .5, 0)]
    return Scene(D[4], bg=[(1.0, rays((255, 90, 170), (255, 150, 210), 480, 1250))], actors=[tb, pl, ck, k, c, pow_(T, 520, 1250, .5)], vig=20,
                 cam=Cam((480, 1240, 1.0), (480, 1250, 1.06), shake=(T, T + .25, 8)),
                 items=[big("1 COOKIE LEFT.", 0, 330, 190), big("*SWIPE.*", T, 500, 230, YELLOW),
                        cap("(it rolled into the fire.)", T + .6, 690, 64, bg=WHITE)])


def s5():
    """Santa's sleeve comes down the chimney, takes the cookie, leaves a gift FOR: MOCHI, then coal bonks Kenji."""
    T, T2 = 1.0, 2.2
    sl = Prop(sleeve, 0, 0, 1.0, z=5); sl.x.k = [(0, FX)]; sl.y.k = [(0, 800), (T - .4, 800), (T, 1450), (T + .7, 1450), (T + 1.0, 800)]
    ck = Prop(lambda cv, t: cookie(cv, 0, 0, 44), 0, 0, 1.0, z=6)
    ck.x.k = [(0, FX + 40)]; ck.y.k = [(0, 1510), (T + .7, 1510), (T + 1.0, 860)]
    gb = Prop(gift_box(), 0, 0, .9, z=7); gb.x.k = [(0, FX), (T + 1.0, FX), (T + 1.4, 760)]; gb.y.k = [(0, -400), (T + 1.0, 1100), (T + 1.4, FY + 60)]
    cl = Prop(lambda cv, t: coal(cv, 0, 0, 1.2), 0, 0, 1.0, z=8); cl.x.k = [(0, FX), (T2, FX), (T2 + .4, 290)]; cl.y.k = [(0, -300), (T2, 1000), (T2 + .25, 950), (T2 + .4, 1320), (T2 + 1.0, 1700)]
    cl.rot.k = [(T2, 0), (T2 + 1, 400)]
    k = Human(KENJI, 270, 2000, .9, seed=.4); k.z = 4
    k.at(-1, pose="beg", expr="worried").at(T + .4, pose="cheer", expr="joy").at(T2 + .4, pose="facepalm", expr="sad")
    k.look.k = [(0, (.9, -.4))]
    c = Cat(860, 1700, .5, flip=True, hat="santa", seed=.3); c.z = 3; c.at(-1, expr="neutral").at(T + 1.5, expr="happy")
    return Scene(D[5], bg=[(.9, living(stock=False))], actors=[sl, ck, gb, c, k, cl, sparkle(T + 1.4, 760, 1500, seed=6), pow_(T2 + .4, 290, 1320, .5)], vig=0,
                 cam=Cam((500, 1240, 1.0), (500, 1250, 1.05), shake=(T2 + .4, T2 + .7, 10)),
                 items=[big("SANTA GOT", 0, 330, 200, until=T2), big("1 COOKIE.", 0, 500, 230, YELLOW, until=T2),
                        big("THE CAT GOT", T2, 330, 200), big("THE GIFT.", T2, 500, 230, YELLOW), cap("(Kenji got coal.)", T2 + .5, 690, 70, bg=WHITE)])


def s6():
    """Loop: the frame-1 living room, Kenji tiptoes again with a giant stack for next year; Mochi in his gift box."""
    k = Human(KENJI, 340, 1990, 1.0, seed=.4); k.z = 4
    k.at(-1, pose="hold", expr="intense", prop=plate_in_hands(big_stack=True), walk=9)
    k.x.k = [(0, 370), (D[6], 250)]; k.look.k = [(0, (.9, -.6))]
    gb = Prop(gift_box("MINE."), 990, 1720, .85, z=2)
    c = Cat(1000, 1600, .45, flip=True, hat="santa", seed=.3); c.z = 3; c.at(-1, expr="smug"); c.look.k = [(0, (-.9, -.3))]
    p = KingPigeon(800, 1100, .85, flip=True, seed=.2); p.z = 6; p.flap = [(-1, 9)]
    p.x.k = [(0, 1300), (D[6], 860)]; p.y.k = [(0, 900), (D[6], 1150)]
    return Scene(D[6], bg=[(.9, living())], actors=[gb, c, k, p], vig=0,
                 cam=Cam((480, 1225, 1.0), (480, 1230, 1.05)),
                 items=[big("NEXT YEAR:", 0, 330, 210), big("200 COOKIES.", 0, 500, 210, YELLOW),
                        CS(["WHAT DO YOU", "LEAVE FOR SANTA?"], 1.3, 690, 70)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("god_rest_ye", 0, s[1], style="sneaky", bpm=208, minor=True)
    m.cue("jingle_bells", s[1], s[1] + 1.4, style="sneaky", bpm=190); m.cue("jingle_bells", s[1] + 1.4, s[2], style="tension", bpm=240)
    m.cue("deck_the_halls", s[2], s[2] + 1.6, style="jolly", bpm=220); m.cue("deck_the_halls", s[2] + 1.6, s[3], style="musicbox", bpm=110, minor=True)
    m.cue("we_wish_you", s[3], s[4], style="jolly", bpm=200)
    m.cue("silent_night", s[4], s[4] + 1.3, style="musicbox", bpm=120); m.cue("carol_of_the_bells", s[4] + 1.3, s[5], style="tension", bpm=246)
    m.cue("joy_to_the_world", s[5], s[5] + 2.2, style="triumph", bpm=210); m.cue("silent_night", s[5] + 2.2, s[6], style="musicbox", bpm=100, minor=True)
    m.cue("god_rest_ye", s[6], end, style="sneaky", bpm=208, minor=True)
    m.sfx("whoosh", 1.0, .6); coo(m, 1.5, .6)
    m.sfx("whoosh", s[1] + .9, .6); m.sfx("boom", s[1] + 1.4, .6); coo(m, s[1] + 1.6, .6, 300)
    for i in range(5): m.sfx("pop", s[1] + 1.5 + i * .12, .3)
    m.sfx("whoosh", s[2] + 1.0, .6); m.sting(s[2] + 1.7, "sad", .45); coo(m, s[2] + 2.0, .5, 280)
    m.sting(s[3] + .6, "chime", .4)
    for i in range(5): m.sfx("pop", s[3] + 1.5 + i * .18, .35)
    m.sting(s[4] + .4, "ding", .4); m.sfx("whoosh", s[4] + 1.3, .6); meow(m, s[4] + 1.5, .5); m.sting(s[4] + 2.0, "question", .4)
    m.sfx("whoosh", s[5] + .6, .5); m.sting(s[5] + 1.1, "chime", .5); m.sting(s[5] + 2.4, "fanfare", .5)
    m.sfx("boom", s[5] + 2.6, .7); m.sting(s[5] + 2.9, "sad", .45); meow(m, s[5] + 3.1, .4)
    coo(m, s[6] + 1.0, .5)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep102", scenes, score, check="--check" in sys.argv)
