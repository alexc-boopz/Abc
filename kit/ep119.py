import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import pow_, meow, rays, YELLOW, RED
from ep89 import coo, sparkle
from ep84 import burst, jig

# Part 119: WHY RENT? LIVE IN A BOX! FORMAT: Infomercial. Pays off Part 118's tease ("the pigeon is a terrible landlord,
# or Kenji and Gerald become box roommates"): evicted to the box, Kenji and Gerald go on late-night TV to sell BOX LIFE
# (TM), $19.99. 2 BEDROOMS! (it's one box; they bonk heads.) BUT WAIT: FREE WINDOW! (a finger pokes a hole; *window =
# hole.) PROBLEM: CATS (Mochi moves in). CALL NOW: first caller... MOM. "I'LL TAKE IT!" She walks on set, stomps the box
# flat and carries it off: SHE'S RECYCLING IT. (it was her box.) Ending: Mom wins. Loop: frame-1 studio, Kenji and
# Gerald now squeezed into a tiny SHOEBOX, the pigeon on the sign. Prompt: would you live in a box?

music.CAROLS["entertainer"] = dict(meter=4, tonic=0, melody=music.mel(   # Scott Joplin, The Entertainer (1902)
    "D4:.25 D#4:.25 E4:.25 C5:.5 E4:.25 C5:.5 E4:.25 C5:1.5 "
    "C5:.25 D5:.25 D#5:.25 E5:.25 C5:.25 D5:.25 E5:.5 B4:.25 D5:.5 C5:1.5"),
    chords=music.chords("C:4 G7:2 C:2"))
music.CAROLS["tell"] = dict(meter=4, tonic=4, melody=music.mel(           # Rossini, William Tell Overture finale (1829)
    "B4:.25 B4:.25 B4:.5 B4:.25 B4:.25 B4:.5 B4:.25 B4:.25 E5:.5 F#5:.5 G#5:.5 "
    "B4:.25 B4:.25 B4:.5 B4:.25 B4:.25 B4:.5 B4:.25 E5:.25 G#5:.5 F#5:.5 D#5:.5"),
    chords=music.chords("E:4 E:2 B7:2"))

D = [3.0, 3.1, 3.2, 2.9, 3.1, 3.6, 3.3]
FLY = 1740
MAG, PINK, LIME, MOSS, CREAM, NAVY = (215, 40, 130), (255, 130, 195), (170, 230, 60), (110, 170, 30), (255, 245, 220), (35, 35, 90)
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
BOXY = 1790   # where boxes sit on the stage


def studio(sign="BOX LIFE"):
    """Magenta sunburst TV studio, lime checker stage, a marquee sign with chasing bulbs, an ON AIR light, spotlights."""
    r = rays(MAG, PINK, cx=540, cy=1000)
    def f(cv, t):
        r(cv, t)
        for sx in (160, 920):                                   # spotlight cones
            cv.drawPath(poly([(sx - 30, 0), (sx + 30, 0), (540 + (sx - 540) * .2 + 260, FLY), (540 + (sx - 540) * .2 - 260, FLY)]),
                        fillp((255, 255, 210), 40))
            draw(cv, rrect(sx - 50, -20, sx + 50, 60, 12), INK, w=0)
        for i in range(26):                                     # chasing bulbs along the back wall
            x = -20 + i * 45
            on = (i + int(t * 8)) % 3 == 0
            cv.drawCircle(x, FLY - 60, 10, fillp((255, 240, 120) if on else (150, 90, 120)))
        draw(cv, rrect(80, 150, 320, 240, 16), INK, w=0)
        text(cv, "ON AIR", 200, 197, 56, RED if int(t * 2) % 2 == 0 else (90, 30, 30))
        ground(cv, FLY, LIME, MOSS)
        for i in range(10):
            for j in range(2):
                if (i + j) % 2: cv.drawRect(skia.Rect(-100 + i * 140, FLY + j * 140, 40 + i * 140, FLY + 140 + j * 140), fillp(MOSS))
        draw(cv, rrect(-40, FLY - 20, 1120, FLY + 12, 6), (255, 255, 255), w=6)   # stage edge
    return f


def flat_box(label, sub, w=560, h=330, flat=None):
    """box_prop that can squash flat: flat=(t0, t1) shrinks the height to 45 px."""
    def f(cv, t):
        hh = h
        if flat:
            k = min(1, max(0, (t - flat[0]) / (flat[1] - flat[0])))
            hh = h - (h - 45) * smooth(k)
        if hh > 150:
            box_prop(label, sub, w, hh)(cv, t)
        else:
            body = poly([(-w / 2 - 40, -hh), (w / 2 + 40, -hh), (w / 2 + 50, 0), (-w / 2 - 50, 0)])
            draw(cv, body, (206, 150, 92), w=8)
    return f


def window_box(t0):
    """Close-up box front; at t0 a finger pokes through, leaving a hole with Kenji's eye peeking out."""
    base = box_prop("BOX LIFE", "(2 bedrooms!)", 620, 420)
    def f(cv, t):
        base(cv, t)
        if t >= t0:
            hx, hy = 150, -300
            draw(cv, ell(hx, hy, 62, 54), (40, 25, 30), w=6)
            if t < t0 + .5:                                   # the finger
                draw(cv, rrect(hx - 22, hy - 110 + 90 * min(1, (t - t0) / .15), hx + 22, hy + 10, 20), (255, 222, 196), w=5)
            else:
                cv.drawPath(ell(hx, hy + 4, 34, 26), fillp(WHITE))
                px = hx + 14 * math.sin(t * 3)
                cv.drawCircle(px, hy + 6, 13, fillp(INK))
            for i in range(7):                               # torn cardboard flaps
                a = i * 2 * math.pi / 7
                cv.drawPath(poly([(hx + 58 * math.cos(a), hy + 50 * math.sin(a)), (hx + 80 * math.cos(a + .2), hy + 70 * math.sin(a + .2)),
                                  (hx + 60 * math.cos(a + .4), hy + 52 * math.sin(a + .4))]), fillp((186, 130, 76)))
    return f


def phone_big(cv, t):
    sh = 8 * math.sin(t * 60) if int(t * 3) % 2 == 0 else 0
    cv.save(); cv.translate(sh, 0); cv.rotate(10)
    draw(cv, rrect(-120, -220, 120, 220, 30), INK, w=0)
    cv.drawRect(skia.Rect(-100, -185, 100, 175), fillp((255, 230, 120)))
    text(cv, "1-800", 0, -60, 56, MAG); text(cv, "BOXES", 0, 10, 56, MAG)
    cv.restore()


def phone_hand(cv, hr, hl, t):
    x, y = hr
    draw(cv, rrect(x - 22, y - 70, x + 22, y + 20, 10), INK, w=0)
    cv.drawRect(skia.Rect(x - 16, y - 60, x + 16, y + 10), fillp((255, 230, 120)))


def tag_fp(s):
    def f(cv, t):
        draw(cv, rrect(-200, -36, 200, 36, 10), WHITE, w=5)
        text(cv, s, 0, 4, 40, INK, path=CB)
    return f


def in_box(who, x, y, s, flip=False, seed=.4):
    h = Human(who, x, y, s, flip=flip, seed=seed); h.z = 3; return h


# ---------------------------------------------------------------- scenes
def s0(loop=False):
    """Hook: a box slams onto the stage, Kenji bursts up out of it cheering, $19.99 burst. (Loop: a tiny SHOEBOX.)"""
    acts = []
    if not loop:
        bx = Prop(box_prop("BOX LIFE", None, 600, 330), 560, 0, 1.0, z=5)
        bx.y.k = [(0, BOXY - 60), (.25, BOXY), (.33, BOXY - 15), (.45, BOXY)]
        k = in_box(KENJI, 560, 0, .72)
        k.y.k = [(0, 1560), (.25, 1690), (.55, 1560), (.9, 1700), (1.4, 1620), (1.8, 1700), (2.3, 1640), (2.7, 1700)]
        k.at(-1, pose="cheer", expr="shout", talk=1.4).at(1.6, pose="present", expr="joy", talk=1.0)
        k.look.k = [(0, (.4, -.4))]
        b = Prop(burst("$19.99", 80, 140), 860, 1250, 1.0, z=6); jig(b, 8, .25, 14)
        p = Pigeon(930, FLY + 20, .42, flip=True, seed=.2); p.z = 4
        acts = [k, bx, b, p, pow_(.25, 560, BOXY - 60, .5)]
        items = [dict(big("WHY RENT?", 0, 300, 200), pop=False), dict(big("LIVE IN A BOX!", 0, 480, 160, YELLOW), pop=False),
                 cap("(the pigeon evicted him.)", 1.2, 650, 56, bg=WHITE)]
        cam = Cam((540, 1300, 1.1), (545, 1290, 1.16), shake=(.25, .55, 14))
    else:
        bx = Prop(box_prop("SHOEBOX", None, 380, 200), 560, BOXY, 1.0, z=5)
        k = in_box(KENJI, 470, 1690, .62)
        k.at(-1, pose="cold", expr="worried")
        k.rot.k = [(j * .16, 3 if j % 2 else -3) for j in range(24)]
        g = in_box(GERALD, 660, 1700, .62, flip=True, seed=.7)
        g.at(-1, pose="cold", expr="sad").at(1.2, pose="shrug", expr="worried", talk=.6)
        c = Cat(560, BOXY - 200, .38, seed=.3); c.z = 6; c.at(-1, expr="smug").at(1.6, expr="sleep")
        p = Pigeon(930, FLY + 20, .42, flip=True, seed=.2); p.z = 4
        acts = [k, g, bx, c, p]
        items = [big("NEW HOME:", 0, 300, 180, until=1.3), big("A SHOEBOX.", 0, 480, 180, YELLOW, until=1.3),
                 CS(["WOULD YOU LIVE", "IN A BOX?"], 1.3, 470, 84)]
        cam = Cam((540, 1300, 1.1), (545, 1290, 1.16))
    return Scene(D[6] if loop else D[0], bg=[(1.0, studio())], actors=acts, vig=50, items=items, cam=cam)


def s1():
    """2 BEDROOMS! Gerald pops up out of the same box; they bonk heads. (it's one box.)"""
    T = 1.4
    bx = Prop(box_prop("BOX LIFE", None, 700, 330), 540, BOXY, 1.0, z=5)
    k = in_box(KENJI, 360, 1700, .7)
    k.at(-1, pose="present", expr="joy", talk=1.2).at(T, pose="facepalm", expr="shock")
    k.x.k = [(0, 360), (T - .2, 360), (T, 440), (T + .25, 330)]
    g = in_box(GERALD, 720, 0, .7, flip=True, seed=.7)
    g.y.k = [(0, 2300), (.5, 2300), (.8, 1690), (.95, 1720)]
    g.x.k = [(0, 720), (T - .2, 720), (T, 640), (T + .25, 750)]
    g.at(-1, pose="cheer", expr="joy").at(T, pose="facepalm", expr="shock")
    g.hidden = [(-99, .55)]
    st = Prop(lambda cv, t: [cv.drawCircle(60 * math.cos(t * 8 + i * 2.1), -20 * math.sin(t * 8 + i * 2.1), 14, fillp(YELLOW)) for i in range(3)],
              540, 1180, 1.0, z=7); st.hidden = [(-99, T + .1)]
    return Scene(D[1], bg=[(1.0, studio())], actors=[k, g, bx, st, pow_(T, 540, 1260, .6)], vig=50,
                 cam=Cam((540, 1320, 1.08), (540, 1300, 1.14), shake=(T, T + .3, 12)),
                 items=[big("2 BEDROOMS!", 0, 330, 200), cap("(it's one box.)", T + .1, 520, 62, bg=WHITE)])


def s2():
    """BUT WAIT! THERE'S MORE! Close-up: a finger pokes a hole in the box: FREE WINDOW! *window = hole."""
    T = 1.3
    bx = Prop(window_box(T), 540, 1820, 1.25, z=3)
    jig(bx, 1.2, .1, 40)
    return Scene(D[2], bg=[(1.0, rays(LIME, (230, 255, 150), cx=540, cy=1300))], actors=[bx, pow_(T + .05, 730, 1450, .5)],
                 vig=60, cam=Cam((540, 1150, 1.0), (540, 1170, 1.07), shake=(T, T + .3, 12)),
                 items=[big("BUT WAIT!", 0, 320, 210, until=T), big("THERE'S MORE!", 0, 500, 170, YELLOW, until=T),
                        big("FREE WINDOW!", T, 360, 180, YELLOW), cap("*window = hole.", T + .6, 560, 56, bg=WHITE)])


def s3():
    """PROBLEM: CATS. Mochi drops into the box from above; Kenji's arm gets shoved out the side. Smug close-up."""
    c = Cat(540, 0, 1.0, seed=.3); c.z = 2
    c.y.k = [(0, -300), (.35, 1560), (.45, 1600), (.6, 1580)]
    c.at(-1, expr="shock").at(.5, expr="smug").at(1.8, expr="sleep")
    bx = Prop(box_prop("BOX LIFE", None, 760, 380), 540, 1960, 1.3, z=3)
    return Scene(D[3], bg=[(1.0, rays((60, 170, 230), (160, 225, 255), cx=540, cy=1250))], actors=[c, bx, pow_(.38, 540, 1250, .6)],
                 vig=60, cam=Cam((540, 1100, 1.0), (540, 1120, 1.06), shake=(.35, .6, 14)),
                 items=[big("PROBLEM:", .3, 320, 200), big("CATS.", .3, 500, 230, YELLOW),
                        cap("(the cat moved in.)", 1.0, 680, 60, bg=WHITE)])


def s4():
    """CALL NOW! A ringing 1-800-BOXES phone, then the first caller: MOM, on orange rays, phone at her ear."""
    T = 1.1
    ph = Prop(phone_big, 540, 1260, 1.2, z=3); ph.hidden = [(T, 99)]
    m = Human(MOM, 540, 1960, 1.0, seed=.5); m.z = 3; m.hidden = [(-99, T)]
    m.prop.set(-1, phone_hand)
    m.at(-1, pose="phone", expr="smile").at(T + .5, pose="phone", expr="intense", talk=1.2)
    return Scene(D[4], bg=[(1.0, rays((255, 140, 40), (255, 210, 120), cx=540, cy=1250))], actors=[ph, m], vig=70,
                 cam=Cam((540, 1100, 1.0), (540, 1110, 1.06), shake=(0, T, 6)),
                 items=[big("CALL NOW!", 0, 360, 230, until=T),
                        big("FIRST CALLER:", T, 320, 170), big("MOM.", T, 500, 230, YELLOW),
                        cap('"I\'LL TAKE IT!"', T + .5, 690, 64, bg=WHITE)])


def s5():
    """Mom marches on set, stomps the box flat (Kenji and Gerald spill out), and drags it off: SHE'S RECYCLING IT."""
    T = 1.15   # stomp lands
    bx = Prop(flat_box("BOX LIFE", None, 640, 330, flat=(T - .05, T + .1)), 560, BOXY, 1.0, z=5)
    bx.x.k = [(0, 560), (T + 1.0, 560), (D[5], 1000)]
    k = in_box(KENJI, 400, 1700, .66)
    k.at(-1, pose="hips", expr="smile").at(T - .5, pose="panic", expr="shock").at(T + .1, x=230, y=1820, move=.3, pose="panic", expr="shout", talk=.8)
    g = in_box(GERALD, 690, 1700, .66, flip=True, seed=.7)
    g.at(-1, pose="hips", expr="smile").at(T - .5, pose="panic", expr="shock").at(T + .1, x=330, y=1840, move=.35, pose="facepalm", expr="sad")
    m = Human(MOM, 0, 0, .72, flip=True, seed=.5); m.z = 6
    m.x.k = [(0, 1250), (.7, 760), (T + 1.0, 760), (D[5], 1180)]
    m.y.k = [(0, FLY + 40), (.75, FLY + 40), (.95, FLY - 260), (T, BOXY - 30), (T + .9, BOXY - 30), (T + 1.0, FLY + 40)]
    m.walks += [(0, .7), (T + 1.0, D[5])]
    m.at(-1, pose="hips", expr="angry").at(.8, pose="cheer", expr="shout").at(T + .2, pose="hold", expr="smug", talk=.6)
    return Scene(D[5], bg=[(1.0, studio())], actors=[k, g, bx, m, pow_(T, 600, BOXY - 80, .7)], vig=50,
                 cam=Cam((560, 1320, 1.06), (580, 1330, 1.12), shake=(T, T + .35, 16)),
                 items=[big("SHE'S", T + .1, 300, 190), big("RECYCLING IT.", T + .1, 480, 170, YELLOW),
                        cap("(it was her box.)", T + .9, 660, 60, bg=WHITE)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s0(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("entertainer", 0, s[1], style="jolly", bpm=190)
    m.cue("entertainer", s[1], s[2], style="sneaky", bpm=190)
    m.cue("tell", s[2], s[3], style="triumph", bpm=200)
    m.cue("entertainer", s[3], s[4], style="musicbox", bpm=170, minor=True)
    m.cue("tell", s[4], s[5], style="tension", bpm=210, minor=True)
    m.cue("tell", s[5], s[6], style="triumph", bpm=220)
    m.cue("entertainer", s[6], end, style="jolly", bpm=190)
    m.sfx("slam", .25, .7); m.sting(.3, "fanfare", .35); m.sting(1.2, "ding", .3)
    m.sfx("pop", s[1] + .75, .5); m.sfx("thud", s[1] + 1.4, .7); m.sting(s[1] + 1.5, "sad", .3)
    m.sting(s[2] + .1, "fanfare", .35); m.sfx("pop", s[2] + 1.3, .7); m.sting(s[2] + 1.9, "ding", .3)
    m.sfx("whoosh", s[3] + .05, .4); m.sfx("thud", s[3] + .38, .6); meow(m, s[3] + .9, .6)
    for j in range(4): m.sting(s[4] + .1 + j * .27, "ding", .18)
    m.sting(s[4] + 1.2, "chime", .4)
    m.sfx("whoosh", s[5] + .85, .4); m.sfx("boom", s[5] + 1.15, .8); m.sting(s[5] + 1.3, "fanfare", .4); m.sting(s[5] + 2.2, "sad", .3)
    coo(m, s[6] + .6, .3); meow(m, s[6] + 1.7, .3); m.sting(s[6] + 1.4, "question", .35)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep119", scenes, score, check="--check" in sys.argv)
