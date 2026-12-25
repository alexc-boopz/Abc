import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle
from ep104 import puppy, shake

# Part 105: ONE BOX. TWO PETS. FORMAT: Kenji actually wins.
# Pays off Part 104's tease ("the puppy and Mochi fight over the box"): on Christmas morning the new puppy and Mochi
# have a boxing match (it's nearly Boxing Day) over one small empty gift box, with Kenji as the referee.
# ROUND 1: the puppy gets in, Mochi sits on the puppy. Kenji drags in a GIANT box: they both ignore it.
# PLAN B: two boxes: both pets squeeze into the same one. PLAN C: Kenji climbs into the giant box himself and BOTH pets
# jump in with him. It really works. Tiny twist: the pigeon quietly takes the small box. Loop: the frame-1 ring and
# framing, now Kenji is the box with both pets asleep on him, while the pigeon bounces in the small one.
# Comment prompt: what does your pet fight over?

D = [3.0, 3.0, 3.3, 3.0, 3.4, 4.0]
SNF = Snow(30, seed=1052, near=True)
MINT, PLUM = (120, 210, 190), (110, 50, 120)
FLY = 1700
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
CARD = (206, 150, 92)


def ring(cv, t):
    """Mint living room turned into a boxing ring: plum floor, red and blue ropes, corner posts, tree, lights."""
    room(cv, t, wall=MINT, floor=PLUM, y=FLY - 100, window=True, night=False)
    for i in range(9):      # diamond wallpaper
        for j in range(5):
            x, y = 40 + i * 130 + (j % 2) * 65, 120 + j * 170
            draw(cv, poly([(x, y - 30), (x + 22, y), (x, y + 30), (x - 22, y)]), (250, 236, 160), w=0, a=170)
    string_lights(cv, t, [(30, 180), (540, 250), (1050, 180)], sag=36, n_per=7, seed=8)
    xmas_tree(cv, t, 960, FLY - 120, .7)
    for x in (40, 1040):    # corner posts
        draw(cv, rrect(x - 22, FLY - 640, x + 22, FLY - 60, 10), (240, 200, 60), w=6)
    for k, (yy, col) in enumerate(((FLY - 580, (220, 50, 60)), (FLY - 440, WHITE), (FLY - 300, (40, 90, 220)))):
        sag = 14 * math.sin(t * 3 + k)
        p = skia.Path(); p.moveTo(40, yy); p.quadTo(540, yy + 30 + sag, 1040, yy)
        cv.drawPath(p, skia.Paint(Color=skia.Color(*INK), Style=skia.Paint.kStroke_Style, StrokeWidth=22, AntiAlias=True))
        cv.drawPath(p, skia.Paint(Color=skia.Color(*col), Style=skia.Paint.kStroke_Style, StrokeWidth=12, AntiAlias=True))


def small_box(lab="MINE.", sub=""):
    return box_prop(lab, sub, 380, 230)


def giant_box(cv, t):
    box_prop("KENJI", "(the box)", 760, 520)(cv, t)


def pigeon_box(cv, t):
    """The small box with the pigeon's head and wings poking out of it."""
    hy = -300 + 10 * math.sin(t * 8)
    for sd in (-1, 1):
        cv.save(); cv.translate(sd * 70, hy + 40); cv.rotate(sd * (20 + 25 * math.sin(t * 14)))
        draw(cv, ell(sd * 50, 0, 60, 24), (150, 160, 190), w=5); cv.restore()
    draw(cv, ell(0, hy, 66, 70), (150, 160, 190), w=6)
    draw(cv, poly([(50, hy - 6), (96, hy + 4), (50, hy + 16)]), (250, 180, 60), w=4)
    cv.drawPath(ell(22, hy - 16, 11, 13), fillp(INK)); cv.drawCircle(25, hy - 21, 4, fillp(WHITE))
    small_box("MINE.", "")(cv, t)


def bell_card(cv, t):
    draw(cv, rrect(-250, -80, 250, 80, 20), (250, 210, 60), w=7)
    text(cv, "ROUND 1", 0, 30, 90, INK, path=CB)


def s0():
    """Hook: Mochi and the puppy tug a small box between them, it flies up and down; referee Kenji panics."""
    b = Prop(small_box(), 0, 0, .75, z=5)
    b.x.k = [(0, 620), (.5, 660), (1.0, 580), (1.5, 670), (2.0, 580), (2.5, 660), (3.0, 620)]
    b.y.k = [(0, FLY - 160), (.35, FLY - 230), (.7, FLY - 60), (1.1, FLY - 220), (1.5, FLY - 50), (1.9, FLY - 240), (2.4, FLY - 70), (3.0, FLY - 160)]
    shake(b, 0, D[0], 12, .12)
    c = Cat(400, FLY + 40, .5, seed=.3, hat="santa"); c.z = 6
    c.x.k = [(0, 400), (.5, 430), (1.0, 370), (1.5, 440), (2.0, 370), (2.5, 430), (3.0, 400)]
    c.at(-1, expr="stare"); c.look.k = [(0, (.9, -.4))]
    p = puppy(830, FLY + 50, .72, flip=True); p.z = 6
    p.x.k = [(0, 870), (.5, 900), (1.0, 840), (1.5, 910), (2.0, 840), (2.5, 900), (3.0, 870)]
    k = Human(KENJI, 190, FLY - 60, .62, seed=.4); k.z = 3
    k.at(-1, pose="panic", expr="shock", talk=.6).at(1.6, pose="shrug", expr="worried")
    k.look.k = [(0, (.9, -.3))]
    return Scene(D[0], bg=[(.9, ring)], actors=[k, b, c, p], vig=40,
                 cam=Cam((540, 1300, 1.05), (540, 1310, 1.1), shake=(0, D[0], 4)),
                 items=[dict(big("ONE BOX. TWO PETS.", 0, 330, 160), pop=False),
                        dict(cap("(christmas. ding ding.)", 0, 510, 64, bg=WHITE), pop=False)])


def s1():
    """ROUND 1: the puppy dives into the box. Mochi sits on the puppy."""
    T = 1.3
    b = Prop(small_box(), 560, 2000, 1.2, z=3)
    p = puppy(0, 0, .9); p.z = 4
    p.x.k = [(0, 220), (.6, 560)]; p.y.k = [(0, 2000), (.3, 1500), (.6, 1760), (D[1], 1770)]
    c = Cat(0, 0, .6, hat="santa", seed=.3); c.z = 5
    c.x.k = [(0, 980), (T, 980), (T + .4, 600)]; c.y.k = [(0, 2000), (T, 2000), (T + .2, 1380), (T + .4, 1560), (D[1], 1560)]
    c.at(-1, expr="smug").at(T + .4, expr="smug"); c.look.k = [(0, (-.9, 0)), (T + .4, (0, .5))]
    rc = Prop(bell_card, 540, 1100, 1.0, z=6); rc.rot.k = [(0, -6), (.2, 4), (.4, -2)]; rc.at(-1, hide=T)
    return Scene(D[1], bg=[(1.0, rays((30, 180, 220), (120, 230, 250), 540, 1300))], actors=[b, p, c, rc, pow_(T + .4, 600, 1450, .4)], vig=30,
                 cam=Cam((540, 1280, 1.0), (540, 1290, 1.05), shake=(T + .4, T + .7, 10)),
                 items=[big("THE DOG GOT IN.", .5, 330, 180, until=T + .4), big("THE CAT SAT ON THE DOG.", T + .4, 330, 150, YELLOW),
                        cap("(technically also in.)", T + 1.1, 560, 64, bg=WHITE)])


def s2():
    """Kenji drags in a GIANT box. Both pets ignore it and stare at the small one."""
    T = 1.4
    g = Prop(giant_box, 0, FLY + 40, .8, z=3); g.x.k = [(0, 1500), (T, 640)]
    k = Human(KENJI, 0, FLY + 40, .6, seed=.4); k.z = 4
    k.x.k = [(0, 1250), (T, 330)]
    k.at(-1, pose="present", expr="joy", walk=T).at(T, pose="cheer", expr="joy", talk=.8).at(T + 1.0, pose="facepalm", expr="sad")
    k.look.k = [(0, (.9, 0))]; k.flip.set(-1, True)
    sb = Prop(small_box(), 260, FLY + 40, .62, z=5)
    c = Cat(140, FLY + 40, .44, hat="santa", seed=.3); c.z = 6; c.at(-1, expr="stare"); c.look.k = [(0, (.6, .3))]
    p = puppy(380, FLY + 40, .6, flip=True); p.z = 6
    return Scene(D[2], bg=[(.9, ring)], actors=[g, k, sb, c, p], vig=40,
                 cam=Cam((560, 1300, 1.02), (500, 1310, 1.06)),
                 items=[big('"A BIGGER BOX!!"', 0, 330, 180, until=T + .6), big("THEY WANT THE SMALL ONE.", T + .6, 330, 150, YELLOW),
                        cap("(it's 1000x smaller.)", T + 1.2, 520, 64, bg=WHITE)])


def s3():
    """PLAN B: two small boxes. Both pets squeeze into the same one."""
    T = 1.1
    b1 = Prop(small_box("ONE", ""), 300, 1950, 1.0, z=5)
    b2 = Prop(small_box("TWO", ""), 800, 1950, 1.0, z=5); shake(b1, T + .3, D[3], 5, .08)
    c = Cat(0, 0, .55, hat="santa", seed=.3); c.z = 4
    c.x.k = [(0, 300), (D[3], 250)]; c.y.k = [(0, 1720), (T, 1720), (D[3], 1730)]
    c.at(-1, expr="happy").at(T + .3, expr="shock")
    p = puppy(0, 0, .8, flip=True); p.z = 4
    p.x.k = [(0, 800), (T, 800), (T + .3, 560), (T + .5, 380)]; p.y.k = [(0, 1760), (T, 1760), (T + .2, 1350), (T + .5, 1700)]
    return Scene(D[3], bg=[(1.0, rays((240, 120, 40), (255, 190, 100), 540, 1300))], actors=[c, p, b1, b2, pow_(T + .5, 330, 1500, .45)], vig=30,
                 cam=Cam((540, 1280, 1.0), (520, 1270, 1.06), shake=(T + .5, T + .8, 10)),
                 items=[big("PLAN B: 2 BOXES.", 0, 330, 190, until=T + .5), big("SAME BOX.", T + .5, 330, 220, YELLOW),
                        cap("(physics: no.)", T + 1.2, 520, 70, bg=WHITE)])


def s4():
    """PLAN C: Kenji climbs into the giant box himself. Both pets leap in with him. It works."""
    T = 1.1
    g = Prop(giant_box, 560, FLY + 60, .9, z=5)
    k = Human(KENJI, 0, 0, .66, seed=.4); k.z = 3
    k.x.k = [(0, 120), (T, 560)]; k.y.k = [(0, FLY + 60), (T - .3, FLY - 420), (T, FLY - 170), (D[4], FLY - 170)]
    k.at(-1, pose="cheer", expr="intense").at(T, pose="wave", expr="worried").at(T + .9, pose="cheer", expr="joy", talk=1.0)
    k.look.k = [(0, (.9, 0)), (T, (0, -.2))]
    c = Cat(0, 0, .4, hat="santa", seed=.3); c.z = 4
    c.x.k = [(0, 140), (T + .3, 140), (T + .8, 420)]; c.y.k = [(0, FLY + 60), (T + .3, FLY + 60), (T + .55, FLY - 560), (T + .8, FLY - 380)]
    c.at(-1, expr="stare").at(T + .8, expr="happy")
    p = puppy(0, 0, .55, flip=True); p.z = 4
    p.x.k = [(0, 1000), (T + .4, 1000), (T + .9, 720)]; p.y.k = [(0, FLY + 60), (T + .4, FLY + 60), (T + .65, FLY - 560), (T + .9, FLY - 380)]
    return Scene(D[4], bg=[(.9, ring)], actors=[k, c, p, g, sparkle(T + .9, 560, FLY - 600, seed=7)], vig=40,
                 cam=Cam((540, 1290, 1.04), (540, 1300, 1.1)),
                 items=[big("PLAN C: BE THE BOX.", 0, 330, 170, until=T + .9), big("IT WORKED.", T + .9, 330, 230, YELLOW),
                        cap("(no catch. he won.)", T + 1.6, 520, 66, bg=WHITE)])


def s5():
    """Loop: frame-1 ring and framing. Kenji is the box, both pets asleep on him; the pigeon bounces in the small box."""
    g = Prop(giant_box, 600, FLY + 60, .82, z=5)
    k = Human(KENJI, 600, FLY - 170, .6, seed=.4); k.z = 3
    k.at(-1, pose="hold", expr="smile").at(2.2, expr="sleep")
    c = Cat(450, FLY - 360, .38, hat="santa", seed=.3); c.z = 4; c.at(-1, expr="sleep")
    p = puppy(760, FLY - 370, .48, flip=True); p.z = 4
    pb = Prop(pigeon_box, 0, 0, .6, z=6)
    pb.x.k = [(0, 170)]; pb.y.k = [(i * .3, FLY + 40 - (120 if i % 2 else 0)) for i in range(13)]
    shake(pb, 0, D[5], 8, .1)
    return Scene(D[5], bg=[(.9, ring)], actors=[k, c, p, g, pb], fg=[SNF], vig=40,
                 cam=Cam((540, 1310, 1.1), (540, 1300, 1.05)),
                 items=[big("HE WON CHRISTMAS.", 0, 330, 170), dict(CS(["(the pigeon got", "the small box.)"], .5, 500, 62, bg=WHITE)),
                        CS(["WHAT DOES YOUR", "PET FIGHT OVER?"], 1.6, 650, 66)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5()]


def woof(m, t, g=.5):
    coo(m, t, g, f0=520)


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("carol_of_the_bells", 0, s[1], style="tension", bpm=244)
    m.cue("jingle_bells", s[1], s[2], style="jolly", bpm=232)
    m.cue("god_rest_ye", s[2], s[2] + 1.9, style="triumph", bpm=200); m.cue("silent_night", s[2] + 1.9, s[3], style="musicbox", bpm=110, minor=True)
    m.cue("deck_the_halls", s[3], s[4], style="sneaky", bpm=220, minor=True)
    m.cue("joy_to_the_world", s[4], s[4] + 2.0, style="tension", bpm=200); m.cue("joy_to_the_world", s[4] + 2.0, s[5], style="triumph", bpm=214)
    m.cue("silent_night", s[5], s[5] + 1.8, style="musicbox", bpm=120); m.cue("carol_of_the_bells", s[5] + 1.8, end, style="tension", bpm=244)
    m.sting(.05, "ding", .6); woof(m, .5, .5); meow(m, 1.1, .45); woof(m, 1.9, .45); m.sfx("pop", 2.4, .3)
    m.sting(s[1] + .05, "ding", .6); m.sfx("pop", s[1] + .6, .4); meow(m, s[1] + 1.5, .5); m.sfx("boom", s[1] + 1.7, .4)
    m.sfx("scratch", s[2] + .1, .4); m.sting(s[2] + 1.5, "fanfare", .4); m.sting(s[2] + 2.1, "sad", .45)
    m.sfx("pop", s[3] + 1.4, .4); woof(m, s[3] + 1.5, .45); meow(m, s[3] + 1.8, .45); m.sting(s[3] + 2.2, "question", .35)
    m.sfx("whoosh", s[4] + .6, .4); m.sfx("thud", s[4] + 1.1, .4); meow(m, s[4] + 1.8, .4); woof(m, s[4] + 2.0, .4); m.sting(s[4] + 2.0, "chime", .5)
    coo(m, s[5] + .5, .4); coo(m, s[5] + 1.6, .4); m.sting(s[5] + 1.6, "question", .35)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep105", scenes, score, check="--check" in sys.argv)
