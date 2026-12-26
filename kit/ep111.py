import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle
from ep84 import jig
from ep104 import puppy_draw
from ep109 import loaf, UNI, tie
from ep110 import steam

# Part 111: THE INSPECTOR IS HIS MOM. FORMAT: You decide. Pays off Part 110's tease (the pigeon's bakery gets a health
# inspector: Mom). Boxing Day surprise inspection at PIGEON'S: RULE 1, NO ANIMALS; the bakery has three (the boss is a
# pigeon, the oven is the cat, the dog just likes bread). Kenji: QUICK, BE BREAD! The cat curls into a loaf on the shelf
# (cats are 90% loaf). Mom picks up the warm "loaf": it purrs. Then she tastes a cat-warmed roll: delicious (she ate 12).
# Loop: frame-1 counter framing, Mom's stamp raised over the counter, frozen: PASS or SHUT IT DOWN? Ending: cliffhanger,
# viewers vote (A: pass, B: shut it down).

D = [2.9, 3.0, 3.2, 3.2, 3.1, 3.0, 3.8]
SNF = Snow(22, seed=1111, near=True)
BUTTER, CHERRY, DCHERRY, TEAL, MINT, CRUST = (255, 226, 130), (200, 40, 60), (150, 25, 45), (20, 140, 150), (150, 235, 200), (205, 130, 55)
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
FLY = 1760
TOP = FLY - 230
INSP = dict(MOM, top=(70, 110, 200), top_sh=(45, 80, 160))


def shop(cv, t):
    """Butter-yellow bakery, red gingham band, cherry floor, wood shelves of bread, teal PIGEON'S banner, lights, tree."""
    room(cv, t, wall=BUTTER, floor=DCHERRY, y=FLY - 140, window=True, night=False)
    for i in range(14):
        for j in range(4):
            if (i + j) % 2: cv.drawRect(skia.Rect(i * 80, FLY - 460 + j * 80, i * 80 + 80, FLY - 380 + j * 80), fillp(CHERRY, 130))
    draw(cv, rrect(90, 190, 720, 320, 60), TEAL, w=8)
    text(cv, "PIGEON'S", 405, 258, 100, WHITE, stroke=6)
    for row in range(2):
        y = 560 + row * 220
        draw(cv, rrect(40, y, 600, y + 24, 6), (150, 95, 55), w=5)
        for j in range(4): loaf(cv, 110 + j * 140, y - 36, 1.0)
    string_lights(cv, t, [(-30, 120), (540, 180), (1110, 120)], sag=34, n_per=7, seed=111)
    xmas_tree(cv, t, 990, FLY - 140, .55)


def counter(cv, t):
    draw(cv, rrect(-420, -230, 420, 0, 10), TEAL, w=8)
    draw(cv, rrect(-450, -260, 450, -220, 10), (250, 245, 235), w=7)
    for i in range(-3, 4): draw(cv, ell(i * 110, -120, 24, 24), MINT, w=0, a=220)


def clipboard(cv, t):
    draw(cv, rrect(-80, -110, 80, 110, 10), (170, 110, 60), w=6)
    cv.drawRect(skia.Rect(-62, -86, 62, 96), fillp(WHITE))
    draw(cv, rrect(-30, -124, 30, -96, 6), (190, 190, 200), w=5)
    for k in range(4):
        cv.drawPath(poly([(-46, -50 + k * 34), (40, -50 + k * 34)], close=False), strokep((120, 120, 140), 6))
    cv.drawPath(poly([(-50, -64), (-40, -50), (-24, -76)], close=False), strokep(RED, 7))


def in_hand(fn, dy=0, s=1.0, side=0):
    def f(cv, a, b, t):
        h = (a, b)[side]
        cv.save(); cv.translate(h[0], h[1] + dy); cv.scale(s, s); fn(cv, t); cv.restore()
    return f


def stamp(cv, t):
    draw(cv, rrect(-22, -150, 22, -40, 10), (120, 70, 40), w=6)
    draw(cv, ell(0, -165, 46, 34), (120, 70, 40), w=6)
    draw(cv, rrect(-80, -44, 80, 0, 8), RED, w=6)


def flour(t0, x, y, seed=5):
    rn = __import__("random").Random(seed)
    ps = [(rn.uniform(-3.1, 0), rn.uniform(150, 420), rn.uniform(18, 40)) for _ in range(26)]
    def f(cv, t):
        u = (t - t0) / .8
        if u < 0 or u > 1: return
        for a, r, sz in ps:
            cv.drawCircle(x + math.cos(a) * r * smooth(u), y + math.sin(a) * r * smooth(u), sz * (1 - .4 * u), fillp(WHITE, int(230 * (1 - u))))
    return Prop(f, 0, 0, 1.0, z=9)


def s0():
    """Hook: Mom (inspector blue) storms in from the left and slams her clipboard on the counter; Kenji jumps; flour flies."""
    T = .4
    k = Human(UNI, 640, FLY - 40, .68, seed=.4, flip=True); k.z = 3
    k.at(-1, pose="panic", expr="shock").at(1.5, pose="beg", expr="worried", talk=.8)
    k.y.k = [(0, FLY - 40), (T, FLY - 40), (T + .15, FLY - 150), (T + .45, FLY - 40)]
    k.look.k = [(0, (-.9, -.2))]
    cn = Prop(counter, 540, FLY, 1.0, z=5)
    m = Human(INSP, 0, FLY + 120, .78, seed=.8); m.z = 6
    m.x.k = [(-.5, -120), (T, 250), (99, 250)]
    m.at(-1, pose="point", expr="angry", talk=1.2).at(1.6, pose="hips", expr="intense")
    m.look.k = [(0, (.9, -.1))]
    cb = Prop(clipboard, 0, 0, .9, z=7)
    cb.x.k = [(-.5, 0), (T, 430), (99, 430)]; cb.y.k = [(-.5, 1100), (T - .1, 1300), (T, TOP - 20), (99, TOP - 20)]
    cb.rot.k = [(-.5, -60), (T, 80), (99, 82)]
    return Scene(D[0], bg=[(.9, shop)], actors=[k, cn, m, cb, flour(T, 430, TOP - 30), pow_(T, 430, TOP - 30, .45)], fg=[SNF], vig=40,
                 cam=Cam((540, 1300, 1.16), (545, 1300, 1.2), shake=(T, T + .3, 14)),
                 items=[dict(big("THE INSPECTOR", 0, 320, 160), pop=False), dict(big("IS HIS MOM.", 0, 490, 200, YELLOW), pop=False),
                        cap("(surprise health check.)", 1.1, 660, 58, bg=WHITE)])


def s1():
    """Close-up: Mom on coral rays reads the clipboard, then points: RULE 1: NO ANIMALS. Kenji gulps (cut-in)."""
    T = 1.3
    m = Human(INSP, 480, 2120, 1.2, seed=.8); m.z = 3
    m.at(-1, pose="hold", expr="smug", talk=1.0).at(T, pose="point", expr="shout", talk=.9)
    m.prop.set(-1, in_hand(clipboard, 40, 1.2)); m.prop.set(T, None)
    m.look.k = [(0, (0, .4)), (T, (.6, -.1))]
    return Scene(D[1], bg=[(1.0, rays((255, 110, 90), (255, 190, 150), cy=1300))], actors=[m], fg=[SNF], vig=60,
                 cam=Cam((540, 1150, 1.0), (540, 1170, 1.08), shake=(T, T + .25, 8)),
                 items=[big("RULE 1:", 0, 330, 210), big("NO ANIMALS.", T, 510, 200, YELLOW),
                        cap("(uh oh.)", T + .6, 690, 62, bg=WHITE)])


def s2():
    """Wide pan: the boss pigeon in a tie on the counter, the cat asleep on a steaming loaf, the puppy chewing a roll."""
    p = Pigeon(300, TOP - 30, .6, flip=False, seed=.2); p.z = 7; p.flap = [(.1, .5)]
    tt = Prop(tie, 300 + 50 * .6, TOP - 30 - 165 * .6, .54, z=8)
    lf = Prop(lambda cv, t: loaf(cv, 0, 0, 1.6), 620, TOP - 20, 1.0, z=6)
    c = Cat(620, TOP - 40, .48, hat="santa", seed=.3); c.z = 7; c.at(-1, expr="sleep")
    st = Prop(steam(3, 180), 620, TOP - 230, 1.0, z=7.5)
    cn = Prop(counter, 540, FLY, 1.0, z=5)
    dg = Prop(lambda cv, t: (puppy_draw(cv, t, 1.6), loaf(cv, 120, -150, .8)), 820, FLY + 150, .7, z=9); dg.flip.set(-1, True)
    return Scene(D[2], bg=[(.9, shop)], actors=[cn, p, tt, lf, c, st, dg], fg=[SNF], vig=40,
                 cam=Cam((420, 1320, 1.15), (640, 1340, 1.15)),
                 items=[big("THE BOSS: PIGEON.", 0, 320, 140), big("THE OVEN: CAT.", .9, 480, 150, YELLOW),
                        cap("(the dog just likes bread.)", 1.8, 660, 56, bg=WHITE)])


def s3():
    """Kenji panics: QUICK! BE BREAD! The cat hops onto the bread shelf and curls up between loaves; the pigeon hides in a basket."""
    T = 1.2
    k = Human(UNI, 760, FLY + 140, .75, seed=.4, flip=True); k.z = 6
    k.at(-1, pose="panic", expr="shout", talk=1.0).at(T + .8, pose="point", expr="smug")
    k.look.k = [(0, (-.9, -.6))]
    c = Cat(0, 0, .3, hat="santa", seed=.3); c.z = 4; c.at(-1, expr="stare").at(T + .5, expr="sleep")
    c.x.k = [(0, 640), (T, 640), (T + .5, 450), (99, 450)]; c.y.k = [(0, FLY), (T, FLY), (T + .25, 1380), (T + .5, 1590), (99, 1590)]
    c.s.k = [(0, .3), (T + .5, .3), (T + .7, .36), (99, .36)]
    tray = Prop(lambda cv, t: (draw(cv, rrect(-230, -30, 230, 20, 10), (150, 95, 55), w=6), [loaf(cv, x, -50, 1.1) for x in (-160, 160)]), 450, 1620, 1.0, z=3.5)
    bk = Prop(lambda cv, t: (draw(cv, rrect(-110, -70, 110, 0, 20), (190, 140, 70), w=6),
                             [cv.drawPath(poly([(-100 + i * 40, -66), (-80 + i * 40, -4)], close=False), strokep((150, 100, 45), 5)) for i in range(5)]),
              180, FLY + 20, 1.0, z=5)
    p = Pigeon(180, FLY - 10, .4, seed=.2); p.z = 4.5
    return Scene(D[3], bg=[(.9, shop)], actors=[bk, p, tray, c, k], fg=[SNF], vig=40,
                 cam=Cam((520, 1320, 1.08), (480, 1300, 1.12)),
                 items=[big("QUICK!", 0, 320, 220, until=T), big("BE BREAD!", 0, 500, 210, YELLOW, until=T),
                        big("CATS ARE", T, 320, 200), big("90% LOAF.", T, 500, 210, YELLOW),
                        cap("(she can't tell.)", T + .7, 680, 58, bg=WHITE)])


def s4():
    """Close-up on cobalt rays: Mom lifts the 'loaf' (the cat, curled, Santa hat): THIS LOAF IS WARM. It purrs. Shock."""
    T = 1.4
    m = Human(INSP, 420, 2130, 1.15, seed=.8); m.z = 3
    m.at(-1, pose="hold", expr="smile", talk=1.0).at(T, pose="hold", expr="shock")
    m.look.k = [(0, (.4, .5))]
    c = Cat(580, 1680, .7, hat="santa", seed=.3); c.z = 5; c.at(-1, expr="sleep").at(T, expr="stare")
    c.y.k = [(0, 1740), (.4, 1680), (99, 1680)]
    return Scene(D[4], bg=[(1.0, rays((40, 70, 200), (120, 160, 255), cy=1300))], actors=[m, c, sparkle(T, 600, 1300, seed=11)], fg=[SNF], vig=60,
                 cam=Cam((540, 1150, 1.0), (540, 1180, 1.07), shake=(T, T + .25, 8)),
                 items=[big("THIS LOAF", 0, 320, 210), big("IS WARM.", 0, 500, 210, YELLOW),
                        cap("(...and purring.)", T, 680, 62, bg=WHITE)])


def s5():
    """Mom (half-shocked) bites a cat-warmed roll on mint rays: ...DELICIOUS. A pile of rolls vanishes. (she ate 12.)"""
    T = 1.2
    m = Human(INSP, 520, 2110, 1.2, seed=.8); m.z = 3
    m.at(-1, pose="hold", expr="worried", talk=.4).at(.7, pose="hold", expr="joy", talk=1.6)
    m.prop.set(-1, in_hand(lambda cv, t: loaf(cv, 0, 0, 1.3), -20))
    m.look.k = [(0, (0, .2))]
    n = Prop(lambda cv, t: [loaf(cv, (i % 4) * 110 - 165, -(i // 4) * 60, 1.0) for i in range(max(0, 12 - int(t * 6)))], 520, 1980, 1.0, z=4)
    return Scene(D[5], bg=[(1.0, rays((20, 150, 120), (140, 240, 190), cy=1300))], actors=[m, n, sparkle(.7, 520, 1250, seed=4)], fg=[SNF], vig=60,
                 cam=Cam((540, 1160, 1.02), (540, 1170, 1.1)),
                 items=[big("...DELICIOUS.", .5, 340, 200),
                        cap("(she ate 12.)", T + .3, 540, 66, bg=YELLOW)])


def s6():
    """Loop: frame-1 counter framing. Mom raises the stamp over the counter and freezes; Kenji, cat, pigeon, dog all stare."""
    k = Human(UNI, 640, FLY - 40, .68, seed=.4, flip=True); k.z = 3
    k.at(-1, pose="beg", expr="worried")
    k.look.k = [(0, (-.9, -.5))]
    cn = Prop(counter, 540, FLY, 1.0, z=5)
    m = Human(INSP, 250, FLY + 120, .78, seed=.8); m.z = 6
    m.at(-1, pose="cheer", expr="intense", talk=.5)
    m.look.k = [(0, (.6, -.6))]
    sp = Prop(stamp, 0, 0, .9, z=7)
    sp.x.k = [(0, 330), (.5, 390), (99, 390)]; sp.y.k = [(0, 1420), (.5, 1290), (99, 1290)]
    sp.rot.k = [(0, -30), (.5, 10)] + [(.5 + i * .15, 10 + (4 if i % 2 else -4)) for i in range(1, 22)]
    cb = Prop(clipboard, 430, TOP - 20, .9, z=7); cb.rot.k = [(0, 82)]
    c = Cat(800, TOP - 40, .38, hat="santa", seed=.3); c.z = 7; c.at(-1, expr="shock")
    p = Pigeon(890, TOP - 30, .35, flip=True, seed=.2); p.z = 7.5
    return Scene(D[6], bg=[(.9, shop)], actors=[k, cn, m, sp, cb, c, p], fg=[SNF], vig=40,
                 cam=Cam((540, 1300, 1.2), (545, 1300, 1.16), shake=(.5, 3.8, 2)),
                 items=[big("PASS?", 0, 320, 200), big("OR SHUT IT DOWN?", .5, 490, 150, YELLOW),
                        CS(["A: PASS  B: SHUT IT", "COMMENT BELOW"], 1.5, 640, 56)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("god_rest_ye", 0, s[1], style="tension", bpm=232)
    m.cue("jingle_bells", s[1], s[2], style="sneaky", bpm=210, minor=True)
    m.cue("deck_the_halls", s[2], s[3], style="jolly", bpm=228)
    m.cue("we_wish_you", s[3], s[4], style="tension", bpm=246)
    m.cue("silent_night", s[4], s[5], style="musicbox", bpm=120)
    m.cue("joy_to_the_world", s[5], s[6], style="triumph", bpm=214)
    m.cue("carol_of_the_bells", s[6], end, style="tension", bpm=232)
    m.sfx("whoosh", 0, .4); m.sfx("boom", .4, .55); m.sting(.5, "sad", .3); m.sting(1.2, "question", .35)
    m.sting(s[1] + 1.3, "fanfare", .4); m.sfx("pop", s[1] + 1.9, .3)
    coo(m, s[2] + .2, .5); m.sting(s[2] + .95, "ding", .3); meow(m, s[2] + 1.0, .3); m.sting(s[2] + 1.85, "chime", .3)
    m.sfx("whoosh", s[3] + 1.2, .45); meow(m, s[3] + 1.5, .35); m.sting(s[3] + 1.9, "ding", .35)
    m.sting(s[4] + 1.4, "question", .4); meow(m, s[4] + 1.5, .45)
    m.sting(s[5] + .5, "chime", .4); m.sting(s[5] + 1.5, "fanfare", .4)
    m.sfx("whoosh", s[6] + .1, .4); m.sting(s[6] + .6, "question", .4); coo(m, s[6] + 1.4, .4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.05)


if __name__ == "__main__":
    run("ep111", scenes, score, check="--check" in sys.argv)
