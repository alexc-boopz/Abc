import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle

# Part 103: HE ASKED SANTA FOR A DOG. FORMAT: Flashback (Christmas Eve, Kenji age 8: how he met Mochi).
# Playfully subverts Part 102's tease ("what's inside Mochi's gift from Santa?"): we see the first gift box ever,
# the one Mochi came in. Kid Kenji wanted a DOG; a shaking box on the snowy porch pops open: a kitten in a Santa hat.
# He trains it like a dog: FETCH (the kitten stares, the ball bonks Kenji), SIT (it sits on his head). Mom: "Santa
# doesn't do returns." Then a young pigeon drops the real gift tag: TO: MOCHI. GIFT: 1 HUMAN. Kenji was the gift.
# Loop: today, the same porch, grown Kenji asked Santa for a dog AGAIN and the box is shaking again.
# Ending: twist reveal (the cat got the gift: Kenji).

D = [3.0, 3.0, 3.2, 3.0, 3.0, 3.6, 3.4]
ST = list(np.cumsum([0] + D[:-1]))
SNB = Snow(46, seed=1031)
SNF = Snow(70, seed=1032, near=True)
TEAL, TEAL2 = (24, 70, 96), (60, 120, 140)
PEACH = (255, 200, 150)
SEPIA = (255, 170, 90, 46)
FLY = 1700          # porch floor y
POSES["throw"] = ((300, -700), (120, -330))
POSES["sit"] = ((150, -200), (150, -200))


def porch(cv, t):
    """Snowy teal night, moon, a peach house with a lit window, lamp post, snowy porch floor."""
    sky(cv, (14, 30, 70), TEAL2, 0, FLY)
    stars(cv, t, 70, 31, 900)
    moon(cv, 820, 300, 80)
    house(cv, t, x0=-120, y0=FLY - 10, w=760, h=900, wall=PEACH, roof=(90, 60, 140), door=(200, 60, 70))
    lamp_post(cv, t, 930, FLY, 820)
    ground(cv, FLY, (235, 242, 255), (190, 205, 235))
    cv.drawRect(skia.Rect(-600, FLY - 16, W + 600, FLY + 6), fillp((150, 110, 90)))
    snow_piles(cv, FLY + 60, seed=8)


def kitchen(cv, t):
    """Old mustard kitchen with a teal floor and a snowy window (flashback)."""
    room(cv, t, wall=(205, 160, 60), floor=(40, 130, 130), y=1600, window=True, night=True)
    draw(cv, rrect(80, 900, 420, 1600, 10), (170, 90, 60), w=8)                    # cupboard
    for yy in (1080, 1330): cv.drawCircle(380, yy, 12, fillp((255, 210, 70)))
    string_lights(cv, t, [(560, 260), (780, 330), (1000, 260)], sag=30, n_per=5, seed=3)
    xmas_tree(cv, t, 960, 1640, .8)


def ball(cv, t):
    draw(cv, ell(0, 0, 46, 46), (240, 50, 60), w=6)
    cv.drawPath(poly([(-44, 0), (44, 0)], close=False), strokep(WHITE, 8))


def gift_tag(cv, t):
    """A big brown paper tag on a string: TO: MOCHI / GIFT: 1 HUMAN."""
    cv.drawPath(poly([(-260, -150), (-330, -230)], close=False), strokep((200, 40, 50), 8))
    draw(cv, poly([(-260, -150), (260, -150), (260, 150), (-260, 150), (-330, 0)]), (225, 185, 130), w=8)
    cv.drawCircle(-250, 0, 18, fillp(INK))
    text(cv, "TO: MOCHI", 20, -40, 86, INK)
    text(cv, "GIFT: 1 HUMAN", 20, 80, 70, (190, 30, 40))


def box(lab, sub):
    return box_prop(lab, sub, 520, 300)


def shake(p, t0, t1, amp=6):
    ks = []; t = t0; i = 0
    while t < t1:
        ks.append((t, amp if i % 2 else -amp)); t += .09; i += 1
    ks.append((t1, 0)); p.rot.k = ks


def s0():
    """Hook: Christmas Eve, age 8. Kid Kenji sprints at a shaking box on the snowy porch."""
    k = Human(KENJI, 0, FLY + 10, .62, seed=.4); k.z = 4
    k.at(-1, pose="cheer", expr="joy", walk=9, talk=.6).at(1.6, pose="panic", expr="joy", talk=.8)
    k.x.k = [(0, 120), (D[0], 300)]; k.look.k = [(0, (.9, .2))]
    b = Prop(box("TO: KENJI", "(do not shake)"), 690, FLY + 20, .78, z=3); shake(b, 0, D[0], 5)
    return Scene(D[0], bg=[(.9, porch), (1.0, SNB)], actors=[b, k], fg=[SNF], vig=40, grade=SEPIA,
                 cam=Cam((480, 1260, 1.06), (500, 1270, 1.0)),
                 items=[dict(big("HE ASKED SANTA", 0, 330, 180), pop=False), dict(big("FOR A DOG.", 0, 500, 230, YELLOW), pop=False),
                        cap("(christmas eve, age 8.)", .8, 690, 64, bg=WHITE)])


def s1():
    """The box pops open: a kitten in a Santa hat. Kid Kenji's face falls."""
    T = .9
    b = Prop(box("TO: KENJI", "(do not shake)"), 640, FLY + 20, .78, z=4); shake(b, 0, T, 7)
    c = Cat(640, FLY + 120, .3, flip=True, hat="santa", seed=.3); c.z = 3
    c.y.k = [(0, FLY + 120), (T, FLY + 120), (T + .35, FLY - 250), (T + .6, FLY - 205)]
    c.at(-1, expr="shock", hide=1 + T).at(T + .3, expr="smug"); c.look.k = [(0, (-.9, -.2))]
    k = Human(KENJI, 260, FLY + 10, .62, seed=.4); k.z = 5
    k.at(-1, pose="present", expr="joy").at(T + .4, pose="shrug", expr="shock", talk=.6).at(T + 1.4, expr="sad")
    k.look.k = [(0, (.9, -.2))]
    return Scene(D[1], bg=[(.9, porch), (1.0, SNB)], actors=[c, b, k, pow_(T, 640, FLY - 200, .6), sparkle(T + .3, 640, FLY - 300, seed=3)], vig=40, grade=SEPIA,
                 cam=Cam((500, 1300, 1.12), (520, 1330, 1.22), shake=(T, T + .3, 10)),
                 items=[big("SANTA SENT...", 0, 330, 200), big("A CAT.", T + .2, 500, 260, YELLOW),
                        cap('("...it\'s a weird dog.")', T + 1.2, 690, 66, bg=WHITE)])


def s2():
    """Training day: FETCH! The ball goes, the kitten stares, the ball bounces back and bonks Kenji."""
    T = .8
    k = Human(KENJI, 300, 1610, .8, seed=.4); k.z = 4
    k.at(-1, pose="throw", expr="intense", talk=.5).at(T, pose="point", expr="smile").at(T + 1.4, pose="facepalm", expr="sad")
    k.look.k = [(0, (.9, -.3))]
    bl = Prop(ball, 0, 0, 1.0, z=6)
    bl.x.k = [(0, 420), (T, 420), (T + .6, 900), (T + 1.0, 600), (T + 1.4, 330)]
    bl.y.k = [(0, 1100), (T, 1100), (T + .3, 850), (T + .6, 1560), (T + 1.0, 1100), (T + 1.4, 930), (T + 2.2, 1580)]
    bl.rot.k = [(T, 0), (T + 2.2, 900)]
    c = Cat(800, 1610, .34, flip=True, hat="santa", seed=.3); c.z = 3; c.at(-1, expr="stare")
    c.look.k = [(0, (-.9, -.3)), (T + .6, (.6, .3)), (T + 1.0, (-.9, -.3))]
    return Scene(D[2], bg=[(.9, kitchen)], actors=[c, k, bl, pow_(T + 1.4, 330, 930, .5)], vig=40, grade=SEPIA,
                 cam=Cam((500, 1230, 1.0), (500, 1240, 1.05), shake=(T + 1.4, T + 1.7, 9)),
                 items=[big("TRAINING DAY.", 0, 330, 200), big('"FETCH!"', 0, 500, 220, YELLOW),
                        cap("(the ball fetched him.)", T + 1.5, 690, 66, bg=WHITE)])


def s3():
    """SIT! The kitten jumps up and sits on his head."""
    T = 1.0
    k = Human(KENJI, 420, 2150, 1.15, seed=.4); k.z = 4
    k.at(-1, pose="point", expr="intense", talk=.6).at(T + .5, pose="shrug", expr="worried")
    k.look.k = [(0, (.9, .3)), (T + .4, (0, -1))]
    c = Cat(0, 0, .45, flip=True, hat="santa", seed=.3); c.z = 6
    c.x.k = [(0, 820), (T, 820), (T + .45, 470)]; c.y.k = [(0, 1760), (T, 1760), (T + .25, 980), (T + .45, 1170)]
    c.at(-1, expr="neutral").at(T + .45, expr="smug"); c.look.k = [(0, (-.8, -.3)), (T + .5, (0, .3))]
    return Scene(D[3], bg=[(1.0, rays((60, 170, 200), (130, 210, 230), 480, 1250))], actors=[k, c, pow_(T + .45, 470, 1170, .4)], vig=30, grade=SEPIA,
                 cam=Cam((500, 1250, 1.0), (500, 1240, 1.05)),
                 items=[big('"SIT!"', 0, 330, 240), big("IT SAT.", T + .45, 500, 230, YELLOW),
                        cap("(technically.)", T + .9, 690, 70, bg=WHITE)])


def s4():
    """Kenji begs Mom to return it. Mom, arms on hips: Santa doesn't do returns."""
    m = Human(MOM, 720, 1610, .9, flip=True, seed=.6); m.z = 3
    m.at(-1, pose="hips", expr="smug").at(.9, talk=1.4, pose="point")
    k = Human(KENJI, 280, 1610, .72, seed=.4); k.z = 4
    k.at(-1, pose="beg", expr="sad", talk=.8); k.look.k = [(0, (.9, -.6))]
    c = Cat(0, 0, .32, flip=True, hat="santa", seed=.3); c.z = 5
    c.x.k = [(0, 300)]; c.y.k = [(0, 1610 - 600)]; c.at(-1, expr="sleep")
    return Scene(D[4], bg=[(.9, kitchen)], actors=[m, k, c], vig=40, grade=SEPIA,
                 cam=Cam((500, 1250, 1.04), (520, 1240, 1.0)),
                 items=[big('"RETURN IT!"', 0, 330, 210, until=.9), big('"SANTA DOESN\'T', .9, 330, 170), big('DO RETURNS."', .9, 500, 200, YELLOW),
                        cap("(mom, every year since.)", 1.8, 690, 62, bg=WHITE)])


def s5():
    """A young pigeon flies in and drops the real gift tag: TO: MOCHI. GIFT: 1 HUMAN."""
    T = 1.0
    p = Pigeon(0, 0, .55, flip=True, seed=.2); p.z = 5; p.flap = [(-1, 9)]
    p.x.k = [(0, 1250), (T, 700), (D[5], -200)]; p.y.k = [(0, 900), (T, 1050), (D[5], 800)]
    tg = Prop(gift_tag, 0, 0, .9, z=6)
    tg.x.k = [(0, 1260), (T, 700), (T + .5, 500)]; tg.y.k = [(0, 1000), (T, 1150), (T + .5, 1350)]
    tg.rot.k = [(0, -20), (T, -15), (T + .5, -4), (T + .8, 3), (T + 1.1, -2)]
    k = Human(KENJI, 250, 2050, .9, seed=.4); k.z = 3
    k.at(-1, pose="hold", expr="worried").at(T + .8, pose="panic", expr="shock", talk=.7)
    k.look.k = [(0, (.9, -.4))]
    c = Cat(860, 1960, .5, flip=True, hat="santa", seed=.3); c.z = 4; c.at(-1, expr="neutral").at(T + 1.0, expr="smug")
    return Scene(D[5], bg=[(1.0, rays((240, 120, 60), (255, 180, 110), 480, 1300))], actors=[k, c, p, tg, sparkle(T + .5, 500, 1350, seed=9)], vig=30, grade=SEPIA,
                 cam=Cam((500, 1260, 1.0), (500, 1290, 1.08), shake=(T + .8, T + 1.0, 6)),
                 items=[big("WAIT. THE TAG...", 0, 330, 170, until=T + 1.0), big("HE WAS", T + 1.0, 330, 220), big("THE GIFT.", T + 1.0, 500, 240, YELLOW),
                        cap("(the pigeon delivered it.)", T + 1.6, 690, 62, bg=WHITE)])


def s6():
    """Loop: today, the same porch. Grown Kenji asked for a dog AGAIN. The box shakes. Mochi watches."""
    k = Human(KENJI, 0, FLY + 10, .9, seed=.4); k.z = 4
    k.at(-1, pose="cheer", expr="joy", walk=1.4, talk=.6).at(1.4, pose="present", expr="intense")
    k.x.k = [(0, 120), (1.4, 290)]; k.look.k = [(0, (.9, .2))]
    b = Prop(box("TO: KENJI", "(do not shake)"), 690, FLY + 20, .78, z=3); shake(b, 0, D[6], 5)
    c = Cat(700, FLY - 215, .4, flip=True, hat="santa", seed=.3); c.z = 5; c.at(-1, expr="smug"); c.look.k = [(0, (-.9, -.2))]
    return Scene(D[6], bg=[(.9, porch), (1.0, SNB)], actors=[c, b, k], fg=[SNF], vig=40,
                 cam=Cam((500, 1270, 1.0), (480, 1260, 1.06)),
                 items=[big("TODAY: HE ASKED", 0, 330, 170), big("FOR A DOG. AGAIN.", 0, 500, 170, YELLOW),
                        CS(["CAT OR DOG?", "COMMENT BELOW"], 1.4, 690, 70)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("jingle_bells", 0, s[1], style="jolly", bpm=226)
    m.cue("jingle_bells", s[1], s[1] + 1.0, style="tension", bpm=250); m.cue("silent_night", s[1] + 1.0, s[2], style="musicbox", bpm=96, minor=True)
    m.cue("we_wish_you", s[2], s[3], style="sneaky", bpm=200)
    m.cue("deck_the_halls", s[3], s[4], style="jolly", bpm=214)
    m.cue("god_rest_ye", s[4], s[5], style="sneaky", bpm=196, minor=True)
    m.cue("carol_of_the_bells", s[5], s[5] + 2.0, style="tension", bpm=244); m.cue("joy_to_the_world", s[5] + 2.0, s[6], style="triumph", bpm=206)
    m.cue("jingle_bells", s[6], end, style="jolly", bpm=226)
    m.bed("wind", 0, s[1], .25)
    m.sfx("whoosh", s[1] + .8, .5); m.sfx("boom", s[1] + .9, .5); meow(m, s[1] + 1.2, .6); m.sting(s[1] + 1.6, "sad", .45)
    m.sfx("whoosh", s[2] + .8, .5); m.sfx("pop", s[2] + 1.4, .4); m.sfx("pop", s[2] + 1.8, .4); m.sfx("boom", s[2] + 2.2, .6); m.sting(s[2] + 2.4, "sad", .4)
    m.sfx("whoosh", s[3] + 1.0, .5); m.sfx("pop", s[3] + 1.45, .5); m.sting(s[3] + 1.8, "ding", .4)
    m.sting(s[4] + 1.0, "question", .4); meow(m, s[4] + 2.2, .35)
    coo(m, s[5] + .6, .6); m.sfx("whoosh", s[5] + 1.0, .5); m.sting(s[5] + 1.9, "fanfare", .5); meow(m, s[5] + 2.4, .5)
    m.sfx("pop", s[6] + .5, .3); m.sfx("pop", s[6] + 1.2, .3); m.sting(s[6] + 1.6, "question", .4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep103", scenes, score, check="--check" in sys.argv)
