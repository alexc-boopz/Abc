import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music

# Part 40: Kenji leaves cookies for Santa. FORMAT: Mochi's POV (first-person cat captions).
# Kenji bakes 40 cookies (all burnt), builds a box-and-stick "Santa trap" (Mochi walks in, obviously),
# swears he'll stay up all night (lasts 1 minute), and at 3 AM "Santa" comes in: it's MOM in a Santa
# suit. She eats 39 burnt cookies, leaves Kenji coal and pays the cat 1 tuna to keep quiet.
# Morning: Kenji thinks Santa came; Mom is still wearing the hat. Ending: mom wins.
# Sets: navy-teal living room with fireplace + stockings + tree, mustard kitchen with a smoking oven.
# Hook style: "POV:" + mid-action (plate of smoking cookies flying). Loops: last shot = frame-1 framing.

FLOOR_Y = 1560
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
GOLD = (255, 205, 70)
RED = (220, 50, 60)
BURNT = (70, 42, 30)
SANTA_RED = (205, 38, 48)


# ---------------------------------------------------------------- props
def cookie(cv, x, y, r=34, col=BURNT):
    draw(cv, ell(x, y, r, r * 0.8), col, w=5)
    for k in range(3):
        cv.drawCircle(x - 12 + k * 12, y - 6 + (k % 2) * 10, 4, fillp((30, 20, 15)))


def smoke_puffs(cv, t, n=4, spread=30, h=220, a=140):
    for i in range(n):
        ph = (t * 0.9 + i / n) % 1
        cv.drawPath(ell(spread * math.sin(i * 2 + t * 2), -ph * h, 22 + 40 * ph, 22 + 40 * ph),
                    fillp((90, 90, 95), int(a * (1 - ph))))


def plate(nfn=lambda t: 6, smoky=True):
    def f(cv, t):
        n = nfn(t)
        draw(cv, ell(0, -20, 150, 38), (245, 245, 250), w=6)
        cv.drawPath(ell(0, -24, 110, 24), fillp((225, 225, 235)))
        spots = [(-70, -40), (0, -44), (70, -40), (-35, -78), (35, -78), (0, -112)]
        for i in range(min(n, 6)):
            cookie(cv, *spots[i])
        if smoky and n > 0:
            cv.save(); cv.translate(0, -120)
            smoke_puffs(cv, t, 3, 40, 160, 110)
            cv.restore()
    return f


def plate_in_hands(nfn=lambda t: 6):
    f = plate(nfn)

    def g(cv, hr, hl, t):
        x, y = (hr[0] + hl[0]) / 2, min(hr[1], hl[1])
        cv.save(); cv.translate(x, y + 10); f(cv, t); cv.restore()
    return g


def coal(cv, x, y, s=1.0):
    draw(cv, blob([(x - 50 * s, y), (x - 40 * s, y - 50 * s), (x + 5 * s, y - 70 * s), (x + 50 * s, y - 40 * s),
                   (x + 45 * s, y + 10 * s), (x, y + 25 * s)]), (40, 40, 48), w=6)
    cv.drawCircle(x - 10 * s, y - 35 * s, 8 * s, fillp((110, 110, 125)))


def coal_in_hand(cv, hr, hl, t):
    coal(cv, hr[0], hr[1] - 40, 1.3)


def phone_in_hand(cv, hr, hl, t):
    x, y = hr
    glow(cv, x - 10, y - 130, 160, (140, 200, 255), 100)
    draw(cv, rrect(x - 55, y - 250, x + 45, y - 20, 18), (30, 30, 40), w=6)
    cv.drawPath(rrect(x - 45, y - 235, x + 35, y - 40, 10), fillp((160, 215, 255)))
    draw(cv, ell(x, y - 30, 30, 30), KENJI["skin"], w=6)


def cookie_in_hand(cv, hr, hl, t):
    cookie(cv, hr[0], hr[1] - 40, 40)


def tuna(cv, t):
    draw(cv, rrect(-70, -80, 70, 0, 14), (190, 195, 205), w=6)
    cv.drawRect(skia.Rect(-66, -62, 66, -20), fillp((60, 140, 200)))
    text(cv, "TUNA", 0, -28, 34, WHITE, path=CB)


def zzz(cv, t):
    for i in range(3):
        k = (t * 0.8 + i / 3) % 1
        text(cv, "z", 40 * k, -60 - 150 * k, 40 + 40 * k, WHITE, stroke=8)


def table(cv, t):
    draw(cv, rrect(-200, -120, 200, -90, 10), (140, 90, 55), w=6)
    for sd in (-1, 1):
        draw(cv, rrect(sd * 160 - 14, -95, sd * 160 + 14, 0, 4), (110, 70, 42), w=5)


def trap(drop):
    def f(cv, t):
        cookie(cv, 0, -20, 30)
        def box():
            body = rrect(-170, -230, 170, 0, 8)
            draw(cv, body, (206, 150, 92), w=8)
            cv.drawRect(skia.Rect(90, -226, 166, -4), fillp((186, 130, 76)))
            draw(cv, body, None, w=8)
            text(cv, "SANTA", 0, -135, 66, INK, path=CB)
            text(cv, "TRAP", 0, -60, 66, RED, path=CB)
        if t < drop:
            cv.drawPath(poly([(150, 0), (150, -150)], close=False), strokep((150, 100, 60), 12))
            cv.save(); cv.translate(-170, 0); cv.rotate(-24); cv.translate(170, 0); box(); cv.restore()
        else:
            cv.save()
            k = min(1.0, (t - drop) / 0.12)
            cv.translate(-170, 0); cv.rotate(-24 * (1 - k)); cv.translate(170, 0)
            box()
            cv.restore()
            if t > drop + 0.5:     # tail sticks out
                tube(cv, (160, -10), (230, -40), (250, -110), 26, (250, 238, 218))
    return f


def clock(label_fn):
    def f(cv, t):
        draw(cv, rrect(-170, -90, 170, 90, 18), (30, 30, 40), w=7)
        text(cv, label_fn(t), 0, 40, 110, (255, 70, 70), path=CB)
    return f


# ---------------------------------------------------------------- Mom in a Santa suit
SANTA_MOM = dict(MOM, top=SANTA_RED, top_sh=(160, 25, 35), pants=SANTA_RED, shoes=(30, 30, 35), sole=(20, 20, 20),
                 pearls=False)


class SantaMom(Human):
    def __init__(self, *a, **k):
        super().__init__(SANTA_MOM, *a, **k)

    def draw(self, cv, t):
        super().draw(cv, t)
        # white belt trim + buckle
        cv.save()
        cv.translate(0, -560)
        sw = 10 * math.sin(t * 3 + self.seed)
        draw(cv, blob([(-150, -175), (0, -250), (150, -175), (130, -220), (90 + sw, -330), (190 + sw, -360), (40, -280),
                       (-120, -215)]), SANTA_RED, w=7)
        draw(cv, ell(195 + sw, -360, 34, 34), WHITE, w=6)
        draw(cv, rrect(-180, -215, 180, -160, 27), WHITE, w=6)
        cv.restore()


# ---------------------------------------------------------------- sets
def fireplace(cv, t):
    x0, x1, y1 = 40, 420, FLOOR_Y
    draw(cv, rrect(x0, y1 - 430, x1, y1, 6), (150, 70, 60), w=7)
    for r in range(6):
        for c in range(4):
            off = 45 if r % 2 else 0
            cv.drawPath(rrect(x0 + 8 + c * 95 + off - 45, y1 - 420 + r * 70, x0 + c * 95 + off + 40, y1 - 360 + r * 70, 4),
                        strokep((120, 50, 45), 4))
    draw(cv, rrect(x0 + 80, y1 - 280, x1 - 80, y1, 40), (25, 15, 15), w=6)
    fl = 1 + 0.15 * math.sin(t * 13) + 0.1 * math.sin(t * 7.3)
    glow(cv, (x0 + x1) / 2, y1 - 80, 230 * fl, (255, 140, 40), 170)
    for i, (c, h) in enumerate([((255, 120, 40), 150), ((255, 200, 60), 100)]):
        hh = h * fl
        draw(cv, blob([((x0 + x1) / 2 - 70 + i * 20, y1 - 10), ((x0 + x1) / 2, y1 - 10 - hh), ((x0 + x1) / 2 + 70 - i * 20, y1 - 10)]), c, w=0 if i else 4)
    draw(cv, rrect(x0 - 30, y1 - 460, x1 + 30, y1 - 420, 8), (110, 70, 45), w=6)       # mantel
    for i, (lab, col) in enumerate([("KENJI", (220, 40, 50)), ("MOM", (40, 140, 80)), ("M", (60, 110, 200))]):
        sx = x0 + 50 + i * 125
        sy = y1 - 420
        sc = 0.7 if lab == "M" else 1.0
        draw(cv, poly([(sx, sy), (sx + 60 * sc, sy), (sx + 60 * sc, sy + 120 * sc), (sx + 100 * sc, sy + 150 * sc),
                       (sx + 85 * sc, sy + 185 * sc), (sx - 10, sy + 160 * sc), (sx, sy + 130 * sc)]), col, w=5)
        cv.drawRect(skia.Rect(sx - 6, sy, sx + 66 * sc, sy + 26), fillp(WHITE))
        text(cv, lab, sx + 30 * sc, sy + 22, 22 if lab != "M" else 22, INK, path=CB)


def living(night=True):
    wall = (34, 74, 100)

    def f(cv, t):
        room(cv, t, wall=wall, floor=(120, 82, 60), y=FLOOR_Y, window=True, night=night)
        if night:
            cv.save(); cv.clipPath(rrect(625, 325, 915, 695, 4), doAntiAlias=True)
            for i in range(14):
                x = 640 + (i * 53 + t * 30) % 280
                y = 330 + (i * 97 + t * 90) % 370
                cv.drawCircle(x, y, 4, fillp(WHITE, 200))
            cv.restore()
        string_lights(cv, t, [(0, 150), (540, 200), (W, 150)], sag=34, n_per=10, seed=7)
        fireplace(cv, t)
        xmas_tree(cv, t, 930, FLOOR_Y + 10, 0.85)
    return f


LIVING = [(0.0, lambda cv, t: None), (1.0, living(True))]
MORNING = [(1.0, living(False))]


def kitchen(cv, t):
    sky(cv, (240, 200, 100), (215, 170, 70), 0, FLOOR_Y)
    for i in range(0, W + 100, 100):
        cv.drawRect(skia.Rect(i, 0, i + 50, FLOOR_Y), fillp((250, 215, 120), 110))
    for i in range(4):                                     # cabinets
        draw(cv, rrect(40 + i * 250, 140, 260 + i * 250, 400, 10), (110, 170, 160), w=6)
        cv.drawCircle(230 + i * 250, 270, 10, fillp(INK))
    ground(cv, FLOOR_Y, (240, 240, 240), (200, 200, 205))
    for r in range(6):                                     # checker floor
        for c in range(14):
            if (r + c) % 2:
                cv.drawRect(skia.Rect(-200 + c * 110, FLOOR_Y + r * 70, -90 + c * 110, FLOOR_Y + 70 + r * 70),
                            fillp((40, 40, 50)))
    # oven
    draw(cv, rrect(560, 1020, 1000, FLOOR_Y, 14), (220, 220, 228), w=7)
    draw(cv, rrect(600, 1180, 960, 1490, 10), (40, 30, 30), w=6)
    glow(cv, 780, 1335, 160, (255, 110, 40), 160)
    for i in range(4):
        cv.drawCircle(640 + i * 100, 1090, 22, fillp(INK))
    cv.save(); cv.translate(780, 1150)
    smoke_puffs(cv, t, 6, 120, 900, 190)
    cv.restore()


KITCHEN = [(1.0, kitchen)]


# ---------------------------------------------------------------- scenes
CAM0 = (540, 1000, 1.0)


def base_cast(seed=0.0, n=6):
    k = Human(KENJI, x=290, y=1830, s=0.6, seed=seed)
    m = Cat(x=820, y=1850, s=0.38, hat="santa", seed=seed + 1)
    tb = Prop(table, x=560, y=1800, s=1.0)
    tb.z = -1
    return k, m, tb


def flying_plate(t0, t1, a=(580, 1380), b=(560, 1690), nfn=lambda t: 6):
    p = Prop(plate(nfn), x=a[0], y=a[1], s=1.0)
    p.z = 3
    p.x.k = [(t0, a[0]), (t1, b[0])]
    p.y.k = [(t0, a[1]), ((t0 + t1) / 2, min(a[1], b[1]) - 90), (t1, b[1])]
    p.rot.k = [(t0, -18), (t1, 0)]
    return p


def scene0():
    k, m, tb = base_cast()
    k.at(0.0, pose="present", expr="shout").at(0.55, pose="point", expr="smug", talk=0.8)
    m.at(0.0, expr="stare")
    pl = flying_plate(0.0, 0.5)
    return Scene(2.6, bg=LIVING, actors=[tb, pl, k, m], fg=[], cam=Cam(CAM0, (540, 990, 1.04), shake=(0.5, 0.7, 10)),
                 items=[dict(XS("POV: he's trapping SANTA.", WHITE, 90, 0.0, (465, 250), ang=-3, wob=2, maxw=820), pop=False),
                        CS(["(I'm the cat.)"], 0.9, 430, 46, bg=(255, 225, 40))])


def scene1():
    k = Human(KENJI, x=330, y=2250, s=1.0, seed=2.0)
    k.at(0.0, pose="panic", expr="shock").at(1.6, pose="shrug", expr="smug", talk=1.0)
    return Scene(2.8, bg=KITCHEN, actors=[k], cam=Cam((520, 1250, 1.0), (520, 1270, 1.08), shake=(0.9, 1.2, 10)),
                 items=[XS("he baked 40 cookies.", WHITE, 80, 0.05, (465, 240), ang=-2, wob=2, maxw=820),
                        XS("all 40: BURNT.", (255, 110, 90), 92, 0.9, (465, 420), ang=4, wob=4),
                        BS(["they're", "CAJUN style."], 1.6, (660, 720), 50, tail="left")])


def scene2():
    k, m, tb = base_cast(seed=3.0)
    k.at(0.0, x=200, pose="point", expr="smug")
    tr = Prop(trap(2.2), x=640, y=1840, s=0.9)
    tr.z = 4
    m.at(0.0, x=930, expr="stare").at(1.1, x=650, walk=1.0, move=1.0, flip=True, expr="happy")
    m.at(2.2, hide=9)
    return Scene(3.0, bg=LIVING, actors=[k, m, tr], cam=Cam(CAM0, (560, 1010, 1.05), shake=(2.2, 2.45, 12)),
                 items=[CS(["the trap: a box.", "a stick. a cookie."], 0.05, 260, 46, bg=WHITE),
                        dict(XS("...that's a CAT trap.", GOLD, 76, 0.9, (465, 470), ang=-3, wob=2), until=2.2),
                        XS("I went in. obviously.", WHITE, 76, 2.25, (465, 470), ang=3, wob=3)])


def scene3():
    k = Human(KENJI, x=780, y=1830, s=0.58, seed=4.0)
    k.at(0.0, pose="phone", expr="intense").at(1.2, pose="idle", expr="sleep").at(1.35, rot=-86, move=0.3)
    k.prop.set(0.0, phone_in_hand); k.prop.set(1.2, None)
    ck = Prop(clock(lambda t: "11:58" if t < 1.2 else "11:59"), x=560, y=1000, s=0.9)
    z = Prop(zzz, x=420, y=1650, s=1.2)
    z.z = 5
    z.at(0.0, hide=1.7)
    return Scene(2.6, bg=LIVING, actors=[ck, k, z], cam=Cam((540, 1010, 1.02), (560, 1040, 1.07), shake=(1.6, 1.8, 10)),
                 items=[CS(["\"I'll stay up ALL NIGHT.\""], 0.05, 260, 44, bg=WHITE),
                        XS("lasted 1 minute.", GOLD, 88, 1.3, (465, 470), ang=-4, wob=3)])


def scene4():
    k = Human(KENJI, x=540, y=1900, s=0.58, seed=5.0)
    k.at(0.0, rot=-86, move=0.01, expr="sleep")
    z = Prop(zzz, x=200, y=1740, s=1.0)
    z.z = 5
    tb = Prop(table, x=690, y=1800)
    tb.z = -1
    n = lambda t: 6 if t < 1.7 else (3 if t < 2.2 else (1 if t < 2.6 else 0))
    pl = Prop(plate(n, smoky=False), x=690, y=1690)
    pl.z = 1
    mo = SantaMom(x=1200, y=1830, s=0.55, seed=6.0, flip=True)
    mo.at(0.0, x=880, walk=1.3, move=1.3, expr="smug", pose="hold").at(1.4, pose="hold", expr="joy", talk=1.6)
    mo.prop.set(1.4, cookie_in_hand)
    ck = Prop(clock(lambda t: "3:00"), x=560, y=1000, s=0.9)
    return Scene(3.1, bg=LIVING, actors=[ck, tb, pl, k, z, mo], cam=Cam((560, 1020, 1.03), (600, 1060, 1.08)),
                 grade=(10, 15, 60, 70),
                 items=[CS(["3 AM. someone came in."], 0.05, 260, 46, bg=WHITE),
                        XS("it was MOM.", (255, 120, 120), 100, 0.9, (465, 450), ang=-4, wob=3),
                        CS(["she ate 39. (burnt.)"], 1.9, 620, 44, bg=(255, 225, 40))])


def scene5():
    mo = SantaMom(x=380, y=2180, s=0.95, seed=7.0, flip=False)
    mo.at(0.0, pose="hold", expr="smug").at(1.5, pose="present", expr="smile")
    mo.prop.set(0.0, coal_in_hand); mo.prop.set(1.5, None)
    tn = Prop(tuna, x=420, y=1500, s=1.0)
    tn.z = 4
    tn.x.k = [(1.5, 420), (2.0, 800)]
    tn.y.k = [(1.5, 1500), (1.75, 1300), (2.0, 1780)]
    tn.at(0.0, hide=1.5)
    m = Cat(x=850, y=1900, s=0.42, hat="santa", seed=8.0)
    m.at(0.0, expr="stare").at(2.0, expr="happy")
    return Scene(2.9, bg=LIVING, actors=[mo, m, tn], cam=Cam((540, 1150, 1.0), (540, 1170, 1.05)), grade=(10, 15, 60, 70),
                 items=[CS(["she left him a gift:"], 0.05, 260, 46, bg=WHITE),
                        dict(XS("COAL.", (200, 200, 210), 110, 0.6, (465, 440), ang=-5, wob=4), until=1.5),
                        XS("and paid ME 1 tuna to stay quiet.", GOLD, 70, 1.6, (465, 470), ang=3, wob=2, maxw=800)])


def scene6():
    k = Human(KENJI, x=300, y=1830, s=0.6, seed=9.0)
    k.at(0.0, pose="cheer", expr="joy", talk=0.9).at(1.0, pose="hold", expr="shock")
    k.prop.set(1.0, coal_in_hand)
    mo = Human(dict(MOM), x=800, y=1830, s=0.55, seed=10.0, flip=True)
    mo.at(0.0, pose="hips", expr="smug")
    tb = Prop(table, x=560, y=1800)
    tb.z = -1
    pl = Prop(plate(lambda t: 0, smoky=False), x=560, y=1690)
    pl.z = 1
    return Scene(3.0, bg=MORNING, actors=[tb, pl, k, MomHat(mo)], cam=Cam(CAM0, (540, 1000, 1.05)), grade=(255, 230, 180, 25),
                 items=[dict(BS(["SANTA CAME!!!"], 0.05, (330, 560), 54, tail="left"), until=1.0),
                        XS("...COAL?", (200, 200, 210), 100, 1.05, (465, 290), ang=-4, wob=3),
                        CS(["mom: still wearing the hat."], 1.8, 480, 44, bg=(255, 225, 40))])


class MomHat(Actor):
    """Wrap a Mom Human and draw a Santa hat on her (morning after)."""
    def __init__(self, h):
        super().__init__(0, 0, 1.0)
        self.h = h
        self.z = h.z

    def render(self, cv, t):
        h = self.h
        h.render(cv, t)
        cv.save()
        cv.translate(h.x(t), h.y(t))
        s = h.s(t)
        cv.scale(-s if h.flip(t)[0] else s, s)
        cv.translate(0, -560)
        cv.rotate(-12)
        sw = 10 * math.sin(t * 3)
        draw(cv, blob([(-150, -175), (0, -250), (150, -175), (130, -220), (90 + sw, -330), (190 + sw, -360), (40, -280),
                       (-120, -215)]), SANTA_RED, w=7)
        draw(cv, ell(195 + sw, -360, 34, 34), WHITE, w=6)
        draw(cv, rrect(-180, -215, 180, -160, 27), WHITE, w=6)
        cv.restore()


def scene7():
    k, m, tb = base_cast(seed=11.0)
    k.at(0.0, pose="present", expr="shout").at(0.55, pose="point", expr="smug", talk=0.8)
    m.at(0.0, expr="smug")
    tn = Prop(tuna, x=930, y=1860, s=0.7)
    pl = flying_plate(0.0, 0.5)
    return Scene(2.8, bg=LIVING, actors=[tb, pl, k, m, tn], cam=Cam((540, 990, 1.03), CAM0, shake=(0.5, 0.7, 8)),
                 items=[XS("WHO ATE YOUR SANTA COOKIES?", WHITE, 80, 0.2, (465, 250), ang=-3, wob=2, maxw=820),
                        CS(["comment below: Santa or MOM?"], 0.8, 460, 44, bg=(255, 225, 40))])


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6(), scene7()]


# ---------------------------------------------------------------- score (public-domain carols)
def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("we_wish_you", 0.0, st[1], style="jolly", bpm=172)
    m.cue("god_rest_ye", st[1], st[2], style="tension", bpm=140, minor=True)
    m.cue("we_wish_you", st[2], st[3], style="sneaky", bpm=160)
    m.cue("silent_night", st[3], st[6], style="musicbox", bpm=96)
    m.cue("joy_to_the_world", st[6], st[7], style="triumph", bpm=132)
    m.cue("we_wish_you", st[7], end, style="jolly", bpm=172)
    m.sfx("slam", st[0] + 0.5, 0.6)              # plate lands
    for i in range(4):                           # smoke alarm
        m.sting(st[1] + 0.9 + i * 0.22, "ding", 0.5)
    m.sting(st[1] + 1.7, "sad", 0.6)             # cajun
    m.sfx("thud", st[2] + 2.2, 0.8)              # trap drops
    m.sting(st[2] + 2.3, "chime", 0.6)
    m.sfx("thud", st[3] + 1.5, 0.8)              # Kenji falls asleep
    m.sting(st[4] + 0.9, "question", 0.8)        # it was MOM
    for i in range(3):
        m.sfx("pop", st[4] + 1.6 + i * 0.4, 0.6)  # chomp
    m.sfx("whoosh", st[5] + 1.5, 0.5)            # tuna toss
    m.sting(st[5] + 2.0, "ding", 0.7)
    m.sting(st[6] + 1.05, "sad", 0.8)            # coal
    m.sting(st[6] + 1.8, "fanfare", 0.7)         # mom wins
    m.sfx("slam", st[7] + 0.5, 0.6)
    m.sting(st[7] + 0.9, "question")
    for t in st[1:]:
        m.sfx("whoosh", t - 0.12, 0.3)
    m.save(path, fade=0.1)


if __name__ == "__main__":
    run("ep40", scenes, score, check="--check" in sys.argv)
