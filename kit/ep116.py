import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo
from ep115 import door_draw

# Part 116: LOCKED OUT. AGAIN. FORMAT: Flashback. Pays off Part 115's tease (Kenji, locked out, tries to get back
# into his own house / Gerald explains why he lives there now). Night, Kenji pounds on his own front door; Mochi
# watches from the window. He remembers 3 YEARS AGO: locked out in the rain, a wet box on the step meows, he gives
# the kitten his last fry, the kitten squeezes through the mail slot and OPENS THE DOOR from inside. Back to now:
# "like old times, buddy?" The door opens... Gerald, in Kenji's robe: "OH. YOU LIVE HERE?" SLAM. Loop: frame-1
# framing, Kenji knocking, Mochi eating the fry in the window. Ending: Gerald wins. Prompt: how did you meet your pet?

music.CAROLS["lullaby"] = dict(meter=3, tonic=7, melody=music.mel(   # Brahms, "Wiegenlied" Op. 49 No. 4 (1868)
    "B4:.5 B4:.5 D5:2 B4:.5 B4:.5 D5:2 B4:.5 D5:.5 G5:1 F#5:1.5 E5:.5 E5:1 D5:1 "
    "A4:.5 B4:.5 C5:1 A4:1 A4:.5 B4:.5 C5:2 A4:.5 C5:.5 F#5:.5 E5:.5 D5:1 F#5:1 G5:2"),
    chords=music.chords("G:3 G:3 G:3 D:3 D:3 D:3 D7:3 G:3"))
music.CAROLS["ode"] = dict(meter=4, tonic=2, melody=music.mel(       # Beethoven, "Ode to Joy" (1824)
    "F#4:1 F#4:1 G4:1 A4:1 A4:1 G4:1 F#4:1 E4:1 D4:1 D4:1 E4:1 F#4:1 F#4:1.5 E4:.5 E4:2"),
    chords=music.chords("D:4 A:4 D:4 A:4"))

D = [3.2, 3.4, 3.2, 3.4, 3.6, 3.6]
FLY = 1640
NAVY, BRICK, TEAL, SEPIA = (30, 35, 80), (205, 95, 70), (60, 190, 180), (190, 140, 70)
RAIN = Rain(150, seed=116)


def facade(wall=BRICK, night=True):
    """Front of the house at night: brick wall, porch step, lit window on the right (Mochi sits in it)."""
    def f(cv, t):
        sky(cv, NAVY, shade(NAVY, .7), 0, FLY)
        stars(cv, t, n=60, seed=116, y1=500)
        draw(cv, rrect(-100, 380, 1200, FLY, 0), wall, w=8)
        for j in range(18):
            y = 400 + j * 70
            for i in range(10):
                x = -80 + i * 140 + (70 if j % 2 else 0)
                cv.drawPath(rrect(x, y, x + 120, y + 56, 4), strokep(shade(wall, .78), 4))
        draw(cv, poly([(-140, 400), (1220, 400), (1180, 330), (-100, 330)]), (60, 50, 70), w=8)
        glow(cv, 1000, 720, 260, (255, 200, 110), 120)
        draw(cv, rrect(-40, 560, 480, 960, 8), (255, 214, 140), w=8)        # window (right of the door, to the left)
        cv.drawPath(rrect(-20, 580, 460, 940, 4), fillp((255, 230, 170)))
        glow(cv, 220, 760, 240, (255, 240, 200), 90)
        draw(cv, rrect(-60, FLY - 60, 1200, FLY + 20, 0), (150, 150, 165), w=6)  # porch step
        ground(cv, FLY + 20, (90, 95, 120), (60, 60, 90))
        glow(cv, 760, 560, 90, (255, 240, 170), 140)                       # porch light
        draw(cv, ell(760, 560, 34, 40), (255, 245, 190), w=5)
    return f


def sill(cv, t):
    """Window frame bars drawn over Mochi."""
    cv.drawPath(poly([(220, 580), (220, 940)], close=False), strokep(INK, 10))
    draw(cv, rrect(-60, 930, 500, 975, 6), (240, 230, 220), w=6)


def flash_grade():
    return (SEPIA[0], SEPIA[1], SEPIA[2], 70)


def wet_box(cv, t):
    wob = 6 * math.sin(t * 14) if 0.9 < t < 1.6 else 0
    cv.save(); cv.rotate(wob)
    draw(cv, rrect(-150, -180, 150, 0, 8), (200, 150, 90), w=7)
    draw(cv, poly([(-150, -180), (-200, -250), (-40, -200)]), (215, 165, 100), w=6)
    draw(cv, poly([(150, -180), (200, -250), (40, -200)]), (215, 165, 100), w=6)
    text(cv, "FREE?", 0, -80, 54, INK, path=ARCH)
    cv.restore()


def fry(cv, hr, hl, t):
    x, y = hr
    cv.save(); cv.translate(x, y); cv.rotate(-25)
    draw(cv, rrect(-12, -110, 12, 10, 5), (255, 205, 70), w=5)
    cv.restore()


def fry_prop(cv, t):
    draw(cv, rrect(-12, -60, 12, 60, 5), (255, 205, 70), w=5)


def slot_glow(cv, t):
    draw(cv, rrect(-90, -18, 90, 18, 6), (40, 30, 30), w=5)


def robe(base):
    return dict(base, top=(240, 120, 170), top_sh=(205, 90, 140))


def street_scene(dur, actors, items, open_k=lambda t: 0.0, knock=None, cam=None, flash=False, rain=False):
    dr = Prop(door_draw(open_k=open_k, knock=knock), 760, FLY - 40, 1.0, z=1)
    fr = Prop(sill, 0, 0, 1.0, z=8)
    return Scene(dur, bg=[(1.0, facade(SEPIA if flash else BRICK))], actors=[dr, fr] + actors,
                 fg=[RAIN] if rain else [], items=items, grade=flash_grade() if flash else None, vig=60,
                 cam=cam or Cam((540, 1250, 1.0), (545, 1255, 1.03)))


def s0(loop=False):
    """Hook: Kenji pounds on his own front door; Mochi watches smugly from the window."""
    k = Human(KENJI, 520, FLY + 90, .62, seed=.4); k.z = 5
    k.at(-1, pose="beg", expr="shout", talk=1.4).at(1.8, pose="panic", expr="worried")
    k.look.k = [(0, (.9, -.2)), (1.8, (-.9, -.6))]
    k.rot.k = [(j * .15, 4 if j % 2 else -4) for j in range(24)]
    c = Cat(220, 935, .36, seed=.3); c.z = 6
    knocks = [.15, .45, .75, 1.05, 1.35]
    if not loop:
        c.at(-1, expr="stare").at(1.9, expr="smug")
        items = [dict(big("LOCKED OUT.", 0, 330, 190), pop=False),
                 dict(big("AGAIN.", 0, 510, 210, YELLOW), pop=False),
                 cap("(of his own house.)", 1.9, 1180, 58, bg=WHITE)]
        return street_scene(D[0], [k, c], items, knock=knocks)
    c.at(-1, expr="happy")
    fp = Prop(fry_prop, 300, 850, .7, z=7); fp.rot.k = [(0, -30), (1, -10), (2, -30), (3, -10)]
    items = [big("LOCKED OUT.", 0, 330, 190), big("AGAIN.", .2, 510, 210, YELLOW, until=2.0),
             CS(["HOW DID YOU", "MEET YOUR PET?"], 2.0, 560, 70)]
    return street_scene(D[5], [k, c, fp], items, knock=knocks)


def s1():
    """Flashback: 3 YEARS AGO. Kenji sits on the step in the rain. A wet box next to him meows."""
    k = Human(dict(KENJI, top=(90, 120, 200), top_sh=(70, 95, 170)), 420, FLY + 90, .6, seed=.5); k.z = 5
    k.at(-1, pose="cold", expr="sad").at(1.5, pose="shrug", expr="shock").at(2.4, pose="point", expr="joy")
    k.look.k = [(0, (0, .3)), (1.5, (.9, .2))]
    bx = Prop(wet_box, 800, FLY + 100, .9, z=6)
    items = [dict(big("3 YEARS AGO...", 0, 330, 160, YELLOW), pop=False),
             cap("(same door. same guy.)", .6, 520, 58, bg=WHITE, until=1.5),
             big("*MEOW*", 1.5, 520, 170)]
    return street_scene(D[1], [k, bx], items, flash=True, rain=True,
                        cam=Cam((560, 1350, 1.12), (600, 1380, 1.2)))


def s2():
    """Close-up: a tiny wet kitten (Mochi) pops out; Kenji gives it his last fry."""
    k = Human(dict(KENJI, top=(90, 120, 200), top_sh=(70, 95, 170)), 300, FLY + 480, 1.0, seed=.5); k.z = 4
    k.prop.set(-1, fry)
    k.at(-1, pose="hold", expr="smile", talk=.8).at(1.6, pose="hold", expr="joy")
    k.look.k = [(0, (.9, .4))]
    c = Cat(760, 1500, .55, flip=True, seed=.9); c.z = 5
    c.y.k = [(0, 1900), (.4, 1500)]
    c.at(-1, expr="stare").at(1.6, expr="happy")
    return Scene(D[2], bg=[(1.0, rays((245, 170, 90), (255, 225, 160), 760, 1300))], actors=[k, c, pow_(.4, 760, 1300, .5)],
                 fg=[RAIN], grade=flash_grade(), vig=40, cam=Cam((540, 1300, 1.0), (560, 1300, 1.06)),
                 items=[big("HIS LAST FRY.", 0, 330, 170), cap("(dinner AND breakfast.)", 1.6, 520, 60, bg=WHITE)])


def s3():
    """The kitten squeezes through the mail slot... and the door swings open from the inside."""
    op = lambda t: 0.0 if t < 1.6 else min(1, (t - 1.6) / .4)
    k = Human(dict(KENJI, top=(90, 120, 200), top_sh=(70, 95, 170)), 360, FLY + 90, .6, seed=.5); k.z = 5
    k.at(-1, pose="think", expr="worried").at(1.8, pose="cheer", expr="joy")
    k.look.k = [(0, (.9, -.2))]
    c = Cat(0, 0, .3, seed=.9); c.z = 6
    c.x.k = [(0, 560), (1.0, 760)]; c.y.k = [(0, FLY + 90), (.6, FLY + 90), (1.0, FLY - 360)]
    c.s.k = [(0, .3), (1.0, .3), (1.2, .05)]
    c.at(-1, walk=.6, expr="happy").at(1.2, hide=9)
    sl = Prop(slot_glow, 760, FLY - 380, 1.0, z=2)
    items = [big("THE CAT", 0, 330, 180), big("OPENED THE DOOR.", .3, 500, 140, YELLOW),
             cap("(from the inside.)", 1.8, 680, 58, bg=WHITE)]
    sc = street_scene(D[3], [k, c, sl], items, open_k=op, flash=True, rain=True,
                      cam=Cam((560, 1300, 1.08), (600, 1300, 1.14)))
    sc.actors.append(pow_(1.6, 760, FLY - 420, .5))
    return sc


def s4():
    """Now: 'Like old times, buddy?' The door opens... Gerald in Kenji's robe: OH. YOU LIVE HERE? SLAM."""
    op = lambda t: 0.0 if t < 1.2 else min(1, (t - 1.2) / .3) if t < 2.9 else max(0, 1 - (t - 2.9) / .12)
    k = Human(KENJI, 420, FLY + 90, .62, seed=.4); k.z = 5
    k.prop.set(-1, fry)
    k.at(-1, pose="hold", expr="smile", talk=1.0).at(1.4, pose="panic", expr="shock").at(3.0, pose="facepalm", expr="sad")
    k.look.k = [(0, (-.9, -.6)), (1.3, (.9, -.3))]
    c = Cat(220, 935, .36, seed=.3); c.z = 6; c.at(-1, expr="smug")
    g = Human(robe(GERALD), 0, 0, .58, flip=True, seed=.7); g.z = 3
    g.x.k = [(0, 900), (1.2, 900), (1.6, 780)]; g.y.k = [(0, FLY + 50)]
    g.s.k = [(0, 0), (1.15, 0), (1.2, .58)]
    g.at(-1, pose="wave", expr="smile", talk=1.2).at(2.6, pose="hips", expr="smug")
    items = [big('"LIKE OLD TIMES,', 0, 330, 130, until=1.3), big('BUDDY?"', 0, 480, 150, YELLOW, until=1.3),
             big('"OH. YOU LIVE HERE?"', 1.4, 480, 110, YELLOW),
             cap("(gerald, since tuesday.)", 2.1, 680, 58, bg=WHITE)]
    sc = street_scene(D[4], [k, c, g], items, open_k=op,
                      cam=Cam((560, 1280, 1.04), (600, 1300, 1.1), shake=(2.95, 3.25, 10)))
    sc.actors.append(pow_(3.0, 760, FLY - 420, .6))
    return sc


scenes = [s0(), s1(), s2(), s3(), s4(), s0(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("ode", 0, s[1], style="tension", bpm=210)
    m.cue("lullaby", s[1], s[4], style="musicbox", bpm=120)
    m.cue("ode", s[4], s[5], style="sneaky", bpm=180, minor=True)
    m.cue("ode", s[5], end, style="jolly", bpm=200)
    for kt in (.15, .45, .75, 1.05, 1.35): m.sfx("thud", kt, .45)
    m.sting(1.9, "sad", .3)
    m.sfx("wind", s[1], .25)
    meow(m, s[1] + 1.5, .6); meow(m, s[2] + .5, .5)
    m.sting(s[2] + 1.6, "chime", .35)
    m.sfx("pop", s[3] + 1.2, .4); m.sting(s[3] + 1.7, "fanfare", .4)
    m.sting(s[4] + 1.4, "question", .35); m.sfx("slam", s[4] + 2.95, .7)
    for kt in (.15, .45, .75, 1.05, 1.35): m.sfx("thud", s[5] + kt, .45)
    meow(m, s[5] + 1.8, .4); m.sting(s[5] + 2.1, "question", .3)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep116", scenes, score, check="--check" in sys.argv)
