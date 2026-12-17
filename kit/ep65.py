import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, santahat, YELLOW, RED
from ep62 import Crab
from ep63 import HatMom

# Part 65: NAUGHTY LIST LAWYER. FORMAT: Infomercial (a cheap TV lawyer ad). Clients confess (the crab's list from Part 64),
# every one of them walks away NICE, and the backdrop, the trousers and the fine print fall apart on air. The catch:
# the blame had to go somewhere, so the whole list now says KENJI and the coal piles up to his chin.

LAW = dict(KENJI, top=(44, 62, 150), top_sh=(28, 42, 112), pants=(44, 62, 150), hood=False, tie=(255, 200, 40))
PJ = dict(LAW, pants=(255, 150, 196), shoes=(255, 214, 232), sole=(236, 110, 160))
GREEN = (20, 170, 90)
GOLD = (255, 204, 70)


# ---------------------------------------------------------------- sets
def lawset(cv, t):
    """A cardboard law office: emerald shelves, gold trim, navy books."""
    cv.drawRect(skia.Rect(-200, 560, 1280, 1800), fillp((14, 120, 104)))
    for j in range(4):
        y = 860 + j * 250
        for i in range(-3, 26):
            h = 130 + (i * 53 + j * 31) % 60; c = ((200, 60, 70), (250, 190, 80), (50, 80, 180), (240, 236, 214))[(i * 3 + j) % 4]
            if (i + j * 2) % 9 == 4: continue
            draw(cv, rrect(i * 50, y - h, i * 50 + 43, y, 5), c, w=6); cv.drawRect(skia.Rect(i * 50 + 5, y - h + 22, i * 50 + 38, y - h + 32), fillp(GOLD))
        draw(cv, rrect(-200, y, 1280, y + 30, 4), (190, 130, 50), w=8)
    for x in (-30, 880): draw(cv, rrect(x, 560, x + 90, 1800, 8), (246, 240, 220), w=9); [cv.drawPath(poly([(x + 26 + k * 19, 600), (x + 26 + k * 19, 1790)], close=False), strokep((206, 190, 160), 6)) for k in range(3)]
    string_lights(cv, t, [(-60, 640), (460, 700), (1140, 640)], sag=40, n_per=8)


def studio(cv, t): sky(cv, (14, 120, 104), (14, 120, 104)); lawset(cv, t); ground(cv, 1800, (110, 60, 60), (80, 40, 50))


def laundry(cv, t):
    """What is behind the cardboard: Mom's pink laundry room."""
    room(cv, t, wall=(255, 190, 206), floor=(120, 200, 226), y=1600, window=False)
    for i in range(-1, 9): cv.drawRect(skia.Rect(i * 140, 0, i * 140 + 50, 1590), fillp(WHITE, 70))
    for k, x in enumerate((40, 620)):
        q = 5 * math.sin(t * 34 + k * 2); cv.save(); cv.translate(x + q, 1620); draw(cv, rrect(0, -370, 300, 0, 18), (250, 252, 255), w=10); draw(cv, rrect(20, -350, 280, -296, 8), (190, 206, 226), w=6)
        draw(cv, ell(150, -150, 104, 104), (110, 190, 230), w=10); cv.save(); cv.clipPath(ell(150, -150, 98, 98)); cv.translate(150, -150); cv.rotate(t * 400)
        for i, c in enumerate(((255, 90, 120), (255, 220, 80), (130, 90, 230))): cv.save(); cv.rotate(i * 120); draw(cv, ell(46, 20, 46, 30), c, w=6); cv.restore()
        cv.restore(); cv.restore()
    cv.drawPath(poly([(-60, 780), (460, 830), (1140, 770)], close=False), strokep(INK, 8))
    for i, c in enumerate(((255, 226, 90), (110, 220, 190), (150, 130, 250), (255, 120, 120))):
        cv.save(); cv.translate(90 + i * 235, 812 + 8 * math.sin(i)); cv.rotate(5 * math.sin(t * 3 + i)); draw(cv, poly([(-60, 0), (60, 0), (52, 150), (8, 150), (0, 60), (-8, 150), (-52, 150)]) if i % 2 else blob([(-34, 0), (34, 0), (34, 100), (84, 130), (70, 172), (-20, 160)]), c, w=8); cv.restore()


def hearth(cv, t):
    """Royal-blue living room, fireplace and stockings."""
    room(cv, t, wall=(62, 92, 220), floor=(250, 190, 120), y=1620, window=False)
    draw(cv, rrect(150, 1000, 830, 1640, 8), (236, 120, 96), w=10); draw(cv, rrect(260, 1180, 720, 1640, 60), (60, 24, 40), w=10)
    for i in range(5):
        h = 190 + 50 * math.sin(t * 11 + i * 2); x = 330 + i * 80; draw(cv, blob([(x - 50, 1640), (x - 34, 1640 - h * .5), (x, 1640 - h), (x + 34, 1640 - h * .5), (x + 50, 1640)]), (255, 150 + 20 * (i % 3), 40), w=0)
    draw(cv, rrect(110, 950, 870, 1016, 12), (255, 240, 220), w=10)
    for i, c in enumerate((RED, (40, 190, 130), GOLD)): cv.save(); cv.translate(230 + i * 250, 1014); cv.rotate(4 * math.sin(t * 3 + i)); draw(cv, blob([(-34, 0), (34, 0), (34, 90), (78, 122), (62, 160), (-24, 150)]), c, w=8); draw(cv, rrect(-42, -8, 42, 30, 8), WHITE, w=7); cv.restore()
    string_lights(cv, t, [(-60, 640), (460, 700), (1140, 640)], sag=44, n_per=8)


def night(cv, t):
    """Violet snowy night with a big moon."""
    sky(cv, (70, 30, 150), (240, 130, 190), 0, 1650); stars(cv, t, 70); moon(cv, 730, 800, 80); skyline(cv, t, 1640, 6, (90, 50, 160), (255, 226, 120)); ground(cv, 1640, WHITE, (214, 200, 250)); snow_piles(cv, 1655)


# ---------------------------------------------------------------- props
def lump(cv, t=0):
    draw(cv, poly([(-62, 20), (-50, -38), (-8, -62), (44, -44), (64, 8), (30, 48), (-30, 52)]), (52, 50, 70), w=9); cv.drawPath(poly([(-36, -26), (-4, -44), (14, -18), (-20, -4)]), fillp((120, 118, 150)))


def coals(specs):
    """(x, t0, size): lumps falling from above the frame."""
    def f(cv, t):
        for i, (x, t0, s) in enumerate(specs):
            u = t - t0
            if -.05 < u < 1.4: cv.save(); cv.translate(x, 500 + 1500 * u + 900 * u * u); cv.rotate(u * 300 * (1 if i % 2 else -1)); cv.scale(s, s); lump(cv); cv.restore()
    return Prop(f, x=0, y=0, z=5)


def bonk(hx, hy, t0, d=1, s=1.1):
    """One lump hits the head and bounces off."""
    p = Prop(lump, x=hx, y=hy, s=s, z=7); p.y.k = [(t0 - .35, hy - 800), (t0, hy), (t0 + .2, hy - 150), (t0 + .7, hy + 1300)]; p.x.k = [(t0, hx), (t0 + .7, hx + d * 480)]; p.rot.k = [(t0 - .3, 0), (t0 + .7, d * 400)]
    return p


def stamp(s, T, x=640, y=1400, c=GREEN, size=150, rot=-12):
    def f(cv, t):
        if t < T: return
        k = 1 + 1.6 * max(0, 1 - (t - T) / .14); w = len(s) * size * .27 + 40
        cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(k, k); draw(cv, rrect(-w, -size * .72, w, size * .72, 20), WHITE, w=20); draw(cv, rrect(-w + 14, -size * .72 + 14, w - 14, size * .72 - 14, 12), WHITE, outline=c, w=12); text(cv, s, 0, 4, size, c); cv.restore()
    return Prop(f, x=0, y=0, z=8)


def lawyer(s=1.2, x=420, y=2060, seed=.9, st=LAW): k = Human(st, x, y, s, seed=seed); k.z = 3; return k


def carrot(cv, r, l, t):
    n = 1 if t < .5 else .75 if t < .9 else .5; cv.save(); cv.translate(*r); cv.rotate(-84); draw(cv, poly([(-26, -10), (26, -10), (26 - 22 * n, -10 - 170 * n), (-26 + 22 * n, -10 - 170 * n)]), (255, 140, 40), w=8)
    for q in (-24, 0, 24): cv.drawPath(poly([(0, -6), (q, 50)], close=False), strokep((60, 180, 80), 13))
    cv.restore()


# ---------------------------------------------------------------- scenes
RAIN = [(130, -.35, .9), (790, -.2, 1.0), (250, .25, .8), (690, .5, 1.1), (120, .8, 1.0), (830, 1.0, .8), (300, 1.3, 1.0), (740, 1.6, .9), (160, 1.9, 1.0), (800, 2.2, 1.0), (240, 2.6, .9), (700, 2.9, 1.0), (140, 3.3, .9), (810, 3.6, 1.0)]


def s0():
    k = lawyer(); k.at(-1, pose="point", expr="shout", talk=1.95).at(.9, pose="facepalm", expr="shock", talk=.4).at(1.3, pose="present", expr="joy", talk=.8)
    k.rot.k = [(0, -3), (.3, 3), (.6, -3), (.9, 4), (1.0, -7), (1.3, 0)]
    return Scene(2.0, bg=[(.9, studio)], actors=[k, coals(RAIN[:8]), bonk(430, 1130, .9), pow_(.9, 430, 1130, .8)], vig=20, cam=Cam((470, 1200, 1.1), (480, 1190, 1.0), shake=(.9, 1.2, 14)),
                 items=[dict(big("ON THE NAUGHTY LIST?", 0, 385, 150), pop=False), dict(cap("call 1-800-NOT-ME", 0, 535, 76, bg=GOLD), pop=False)])


def s1():
    T = 1.35
    g = Human(GERALD, 420, 1840, 1.08, seed=.3); g.z = 3; g.at(0, pose="phone", expr="smug", talk=1.2).at(T, pose="cheer", expr="joy"); g.prop.set(-1, carrot); g.prop.set(T, None); g.look.k = [(0, (0, 0)), (.3, (.7, -.2)), (T, (0, 0))]
    return Scene(2.2, bg=[(.6, rays((0, 180, 200), (90, 226, 230)))], actors=[g, stamp("NICE!", T, 590, 1490), pow_(T, 590, 1490, 1.3)], vig=20, cam=Cam((460, 1220, 1.0), (470, 1220, 1.06), shake=(T, T + .25, 16)),
                 items=[big("HE ATE 40 SNOWMEN'S NOSES.", 0, 385, 130), cap("\"they never ASKED me to stop.\"", .45, 520, 60, bg=WHITE)])


def s2():
    T = 1.35
    m = HatMom(MOM, 310, 1830, .96, seed=.4); m.z = 3; m.at(0, pose="present", expr="joy", talk=1.2).at(T, expr="smug", pose="shrug"); m.look.k = [(0, (0, 0)), (T, (0, 0)), (T + .2, (.9, 0))]
    def socks(cv, r, l, t):
        for i in (-1, 1): cv.save(); cv.translate(r[0] + i * 34, r[1]); cv.rotate(5 * math.sin(t * 7 + i)); draw(cv, blob([(-22, 0), (22, 0), (22, 80), (64, 104), (50, 136), (-18, 126)]), (255, 226, 80), w=8); cv.drawRect(skia.Rect(-20, 24, 20, 40), fillp(RED)); cv.restore()
    m.prop.set(-1, socks)
    k = lawyer(.94, 1350, 1900, .8); k.x.k = [(T - .12, 1350), (T + .1, 730), (9, 730)]; k.at(0, pose="panic", expr="shock").at(T, talk=1.0); k.look.k = [(0, (-.9, .2)), (9, (-.9, .2))]
    return Scene(2.7, bg=[(.8, hearth)], actors=[m, k, stamp("NICE!", T + .65, 300, 1560, size=120), pow_(T + .65, 300, 1560, 1.2)], vig=20, cam=Cam((460, 1220, 1.0), (490, 1220, 1.06), shake=(T + .65, T + .9, 14)),
                 items=[big("SHE GAVE HIM SOCKS.", 0, 385, 155), cap("\"they were HIS socks.\"", .5, 535, 72, bg=WHITE, until=T), cap("\"WAIT. WHAT?!\"", T, 535, 92)])


def s3():
    T = 1.55
    c = Cat(x=440, y=1790, s=1.36, hat="santa", acc=("tie",), seed=1.0); c.z = 3; c.at(0, expr="stare").at(1.15, expr="smug")
    c.rot.k = [(i * .12, 2.5 if i % 2 else -2.5) for i in range(10)] + [(1.2, 0)]
    def proof(cv, t):
        n = max(0, 1 - int(t / .28) * .25)
        if n > 0: cv.save(); cv.translate(440, 1440 + 8 * math.sin(t * 40)); pts = [(-170 * n, 0)] + [(-170 * n + 340 * n * i / 8, 16 if i % 2 else -14) for i in range(1, 8)] + [(170 * n, 0), (170 * n, 250 * n), (-170 * n, 250 * n)]; draw(cv, poly(pts), (255, 250, 230), w=9); text(cv, "PROOF", 0, 125 * n, 110 * n, RED); cv.restore()
        for i in range(12):
            u = (t * 2 + i * .29) % 1
            if t < 1.15: a = i * 2.4; cv.drawPath(rrect(440 + 320 * u * math.cos(a) - 9, 1480 + 320 * u * math.sin(a) + 260 * u * u - 9, 440 + 320 * u * math.cos(a) + 9, 1480 + 320 * u * math.sin(a) + 260 * u * u + 9, 2), fillp((255, 250, 230)))
    return Scene(2.3, bg=[(.6, rays((255, 120, 70), (255, 176, 110)))], actors=[c, Prop(proof, x=0, y=0, z=5), stamp("NICE?", T, 590, 1510), pow_(T, 590, 1510, 1.2)], vig=20, cam=Cam((460, 1220, 1.0), (460, 1230, 1.06), shake=(T, T + .25, 14)),
                 items=[big("THE CAT: NO PROOF.", 0, 385, 165), cap("(he ATE the proof.)", .6, 540, 74, bg=WHITE)])


def s4():
    T = 1.05
    p = Pigeon(330, 1850, 1.75, seed=1.0); p.z = 4; p.rot.k = [(0, -4), (.3, 4), (.6, -3), (T, 0)]; p.at(T, talk=.9)
    def tie(cv, t): draw(cv, poly([(424, 1660), (462, 1664), (470, 1790), (444, 1830), (410, 1786)]), RED, w=7)
    def tag(cv, t):
        cv.save(); cv.translate(770, 1080); cv.rotate(10 + 4 * math.sin(t * 8)); k = 1 + .06 * math.sin(t * 16); cv.scale(k, k)
        draw(cv, poly([((132 if i % 2 else 104) * math.cos(i * math.pi / 14), (132 if i % 2 else 104) * math.sin(i * math.pi / 14)) for i in range(28)]), RED if int(t * 6) % 2 else (150, 60, 220), w=9); text(cv, "FREE!", 0, 4, 84, WHITE, stroke=12); cv.restore()
    k = lawyer(.62, 800, 1990, .8); k.z = 3; k.at(0, pose="present", expr="joy", talk=2.4)
    return Scene(2.3, bg=[(.6, rays((250, 70, 150), (255, 130, 190)))], actors=[p, Prop(tie, x=0, y=0, z=5), Prop(tag, x=0, y=0, z=6), k], vig=20, cam=Cam((470, 1230, 1.06), (480, 1220, 1.0)),
                 items=[big("BUT WAIT! FREE ALIBI!", 0, 385, 165), cap("a PIGEON who says", .4, 540, 66, bg=WHITE), cap("\"he was with ME.\"", T, 655, 78)])


def s5():
    """The cardboard falls over on air."""
    T = .75
    def board(cv, t):
        u = max(0, (t - T) / .4)
        if u >= 1: draw(cv, rrect(-80, 1700, 1180, 1760, 6), (196, 150, 100), w=10); return
        cv.save(); cv.translate(0, 1760); cv.rotate(0 if u else 1.5 * math.sin(t * 30)); cv.scale(1, 1 - u * u); cv.translate(0, -1760); cv.drawRect(skia.Rect(-200, 500, 1280, 1760), fillp((196, 150, 100))); lawset(cv, t); cv.restore()
    k = lawyer(.8, 430, 1930, .9, PJ); k.at(0, pose="present", expr="joy", talk=.8).at(T + .25, pose="cold", expr="shock"); k.look.k = [(0, (0, 0)), (T, (0, 0)), (T + .2, (.8, .1)), (9, (.8, .1))]
    def dots(cv, t):
        for x, y in ((-40, -120), (48, -70), (-58, -44), (44, -150)): cv.drawCircle(430 + x * .8, 1930 + y * .8, 8, fillp(WHITE))
    m = HatMom(MOM, 1300, 1830, .74, seed=.4); m.z = 2; m.x.k = [(T + .65, 1300), (T + .9, 800), (9, 800)]; m.at(0, pose="point", expr="neutral", flip=True).at(T + .75, talk=1.2, expr="joy")
    return Scene(2.7, bg=[(.9, laundry)], actors=[Prop(board, x=0, y=0, z=1), k, Prop(dots, x=0, y=0, z=4), m], vig=20, cam=Cam((460, 1220, 1.06), (490, 1240, 1.0), shake=(T + .35, T + .75, 20)),
                 items=[cap("\"I'm a REAL lawyer!\"", 0, 395, 80, bg=WHITE, until=T + .2), big("*NOT A LAWYER.", T + .25, 380, 180), cap("\"your PANTS are dry, honey!\"", T + .85, 545, 64, bg=WHITE)])


def s6():
    """Everyone is nice now, so who got the blame?"""
    T = 1.3
    def scroll(cv, t):
        h = 330; cv.save(); cv.translate(430, 1240); cv.rotate(2 * math.sin(t * 4)); cv.save(); draw(cv, rrect(-270, -h, 270, h, 8), (255, 248, 224), w=10)
        text(cv, "NAUGHTY", 0, -h + 90, 100, RED)
        if t < T:
            for i, s in enumerate(("GERALD", "MOM", "THE CAT")): text(cv, s, 0, -110 + i * 140, 92, INK); q = min(1, max(0, (t - .2 - i * .28) / .15)); q and cv.drawPath(poly([(-190, -110 + i * 140), (-190 + 380 * q, -116 + i * 140)], close=False), strokep(GREEN, 18))
        else:
            for i in range(5):
                if t > T + i * .11: text(cv, f"{i + 1}. KENJI", 0, -130 + i * 94, 88, INK)
        for y in (-h, h): draw(cv, rrect(-300, y - 28, 300, y + 28, 28), (226, 190, 120), w=9)
        cv.restore(); cv.restore()
    c = Crab(250, 1850, .9, z=5); c.snap = [(T, 9)]; c.y.k = [(i * .18, 1846 - (14 if i % 2 else 0)) for i in range(17)]
    k = lawyer(.6, 730, 1900, .8); k.at(0, pose="cheer", expr="joy", talk=1.2).at(T + .25, pose="panic", expr="shock", talk=1.3); k.look.k = [(0, (0, 0)), (T, (-.8, -.6)), (9, (-.8, -.6))]
    return Scene(2.8, bg=[(.8, night), (1.0, Snow(80, seed=4))], actors=[Prop(scroll, x=0, y=0, z=2), c, k], vig=30, cam=Cam((470, 1230, 1.0), (480, 1220, 1.06), shake=(T, T + .6, 9)),
                 items=[big("EVERYONE'S NICE NOW!", 0, 385, 155, until=T), big("HE TOOK ALL THE BLAME.", T, 385, 145), cap("offenses: 9,412", T + .6, 530, 70)])


def s7():
    """Loop: the ad again, now chin-deep in coal."""
    T = .9
    k = lawyer(); k.at(-1, pose="point", expr="shout", talk=1.9).at(T, pose="cheer", expr="worried").at(T + 1.2, talk=1.6, expr="shout", pose="panic"); k.rot.k = [(0, -3), (.3, 3), (.6, -3), (T, 0)]
    def pile(cv, t):
        rise = lerp(760, 0, ease_out_back(max(0, min(1, (t - T + .1) / .3))))
        for j in range(6):
            for i in range(11): cv.save(); cv.translate(-60 + i * 112 + (j % 2) * 52, 1640 + abs(i - 4) * 9 + j * 74 + rise); cv.rotate(i * 47 + j * 80); cv.scale(1.15, 1.15); lump(cv); cv.restore()
    c = Crab(720, 1640, .62, z=8); c.y.k = [(T + .3, 700), (T + .6, 1590), (T + .7, 1560), (T + .8, 1590)]; c.snap = [(T + .8, 9)]; c.hidden = [(0, T + .3)]
    return Scene(4.0, bg=[(.9, studio)], actors=[k, coals(RAIN), Prop(pile, x=0, y=0, z=6), c], vig=20, cam=Cam((480, 1190, 1.0), (470, 1200, 1.1), shake=(T, T + .5, 22)),
                 items=[big("NEED A LAWYER?", 0, 385, 185, until=T), big("HE DOES.", T, 372, 190), CS(["WHAT DID YOU DO?", "he'll take the blame"], T + .6, 592, 72, bg=GOLD)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def score(path, starts, end, *_a, **_k):
    st = list(starts); m = music.Mix(end)
    m.cue("joy_to_the_world", 0, st[1], style="triumph", bpm=196)
    m.cue("deck_the_halls", st[1], st[2], style="jolly", bpm=204)
    m.cue("silent_night", st[2], st[2] + 1.35, style="musicbox", bpm=132)
    m.cue("jingle_bells", st[2] + 1.35, st[3], style="jolly", bpm=210)
    m.cue("god_rest_ye", st[3], st[4], style="sneaky", bpm=186)
    m.cue("we_wish_you", st[4], st[5], style="triumph", bpm=212)
    m.cue("joy_to_the_world", st[5], st[5] + .8, style="triumph", bpm=196)
    m.cue("jingle_bells", st[5] + 1.2, st[6], style="musicbox", bpm=150)
    m.cue("deck_the_halls", st[6], st[6] + 1.3, style="jolly", bpm=216)
    m.cue("carol_of_the_bells", st[6] + 1.3, st[7], style="tension", bpm=214)
    m.cue("joy_to_the_world", st[7], end, style="triumph", bpm=196)
    m.sfx("slam", .9, .9); m.sfx("pop", .92, .8)
    for t in (.2, .6, 1.3, 1.7): m.sfx("thud", t, .4)
    m.sfx("scratch", st[1] + .5, .4); m.sfx("scratch", st[1] + .9, .4)
    for t in (st[1] + 1.35, st[2] + 2.0, st[3] + 1.55): m.sfx("slam", t, 1.0); m.sting(t + .05, "ding", .6)
    m.sfx("whoosh", st[2] + 1.25, .9)
    for i in range(4): m.sfx("scratch", st[3] + .05 + i * .28, .5)
    m.sting(st[4], "fanfare", .6); m.sfx("pop", st[4] + 1.05, .8)
    m.sfx("whoosh", st[5] + .78, 1.0); m.sfx("boom", st[5] + 1.12, 1.0); m.sting(st[5] + 1.6, "sad", .4)
    for i in range(3): m.sfx("scratch", st[6] + .2 + i * .28, .35)
    for i in range(5): m.sfx("thud", st[6] + 1.3 + i * .11, .6 + i * .08)
    m.sfx("boom", st[7] + .9, 1.0); m.sfx("slam", st[7] + .95, .8); m.sfx("pop", st[7] + 1.5, .8); m.sting(st[7] + 1.6, "question", .6)
    for t in st[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep65", scenes, score, check="--check" in sys.argv)
