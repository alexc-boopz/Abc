import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, santahat, YELLOW, RED
from ep62 import Crab, gift
from ep63 import Santa, HatMom

# Part 64: SANTA IS A CRAB NOW. FORMAT: Tier list / ranking. Option B of Part 63's vote (no votes, so the cat picked).
# The crab reads out the naughty top 4: the cat, the pigeon (steals the list), Mom (the 22 year old fruitcake) and the old
# Santa, whose back is fine. Kenji is on no list at all, so he earns a spot... and gets the pinch from frame 1.

PAPER = (255, 248, 224)
POSES["disco"] = ((215, -760), (190, -240))
POSES["disco2"] = ((190, -240), (215, -760))


# ---------------------------------------------------------------- sets
def lounge(cv, t):
    """Tangerine living room, aqua night window."""
    room(cv, t, wall=(255, 150, 70), floor=(120, 70, 160), y=1560, window=False)
    draw(cv, rrect(590, 700, 900, 1080, 14), (90, 46, 110), w=9); cv.save(); cv.clipPath(rrect(612, 722, 878, 1058, 6))
    sky(cv, (0, 110, 170), (80, 220, 220), 700, 1080); cv.restore(); moon(cv, 790, 830, 40)
    cv.drawPath(poly([(745, 722), (745, 1058)], close=False), strokep((90, 46, 110), 12))
    xmas_tree(cv, t, 130, 1660, 1.35)
    for i, (x, y) in enumerate(((20, 1440), (110, 1460), (230, 1445), (70, 1290), (180, 1275), (125, 1120))):
        c = ((255, 90, 120), (255, 225, 60), (90, 220, 255))[i % 3]; glow(cv, x, y, 46, c, int(120 + 90 * math.sin(t * 6 + i * 2))); draw(cv, ell(x, y, 20, 20), c, w=6)
    string_lights(cv, t, [(-60, 640), (460, 700), (1140, 640)], sag=46, n_per=8)


def office(cv, t):
    """Deep wine study with a fireplace glow."""
    sky(cv, (120, 20, 70), (190, 50, 90), 0, 1700)
    for i in range(-2, 10): cv.drawRect(skia.Rect(i * 130, 0, i * 130 + 60, 1700), fillp((230, 90, 120), 60))
    for j in range(2):
        draw(cv, rrect(-60, 1000 + j * 240, 200, 1024 + j * 240, 6), (90, 40, 40), w=7); draw(cv, rrect(760, 1000 + j * 240, 1140, 1024 + j * 240, 6), (90, 40, 40), w=7)
        for i in range(6):
            c = ((60, 190, 190), (255, 180, 60), (120, 110, 240))[(i + j) % 3]
            for x in (-40 + i * 38, 790 + i * 44): draw(cv, rrect(x, 900 + j * 240 + (i % 2) * 18, x + 32, 1000 + j * 240, 4), c, w=6)
    string_lights(cv, t, [(-60, 660), (460, 720), (1140, 660)], sag=44, n_per=8); ground(cv, 1700, (70, 30, 80), (50, 20, 60))


def diner(cv, t):
    """Mint dining room."""
    room(cv, t, wall=(90, 214, 180), floor=(236, 110, 110), y=1600, window=False)
    wreath(cv, 190, 820, 90); draw(cv, rrect(640, 720, 880, 1010, 12), (255, 226, 130), w=9); text(cv, "HOME", 760, 830, 70, RED); text(cv, "(not yours)", 760, 910, 38, INK)
    string_lights(cv, t, [(-60, 640), (460, 690), (1140, 640)], sag=44, n_per=8)


def street(cv, t):
    """Bright blue snowy morning."""
    sky(cv, (40, 130, 255), (180, 226, 255), 0, 1600); clouds(cv, t, 760, a=230, speed=40); skyline(cv, t, 1560, 4, (90, 120, 220), (255, 240, 170))
    ground(cv, 1620, WHITE, (200, 222, 255)); snow_piles(cv, 1640)


def disco(cv, t):
    """Hospital ward gone nightclub."""
    k = int(t * 5) % 3; a = ((250, 60, 170), (90, 60, 240), (0, 170, 190))[k]
    sky(cv, shade(a, .6), shade(a, .9), 0, 1660)
    for i in range(7):
        q = math.radians(20 + i * 23 + 16 * math.sin(t * 2 + i)); cv.drawPath(poly([(470, 800), (470 + 1800 * math.cos(q), 800 + 1800 * math.sin(q)), (470 + 1800 * math.cos(q + .11), 800 + 1800 * math.sin(q + .11))]), fillp(((255, 255, 140), (140, 255, 255), (255, 160, 230))[i % 3], 110))
    cv.drawPath(poly([(470, -200), (470, 720)], close=False), strokep(INK, 10)); draw(cv, ell(470, 800, 92, 92), (214, 224, 250), w=9)
    cv.save(); cv.clipPath(ell(470, 800, 88, 88))
    for i in range(7):
        for j in range(7):
            if (i + j + int(t * 8)) % 3 == 0: cv.drawRect(skia.Rect(382 + i * 26, 712 + j * 26, 405 + i * 26, 735 + j * 26), fillp(WHITE))
    cv.restore(); ground(cv, 1660, (50, 30, 90), (40, 20, 70))
    for i in range(8): cv.drawPath(poly([(-100 + i * 160, 1680), (40 + i * 160, 1680), (-20 + i * 190, 2300), (-190 + i * 190, 2300)]), fillp(((255, 90, 180), (255, 226, 80), (80, 230, 230))[(i + int(t * 5)) % 3], 210))


# ---------------------------------------------------------------- props
def paper(cv, w, h, lines, size=64):
    draw(cv, rrect(-w, -h, w, h, 10), PAPER, w=10); draw(cv, rrect(-w - 24, -h - 26, w + 24, -h + 26, 26), (226, 190, 120), w=9); draw(cv, rrect(-w - 24, h - 26, w + 24, h + 26, 26), (226, 190, 120), w=9)
    for i, (s, c) in enumerate(lines): text(cv, s, 0, -h + 110 + i * size * 1.32, size, c)


def badge(n, x=800, y=800, T=0, r=112):
    def f(cv, t):
        if t < T: return
        k = 1 + .9 * max(0, 1 - (t - T) / .16); cv.save(); cv.translate(x, y); cv.scale(k, k); cv.rotate(10 + 3 * math.sin(t * 4))
        draw(cv, poly([((r + (18 if i % 2 else -8)) * math.sin(i * math.pi / 12), (r + (18 if i % 2 else -8)) * math.cos(i * math.pi / 12)) for i in range(24)]), RED, w=10); text(cv, n, 0, 4, 120, WHITE, stroke=14); cv.restore()
    return Prop(f, x=0, y=0, z=8)


def mug(cv, t):
    cv.drawPath(ell(70, -60, 34, 36), strokep(INK, 26)); cv.drawPath(ell(70, -60, 34, 36), strokep(WHITE, 12)); draw(cv, rrect(-66, -130, 66, 0, 12), WHITE, w=9); text(cv, "BOSS", 0, -64, 50, RED)


def cake(cv, t):
    draw(cv, ell(0, 6, 190, 34), (235, 240, 255), w=9); draw(cv, rrect(-140, -130, 140, 0, 26), (132, 70, 46), w=10)
    for i in range(7): draw(cv, ell(-110 + i * 36, -40 - (i * 37) % 60, 13, 13), ((240, 60, 80), (60, 190, 90), (255, 200, 50))[i % 3], w=5)
    draw(cv, blob([(-146, -120), (-90, -160), (0, -150), (90, -160), (146, -120), (90, -96), (0, -110), (-90, -92)]), WHITE, w=8)
    for i in range(3): cv.drawPath(poly([(-70 + i * 70 + 12 * math.sin(t * 6 + i), -190), (-70 + i * 70 - 12 * math.sin(t * 6 + i), -250)], close=False), strokep((120, 190, 60), 12))


def pinched(t0, seed=.9, pre=("panic", "shock")):
    """Close-up: the crab hangs off Kenji's nose."""
    k = Human(KENJI, 420, 2010, 1.25, seed=seed); k.z = 3; k.at(-1, pose=pre[0], expr=pre[1], talk=1.7).at(t0, pose="panic", expr="shock" if t0 > 0 else "shout", talk=9)
    k.rot.k = [(t0 + i * .16, 4 if i % 2 else -4) for i in range(30)]; k.look.k = [(t0 - 1, (.3, .9)), (99, (.3, .9))]
    c = Crab(560, 1480, .74, z=6); c.snap = [(-1, 99)]; c.rot.k = [(t0 + i * .16, 11 if i % 2 else -9) for i in range(30)]
    return k, c


# ---------------------------------------------------------------- scenes
BG = [(.8, lounge)]


def s0():
    k, c = pinched(-.1)
    return Scene(2.2, bg=BG, actors=[k, c, pow_(-.32, 440, 1290, 1.3)], vig=20, cam=Cam((470, 1210, 1.1), (480, 1200, 1.0), shake=(0, .5, 16)),
                 items=[dict(big("SANTA IS A CRAB NOW.", 0, 385, 150), pop=False), dict(cap("(you didn't vote. the cat did.)", 0, 530, 58, bg=WHITE), pop=False)])


def s1():
    T = .75
    def desk(cv, t): draw(cv, rrect(60, 1650, 900, 2300, 16), (150, 80, 50), w=11); draw(cv, rrect(20, 1610, 940, 1690, 14), (200, 120, 70), w=11)
    def scroll(cv, t):
        h = lerp(40, 300, ease_out_back(max(0, min(1, (t - T) / .3)))); cv.save(); cv.translate(650, 1180); cv.rotate(2 * math.sin(t * 4)); cv.save(); cv.clipPath(rrect(-300, -h - 40, 300, h + 40, 0)); paper(cv, 215, h, [("NAUGHTY", RED), ("TOP 4", INK), ("4. ???", INK), ("3. ???", INK), ("2. ???", INK), ("1. ???", INK)] if t > T + .12 else [], 64); cv.restore(); cv.restore()
    c = Crab(240, 1620, .95, z=5); c.snap = [(T, T + .6)]; c.y.k = [(i * .2, 1612 - (16 if i % 2 else 0)) for i in range(14)]
    return Scene(2.0, bg=[(.8, office)], actors=[Prop(scroll, x=0, y=0, z=2), Prop(desk, x=0, y=0, z=3), c], vig=40, cam=Cam((430, 1230, 1.12), (480, 1210, 1.0), shake=(T, T + .3, 10)),
                 items=[big("AND HE HAS A LIST.", 0, 385, 165)])


def s2():
    T = 1.15
    c = Cat(x=300, y=1650, s=1.0, hat="santa", seed=1.0); c.z = 3; c.at(0, expr="stare").at(T + .1, expr="smug"); c.x.k = [(0, 290), (T - .3, 290), (T, 350), (T + .4, 300)]; c.look.k = [(0, (0, 0)), (.4, (1, .4)), (T, (1, .4)), (T + .5, (0, 0))]
    m = Prop(mug, x=600, y=1650, s=1.15, z=4); m.x.k = [(T - .7, 570), (T - .1, 690), (T, 730), (T + .5, 800)]; m.y.k = [(T, 1650), (T + .18, 1740), (T + .45, 2400)]; m.rot.k = [(T, 0), (T + .45, 130)]
    def table(cv, t): draw(cv, rrect(-200, 1645, 735, 1720, 14), (255, 214, 120), w=11); draw(cv, rrect(40, 1716, 110, 2400, 4), (220, 170, 90), w=9); draw(cv, rrect(600, 1716, 670, 2400, 4), (220, 170, 90), w=9)
    k = Human(KENJI, 1010, 2040, .74, seed=.9); k.z = 2; k.x.k = [(T, 1300), (T + .2, 850), (9, 850)]; k.at(0, pose="panic", expr="shock", talk=9); k.look.k = [(0, (-.6, 1)), (9, (-.6, 1))]
    return Scene(2.5, bg=[(.6, rays((255, 90, 150), (255, 140, 185)))], actors=[c, m, k, Prop(table, x=0, y=0, z=3.5), badge("4", 770, 1010)], vig=20, cam=Cam((470, 1230, 1.05), (480, 1230, 1.0), shake=(T + .4, T + .7, 14)),
                 items=[big("THE CAT", 0, 385, 200), cap("crime: 4,012 mugs", .35, 560, 68, bg=WHITE, until=T + .3), cap("4,013.", T + .3, 560, 100)])


def s3():
    """The pigeon steals the list, number and all."""
    T = 1.05
    p = Pigeon(330, 1830, 1.35, mask=True); p.z = 4; p.flap = [(T - .1, 9)]; p.at(0, talk=.8); p.y.k = [(0, 1830), (T, 1830), (T + .9, 900), (T + 1.4, 300)]; p.x.k = [(0, 330), (T, 330), (T + .35, 520), (T + 1.4, 900)]
    def lst(cv, t): cv.rotate(4 * math.sin(t * 8)); paper(cv, 135, 170, [("NAUGHTY", RED), ("3. HIM", INK), ("2. ???", INK)], 60)
    l = Prop(lst, x=760, y=1560, z=5); l.x.k = [(T + .3, 730), (T + 1.4, 1060)]; l.y.k = [(T + .3, 1560), (T + .9, 1180), (T + 1.4, 620)]
    c = Crab(700, 1860, .62, z=6); c.x.k = [(T + .5, 700), (T + 1.4, 860)]; c.y.k = [(T + .5, 1860), (T + .65, 1780), (T + .8, 1860), (T + .95, 1770), (T + 1.1, 1860)]; c.snap = [(T + .4, 9)]
    return Scene(2.4, bg=[(.8, street), (1.0, Snow(80, seed=4))], actors=[p, l, c, badge("3", 150, 1130)], vig=20, cam=Cam((470, 1230, 1.0), (500, 1190, 1.04)),
                 items=[big("THE PIGEON", 0, 385, 190), cap("crime: theft", .3, 555, 72, bg=WHITE, until=T + .3), cap("...he stole the LIST.", T + .3, 555, 74)])


def s4():
    T = 1.35
    m = HatMom(MOM, 300, 1990, .98, seed=.4); m.z = 2; m.at(0, pose="hold", expr="joy", talk=.9).at(T, expr="smug", pose="hips", talk=1.1); m.look.k = [(0, (.8, 0)), (9, (.8, 0))]
    k = Human(KENJI, 770, 2010, .86, seed=.9); k.z = 2; k.at(0, pose="beg", expr="worried").at(.55, pose="panic", expr="shock", talk=.8).at(T + .2, pose="facepalm", expr="sad"); k.look.k = [(0, (-.6, 1)), (T, (-.6, 1)), (T + .3, (-1, 0))]
    def table(cv, t): draw(cv, rrect(-200, 1770, 1200, 1850, 14), WHITE, w=11); draw(cv, rrect(-180, 1850, 1200, 2400, 4), RED, w=9)
    ck = Prop(cake, x=520, y=1770, s=1.05, z=5); ck.y.k = [(0, 1500), (.2, 1775), (.28, 1745), (.36, 1770)]
    return Scene(2.9, bg=[(.8, diner)], actors=[m, k, Prop(table, x=0, y=0, z=4), ck, badge("2", 130, 1000)], vig=20, cam=Cam((480, 1230, 1.0), (500, 1260, 1.08), shake=(.2, .5, 12)),
                 items=[big("HIS MOM", 0, 385, 200), cap("same fruitcake. 22 YEARS.", .5, 560, 66, bg=WHITE, until=T), cap("\"it's an HEIRLOOM.\"", T, 560, 80)])


def s5():
    """Drum roll: he is sure it's him."""
    k = Human(KENJI, 470, 2190, 1.5, seed=.9); k.z = 3; k.at(0, pose="beg", expr="worried", talk=9); k.s.k = [(0, 1.35), (1.5, 1.55)]; k.look.k = [(0, (0, -.6)), (9, (0, -.6))]
    def sweat(cv, t):
        for i in range(6):
            u = (t * 1.3 + i * .37) % 1; x = (190, 745, 230, 705, 160, 770)[i]; y = 1130 + u * 420; draw(cv, blob([(x, y - 34), (x + 20, y + 6), (x, y + 24), (x - 20, y + 6)]), (140, 220, 255), w=6)
    return Scene(1.6, bg=[(.6, rays((90, 40, 190), (130, 70, 240)))], actors=[k, Prop(sweat, x=0, y=0, z=5)], vig=90, cam=Cam((470, 1230, 1.0), (470, 1230, 1.1), shake=(0, 1.6, 5)),
                 items=[big("AND NUMBER 1 IS...", 0, 385, 165), cap("\"it's me. it's SO me.\"", .5, 535, 68, bg=WHITE)])


def s6():
    T = 1.55
    s = Santa(450, 1890, .98, seed=.2, patched=True); s.z = 3
    for i in range(6): s.at(i * .27, pose="disco" if i % 2 == 0 else "disco2", expr="joy")
    s.at(T, pose="cheer", expr="shock"); s.rot.k = [(i * .27, 8 if i % 2 else -8) for i in range(6)] + [(T, 0)]; s.y.k = [(i * .135, 1890 - (46 if i % 2 else 0)) for i in range(12)] + [(T, 1890), (T + .15, 1800), (T + .3, 1890)]
    c = Crab(1100, 1900, .66, z=5); c.x.k = [(T - .45, 1200), (T, 770), (9, 770)]; c.snap = [(T - .4, 9)]
    return Scene(2.6, bg=[(.8, disco)], actors=[s, c, badge("1", 150, 1130), pow_(T, 600, 1640)], vig=30, cam=Cam((470, 1240, 1.08), (480, 1230, 1.0), shake=(T, T + .5, 16)),
                 items=[big("THE OLD SANTA!", 0, 385, 180, YELLOW), cap("his back is FINE.", .5, 550, 78, bg=WHITE, until=T), cap("\"...OW. my BACK.\"", T, 550, 78, bg=WHITE)])


def s7():
    """Kenji is on no list."""
    T = 1.15
    k = Human(KENJI, 290, 1950, .92, seed=.9); k.z = 3; k.at(0, pose="cheer", expr="joy", talk=1.0).at(T, pose="shrug", expr="sad"); k.look.k = [(0, (0, 0)), (T, (1, .2)), (9, (1, .2))]
    def lst(cv, t): cv.rotate(-3 + 2 * math.sin(t * 5)); paper(cv, 185, 250, [("NICE LIST", (30, 150, 80)), ("everyone", INK), ("else", INK)] if t < T else [("KENJI:", INK), ("\"WHO?\"", RED)], 74 if t < T else 100)
    c = Crab(745, 1870, .7, z=5); c.snap = [(T, T + .5)]
    return Scene(2.3, bg=[(.8, office)], actors=[k, Prop(lst, x=735, y=1330, z=2), c], vig=40, cam=Cam((480, 1230, 1.0), (490, 1230, 1.06)),
                 items=[cap("\"so I'm on the NICE list?!\"", 0, 400, 68, bg=WHITE, until=T), big("HE'S ON NO LIST.", T, 385, 175)])


def s8():
    """Loop: he steals the crab's hat to be noticed. It works."""
    T = 1.0
    k, c = pinched(T, pre=("present", "smug")); k.look.k = [(-1, (.6, .5)), (T - .1, (.6, .5)), (T, (.3, .9)), (99, (.3, .9))]
    c.x.k = [(0, 770), (T - .2, 770), (T, 560)]; c.y.k = [(0, 1900), (T - .2, 1900), (T - .08, 1330), (T, 1480)]; c.s.k = [(0, .74), (99, .74)]
    return Scene(4.0, bg=BG, actors=[k, c, pow_(T, 440, 1290, .9)], vig=20, cam=Cam((480, 1200, 1.0), (470, 1210, 1.1), shake=(T, T + .5, 20)),
                 items=[cap("\"your hat is UGLY.\"", 0, 395, 80, bg=WHITE, until=T), big("HE'S ON THE LIST!", T, 375, 165), CS(["NAUGHTY or NICE?", "confess to the crab"], T + .6, 575, 72, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7(), s8()]


def score(path, starts, end, *_a, **_k):
    st = list(starts); m = music.Mix(end)
    m.cue("jingle_bells", 0, st[1], style="triumph", bpm=206)
    m.cue("god_rest_ye", st[1], st[2], style="sneaky", bpm=176)
    m.cue("deck_the_halls", st[2], st[3], style="sneaky", bpm=190)
    m.cue("carol_of_the_bells", st[3], st[3] + 1.05, style="sneaky", bpm=200)
    m.cue("we_wish_you", st[3] + 1.05, st[4], style="jolly", bpm=216)
    m.cue("silent_night", st[4], st[5], style="musicbox", bpm=126)
    m.cue("carol_of_the_bells", st[5], st[6], style="tension", bpm=220)
    m.cue("deck_the_halls", st[6], st[6] + 1.55, style="triumph", bpm=228)
    m.cue("joy_to_the_world", st[6] + 1.55, st[7], style="sneaky", bpm=150, minor=True)
    m.cue("we_wish_you", st[7], st[7] + 1.15, style="jolly", bpm=200)
    m.cue("silent_night", st[7] + 1.15, st[8], style="musicbox", bpm=90, minor=True)
    m.cue("god_rest_ye", st[8], st[8] + 1.0, style="sneaky", bpm=186)
    m.cue("jingle_bells", st[8] + 1.0, end, style="triumph", bpm=206)
    m.sfx("slam", 0, .9); m.sfx("pop", .1, .8)
    m.sfx("whoosh", st[1] + .75, .9); m.sting(st[1] + 1.0, "ding", .5)
    for i, y in ((2, .9), (3, .9), (4, .9), (6, 1.0)): m.sfx("thud", st[i] + .02, y)
    m.sfx("scratch", st[2] + .5, .35); m.sfx("slam", st[2] + 1.55, 1.0); m.sfx("scratch", st[2] + 1.55, .5)
    for i in range(5): m.sfx("whoosh", st[3] + 1.0 + i * .24, .7)
    m.sfx("boom", st[4] + .2, .9); m.sting(st[4] + 1.35, "chime", .5)
    for i in range(16): m.sfx("thud", st[5] + i * .1, .2 + i * .02)
    m.sting(st[6], "fanfare", .6); m.sfx("pop", st[6] + 1.55, 1.0); m.sfx("slam", st[6] + 1.55, .7)
    m.sfx("scratch", st[7] + 1.1, .5); m.sting(st[7] + 1.2, "sad", .45)
    m.sfx("whoosh", st[8] + .8, .9); m.sfx("slam", st[8] + 1.0, 1.0); m.sfx("pop", st[8] + 1.0, .9); m.sting(st[8] + 1.6, "question", .6)
    for t in st[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep64", scenes, score, check="--check" in sys.argv)
