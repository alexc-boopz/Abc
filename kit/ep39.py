import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music

# Part 39: Kenji's ugly sweater contest. FORMAT: Tier list / ranking. Kenji ranks his four homemade
# ugly sweaters S to D, Mochi re-ranks them with paw swipes, then the contest (judge: Mom) is won by
# the D-tier sweater, worn by the cat it was knitted from. Sets: Kenji's teal garage "tier wall",
# the community-hall stage (purple curtains, judge table). Hook style: tier-list board + a claim.
# Loops: the last shot is the frame-1 framing (tier wall, Kenji left, Mochi right).

FLOOR_Y = 1560
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
GOLD = (255, 205, 70)
RED = (220, 50, 60)
GREEN = (40, 140, 80)
TIERS = [("S", (255, 110, 110)), ("A", (255, 180, 100)), ("B", (255, 225, 110)), ("C", (170, 230, 120)),
         ("D", (120, 190, 255))]
BX0, BX1, BY0, ROW = 60, 900, 540, 124
TX = [330, 520, 710]       # slot x inside a row


def row_y(r):
    return BY0 + ROW * r + ROW / 2


# ---------------------------------------------------------------- sweaters
def sweater_shape(cv, col, w=6):
    body = poly([(-70, -80), (-30, -92), (0, -78), (30, -92), (70, -80), (120, -30), (96, 0), (72, -20),
                 (72, 80), (-72, 80), (-72, -20), (-96, 0), (-120, -30)])
    draw(cv, body, col, w=w)
    return body


def sweater(kind):
    def f(cv, t):
        if kind == "blinker":
            body = sweater_shape(cv, GREEN)
            cv.save(); cv.clipPath(body, doAntiAlias=True)
            for i in range(9):
                x = -100 + i * 25
                y = -40 + 22 * math.sin(i * 1.3) + (i % 3) * 30
                on = (int(t * 6) + i) % 2 == 0
                c = [(255, 70, 70), (255, 220, 60), (90, 170, 255)][i % 3]
                if on:
                    glow(cv, x, y, 20, c, 160)
                draw(cv, ell(x, y, 9, 12), c if on else shade(c, 0.5), w=3)
            cv.restore()
            draw(cv, body, None, w=6)
        elif kind == "trash":
            body = sweater_shape(cv, (35, 35, 42))
            cv.save(); cv.clipPath(body, doAntiAlias=True)
            for i in range(5):
                cv.drawPath(poly([(-90 + i * 40, -90), (-60 + i * 40, 90)], close=False), strokep((90, 90, 105), 5))
            cv.drawRect(skia.Rect(-80, 30, 80, 46), fillp((150, 100, 60)))
            cv.restore()
            draw(cv, body, None, w=6)
        elif kind == "mom":
            body = sweater_shape(cv, (200, 40, 55))
            cv.save(); cv.clipPath(body, doAntiAlias=True)
            for i in range(9):
                cv.drawPath(poly([(-100 + i * 25, -60), (-88 + i * 25, -48), (-76 + i * 25, -60)], close=False),
                            strokep(WHITE, 4))
            text(cv, "MOVE", 0, 10, 40, WHITE, path=CB)
            text(cv, "OUT", 0, 55, 40, WHITE, path=CB)
            cv.restore()
            draw(cv, body, None, w=6)
        elif kind == "fur":
            body = sweater_shape(cv, (250, 236, 214))
            cv.save(); cv.clipPath(body, doAntiAlias=True)
            cv.drawPath(ell(40, -30, 50, 40), fillp((240, 160, 80)))
            r = random.Random(4)
            for _ in range(40):
                x, y = r.uniform(-110, 110), r.uniform(-90, 80)
                cv.drawPath(poly([(x, y), (x + r.uniform(-12, 12), y - 14)], close=False), strokep((210, 190, 165), 3))
            cv.restore()
            draw(cv, body, None, w=6)
    return f


def sweater_in_hands(kind, sc=0.9):
    f = sweater(kind)

    def g(cv, hr, hl, t):
        x, y = (hr[0] + hl[0]) / 2, min(hr[1], hl[1])
        cv.save(); cv.translate(x, y - 30); cv.scale(sc, sc)
        f(cv, t)
        cv.restore()
    return g


def zap(cv, t):
    if int(t * 14) % 2:
        return
    for a in range(0, 360, 45):
        r0, r1 = 30, 110
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        cv.drawPath(poly([(r0 * ca, r0 * sa), ((r0 + r1) / 2 * ca + 15 * sa, (r0 + r1) / 2 * sa), (r1 * ca, r1 * sa)],
                         close=False), strokep((255, 240, 90), 10))


def smoke(cv, t):
    for i in range(4):
        ph = (t * 0.8 + i / 4) % 1
        cv.drawPath(ell(30 * math.sin(i * 2 + t), -ph * 260, 40 + 50 * ph, 40 + 50 * ph), fillp((90, 90, 95), int(150 * (1 - ph))))


# ---------------------------------------------------------------- characters in sweaters
class SweaterKenji(Human):
    """Kenji wearing the Blinker (green, garland of bulbs); dead=True after it blows."""
    def __init__(self, *a, dead_at=99.0, **k):
        st = dict(KENJI, top=GREEN, top_sh=(28, 105, 60), hood=False)
        super().__init__(st, *a, **k)
        self.dead_at = dead_at

    def draw(self, cv, t):
        super().draw(cv, t)
        dead = t >= self.dead_at
        for i in range(8):
            x = -105 + i * 30
            y = -400 + 30 * math.sin(i * 0.9)
            c = [(255, 70, 70), (255, 220, 60), (90, 170, 255)][i % 3]
            on = not dead and (int(t * 7) + i) % 2 == 0
            if on:
                glow(cv, x, y, 24, c, 170)
            draw(cv, ell(x, y, 10, 13), c if on else (70, 70, 70), w=3)


class SweaterCat(Cat):
    """Mochi in the tiny sweater knitted from his own fur."""
    def draw(self, cv, t):
        super().draw(cv, t)
        band = blob([(-128, -150), (0, -168), (128, -150), (140, -60), (100, -25), (-100, -25), (-140, -60)])
        draw(cv, band, (250, 236, 214), w=6)
        cv.save(); cv.clipPath(band, doAntiAlias=True)
        for i in range(-5, 6):
            cv.drawPath(poly([(i * 26, -165), (i * 26 + 8, -30)], close=False), strokep((225, 205, 180), 4))
        cv.drawPath(ell(60, -90, 40, 34), fillp((240, 160, 80)))
        cv.restore()
        draw(cv, band, None, w=6)


# ---------------------------------------------------------------- sets
def garage(cv, t):
    sky(cv, (40, 120, 120), (24, 84, 90), 0, FLOOR_Y)
    for i in range(0, W + 100, 120):
        cv.drawRect(skia.Rect(i, 0, i + 6, FLOOR_Y), fillp((30, 95, 100), 160))
    ground(cv, FLOOR_Y, (120, 120, 125), (80, 80, 88))
    cv.drawRect(skia.Rect(-600, FLOOR_Y - 18, W + 600, FLOOR_Y + 6), fillp((20, 60, 64)))
    string_lights(cv, t, [(0, 160), (540, 200), (W, 160)], sag=36, n_per=10, seed=2)


def board(cv, t):
    draw(cv, rrect(BX0 - 16, BY0 - 16, BX1 + 16, BY0 + ROW * 5 + 16, 10), (245, 240, 230), w=8)
    for r, (lab, col) in enumerate(TIERS):
        y0 = BY0 + ROW * r
        cv.drawRect(skia.Rect(BX0, y0, BX0 + 140, y0 + ROW), fillp(col))
        cv.drawRect(skia.Rect(BX0 + 140, y0, BX1, y0 + ROW), fillp((52, 52, 60)))
        text(cv, lab, BX0 + 70, y0 + ROW / 2 + 24, 80, INK, path=CB)
        cv.drawPath(poly([(BX0, y0), (BX1, y0)], close=False), strokep(INK, 5))
    cv.drawPath(rrect(BX0, BY0, BX1, BY0 + ROW * 5, 4), strokep(INK, 7))


GARAGE = [(0.0, garage), (1.0, board), (1.0, Snow(0))]


def stage(cv, t):
    sky(cv, (70, 30, 90), (40, 16, 56), 0, FLOOR_Y)
    for sd in (-1, 1):                        # curtains
        x0 = 0 if sd < 0 else W
        for i in range(5):
            xx = x0 - sd * (i * 46)
            cv.drawPath(rrect(xx - 30, 0, xx + 30, FLOOR_Y, 30), fillp(shade((170, 30, 60), 1 - 0.07 * i)))
    draw(cv, rrect(180, 220, 900, 360, 12), GOLD, w=7)
    text(cv, "UGLY SWEATER", 540, 285, 62, (120, 20, 50), path=CB)
    text(cv, "CONTEST 2026", 540, 345, 50, (120, 20, 50), path=CB)
    string_lights(cv, t, [(160, 420), (540, 470), (920, 420)], sag=30, n_per=10, seed=5)
    glow(cv, 540, 1200, 520, (255, 230, 170), 70)
    ground(cv, FLOOR_Y, (150, 95, 60), (110, 68, 42))
    cv.drawRect(skia.Rect(-600, FLOOR_Y - 18, W + 600, FLOOR_Y + 8), fillp((90, 50, 30)))


STAGE = [(0.0, stage)]


def judge_table(cv, t):
    draw(cv, rrect(-240, -230, 240, 0, 10), (240, 240, 245), w=7)
    text(cv, "JUDGE", 0, -95, 66, RED, path=CB)


def score_card(n, col=WHITE):
    def f(cv, hr, hl, t):
        x, y = hr
        cv.save(); cv.translate(x, y - 120)
        cv.scale(-1, 1)        # Mom is flipped; un-mirror
        cv.drawPath(poly([(0, 110), (0, 30)], close=False), strokep((150, 100, 60), 12))
        draw(cv, rrect(-80, -90, 80, 40, 10), col, w=6)
        text(cv, n, 0, 10, 92, INK, path=CB)
        cv.restore()
    return f


# ---------------------------------------------------------------- helpers
def placed(items):
    """items: [(kind, row, slot)] -> static Props on the board."""
    out = []
    for kind, r, s in items:
        p = Prop(sweater(kind), x=TX[s], y=row_y(r) + 8, s=0.6)
        p.z = 1
        out.append(p)
    return out


def flyer(kind, a, b, t0, t1, rot=(-30, 0), s=0.6):
    p = Prop(sweater(kind), x=a[0], y=a[1], s=s)
    p.z = 4
    p.x.k = [(t0, a[0]), (t1, b[0])]
    p.y.k = [(t0, a[1]), ((t0 + t1) / 2, min(a[1], b[1]) - 120), (t1, b[1])]
    p.rot.k = [(t0, rot[0]), (t1, rot[1])]
    return p


def garage_cast(seed=0.0):
    k = Human(KENJI, x=300, y=1830, s=0.6, seed=seed)
    m = Cat(x=790, y=1830, s=0.36, hat="santa", seed=seed + 1)
    return k, m


CAM0 = (540, 1000, 1.0)


# ---------------------------------------------------------------- scenes
def scene0():
    k, m = garage_cast()
    k.at(0.0, pose="present", expr="shout").at(0.7, pose="point", expr="smug")
    m.at(0.0, expr="stare")
    fl = flyer("blinker", (430, 1500), (TX[0], row_y(0) + 8), 0.0, 0.7, s=0.5)
    zp = Prop(zap, x=TX[0], y=row_y(0), s=0.7)
    zp.z = 5
    zp.at(0.0, hide=0.75)
    zp.at(1.6, hide=99)
    return Scene(2.8, bg=GARAGE, actors=[k, m, fl, zp], cam=Cam(CAM0, (540, 990, 1.03), shake=(0.7, 0.9, 8)),
                 items=[dict(XS("I RANKED MY UGLY SWEATERS.", WHITE, 88, 0.0, (465, 250), ang=-3, wob=2, maxw=820), pop=False),
                        CS(["#1 THE BLINKER: 400 lights,", "1 battery. S TIER."], 0.9, 430, 40, bg=(255, 225, 40), maxw=760)])


def scene1():
    k = Human(KENJI, x=470, y=2250, s=1.0, seed=2.0)
    k.at(0.0, pose="hold", expr="smug", talk=1.4).at(1.6, pose="shrug", expr="joy")
    k.prop.set(0.0, sweater_in_hands("trash", 1.3)); k.prop.set(1.6, None)
    return Scene(2.6, bg=GARAGE, actors=[k], cam=Cam((520, 1250, 1.0), (520, 1260, 1.08)),
                 items=[XS("#2: KNITTED FROM TRASH BAGS.", GOLD, 70, 0.05, (465, 230), ang=2, wob=2, maxw=820),
                        BS(["it's called", "VISION."], 0.5, (330, 520), 52, tail="right"),
                        XS("A TIER.", (255, 180, 100), 90, 1.7, (300, 760), ang=-6, wob=3)])


def scene2():
    k, m = garage_cast(seed=3.0)
    k.at(0.0, pose="hold", expr="smile").at(1.2, pose="facepalm", expr="sad")
    k.prop.set(0.0, sweater_in_hands("mom", 0.9)); k.prop.set(1.2, None)
    m.at(0.0, expr="happy")
    fl = flyer("mom", (330, 1600), (TX[0], row_y(3) + 8), 1.2, 1.8)
    pre = placed([("blinker", 0, 0), ("trash", 1, 0)])
    return Scene(2.9, bg=GARAGE, actors=pre + [k, m, fl], cam=Cam(CAM0, (540, 1000, 1.04)),
                 items=[CS(["#3: knitted by MOM."], 0.05, 260, 44, bg=WHITE),
                        dict(XS("it says: MOVE OUT.", (255, 120, 120), 66, 0.5, (560, 1250), ang=3, wob=2), until=1.25),
                        XS("C TIER. HURTFUL.", (170, 230, 120), 84, 1.3, (465, 440), ang=-3, wob=3)])


def scene3():
    k, m = garage_cast(seed=4.0)
    k.at(0.0, pose="hold", expr="smug").at(1.1, pose="point", expr="smug")
    k.prop.set(0.0, sweater_in_hands("fur", 0.9)); k.prop.set(1.1, None)
    m.at(0.0, expr="stare").at(1.5, expr="shock")
    fl = flyer("fur", (330, 1600), (TX[0], row_y(4) + 8), 1.1, 1.7)
    pre = placed([("blinker", 0, 0), ("trash", 1, 0), ("mom", 3, 0)])
    return Scene(2.7, bg=GARAGE, actors=pre + [k, m, fl], cam=Cam(CAM0, (560, 1020, 1.05)),
                 items=[CS(["#4: 100% MOCHI FUR.", "(collected from the couch)"], 0.05, 260, 42, bg=WHITE, maxw=760),
                        XS("D TIER. TRASH.", (120, 190, 255), 84, 1.2, (465, 440), ang=3, wob=3),
                        dict(XS("the cat: offended.", WHITE, 60, 1.7, (700, 1420), ang=-4, wob=2), sprite=True)])


def scene4():
    k, m = garage_cast(seed=5.0)
    k.at(0.0, pose="idle", expr="neutral").at(1.0, pose="panic", expr="shock")
    m.at(0.0, x=800, y=1800, expr="smug").at(0.2, x=TX[1] + 30, y=row_y(0) + 70, move=0.5).at(0.75, flip=True)
    m.at(1.5, x=TX[1] + 30, y=row_y(4) + 70, move=0.5)
    pre = placed([("trash", 1, 0), ("mom", 3, 0)])
    # blinker gets swiped off S, fur goes from D to S
    bl = flyer("blinker", (TX[0], row_y(0) + 8), (40, 1900), 0.8, 1.5, rot=(0, -200))
    fu = flyer("fur", (TX[0], row_y(4) + 8), (TX[0], row_y(0) + 8), 2.0, 2.6, rot=(0, 360))
    return Scene(3.3, bg=GARAGE, actors=pre + [bl, fu, k, m], cam=Cam(CAM0, (540, 980, 1.02), shake=(1.4, 1.7, 12)),
                 items=[XS("MOCHI'S RE-RANK.", GOLD, 96, 0.1, (465, 250), ang=-4, wob=3),
                        dict(XS("*swipe*", WHITE, 72, 0.8, (600, 420), ang=6, wob=4), until=2.0),
                        XS("*CRASH*", (255, 120, 90), 84, 1.4, (300, 1250), ang=-5, wob=4),
                        dict(XS("D -> S.", (255, 110, 110), 84, 2.3, (640, 430), ang=4, wob=3))])


def scene5():
    k = SweaterKenji(x=420, y=1800, s=0.56, seed=6.0, dead_at=1.2)
    k.at(0.0, pose="cheer", expr="joy").at(1.2, pose="panic", expr="shock")
    jt = Prop(judge_table, x=820, y=1840, s=0.8)
    jt.z = 3
    mo = Human(MOM, x=850, y=1700, s=0.44, seed=7.0, flip=True)
    mo.at(0.0, pose="idle", expr="neutral").at(1.9, pose="wave", expr="smug")
    mo.prop.set(1.9, score_card("2"))
    zp = Prop(zap, x=420, y=1580, s=1.3)
    zp.z = 5
    zp.at(0.0, hide=1.2)
    zp.at(1.8, hide=99)
    sm = Prop(smoke, x=420, y=1400, s=1.0)
    sm.z = 5
    sm.at(0.0, hide=1.5)
    return Scene(3.2, bg=STAGE, actors=[k, mo, jt, zp, sm], fg=[Snow(50, seed=3)], cam=Cam((560, 1200, 1.05), (560, 1260, 1.12), shake=(1.2, 1.6, 16)),
                 items=[CS(["THE CONTEST. judge: MOM."], 0.05, 470, 42, bg=WHITE),
                        dict(XS("*plugs in*", WHITE, 70, 0.5, (330, 640), ang=-4, wob=3), until=1.2),
                        XS("*BZZZT*", (255, 240, 90), 100, 1.2, (330, 640), ang=5, wob=5),
                        dict(XS("score: 2", (255, 120, 90), 80, 2.0, (465, 820), ang=-3, wob=2), sprite=False)])


def scene6():
    m = SweaterCat(x=-120, y=1790, s=0.42, hat="santa", seed=8.0)
    m.at(0.0, x=380, walk=0.9, move=0.9, expr="smug")
    jt = Prop(judge_table, x=820, y=1840, s=0.8)
    jt.z = 3
    mo = Human(MOM, x=850, y=1700, s=0.44, seed=9.0, flip=True)
    mo.at(0.0, pose="idle", expr="shock").at(1.2, pose="cheer", expr="joy")
    mo.prop.set(1.2, score_card("10", GOLD))
    return Scene(3.4, bg=STAGE, actors=[m, mo, jt], fg=[Snow(50, seed=4)], cam=Cam((540, 1250, 1.1), (520, 1300, 1.2)),
                 items=[CS(["the D-tier sweater.", "worn by its original owner."], 0.2, 470, 40, bg=WHITE, maxw=760),
                        XS("WINNER: MOCHI.", GOLD, 104, 1.3, (465, 700), ang=-4, wob=3),
                        CS(["prize: $500 (in treats)"], 2.0, 880, 42, bg=(255, 225, 40))])


def scene7():
    k, m = garage_cast(seed=10.0)
    k.at(0.0, pose="facepalm", expr="sad")
    m.at(0.0, expr="smug")
    k.prop.set(0.0, None)
    pre = placed([("fur", 0, 0), ("trash", 1, 0), ("mom", 3, 0)])
    ke = Prop(sweater("blinker"), x=TX[0], y=row_y(4) + 8, s=0.6)
    ke.z = 1
    ke.at(0.0, hide=0.6)
    return Scene(3.2, bg=GARAGE, actors=pre + [ke, k, m], cam=Cam((540, 990, 1.03), CAM0),
                 items=[XS("WHAT TIER IS YOUR SWEATER?", WHITE, 80, 0.3, (465, 250), ang=-3, wob=2, maxw=820),
                        CS(["comment below. S to D."], 0.8, 430, 44, bg=(255, 225, 40))])


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6(), scene7()]


# ---------------------------------------------------------------- score (public-domain carols)
def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("deck_the_halls", 0.0, st[4], style="jolly", bpm=156)
    m.cue("carol_of_the_bells", st[4], st[5], style="sneaky", bpm=170)
    m.cue("god_rest_ye", st[5], st[6], style="tension", bpm=132, minor=True)
    m.cue("jingle_bells", st[6], st[7], style="triumph", bpm=140)
    m.cue("deck_the_halls", st[7], end, style="jolly", bpm=156)
    m.sfx("slam", st[0] + 0.7, 0.6)             # blinker lands in S
    m.sting(st[1] + 1.7, "ding")                # A tier
    m.sting(st[2] + 1.3, "sad", 0.8)            # C tier hurtful
    m.sfx("slam", st[3] + 1.7, 0.5)             # fur in D
    m.sfx("whoosh", st[4] + 0.8, 0.5)           # swipe
    m.sfx("slam", st[4] + 1.4, 0.8)             # crash
    m.sting(st[4] + 2.3, "chime")               # D -> S
    m.sfx("boom", st[5] + 1.2, 0.7)             # BZZZT
    m.sting(st[5] + 2.0, "sad", 0.7)            # score 2
    m.sting(st[6] + 1.3, "fanfare", 0.9)        # winner
    m.bed("crowd", st[6] + 1.2, st[7], 0.5)
    m.sting(st[7] + 0.4, "question")
    for t in st[1:]:
        m.sfx("whoosh", t - 0.12, 0.3)
    m.save(path, fade=0.1)


if __name__ == "__main__":
    run("ep39", scenes, score, check="--check" in sys.argv)
