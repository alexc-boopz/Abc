import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big, face
from ep59 import pow_, meow, YELLOW, RED
from ep89 import coo, sparkle

# Part 117: THE CAT RENTED OUT HIS ROOM. FORMAT: Interview / documentary (a true-crime style "case file" doc).
# Pays off Part 116's tease (Gerald explains how he got Kenji's house / Kenji moves into the pigeon's nest), both options.
# Hook: Gerald, in Kenji's pink robe, spins Kenji's house key in Kenji's living room while Kenji's face is squashed on the
# window: "I LIVE HERE NOW." Gerald's talking head: "I ANSWERED AN AD." A flyer slams in: ROOM FOR RENT. ASK THE CAT.
# Cutaway, kitchen: Gerald puts a tuna can on the table; Mochi paw-pushes the house key off the table (= yes in cat).
# The pigeon's talking head, in a shower cap: "BEST LANDLORD EVER." (he rents the bathtub). Mom's talking head holds the
# lease: "GERALD PAYS. KENJI DOESN'T." And Kenji? He rents the pigeon's nest (rent: 2 fries). Loop: frame-1 living room,
# Mochi the landlord in a crown on the tuna. Ending: Mochi wins (on purpose). Prompt: what rent would you pay a cat?

music.CAROLS["nachtmusik"] = dict(meter=4, tonic=7, melody=music.mel(  # Mozart, "Eine kleine Nachtmusik" K.525 (1787)
    "G4:1 D4:.5 G4:1 D4:.5 G4:.5 D4:.5 G4:.5 B4:.5 D5:3 "
    "C5:1 A4:.5 C5:1 A4:.5 C5:.5 A4:.5 F#4:.5 A4:.5 D4:3"),
    chords=music.chords("G:4 G:4 D7:4 D7:4"))
music.CAROLS["minuet"] = dict(meter=3, tonic=7, melody=music.mel(     # Petzold, Minuet in G (1725)
    "D5:1 G4:.5 A4:.5 B4:.5 C5:.5 D5:1 G4:1 G4:1 E5:1 C5:.5 D5:.5 E5:.5 F#5:.5 G5:1 G4:1 G4:1"),
    chords=music.chords("G:3 G:3 C:3 G:3"))

D = [3.0, 3.0, 3.4, 3.0, 3.2, 3.4, 3.3]
FLY = 1700
CORAL, CREAM, SLATE, MUSTARD, PLUM, SAGE = (240, 125, 105), (255, 236, 205), (70, 90, 150), (235, 180, 50), (70, 40, 80), (150, 195, 160)
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
ROBE = dict(GERALD, top=(240, 120, 170), top_sh=(205, 90, 140))


def living(cv, t):
    """Coral living room with cream polka dots, slate floor, a framed Kenji portrait with a GERALD sticky, a window."""
    sky(cv, CORAL, shade(CORAL, .85), 0, FLY)
    for j in range(16):
        for i in range(9):
            cv.drawCircle(-20 + i * 140 + (70 if j % 2 else 0), 40 + j * 110, 16, fillp(CREAM, 150))
    cv.drawRect(skia.Rect(-300, FLY - 300, 1400, FLY), fillp(shade(CORAL, .75)))
    for i in range(14):
        cv.drawRect(skia.Rect(i * 90, FLY - 290, i * 90 + 8, FLY - 10), fillp(shade(CORAL, .62)))
    ground(cv, FLY, SLATE, shade(SLATE, .7))
    draw(cv, ell(420, FLY + 90, 420, 70), MUSTARD, w=6, a=230)                 # rug
    draw(cv, rrect(40, 1020, 260, 1280, 10), (120, 80, 50), w=8)               # portrait
    cv.drawRect(skia.Rect(62, 1042, 238, 1258), fillp((200, 230, 250)))
    face(cv, 150, 1130, .28, expr="joy")
    cv.save(); cv.translate(165, 1185); cv.rotate(-8)
    draw(cv, rrect(-80, -40, 80, 40, 4), (255, 245, 120), w=4)
    text(cv, "GERALD", 0, 2, 40, INK, path=CB); cv.restore()
    draw(cv, rrect(620, 1010, 920, 1390, 10), CREAM, w=8)                       # window
    cv.save(); cv.clipPath(rrect(640, 1030, 900, 1370, 4), doAntiAlias=True)
    sky(cv, (130, 200, 250), (210, 240, 255), 1030, 1370)
    face(cv, 770, 1210 + 8 * math.sin(t * 9), .5, rot=4 * math.sin(t * 5), expr="sad")
    cv.drawRect(skia.Rect(640, 1030, 900, 1370), fillp(WHITE, 40))
    cv.restore()
    cv.drawPath(poly([(770, 1030), (770, 1370)], close=False), strokep(CREAM, 10))
    draw(cv, rrect(600, 1385, 940, 1415, 6), CREAM, w=6)


def case_set(wall, glow_c):
    """True-crime interview set: dark gradient, spotlight, a cork evidence board with red string."""
    def f(cv, t):
        sky(cv, wall, shade(wall, .5), 0, 1920)
        glow(cv, 540, 1150, 640, glow_c, 80)
        draw(cv, rrect(660, 760, 1040, 1120, 10), (190, 140, 90), w=8)
        pins = [(720, 820), (960, 840), (760, 1060), (990, 1050), (860, 950)]
        for i in range(len(pins)):
            for j in range(i + 1, len(pins)):
                if (i + j) % 2: cv.drawPath(poly([pins[i], pins[j]], close=False), strokep(RED, 4))
        for k, (x, y) in enumerate(pins):
            draw(cv, rrect(x - 40, y - 34, x + 40, y + 34, 3), WHITE, w=4)
            if k == 0: face(cv, x, y - 2, .13, expr="shock")
            elif k == 4: cv.drawCircle(x, y, 18, fillp((240, 200, 160)))
            else: tuna_can(cv, 0, x, y + 16, .35)
            cv.drawCircle(x, y - 30, 7, fillp(RED))
    return f


def rec(cv, t):
    if int(t * 2) % 2 == 0: cv.drawCircle(95, 130, 20, fillp(RED))
    text(cv, "CASE FILE #117", 120, 132, 40, WHITE, stroke=5, align="l")


def tape(name, role, c):
    """Lower third that looks like a strip of label tape, stamped on."""
    def f(cv, t):
        if t < .25: return
        k = min(1, (t - .25) / .15)
        cv.save(); cv.translate(380, 1470); cv.rotate(-2); cv.scale(1.3 - .3 * k, 1.3 - .3 * k)
        draw(cv, rrect(-320, -60, 320, 22, 6), c, w=6)
        text(cv, name, 0, -18, 60, WHITE, stroke=5)
        draw(cv, rrect(-300, 26, 300, 80, 6), WHITE, w=5)
        text(cv, role, 0, 54, 36, INK, path=CB)
        cv.restore()
    return f


def tuna_can(cv, t, x=0, y=0, s=1.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    draw(cv, rrect(-80, -90, 80, 0, 14), (200, 205, 215), w=6)
    cv.drawRect(skia.Rect(-78, -70, 78, -24), fillp((60, 140, 220)))
    text(cv, "TUNA", 0, -46, 34, WHITE)
    draw(cv, ell(0, -90, 80, 18), (230, 232, 238), w=5)
    cv.restore()


def key_shape(cv, s=1.0):
    cv.save(); cv.scale(s, s)
    cv.drawCircle(0, 0, 30, strokep(INK, 16)); cv.drawCircle(0, 0, 30, strokep(MUSTARD, 9))
    draw(cv, rrect(26, -9, 120, 9, 4), MUSTARD, w=4)
    draw(cv, rrect(90, 6, 104, 30, 2), MUSTARD, w=4); draw(cv, rrect(66, 6, 80, 24, 2), MUSTARD, w=4)
    cv.restore()


def spinning_key(cv, hr, hl, t):
    x, y = hr
    cv.save(); cv.translate(x, y - 20); cv.rotate(t * 900)
    cv.translate(0, -50); key_shape(cv, .9); cv.restore()


def mug(cv, hr, hl, t):
    x, y = hr
    draw(cv, rrect(x - 40, y - 90, x + 40, y + 10, 10), (255, 245, 235), w=6)
    cv.drawPath(rrect(x + 36, y - 70, x + 70, y - 20, 14), strokep(INK, 8))
    text(cv, "KENJI", x, y - 40, 22, RED, path=CB)


def flyer(cv, t):
    draw(cv, rrect(-300, -380, 300, 380, 8), (255, 252, 240), w=8)
    cv.drawCircle(0, -360, 18, fillp(RED))
    text(cv, "ROOM", 0, -250, 120, INK)
    text(cv, "FOR RENT", 0, -120, 100, RED)
    text(cv, "ASK THE CAT", 0, 10, 62, SLATE)
    for dx, dy, r in ((0, 190, 70), (-80, 100, 30), (-28, 78, 30), (28, 78, 30), (80, 100, 30)):
        cv.drawCircle(dx, dy + 50, r, fillp(INK))
    for i in range(6):
        cv.drawPath(poly([(-270 + i * 100, 330), (-270 + i * 100, 378)], close=False), strokep(INK, 3))


def lease(cv, hr, hl, t):
    x, y = hr[0] + 170, hr[1] - 40
    draw(cv, rrect(x - 130, y - 260, x + 130, y + 20, 6), WHITE, w=6)
    text(cv, "LEASE", x, y - 215, 56, INK)
    for i in range(4): cv.drawPath(poly([(x - 100, y - 160 + i * 34), (x + 100, y - 160 + i * 34)], close=False), strokep((170, 170, 180), 5))
    for dx, dy, r in ((0, -20, 26), (-30, -52, 11), (-10, -60, 11), (10, -60, 11), (30, -52, 11)):
        cv.drawCircle(x + 60 + dx, y + dy, r, fillp(RED))


def kitchen(cv, t):
    """Sage kitchen with checker tiles, a fridge, and the window above the sink."""
    sky(cv, SAGE, shade(SAGE, .85), 0, FLY)
    for j in range(6):
        for i in range(12):
            if (i + j) % 2: cv.drawRect(skia.Rect(i * 90, 1060 + j * 90, i * 90 + 90, 1150 + j * 90), fillp(WHITE, 90))
    draw(cv, rrect(760, 520, 1080, FLY, 14), (245, 245, 250), w=8)            # fridge
    cv.drawPath(poly([(760, 900), (1080, 900)], close=False), strokep(INK, 6))
    draw(cv, rrect(800, 940, 830, 1080, 8), (190, 190, 200), w=4)
    draw(cv, rrect(840, 640, 960, 800, 4), (255, 252, 240), w=4)            # flyer magnet
    text(cv, "RENT?", 900, 720, 34, RED)
    ground(cv, FLY, (200, 120, 80), shade((200, 120, 80), .7))


def table(cv, t):
    draw(cv, rrect(-330, -40, 330, 0, 8), (170, 100, 60), w=7)
    draw(cv, rrect(-290, 0, -250, 300, 6), (140, 80, 45), w=6)
    draw(cv, rrect(250, 0, 290, 300, 6), (140, 80, 45), w=6)


def night_tree(cv, t):
    sky(cv, (20, 25, 70), (90, 60, 120), 0, 1920)
    stars(cv, t, n=70, seed=117, y1=1100)
    moon(cv, 820, 300, 80)
    skyline(cv, t, base=1500, seed=11, col=(40, 35, 80))
    tube(cv, (-200, 1650), (500, 1560), (1300, 1640), 90, (110, 70, 45), ow=8)
    for x, y in ((120, 1610), (900, 1600)):
        draw(cv, ell(x, y - 40, 60, 30), (90, 160, 80), w=5)


def nest(cv, t):
    draw(cv, ell(0, 0, 330, 110), (150, 105, 60), w=8)
    for i in range(14):
        a = i * 0.45
        cv.drawPath(poly([(-310 + i * 46, -60 + 30 * math.sin(a)), (-250 + i * 46, 50 - 30 * math.cos(a))], close=False),
                    strokep((110, 75, 40), 9))


def sign_fries(cv, t):
    draw(cv, rrect(-130, -150, 130, -30, 6), WHITE, w=5)
    text(cv, "RENT:", 0, -115, 40, INK)
    text(cv, "2 FRIES", 0, -60, 46, RED)
    cv.drawPath(poly([(0, -30), (0, 40)], close=False), strokep(INK, 10))


def shower_cap(cv, t):
    draw(cv, ell(0, 0, 120, 60), (255, 150, 200), w=6)
    for i in range(-3, 4): cv.drawCircle(i * 30, 40 - abs(i) * 4, 9, fillp(WHITE))


def crown_tuna(cv, t):
    tuna_can(cv, t, 0, 0, 1.0)


# ---------------------------------------------------------------- scenes
def s0(loop=False):
    """Hook: Gerald in Kenji's pink robe spins Kenji's house key; Kenji's face is squashed on the window outside."""
    g = Human(ROBE, 380, FLY + 40, .74, seed=.7); g.z = 4
    g.prop.set(-1, spinning_key)
    g.at(-1, pose="present", expr="smug", talk=1.4).at(1.9, pose="hips", expr="smile")
    g.look.k = [(0, (0, 0)), (1.9, (.9, -.3))]
    acts = [g]
    if not loop:
        items = [dict(big("I LIVE", 0, 320, 190), pop=False), dict(big("HERE NOW.", 0, 500, 190, YELLOW), pop=False),
                 cap("(it's kenji's house.)", 1.9, 680, 58, bg=WHITE)]
        fg = [rec, tape("GERALD", "ex-mayor. new tenant.", RED)]
    else:
        tn = Prop(crown_tuna, 700, FLY + 80, 1.0, z=5)
        c = Cat(700, FLY - 10, .42, hat="crown", seed=.3); c.z = 6; c.at(-1, expr="smug").at(1.6, expr="happy")
        acts += [tn, c, sparkle(.2, 700, FLY - 200, seed=17)]
        items = [big("I LIVE", 0, 320, 190, until=1.6), big("HERE NOW.", 0, 500, 190, YELLOW, until=1.6),
                 cap("(landlord: the cat.)", .6, 680, 58, bg=WHITE, until=1.6),
                 CS(["WHAT RENT WOULD", "YOU PAY A CAT?"], 1.6, 560, 72)]
        fg = [rec]
    return Scene(D[6] if loop else D[0], bg=[(1.0, living)], actors=acts, fg=fg, vig=50, items=items,
                 cam=Cam((520, 1300, 1.12), (525, 1310, 1.17)))


def s1():
    """Gerald's talking head: 'I ANSWERED AN AD.' A flyer slams onto the screen: ROOM FOR RENT. ASK THE CAT."""
    T = 1.3
    g = Human(ROBE, 470, 1900, 1.15, seed=.7)
    g.prop.set(-1, mug)
    g.at(-1, pose="hold", expr="smile", talk=1.2).at(T + .3, pose="shrug", expr="smug")
    g.look.k = [(0, (.4, 0))]
    fl = Prop(flyer, 720, 0, .62, z=8)
    fl.y.k = [(0, 2600), (T, 2600), (T + .25, 1240), (T + .4, 1220), (99, 1220)]
    fl.rot.k = [(0, 30), (T, 30), (T + .25, -6), (T + .4, 4), (99, 4)]
    return Scene(D[1], bg=[(1.0, case_set(PLUM, (255, 190, 150)))], actors=[g, fl, pow_(T + .25, 720, 1220, .6)],
                 fg=[rec], vig=90, cam=Cam((540, 1000, 1.0), (540, 1010, 1.05), shake=(T + .2, T + .45, 10)),
                 items=[big('"I ANSWERED', 0, 320, 170), big('AN AD."', 0, 490, 190, YELLOW)])


def s2():
    """Cutaway, kitchen: Gerald puts down a tuna can; Mochi slowly pushes the house key off the table. Deal."""
    T = 1.9
    tb = Prop(table, 560, 1400, 1.0, z=2)
    g = Human(GERALD, 170, FLY + 60, .62, seed=.7); g.z = 3
    g.prop.set(-1, lambda cv, hr, hl, t: tuna_can(cv, t, hr[0], hr[1] + 20, .8) if t < .9 else None)
    g.at(-1, pose="hold", expr="smile", talk=.8).at(.9, pose="present", expr="joy").at(T + .5, pose="cheer", expr="joy")
    g.look.k = [(0, (.9, -.2))]
    tn = Prop(lambda cv, t: tuna_can(cv, t, 0, 0, .8), 380, 1360, 1.0, z=4); tn.hidden = [(-9, .9)]
    c = Cat(600, 1360, .46, seed=.3); c.z = 5
    c.at(-1, expr="stare").at(1.2, expr="smug")
    ky = Prop(lambda cv, t: key_shape(cv, 1.1), 0, 0, 1.0, z=6)
    ky.x.k = [(0, 760), (1.2, 760), (T, 900), (T + .5, 960)]
    ky.y.k = [(0, 1330), (T, 1330), (T + .5, FLY + 40)]
    ky.rot.k = [(0, 0), (T, 0), (T + .5, 260)]
    pw = Prop(lambda cv, t: draw(cv, ell(0, 0, 40, 30), WHITE, w=5), 0, 0, 1.0, z=7)
    pw.x.k = [(0, 700), (1.2, 700), (T, 840)]; pw.y.k = [(0, 1300)]; pw.hidden = [(-9, 1.1), (T + .2, 99)]
    return Scene(D[2], bg=[(1.0, kitchen)], actors=[tb, g, tn, c, ky, pw, pow_(T + .5, 960, FLY, .4)], vig=50,
                 cam=Cam((560, 1280, 1.05), (600, 1300, 1.12)),
                 items=[big("RENT:", 0, 320, 170), big("1 TUNA.", .2, 490, 200, YELLOW),
                        cap("(key off the table = yes.)", T + .5, 670, 56, bg=WHITE)])


def s3():
    """The pigeon's talking head, in a pink shower cap: 'BEST LANDLORD EVER.' (he rents the bathtub)."""
    T = 1.4
    p = Pigeon(560, 1500, 1.7, flip=True, seed=.2); p.flap = [(T, T + .5)]
    p.expr.k = [(0, "neutral")]
    sc_ = Prop(shower_cap, 432, 1025, .95, z=5)
    return Scene(D[3], bg=[(1.0, case_set((30, 90, 100), (190, 255, 230)))], actors=[p, sc_],
                 fg=[rec, tape("THE PIGEON", "witness. also a tenant.", SLATE)], vig=90,
                 cam=Cam((540, 1000, 1.0), (540, 1010, 1.06), shake=(T, T + .25, 8)),
                 items=[big('"BEST LANDLORD', 0, 320, 150), big('EVER."', 0, 480, 210, YELLOW),
                        cap("(he rents the bathtub.)", T, 660, 56, bg=WHITE)])


def s4():
    """Mom's talking head holds up the lease (signed with a paw): 'GERALD PAYS.' / 'KENJI DOESN'T.'"""
    T = 1.5
    m = Human(MOM, 470, 1860, 1.1, seed=.7)
    m.prop.set(-1, lease)
    m.at(-1, pose="hold", expr="smile", talk=1.1).at(T, pose="hold", expr="smug", talk=.8)
    m.look.k = [(0, (.3, 0)), (T, (.9, -.2))]
    return Scene(D[4], bg=[(1.0, case_set((150, 100, 30), (255, 230, 160)))], actors=[m],
                 fg=[rec, tape("HIS MOM", "co-signed. with the cat.", PLUM)], vig=90,
                 cam=Cam((540, 960, 1.0), (540, 975, 1.05)),
                 items=[big('"GERALD PAYS."', 0, 330, 150),
                        big('"KENJI DOESN\'T."', T, 500, 140, YELLOW),
                        cap("(she picked a side.)", T + .6, 670, 56, bg=WHITE)])


def s5():
    """And Kenji? He rents the pigeon's nest now (rent: 2 fries). Shivering, at night, the pigeon beside him."""
    T = 1.2
    k = Human(KENJI, 420, 1760, .78, seed=.4); k.z = 3
    k.at(-1, pose="cold", expr="sad").at(T + .7, pose="shrug", expr="worried", talk=.8)
    k.look.k = [(0, (0, .2)), (T + .7, (.9, -.2))]
    k.rot.k = [(j * .12, 3 if j % 2 else -3) for j in range(30)]
    ns = Prop(nest, 430, 1640, 1.0, z=5)
    p = Pigeon(800, 1600, .7, flip=True, seed=.4); p.z = 6; p.flap = [(T + .7, T + 1.1)]
    sg = Prop(sign_fries, 780, 1450, 1.0, z=4)
    sg.y.k = [(0, 1900), (T, 1900), (T + .3, 1450)]
    return Scene(D[5], bg=[(1.0, night_tree)], actors=[k, ns, sg, p], fg=[Snow(30, seed=1171, near=True)], vig=70,
                 cam=Cam((540, 1250, 1.0), (560, 1270, 1.08)),
                 items=[big("AND KENJI?", 0, 320, 170, until=T),
                        big("HE RENTS", T, 320, 170), big("THE NEST.", T, 490, 190, YELLOW),
                        cap("(from the pigeon.)", T + .7, 670, 58, bg=WHITE)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s0(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("nachtmusik", 0, s[1], style="jolly", bpm=200)
    m.cue("nachtmusik", s[1], s[2], style="tension", bpm=170, minor=True)
    m.cue("minuet", s[2], s[3], style="sneaky", bpm=190)
    m.cue("nachtmusik", s[3], s[4], style="musicbox", bpm=160)
    m.cue("minuet", s[4], s[5], style="triumph", bpm=180)
    m.cue("minuet", s[5], s[6], style="musicbox", bpm=110, minor=True)
    m.cue("nachtmusik", s[6], end, style="jolly", bpm=200)
    m.sfx("whoosh", 0, .3); m.sting(1.9, "question", .3)
    m.sfx("whoosh", s[1] + 1.2, .5); m.sfx("slam", s[1] + 1.55, .6); m.sting(s[1] + 1.7, "ding", .35)
    m.sfx("thud", s[2] + .9, .4); meow(m, s[2] + 1.3, .4); m.sfx("pop", s[2] + 2.4, .5); m.sting(s[2] + 2.5, "chime", .4)
    coo(m, s[3] + 1.4, .7); m.sting(s[3] + 1.6, "ding", .3)
    m.sting(s[4] + 1.5, "sad", .35)
    m.sfx("wind", s[5], .3); coo(m, s[5] + 1.9, .5); m.sting(s[5] + 1.3, "sad", .35)
    meow(m, s[6] + .4, .4); m.sting(s[6] + 1.6, "question", .35)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep117", scenes, score, check="--check" in sys.argv)
