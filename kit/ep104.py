import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle

# Part 104: THE BOX IS BARKING. FORMAT: Mochi's POV (first-person captions, Kenji barely speaks).
# Pays off Part 103's tease ("what is really in the shaking box this year"): grown Kenji asked Santa for a dog AGAIN.
# Mochi sits on the shaking box "for safety". PLAN 1: push it out into the snow; four paws pop out of the box and it
# walks back in. PLAN 2: hiss at it; the box goes "BORK." and Mochi shoots up in fright. Kenji opens it: a real
# puppy (first real dog in the series). Twist: the puppy runs straight past Kenji to MOM: she wrote Santa a letter too.
# Loop: the same den and framing as frame 1, the puppy is back inside the box (it wags, so the box shakes) and Mochi
# sits on it again: "(fine. it can stay.)". Ending: Mom wins. Comment prompt: how did your pets meet?

D = [3.0, 3.0, 3.4, 3.0, 3.0, 3.4, 3.6]
SNB = Snow(40, seed=1041)
SNF = Snow(60, seed=1042, near=True)
LILAC, EMER = (176, 150, 214), (30, 140, 110)
FLY = 1700
GOLD = (236, 176, 92)
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"


def den(cv, t):
    """Lilac den, emerald floor, red rug, snowy window, string lights, the tree."""
    room(cv, t, wall=LILAC, floor=EMER, y=FLY - 100, window=True, night=True)
    for i in range(7):      # wallpaper stripes
        x = 60 + i * 170
        cv.drawRect(skia.Rect(x, 0, x + 40, FLY - 100), fillp((196, 172, 230), 140))
    draw(cv, ell(560, FLY + 40, 470, 70), (210, 50, 70), w=6)          # rug
    string_lights(cv, t, [(40, 200), (540, 280), (1040, 200)], sag=40, n_per=7, seed=4)
    xmas_tree(cv, t, 950, FLY - 60, .85)


def porch(cv, t):
    """Mint house front on a navy-to-teal snowy night."""
    sky(cv, (14, 22, 60), (40, 110, 130), 0, FLY)
    stars(cv, t, 60, 41, 900)
    moon(cv, 200, 280, 70)
    house(cv, t, x0=380, y0=FLY - 10, w=760, h=900, wall=(170, 228, 200), roof=(200, 60, 70), door=(250, 200, 70))
    lamp_post(cv, t, 140, FLY, 760)
    ground(cv, FLY, (235, 242, 255), (190, 205, 235))
    snow_piles(cv, FLY + 60, seed=6)


def letter(cv, t):
    draw(cv, rrect(-170, -230, 170, 230, 14), (252, 248, 236), w=7)
    text(cv, "DEAR SANTA:", 0, -130, 54, INK, path=CB)
    text(cv, "1 DOG.", 0, -30, 80, (200, 40, 50), path=CB)
    text(cv, "(not a cat)", 0, 70, 44, INK, path=CB)
    text(cv, "- Kenji, 27", 0, 160, 40, INK, path=CB)


def walking_box(lab, sub, legs_from=1e9, w=520, h=300):
    """Gift box; after legs_from four puppy paws poke out under it and trot."""
    top = box_prop(lab, sub, w, h)

    def f(cv, t):
        if t >= legs_from:
            for i, x in enumerate((-170, -60, 60, 170)):
                ph = math.sin((t - legs_from) * 18 + i * 1.7)
                draw(cv, rrect(x - 26, -50 + 10 * ph, x + 26, 8 + 6 * ph, 20), GOLD, w=6)
            cv.save(); cv.translate(0, -48); top(cv, t); cv.restore()
        else:
            top(cv, t)
    return f


def puppy_draw(cv, t, wag=1.0):
    """A small gold puppy, origin at the feet, about 330 px tall."""
    shadow(cv, 0, 0, 140)
    tl = math.sin(t * 20) * 0.5 * wag
    cv.save(); cv.translate(-120, -120); cv.rotate(math.degrees(-0.9 + tl))
    draw(cv, rrect(-14, -110, 14, 0, 14), GOLD, w=6); cv.restore()
    draw(cv, ell(0, -110, 135, 90), GOLD, w=7)                                # body
    cv.drawPath(ell(30, -90, 70, 50), fillp((252, 236, 210)))
    for x in (-80, -20, 50, 100):
        draw(cv, rrect(x - 22, -60, x + 22, 0, 18), GOLD, w=6)
    hy = -230 + 6 * math.sin(t * 6)
    for sd in (-1, 1):                                                        # floppy ears
        cv.save(); cv.translate(70 + sd * 72, hy - 20); cv.rotate(sd * (18 + 6 * math.sin(t * 9)))
        draw(cv, ell(0, 50, 34, 70), (160, 100, 50), w=6); cv.restore()
    draw(cv, ell(70, hy, 100, 88), GOLD, w=7)                                 # head
    draw(cv, ell(100, hy + 40, 50, 34), (252, 236, 210), w=5)                 # muzzle
    cv.drawPath(ell(108, hy + 20, 18, 13), fillp(INK))                       # nose
    for x in (40, 125):
        cv.drawPath(ell(x, hy - 20, 15, 19), fillp(INK))
        cv.drawCircle(x + 5, hy - 27, 6, fillp(WHITE))
    draw(cv, ell(100, hy + 78, 16, 22), (240, 90, 110), w=4)                 # tongue


def puppy(x, y, s, flip=False):
    p = Prop(lambda cv, t: puppy_draw(cv, t), x, y, s)
    if flip:
        p.flip.set(-1, True)
    return p


def shake(p, t0, t1, amp=6, step=.09):
    ks = []; t = t0; i = 0
    while t < t1:
        ks.append((t, amp if i % 2 else -amp)); t += step; i += 1
    ks.append((t1, 0)); p.rot.k = ks


def bark(cv, t):
    text(cv, "BORK.", 0, 0, 150, RED, stroke=14, scol=INK)


def s0():
    """Hook: Mochi in a Santa hat bounces on top of a shaking, barking box; Kenji reaches for it."""
    b = Prop(walking_box("TO: KENJI", "(it barks)"), 640, FLY + 20, .8, z=3); shake(b, 0, D[0], 6)
    c = Cat(640, FLY - 220, .42, flip=True, hat="santa", seed=.3); c.z = 5
    c.y.k = [(i * .18, FLY - 220 - (24 if i % 2 else 0)) for i in range(18)]
    c.at(-1, expr="stare"); c.look.k = [(0, (-.3, .3))]
    k = Human(KENJI, 220, FLY + 40, .62, seed=.4); k.z = 4
    k.at(-1, pose="present", expr="joy", talk=.5).at(1.6, pose="beg", expr="worried")
    k.look.k = [(0, (.9, -.2))]
    return Scene(D[0], bg=[(.9, den)], actors=[b, c, k], vig=40,
                 cam=Cam((520, 1280, 1.05), (540, 1300, 1.12), shake=(0, D[0], 3)),
                 items=[dict(big("THE BOX IS BARKING.", 0, 330, 165), pop=False),
                        dict(cap("(I'm sitting on it. for safety.)", 0, 520, 60, bg=WHITE), pop=False)])


def s1():
    """Kenji shows the letter: DEAR SANTA: 1 DOG (not a cat). Mochi glares."""
    k = Human(KENJI, 330, 2100, 1.05, seed=.4); k.z = 3
    k.at(-1, pose="present", expr="joy", talk=.8).at(1.5, pose="shrug", expr="smug")
    k.look.k = [(0, (.9, 0))]
    lt = Prop(letter, 0, 0, 1.0, z=5)
    lt.x.k = [(0, 640), (1.5, 660)]; lt.y.k = [(0, 2100), (.4, 1450), (1.5, 1430)]
    lt.rot.k = [(0, -30), (.4, 6), (1.0, -3), (1.5, 4)]
    c = Cat(860, 2010, .55, flip=True, hat="santa", seed=.3); c.z = 6
    c.at(-1, expr="stare").at(1.6, expr="shock"); c.look.k = [(0, (-.9, -.3))]
    return Scene(D[1], bg=[(1.0, rays((220, 60, 160), (250, 130, 200), 480, 1300))], actors=[k, lt, c], vig=30,
                 cam=Cam((500, 1260, 1.0), (500, 1270, 1.06)),
                 items=[big("HE ASKED FOR A DOG.", 0, 330, 165), big("AGAIN.", .5, 500, 220, YELLOW),
                        cap("(I am RIGHT HERE.)", 1.6, 690, 70, bg=WHITE)])


def s2():
    """PLAN 1: return to sender. Mochi shoves the box onto the snowy porch; paws pop out and it trots back in."""
    T = 1.4
    b = Prop(walking_box("TO: KENJI", "(it barks)", legs_from=T), 0, FLY + 20, .7, z=3)
    b.x.k = [(0, 560), (.9, 860), (T, 860), (D[2], 260)]
    shake(b, T, D[2], 3, .07)
    c = Cat(0, FLY + 20, .42, flip=True, hat="santa", seed=.3); c.z = 4
    c.x.k = [(0, 280), (.9, 560), (T, 560), (T + .4, 420)]
    c.at(-1, expr="neutral", walk=.9).at(.9, expr="smug").at(T + .2, expr="shock")
    c.y.k = [(0, FLY + 20), (T + .2, FLY + 20), (T + .35, FLY - 120), (T + .6, FLY + 20)]
    c.look.k = [(0, (.9, 0)), (T, (.9, 0)), (T + .4, (-.9, 0))]
    return Scene(D[2], bg=[(.9, porch), (1.0, SNB)], actors=[b, c], fg=[SNF], vig=40,
                 cam=Cam((540, 1300, 1.0), (500, 1300, 1.06)),
                 items=[big("PLAN 1: RETURN IT.", 0, 330, 170, until=T), big("IT GREW LEGS.", T, 330, 200, YELLOW),
                        cap("(and came back in.)", T + .7, 520, 66, bg=WHITE)])


def s3():
    """PLAN 2: scare it. Mochi hisses at the box; the box barks; Mochi shoots straight up."""
    T = 1.2
    b = Prop(walking_box("TO: KENJI", "(it barks)"), 760, 1900, 1.0, z=3); shake(b, T, T + .8, 9, .06)
    c = Cat(0, 0, .62, hat="santa", seed=.3); c.z = 4
    c.x.k = [(0, 330)]; c.y.k = [(0, 1900), (T, 1900), (T + .3, 1250), (T + .8, 1300), (D[3], 1290)]
    c.at(-1, expr="smug", talk=1.0).at(T, expr="shock"); c.look.k = [(0, (.9, .2))]
    br = Prop(bark, 0, 0, 1.0, z=6); br.x.k = [(0, 760)]; br.y.k = [(0, 1500)]; br.at(-1, hide=T)
    br.rot.k = [(T, -8), (T + .1, 6), (T + .2, -4), (T + .3, 0)]
    return Scene(D[3], bg=[(1.0, rays((120, 200, 40), (190, 240, 110), 480, 1300))], actors=[b, c, br, pow_(T, 760, 1520, .5)], vig=30,
                 cam=Cam((500, 1260, 1.0), (500, 1250, 1.05), shake=(T, T + .4, 12)),
                 items=[big("PLAN 2: HISS.", 0, 330, 200), big('"HSSSS!"', .2, 500, 170, YELLOW, until=T),
                        cap("(I lost.)", T + .8, 690, 76, bg=WHITE)])


def s4():
    """Kenji opens the box: a real puppy pops out. Kenji cheers. Mochi: here we go."""
    T = .7
    p = puppy(620, FLY + 20, .9); p.z = 3
    p.y.k = [(0, FLY + 120), (T, FLY + 120), (T + .3, FLY - 160), (T + .55, FLY + 20)]
    b = Prop(box_prop("TO: KENJI", "", 520, 220), 620, FLY + 40, .8, z=4)
    b.x.k = [(0, 620)]; b.y.k = [(0, FLY + 40), (T, FLY + 40), (T + .4, FLY + 900)]
    k = Human(KENJI, 230, FLY + 40, .66, seed=.4); k.z = 5
    k.at(-1, pose="present", expr="worried").at(T + .3, pose="cheer", expr="joy", talk=1.0)
    k.look.k = [(0, (.9, 0))]
    c = Cat(960, FLY + 30, .4, flip=True, hat="santa", seed=.3); c.z = 6; c.at(-1, expr="stare")
    c.look.k = [(0, (-.9, 0))]
    return Scene(D[4], bg=[(.9, den)], actors=[p, b, k, c, sparkle(T + .3, 620, FLY - 300, seed=4)], vig=40,
                 cam=Cam((540, 1300, 1.12), (540, 1320, 1.04), shake=(T, T + .3, 8)),
                 items=[big("HE OPENED IT.", 0, 330, 200, until=T + .3), big('"A DOG!!"', T + .3, 330, 230, YELLOW),
                        cap("(here we go.)", T + 1.2, 520, 70, bg=WHITE)])


def s5():
    """Twist: the puppy runs right past Kenji's open arms to MOM. She wrote Santa a letter too."""
    T = .5
    p = puppy(0, FLY + 20, .8, flip=True); p.z = 4
    p.x.k = [(0, 820), (T, 820), (T + 1.0, 330)]
    p.y.k = [(0, FLY + 20), (T + .5, FLY - 120), (T + 1.0, FLY - 150)]
    m = Human(MOM, 300, FLY + 40, .72, seed=.6); m.z = 3
    m.at(-1, pose="hold", expr="smile").at(T + 1.0, pose="hold", expr="joy", talk=1.6)
    k = Human(KENJI, 640, FLY + 40, .66, flip=True, seed=.4); k.z = 5
    k.at(-1, pose="present", expr="joy").at(T + .5, pose="shrug", expr="shock").at(T + 1.4, expr="sad")
    k.look.k = [(0, (.9, 0)), (T + .6, (-.9, 0))]
    c = Cat(950, FLY + 30, .38, flip=True, hat="santa", seed=.3); c.z = 6; c.at(-1, expr="neutral").at(T + 1.6, expr="smug")
    return Scene(D[5], bg=[(.9, den)], actors=[m, p, k, c], vig=40,
                 cam=Cam((520, 1300, 1.05), (480, 1290, 1.1)),
                 items=[big("IT RAN TO...", 0, 330, 210, until=T + 1.0), big("MOM.", T + 1.0, 330, 260, YELLOW),
                        cap('"I WROTE TO SANTA TOO, HONEY."', T + 1.5, 520, 54, bg=WHITE)])


def s6():
    """Loop: frame-1 den and framing. The puppy is back in its box (it wags, the box shakes); Mochi sits on it again."""
    b = Prop(walking_box("TO: MOM", "(it wags)"), 640, FLY + 20, .8, z=3); shake(b, 0, D[6], 6)
    c = Cat(640, FLY - 220, .42, flip=True, hat="santa", seed=.3); c.z = 5
    c.y.k = [(i * .18, FLY - 220 - (24 if i % 2 else 0)) for i in range(22)]
    c.at(-1, expr="sleep").at(2.0, expr="smug")
    k = Human(KENJI, 220, FLY + 40, .62, seed=.4); k.z = 4
    k.at(-1, pose="beg", expr="sad", talk=.6)
    k.look.k = [(0, (.9, -.2))]
    return Scene(D[6], bg=[(.9, den)], actors=[b, c, k], vig=40,
                 cam=Cam((540, 1300, 1.12), (520, 1280, 1.05), shake=(0, D[6], 3)),
                 items=[big("MOM WON THE DOG.", 0, 330, 180), cap("(fine. it can stay.)", .5, 520, 64, bg=WHITE),
                        CS(["HOW DID YOUR", "PETS MEET?"], 1.6, 690, 70)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6()]


def woof(m, t, g=.5):
    coo(m, t, g, f0=520)


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("deck_the_halls", 0, s[1], style="sneaky", bpm=212)
    m.cue("we_wish_you", s[1], s[2], style="jolly", bpm=220)
    m.cue("god_rest_ye", s[2], s[2] + 1.4, style="sneaky", bpm=190); m.cue("jingle_bells", s[2] + 1.4, s[3], style="tension", bpm=248)
    m.cue("carol_of_the_bells", s[3], s[4], style="tension", bpm=236, minor=True)
    m.cue("joy_to_the_world", s[4], s[5], style="triumph", bpm=210)
    m.cue("silent_night", s[5], s[5] + 1.5, style="musicbox", bpm=100, minor=True); m.cue("we_wish_you", s[5] + 1.5, s[6], style="triumph", bpm=214)
    m.cue("deck_the_halls", s[6], end, style="sneaky", bpm=212)
    woof(m, .4, .5); woof(m, 1.8, .45); meow(m, 2.3, .4)
    m.sting(s[1] + 1.7, "sad", .4)
    m.sfx("whoosh", s[2] + .2, .4); m.sfx("pop", s[2] + 1.4, .4); m.sting(s[2] + 1.6, "question", .4)
    meow(m, s[3] + .3, .6); woof(m, s[3] + 1.2, .8); m.sfx("boom", s[3] + 1.2, .5); m.sting(s[3] + 2.0, "sad", .4)
    m.sfx("pop", s[4] + .7, .5); woof(m, s[4] + 1.0, .5); m.sting(s[4] + 1.1, "fanfare", .5)
    m.sfx("whoosh", s[5] + .6, .5); woof(m, s[5] + 1.5, .5); m.sting(s[5] + 1.6, "sad", .45)
    woof(m, s[6] + .8, .35); meow(m, s[6] + 2.2, .35); m.sting(s[6] + 1.6, "question", .4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep104", scenes, score, check="--check" in sys.argv)
