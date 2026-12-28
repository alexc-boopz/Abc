import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle
from ep84 import burst, slap, jig

# Part 121: NO HUMANS ON THE COUCH. FORMAT: Against the clock. Pays off Part 120's tease ("Kenji's first night in
# Mochi's house, house rule: no humans on the couch"): 60 seconds to lights out and Kenji needs a bed. He dives for
# the couch and a NO HUMANS sign slams down. SPOT 1: the bathtub -> the pigeon is in a bubble bath (with a duck).
# SPOT 2: the floor -> Mochi knocks a glass of water onto him (the floor is the cat's too). SPOT 3: the closet ->
# Gerald: "NO VACANCY." 00:05: Kenji puts on cat ears: I'M A CAT NOW. Mochi squints... and allows it. LIGHTS OUT:
# Kenji gets the couch (Kenji wins) - and the cat sleeps on his face. Loop: the frame-1 couch framing. Comment
# prompt: would you let him on the couch?

music.CAROLS["lullaby"] = dict(meter=3, tonic=7, melody=music.mel(   # Brahms, "Wiegenlied" Op. 49 No. 4 (1868)
    "B4:.5 B4:.5 D5:2 B4:.5 B4:.5 D5:2 B4:.5 D5:.5 G5:1 F#5:1.5 E5:.5 E5:1 D5:1 "
    "A4:.5 B4:.5 C5:1 A4:1 A4:.5 B4:.5 C5:2 A4:.5 C5:.5 F#5:.5 E5:.5 D5:1 F#5:1 G5:2"),
    chords=music.chords("G:3 G:3 G:3 D:3 D:3 D:3 D7:3 G:3"))
music.CAROLS["mountain_king"] = dict(meter=4, tonic=9, melody=music.mel(   # Grieg, "In the Hall of the Mountain King" (1875)
    "A3:.5 B3:.5 C4:.5 D4:.5 E4:.5 C4:.5 E4:1 D#4:.5 B3:.5 D#4:1 D4:.5 Bb3:.5 D4:1 "
    "A3:.5 B3:.5 C4:.5 D4:.5 E4:.5 C4:.5 E4:.5 A4:.5 G4:.5 E4:.5 C4:.5 E4:.5 G4:1.5"),
    chords=music.chords("Am:4 E7:2 Dm:2 Am:4 C:2 E7:2"))

D = [3.0, 3.0, 3.1, 3.0, 3.2, 2.8, 3.6]
ST = list(np.cumsum([0] + D[:-1]))
FLY = 1700
INDIGO, MUSTARD, CORAL, MINT, LILAC = (44, 46, 110), (215, 160, 60), (235, 95, 90), (120, 215, 190), (180, 150, 230)
POSES["dive"] = ((330, -620), (250, -560))


def left_at(si, t):
    return max(0.0, 60 - (ST[si] + t) * (55 / ST[5]))


def timer(si, late=None, x=740, y=1250):
    def f(cv, t):
        left = left_at(si, t); s = int(math.ceil(left)); blink = int(t * 6) % 2
        draw(cv, rrect(-190, -70, 190, 70, 26), (16, 14, 40), w=10)
        cv.drawPath(ell(-130, 0, 40, 40), fillp((255, 235, 150)))
        cv.drawPath(ell(-115, -12, 34, 34), fillp((16, 14, 40)))      # crescent moon
        lab = late if late else f"{s // 60}:{s % 60:02d}"
        text(cv, lab, 45, 4, 96 if len(lab) <= 5 else 66, (255, 230, 80) if late or (left > 10 or blink) else (255, 70, 80))
    return Prop(f, x, y, z=9)


# ---------------------------------------------------------------- sets
def living(cv, t):
    """Night living room: indigo wall with little moons, mustard floor, a moon window, a floor lamp."""
    room(cv, t, wall=INDIGO, floor=MUSTARD, y=FLY - 100, window=True, night=True)
    for i in range(8):
        for j in range(6):
            x, y = 60 + i * 145 + (j % 2) * 72, 130 + j * 150
            cv.drawPath(ell(x, y, 16, 16), fillp((255, 235, 160), 70))
            cv.drawPath(ell(x + 7, y - 5, 13, 13), fillp(shade(INDIGO, 1.05)))
    cv.save(); cv.clipPath(rrect(625, 325, 915, 695, 4), doAntiAlias=True)
    glow(cv, 840, 420, 110, (255, 240, 180), 90); cv.drawPath(ell(840, 420, 46, 46), fillp((255, 245, 200))); cv.restore()
    cv.drawPath(poly([(110, FLY - 100), (110, 1020)], close=False), strokep((40, 30, 40), 12))
    glow(cv, 110, 1000, 260, (255, 210, 120), 70)
    draw(cv, poly([(40, 1040), (180, 1040), (150, 930), (70, 930)]), (255, 200, 110), w=6)
    draw(cv, ell(540, FLY + 60, 420, 64), LILAC, w=6)


def couch_back(cv, t):
    draw(cv, rrect(-400, -460, 400, -140, 60), shade(CORAL, .8), w=10)


def couch_front(cv, t):
    draw(cv, rrect(-370, -230, 370, -40, 34), CORAL, w=10)
    for sd in (-1, 1): draw(cv, rrect(sd * 420 - 70, -320, sd * 420 + 70, -20, 46), CORAL, w=10)
    for x in (-320, 320): draw(cv, rrect(x - 16, -40, x + 16, 10, 6), (90, 60, 40), w=5)


def sign(cv, t):
    cv.drawPath(poly([(-150, -330), (0, -420), (150, -330)], close=False), strokep((240, 240, 240), 5))
    draw(cv, rrect(-230, -330, 230, -40, 14), (255, 250, 235), w=8)
    text(cv, "NO", 0, -260, 80, RED, stroke=0)
    text(cv, "HUMANS", 0, -175, 80, INK)
    cv.drawPath(ell(150, -95, 26, 22), fillp((245, 150, 170)))       # paw print
    for k in range(4): cv.drawPath(ell(120 + k * 20, -128 - (k % 3 == 0) * -8, 9, 9), fillp((245, 150, 170)))


def bathroom(cv, t):
    """Mint tile bathroom, lilac floor, a round mirror."""
    sky(cv, MINT, shade(MINT, .85), 0, FLY - 100)
    for i in range(10):
        cv.drawRect(skia.Rect(i * 120, 0, i * 120 + 6, FLY - 100), fillp(WHITE, 120))
    for j in range(14):
        cv.drawRect(skia.Rect(0, j * 120, W, j * 120 + 6), fillp(WHITE, 120))
    ground(cv, FLY - 100, LILAC, shade(LILAC, .7))
    draw(cv, ell(780, 820, 150, 180), (230, 245, 255), w=10)
    cv.drawPath(poly([(720, 760), (800, 700)], close=False), strokep(WHITE, 10))


def tub_back(cv, t):
    draw(cv, ell(0, -260, 420, 70), (200, 220, 235), w=8)
    cv.drawPath(ell(0, -255, 380, 50), fillp((150, 200, 240)))


def tub_front(cv, t):
    draw(cv, poly([(-430, -270), (430, -270), (380, -20), (-380, -20)]), WHITE, w=10)
    for x in (-320, 320): draw(cv, ell(x, -10, 40, 22), (230, 190, 60), w=6)
    for i in range(14):
        bx = -360 + i * 55 + 10 * math.sin(t * 3 + i); by = -290 - 30 * math.sin(i * 1.7) + 6 * math.sin(t * 4 + i)
        draw(cv, ell(bx, by, 48, 40), (250, 252, 255), w=4)
    # rubber duck
    bob = 8 * math.sin(t * 4)
    draw(cv, ell(260, -330 + bob, 52, 36), (255, 220, 60), w=5); draw(cv, ell(290, -375 + bob, 30, 28), (255, 220, 60), w=5)
    draw(cv, poly([(316, -378 + bob), (346, -370 + bob), (316, -362 + bob)]), (255, 140, 40), w=3)
    cv.drawCircle(296, -382 + bob, 5, fillp(INK))


def hallway(cv, t):
    """Lime hallway with picture frames and a teal runner."""
    sky(cv, (170, 210, 90), (130, 180, 70), 0, FLY - 100)
    for i in range(0, W + 120, 120): cv.drawRect(skia.Rect(i, 0, i + 50, FLY - 100), fillp((185, 225, 105), 120))
    ground(cv, FLY - 100, (120, 90, 70), (80, 60, 45))
    draw(cv, rrect(-200, FLY - 60, 1300, FLY + 60, 10), (40, 160, 170), w=6)
    draw(cv, rrect(760, 520, 960, 760, 6), (240, 200, 120), w=8)
    cv.drawPath(ell(860, 640, 50, 60), fillp((250, 230, 210)))


def closet_back(cv, t):
    draw(cv, rrect(-230, -880, 230, 0, 8), (60, 40, 70), w=0)
    cv.drawRect(skia.Rect(-230, -720, 230, -708), fillp((200, 200, 210)))
    for i in range(5):
        x = -170 + i * 85 + 6 * math.sin(t * 3 + i)
        cv.drawPath(poly([(x - 34, -660), (x, -708), (x + 34, -660), (x - 34, -660)], close=False), strokep((220, 220, 230), 5))
    draw(cv, rrect(-200, -40, 200, 0, 6), (230, 230, 235), w=4)


def closet_front(cv, t, door=None):
    for x0, x1 in ((-290, -230), (230, 290)):
        draw(cv, rrect(x0, -940, x1, 0, 4), (240, 240, 240), w=6)
    draw(cv, rrect(-290, -950, 290, -880, 4), (240, 240, 240), w=6)
    draw(cv, poly([(290, -930), (440, -980), (440, 40), (290, 0)]), (250, 120, 90), w=6)
    cv.drawCircle(410, -460, 14, fillp((250, 210, 70)))
    draw(cv, rrect(320, -760, 420, -680, 8), WHITE, w=4)
    text(cv, "FULL", 370, -718, 30, RED)


def sleepmask(cv, t):
    draw(cv, rrect(-150, -40, 150, 40, 30), (90, 60, 150), w=6)
    text(cv, "Z", -60, 2, 44, YELLOW); text(cv, "Z", 60, 2, 44, YELLOW)


def pillow_in_hand(cv, hr, hl, t):
    x, y = (hr[0] + hl[0]) / 2, (hr[1] + hl[1]) / 2
    draw(cv, rrect(x - 130, y - 70, x + 130, y + 60, 50), (250, 250, 255), w=6)
    cv.drawPath(poly([(x - 60, y), (x + 60, y - 10)], close=False), strokep((220, 220, 235), 6))


def glass(cv, t):
    draw(cv, poly([(-40, -110), (40, -110), (30, 0), (-30, 0)]), (200, 235, 255), w=6, a=230)
    cv.drawPath(poly([(-34, -70), (34, -70), (28, -6), (-28, -6)]), fillp((80, 170, 255), 200))


def table(cv, t):
    draw(cv, rrect(-150, -380, 150, -340, 10), (150, 95, 60), w=6)
    for x in (-120, 120): draw(cv, rrect(x - 14, -340, x + 14, 0, 6), (130, 80, 50), w=5)


def splash(t0, x, y):
    rn = __import__("random").Random(4); ds = [(rn.uniform(-2.8, -.3), rn.uniform(400, 900), rn.uniform(16, 30)) for _ in range(20)]
    def f(cv, t):
        u = t - t0
        if 0 <= u < .9:
            for a, v, r in ds:
                px, py = x + v * u * math.cos(a), y + v * u * math.sin(a) + 1400 * u * u
                cv.drawPath(ell(px, py, r, r * 1.3), fillp((90, 180, 255), int(255 * (1 - u / .9))))
    return Prop(f, 0, 0, z=9)


def drip(x, y, t0):
    def f(cv, t):
        if t < t0: return
        for i in range(4):
            u = ((t - t0) * 1.2 + i / 4) % 1
            cv.drawPath(ell(x + i * 40 - 60, y + 120 * u, 10, 14), fillp((90, 180, 255), int(240 * (1 - u))))
    return Prop(f, 0, 0, z=9)


def dark(t0, a=120):
    def f(cv, t):
        if t >= t0:
            k = min(1, (t - t0) / .25)
            cv.drawRect(skia.Rect(-800, -800, W + 800, H + 800), fillp((10, 10, 40), int(a * k)))
    return Prop(f, 0, 0, z=8)


def zzz(x, y, t0=0):
    def f(cv, t):
        if t < t0: return
        for k in range(3):
            u = ((t - t0) * .6 + k / 3) % 1
            text(cv, "z", x + 40 * u + k * 10, y - 160 * u, 50 + 30 * k, WHITE)
    return Prop(f, 0, 0, z=10)


class EarKenji(Human):
    """Kenji with a cat-ear headband from ears_t on."""
    def __init__(self, *a, ears_t=99, **k):
        super().__init__(KENJI, *a, **k); self.ears_t = ears_t

    def _head(self, cv, t, expr):
        super()._head(cv, t, expr)
        if t >= self.ears_t:
            pop = min(1.0, (t - self.ears_t) / .15)
            cv.drawPath(poly([(-175, -150), (-90, -300), (0, -320), (90, -300), (175, -150)], close=False), strokep((240, 110, 170), 22))
            for sd in (-1, 1):
                tip = (sd * 170, -300 - 150 * pop)
                draw(cv, poly([(sd * 70, -300), tip, (sd * 175, -250)]), (240, 110, 170), w=8)
                draw(cv, poly([(sd * 95, -295), (sd * 160, -300 - 110 * pop), (sd * 160, -265)]), (255, 190, 215), w=0)


def couch_set(x=540):
    return Prop(couch_back, x, FLY + 40, 1.0, z=1), Prop(couch_front, x, FLY + 40, 1.0, z=5)


# ---------------------------------------------------------------- scenes
def s0(loop=False):
    """Hook: Kenji mid-dive at the couch, a NO HUMANS sign slams down, he bounces off. (Loop: he's asleep there, cat on his face.)"""
    cb, cf = couch_set()
    c = Cat(0, 0, .46, flip=True, hat="crown", seed=.3); c.z = 6
    if not loop:
        T = .5
        sg = Prop(sign, 540, 0, 1.0, z=7)
        sg.y.k = [(0, 700), (T, FLY - 120), (T + .08, FLY - 150), (T + .16, FLY - 120)]
        k = Human(KENJI, 0, 0, .62, seed=.4); k.z = 8
        k.x.k = [(0, 110), (T, 300), (T + .5, 170), (D[0], 180)]
        k.y.k = [(0, FLY - 430), (T, FLY - 520), (T + .3, FLY - 700), (T + .6, FLY + 60), (D[0], FLY + 60)]
        k.rot.k = [(0, 62), (T, 70), (T + .6, -10), (T + .8, 0)]
        k.at(-1, pose="dive", expr="joy").at(T, pose="panic", expr="shock", talk=.8).at(T + .9, pose="facepalm", expr="sad")
        k.look.k = [(0, (.9, .2)), (T, (.6, -.6))]
        c.x.k = [(0, 820)]; c.y.k = [(0, FLY - 160)]
        c.at(-1, expr="stare"); c.look.k = [(0, (-.9, .1))]
        acts = [cb, c, cf, sg, k, timer(0, y=1000), pow_(T, 400, FLY - 420, .6)]
        items = [dict(big("NO HUMANS", 0, 310, 200), pop=False), dict(big("ON THE COUCH.", 0, 500, 170, YELLOW), pop=False),
                 cap("(60 sec to lights out.)", 1.1, 680, 60, bg=WHITE)]
        cam = Cam((540, 1300, 1.0), (545, 1295, 1.05), shake=(T, T + .3, 12))
        return Scene(D[0], bg=[(.9, living)], actors=acts, vig=30, items=items, cam=cam)
    T = 1.0
    sg = Prop(sign, 540, FLY - 120, 1.0, z=0); sg.rot.k = [(0, -12)]; sg.x.k = [(0, 820)]; sg.y.k = [(0, FLY + 80)]
    k = EarKenji(0, 0, .6, seed=.4, ears_t=-1); k.z = 3
    k.x.k = [(0, 470)]; k.y.k = [(0, FLY - 250)]; k.rot.k = [(0, 86)]
    k.at(-1, pose="idle", expr="sleep").at(T + .1, expr="shock", talk=.6).at(T + .9, expr="sleep")
    c.x.k = [(0, 150), (T - .3, 150), (T, 800)]; c.y.k = [(0, FLY + 60), (T - .3, FLY + 60), (T - .1, FLY - 500), (T, FLY - 300)]
    c.at(-1, expr="neutral").at(T + .2, expr="sleep")
    acts = [cb, sg, k, c, cf, dark(-1, 70), zzz(560, 1150, T + .9), timer(6, late="ZZZ", y=1000), pow_(T, 800, FLY - 330, .5)]
    items = [big("HE GOT THE COUCH.", 0, 310, 150, until=1.8), cap("(the cat got his face.)", T + .1, 470, 58, bg=WHITE, until=1.8),
             CS(["WOULD YOU LET HIM", "ON THE COUCH?"], 1.8, 400, 84)]
    return Scene(D[6], bg=[(.9, living)], actors=acts, vig=30, items=items,
                 cam=Cam((540, 1300, 1.0), (545, 1295, 1.05), shake=(T, T + .2, 8)))


def s1():
    """SPOT 1: THE BATHTUB. Kenji walks in with his pillow; the pigeon is in a bubble bath."""
    T = 1.1
    tb, tf = Prop(tub_back, 620, FLY + 40, 1.0, z=1), Prop(tub_front, 620, FLY + 40, 1.0, z=5)
    p = Pigeon(0, 0, .55, flip=True, seed=.2); p.z = 3
    p.x.k = [(0, 640)]; p.y.k = [(0, FLY - 250), (T, FLY - 250), (T + .25, FLY - 340), (T + .5, FLY - 280)]
    p.flap = [(T, T + .6)]; p.z = 6
    k = Human(KENJI, 0, FLY + 40, .6, seed=.4); k.z = 6
    k.x.k = [(0, -100), (T, 200)]
    k.at(-1, pose="hold", expr="joy", walk=T, prop=pillow_in_hand).at(T, pose="panic", expr="shock", talk=.5)
    k.look.k = [(0, (.9, 0)), (T, (.9, -.5))]
    return Scene(D[1], bg=[(.95, bathroom)], actors=[tb, p, tf, k, timer(1), pow_(T + .2, 640, FLY - 330, .5)], vig=30,
                 cam=Cam((520, 1300, 1.0), (560, 1300, 1.06), shake=(T + .2, T + .4, 8)),
                 items=[big("SPOT 1: THE TUB.", 0, 310, 170, until=T + .2), big("TAKEN.", T + .2, 310, 230, YELLOW),
                        cap("(by a pigeon. in bubbles.)", T + .8, 500, 60, bg=WHITE)])


def s2():
    """SPOT 2: THE FLOOR. Kenji lies down on the rug, Mochi pushes a glass of water off the table onto him."""
    T = 1.4
    tbl = Prop(table, 820, FLY + 40, 1.0, z=2)
    g = Prop(glass, 0, 0, 1.0, z=4)
    g.x.k = [(0, 760), (T - .3, 760), (T - .15, 700), (T, 560)]; g.y.k = [(0, FLY - 300), (T - .3, FLY - 300), (T, FLY - 20)]
    g.rot.k = [(0, 0), (T - .3, 0), (T, -160)]
    c = Cat(890, FLY - 300, .4, flip=True, hat="crown", seed=.3); c.z = 3
    c.at(-1, expr="stare").at(T - .5, expr="smug"); c.look.k = [(0, (-.9, .6))]
    k = Human(KENJI, 0, 0, .6, seed=.4); k.z = 5
    k.x.k = [(0, 330)]; k.y.k = [(0, FLY + 40), (.5, FLY + 40), (.8, FLY - 20)]; k.rot.k = [(0, 0), (.4, 0), (.8, 86)]
    k.at(-1, pose="hold", expr="smile", prop=pillow_in_hand).at(.8, expr="sleep").at(T, pose="panic", expr="shock", prop=None, talk=.6).at(T + .9, pose="idle", expr="sad")
    return Scene(D[2], bg=[(.9, living)], actors=[tbl, c, k, g, splash(T, 560, FLY - 60), drip(460, FLY - 200, T + .5), timer(2, x=330)], vig=30,
                 cam=Cam((560, 1330, 1.08), (560, 1320, 1.14), shake=(T, T + .25, 10)),
                 items=[big("SPOT 2: THE FLOOR.", 0, 310, 160, until=T), big("SPLASH.", T, 310, 230, YELLOW),
                        cap("(the floor is the cat's too.)", T + .6, 500, 56, bg=WHITE)])


def s3():
    """SPOT 3: THE CLOSET. Kenji opens it: Gerald, in a sleep mask: NO VACANCY."""
    T = 1.0
    cl = Prop(closet_back, 560, FLY + 20, 1.0, z=1); cf = Prop(lambda cv, t: closet_front(cv, t), 560, FLY + 20, 1.0, z=4)
    g = Human(GERALD, 560, FLY + 20, .55, seed=.7); g.z = 2
    g.at(-1, pose="idle", expr="sleep").at(T, pose="point", expr="angry", talk=1.0)
    g.look.k = [(0, (-.6, 0))]
    mk = Prop(sleepmask, 560, FLY + 20 - 560 * .55 - 25, .55, z=3); mk.y.k = [(0, FLY - 290), (T, FLY - 290), (T + .2, FLY - 400)]
    k = Human(KENJI, 0, FLY + 40, .6, flip=False, seed=.4); k.z = 5
    k.x.k = [(0, 80), (.8, 170)]
    k.at(-1, pose="hold", expr="smile", walk=.8, prop=pillow_in_hand).at(T + .1, pose="shrug", expr="shock")
    k.look.k = [(0, (.9, 0))]
    return Scene(D[3], bg=[(.9, hallway)], actors=[cl, g, mk, cf, k, timer(3, x=700)], vig=30,
                 cam=Cam((540, 1300, 1.0), (540, 1290, 1.05)),
                 items=[big("SPOT 3: THE CLOSET.", 0, 310, 155, until=T), big("GERALD:", T, 310, 180, YELLOW),
                        big("\"NO VACANCY.\"", T, 480, 160), cap("(he pays rent. in coupons.)", T + .8, 650, 56, bg=WHITE)])


def s4():
    """00:05. Close-up on violet rays: Kenji snaps on cat ears. I'M A CAT NOW. Mochi squints... nods."""
    T = .9
    k = EarKenji(400, 2180, 1.0, seed=.4, ears_t=T); k.z = 4
    k.at(-1, pose="think", expr="intense").at(T, pose="cheer", expr="smug", talk=.9)
    k.look.k = [(0, (.4, -.3)), (T, (.8, .1))]
    c = Cat(860, 2080, .5, flip=True, hat="crown", seed=.3); c.z = 5
    c.at(-1, expr="stare").at(2.0, expr="happy"); c.look.k = [(0, (-.9, -.3))]
    return Scene(D[4], bg=[(1.0, rays((120, 70, 200), (190, 140, 250), 480, 1300))], actors=[k, c, sparkle(2.0, 540, 1300, seed=7), timer(4, late="0:05", x=330, y=1180)], vig=30,
                 cam=Cam((540, 1300, 1.0), (540, 1310, 1.07), shake=(T, T + .2, 8)),
                 items=[big("NEW PLAN:", 0, 310, 200, until=T), big("I'M A CAT NOW.", T, 310, 170, YELLOW),
                        cap("(the cat is... thinking.)", T + .6, 480, 58, bg=WHITE, until=2.0),
                        cap("(APPROVED.)", 2.0, 480, 70, bg=(140, 255, 170))])


def s5():
    """LIGHTS OUT. Kenji leaps onto the couch with his pillow; the lights go out; he's asleep. He won."""
    T = .9
    cb, cf = couch_set()
    k = EarKenji(0, 0, .6, seed=.4, ears_t=-1); k.z = 3
    k.x.k = [(0, 150), (T, 470)]; k.y.k = [(0, FLY + 40), (T * .5, FLY - 400), (T, FLY - 250)]
    k.rot.k = [(0, 0), (T * .6, 40), (T, 86)]
    k.at(-1, pose="cheer", expr="joy", talk=.5).at(T, pose="idle", expr="sleep")
    c = Cat(150, FLY + 60, .42, hat="crown", seed=.3); c.z = 6; c.at(-1, expr="happy").at(1.6, expr="smug")
    c.look.k = [(0, (.9, -.3))]
    return Scene(D[5], bg=[(.9, living)], actors=[cb, k, cf, c, dark(T + .2, 90), zzz(600, 1200, T + .5), timer(5, y=1000)], vig=30,
                 cam=Cam((540, 1300, 1.0), (545, 1300, 1.04)),
                 items=[big("0:00. LIGHTS OUT.", 0, 310, 160), cap("(he made it.)", T + .3, 480, 64, bg=WHITE)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s0(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("mountain_king", 0, s[1], style="sneaky", bpm=150, minor=True)
    m.cue("mountain_king", s[1], s[2], style="tension", bpm=170)
    m.cue("lullaby", s[2], s[2] + 1.3, style="musicbox", bpm=110); m.cue("mountain_king", s[2] + 1.3, s[3], style="tension", bpm=190)
    m.cue("mountain_king", s[3], s[4], style="sneaky", bpm=205)
    m.cue("mountain_king", s[4], s[4] + 2.0, style="tension", bpm=225); m.cue("lullaby", s[4] + 2.0, s[5], style="triumph", bpm=150)
    m.cue("lullaby", s[5], s[6], style="musicbox", bpm=120)
    m.cue("lullaby", s[6], s[6] + 1.8, style="musicbox", bpm=120); m.cue("mountain_king", s[6] + 1.8, end, style="sneaky", bpm=150, minor=True)
    m.sfx("whoosh", .05, .4); m.sfx("slam", .5, .7); m.sting(.6, "sad", .3); meow(m, 1.6, .35)
    m.sfx("pop", s[1] + .6, .25); coo(m, s[1] + 1.3, .55); m.sting(s[1] + 1.4, "ding", .35); coo(m, s[1] + 2.1, .4)
    m.sfx("thud", s[2] + .8, .3); m.sfx("whoosh", s[2] + 1.1, .3); m.sfx("boom", s[2] + 1.4, .35); m.sting(s[2] + 1.6, "sad", .35); meow(m, s[2] + 2.2, .4)
    m.sfx("slam", s[3] + .9, .4); m.sting(s[3] + 1.1, "question", .35)
    m.sfx("pop", s[4] + .9, .45); m.sting(s[4] + 1.0, "ding", .35); meow(m, s[4] + 1.9, .4); m.sting(s[4] + 2.0, "fanfare", .4)
    m.sfx("whoosh", s[5] + .2, .4); m.sfx("thud", s[5] + .9, .45); m.sting(s[5] + 1.2, "chime", .4)
    m.sfx("whoosh", s[6] + .6, .3); m.sfx("thud", s[6] + 1.0, .45); meow(m, s[6] + 1.2, .35); m.sting(s[6] + 1.9, "question", .35)
    for t in s[1:]: m.sfx("whoosh", t - .12, .2)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep121", scenes, score, check="--check" in sys.argv)
