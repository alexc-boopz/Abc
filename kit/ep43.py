import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music

# Part 43: Kenji's Christmas dinner. FORMAT: Interview / documentary (mockumentary talking heads, REC overlay,
# lower thirds). "HE COOKED CHRISTMAS DINNER." The turkey is frozen solid (CLONK). Mom: "He microwaves CEREAL."
# Kenji thaws it with a hair dryer for 4 hours (turkey: still frozen, hair dryer: melted). Gerald: "I brought my
# own food." (a sandwich in a briefcase). The pigeon: "coo." [translated: "I came for the bread."].
# Dinner reveal under a silver dome: 4 cups of 25-cent RAMEN. Mom, last interview: "Honestly?" ... "Best Christmas
# in YEARS." Kenji in tears, wins. Loop: next year he's cooking again, the turkey flies like frame 1.
# Ending: Kenji actually wins (wholesome). Sets: mint kitchen, Mom's red couch room, Gerald's green-gold study,
# the snowy window sill, the dinner table. Hook: mid-action (frozen turkey bounce) + claim.

FLOOR_Y = 1420
MINT = (120, 190, 170)
KFLOOR = (230, 225, 210)
GOLD = (255, 205, 70)
RED = (230, 50, 60)
YELLOW = (255, 225, 40)
ICE = (190, 230, 255)
COMIC = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
SNOWF = [(random.Random(i).uniform(0, 1), random.Random(i + 99).uniform(0, 1), random.Random(i + 7).uniform(0.4, 1))
         for i in range(40)]


def snowy_window(cv, t, x0, y0, x1, y1, frame=(250, 245, 235), night=True):
    draw(cv, rrect(x0 - 25, y0 - 25, x1 + 25, y1 + 25, 10), frame, w=8)
    cv.save()
    cv.clipPath(rrect(x0, y0, x1, y1, 4), doAntiAlias=True)
    sky(cv, (25, 35, 80) if night else (150, 200, 240), (80, 80, 140) if night else (230, 240, 255), y0, y1)
    for fx, fy, z in SNOWF:
        x = x0 + (fx * (x1 - x0) + 14 * math.sin(t * 1.5 + fy * 9)) % (x1 - x0)
        y = y0 + (fy * (y1 - y0) + t * 120 * z) % (y1 - y0)
        cv.drawCircle(x, y, 3 + 6 * z, fillp(WHITE, 220))
    draw(cv, rrect(x0 - 10, y1 - 40, x1 + 10, y1 + 6, 20), WHITE, w=0)      # snow on the sill
    cv.restore()
    cv.drawPath(poly([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], close=False), strokep(frame, 10))
    cv.drawPath(poly([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], close=False), strokep(frame, 10))


# ---------------------------------------------------------------- sets
def kitchen(cv, t):
    room(cv, t, wall=MINT, floor=KFLOOR, y=FLOOR_Y, window=False)
    snowy_window(cv, t, 420, 330, 760, 700)
    string_lights(cv, t, [(380, 300), (590, 350), (800, 300)], sag=20, n_per=7, seed=2)
    # fridge
    draw(cv, rrect(-60, 560, 260, FLOOR_Y, 18), (240, 245, 250), w=8)
    cv.drawPath(poly([(-60, 900), (260, 900)], close=False), strokep(INK, 6))
    for y in (760, 1000):
        draw(cv, rrect(210, y, 228, y + 110, 6), (190, 195, 205), w=4)
    # counter + oven with smoke
    draw(cv, rrect(800, 1020, 1200, FLOOR_Y, 6), (200, 140, 90), w=8)
    draw(cv, rrect(780, 990, 1220, 1040, 6), (245, 240, 230), w=6)
    draw(cv, rrect(840, 1110, 1060, 1330, 12), (60, 60, 70), w=7)
    draw(cv, rrect(870, 1150, 1030, 1290, 8), (255, 140, 60), w=5)
    for i in range(4):
        k = ((t * 0.7 + i * 0.25) % 1.0)
        cv.drawCircle(950 + 30 * math.sin(t * 2 + i), 990 - k * 500, 40 + 60 * k, fillp((90, 90, 95), int(150 * (1 - k))))


KITCHEN = [(1.0, kitchen)]


def mom_room(cv, t):
    sky(cv, (170, 60, 70), (120, 40, 55), 0, H)
    for i in range(0, W + 200, 90):
        cv.drawRect(skia.Rect(i, 0, i + 40, H), fillp((185, 72, 80), 120))
    snowy_window(cv, t, 610, 330, 920, 720)
    xmas_tree(cv, t, 150, 1250, 0.9)
    string_lights(cv, t, [(-50, 200), (540, 270), (W + 50, 200)], sag=30, n_per=11, seed=5)
    # couch back behind her
    draw(cv, rrect(-60, 1080, W + 60, 1500, 60), (90, 130, 110), w=8)
    for x in (100, 440, 780):
        draw(cv, rrect(x, 1110, x + 300, 1400, 40), (110, 155, 130), w=6)


MOM_ROOM = [(1.0, mom_room)]


def gerald_study(cv, t):
    sky(cv, (40, 90, 60), (25, 60, 40), 0, H)
    for i in range(0, W + 200, 120):
        cv.drawRect(skia.Rect(i, 0, i + 10, H), fillp(GOLD, 90))
    # portrait of himself, labeled ME
    draw(cv, rrect(560, 250, 900, 700, 6), (200, 160, 60), w=10)
    draw(cv, rrect(590, 280, 870, 670, 4), (60, 50, 70), w=4)
    draw(cv, ell(730, 450, 80, 95), (250, 215, 185), w=5)
    draw(cv, blob([(630, 670), (650, 560), (810, 560), (830, 670)]), (40, 40, 60), w=5)
    text(cv, "ME", 730, 760, 60, GOLD, stroke=8)
    # bookshelf
    draw(cv, rrect(40, 300, 360, 1100, 6), (110, 70, 40), w=8)
    r = random.Random(3)
    for sh in range(4):
        y = 340 + sh * 190
        x = 60
        while x < 330:
            w = r.uniform(26, 50)
            draw(cv, rrect(x, y + r.uniform(0, 40), x + w, y + 170, 4),
                 r.choice([(180, 50, 50), (50, 90, 160), (220, 180, 60), (60, 130, 80)]), w=4)
            x += w + 4
    wreath(cv, 980, 860, 50)


GERALD_ROOM = [(1.0, gerald_study)]


def sill(cv, t):
    sky(cv, (25, 35, 80), (90, 80, 150), 0, H)
    stars(cv, t, 50, 4, 1100)
    skyline(cv, t, 1300, col=(40, 40, 90), lit=(255, 220, 130))
    Snow(120, seed=11)(cv, t)
    draw(cv, rrect(-60, 1400, W + 60, 1520, 10), (250, 245, 235), w=8)        # the outside window sill
    draw(cv, rrect(-60, 1370, W + 60, 1420, 20), WHITE, w=0)
    cv.drawRect(skia.Rect(-60, 1520, W + 60, H + 100), fillp((200, 120, 100)))
    for y in range(1560, H + 100, 60):
        cv.drawPath(poly([(-60, y), (W + 60, y)], close=False), strokep((170, 95, 80), 5))


SILL = [(1.0, sill)]


def dining(cv, t):
    room(cv, t, wall=(150, 70, 80), floor=(110, 80, 60), y=FLOOR_Y - 100, window=False)
    snowy_window(cv, t, 380, 330, 700, 700)
    string_lights(cv, t, [(-50, 220), (540, 300), (W + 50, 220)], sag=30, n_per=11, seed=8)
    xmas_tree(cv, t, 920, FLOOR_Y - 90, 0.8)


DINING = [(1.0, dining)]


def table_front(cv, t):
    draw(cv, rrect(-100, 1500, W + 100, 1580, 10), (245, 240, 230), w=7)          # tablecloth
    cv.drawRect(skia.Rect(-100, 1580, W + 100, H + 200), fillp((200, 60, 60)))
    for x in range(-80, W + 100, 80):
        cv.drawPath(poly([(x, 1580), (x, H + 200)], close=False), strokep((180, 45, 50), 6))


# ---------------------------------------------------------------- props
def turkey(frozen=True):
    def f(cv, t):
        body = blob([(-120, 0), (-150, -90), (-60, -160), (60, -160), (150, -90), (120, 0)])
        draw(cv, body, ICE if frozen else (200, 130, 70), w=7)
        for sd in (-1, 1):
            draw(cv, ell(sd * 130, -40, 50, 34), ICE if frozen else (190, 120, 60), w=6)
            draw(cv, ell(sd * 180, -40, 18, 18), WHITE, w=5)
        if frozen:
            for (x, y) in [(-60, -110), (30, -130), (80, -70), (-90, -50)]:
                cv.drawPath(poly([(x - 14, y), (x + 14, y)], close=False), strokep(WHITE, 6))
                cv.drawPath(poly([(x, y - 14), (x, y + 14)], close=False), strokep(WHITE, 6))
            for i in range(3):
                cv.drawPath(poly([(-40 + i * 40, 0), (-40 + i * 40, 30 + 8 * i)], close=False), strokep(ICE, 10))
    return f


def hair_dryer(cv, hr, hl, t):
    x, y = hr
    draw(cv, rrect(x - 20, y - 10, x + 20, y + 70, 10), (230, 80, 140), w=5)
    draw(cv, rrect(x - 30, y - 70, x + 110, y - 10, 25), (230, 80, 140), w=6)
    for i in range(3):
        k = (t * 3 + i / 3) % 1
        cv.drawPath(poly([(x + 120 + k * 120, y - 60 + i * 20), (x + 160 + k * 120, y - 60 + i * 20)], close=False),
                    strokep(WHITE, 6, int(220 * (1 - k))))


def melted_dryer(cv, hr, hl, t):
    x, y = hr
    draw(cv, blob([(x - 20, y + 60), (x - 30, y - 40), (x + 40, y - 80), (x + 110, y - 10), (x + 60, y + 30)]),
         (200, 70, 120), w=6)
    cv.drawCircle(x + 40 + 10 * math.sin(t * 5), y - 100 - (t * 60) % 80, 22, fillp((90, 90, 95), 150))


def briefcase(cv, t):
    draw(cv, rrect(-130, -170, 130, 0, 12), (100, 60, 40), w=7)
    draw(cv, rrect(-40, -200, 40, -165, 10), None, w=8)
    cv.drawCircle(0, -100, 12, fillp(GOLD))


def sandwich(cv, t):
    draw(cv, ell(0, -20, 110, 30), (230, 180, 110), w=6)
    cv.drawRect(skia.Rect(-105, -14, 105, 0), fillp((100, 200, 90)))
    draw(cv, ell(0, 10, 110, 26), (230, 180, 110), w=6)


def ramen(cv, t):
    draw(cv, blob([(-60, -130), (60, -130), (48, 0), (-48, 0)]), (250, 250, 245), w=6)
    cv.drawRect(skia.Rect(-56, -100, 56, -70), fillp(RED))
    text(cv, "25¢", 0, -38, 34, INK, path=COMIC)
    for i in range(2):
        cv.drawCircle(-12 + 24 * i + 6 * math.sin(t * 3 + i), -160 - (t * 50 + i * 30) % 60, 12, fillp(WHITE, 140))


def cloche(lift_t):
    def f(cv, t):
        k = smooth(min(1, max(0, (t - lift_t) / 0.35)))
        cv.save()
        cv.translate(-330 * k, -560 * k)
        cv.rotate(-30 * k)
        p = skia.Path()
        p.addArc(skia.Rect(-280, -260, 280, 260), 180, 180)
        p.close()
        draw(cv, p, (215, 220, 230), w=7)
        draw(cv, ell(0, -270, 30, 18), (215, 220, 230), w=5)
        cv.drawPath(poly([(-180, -170), (-80, -220)], close=False), strokep(WHITE, 14, 200))
        cv.restore()
    return f


def tissue(cv, hr, hl, t):
    x, y = hr
    draw(cv, blob([(x - 30, y), (x - 10, y - 60), (x + 30, y - 40), (x + 20, y + 10)]), WHITE, w=4)


# ---------------------------------------------------------------- documentary overlays (screen space)
def rec(start_sec):
    def f(cv, t):
        if int(t * 2) % 2 == 0:
            cv.drawCircle(80, 100, 18, fillp((255, 40, 40)))
        text(cv, "REC", 150, 116, 50, WHITE, stroke=6, align="c")
        s = start_sec + t
        text(cv, f"{int(s) // 3600:02d}:{int(s) // 60 % 60:02d}:{int(s) % 60:02d}:{int(s * 30) % 30:02d}", 360, 116, 40, WHITE, stroke=6)
        for (x, y, dx, dy) in [(40, 180, 1, 1), (890, 180, -1, 1), (40, 1520, 1, -1), (890, 1520, -1, -1)]:
            cv.drawPath(poly([(x, y + dy * 70), (x, y), (x + dx * 70, y)], close=False), strokep(WHITE, 7))
    return f


def lower_third(name, role, col):
    """Name strip on the left, inside the safe zone (y 1290-1460)."""
    def f(cv, t):
        k = smooth(min(1, t / 0.25))
        x = lerp(-600, 60, k)
        draw(cv, rrect(x, 1300, x + 640, 1390, 8), col, w=6)
        text(cv, name, x + 320, 1368, 60, WHITE, stroke=6)
        draw(cv, rrect(x + 20, 1395, x + 620, 1455, 6), WHITE, w=5)
        text(cv, role, x + 320, 1440, 40, INK, path=COMIC)
    return f


GRADE = (60, 40, 20, 26)
CAM0 = (520, 1180, 1.2)


# ---------------------------------------------------------------- scenes
def scene0():
    k = Human(KENJI, x=330, y=1760, s=0.6)
    k.at(0.0, pose="panic", expr="shock").at(0.9, pose="shrug", expr="worried", talk=1.0)
    m = Cat(x=800, y=1760, s=0.36, hat="santa", flip=True)
    m.at(0.0, expr="stare", look=(-0.6, -0.2))
    tk = Prop(turkey(), x=600, y=1100, s=0.9)
    tk.z = 3
    tk.x.k = [(0.0, 560), (0.45, 620), (0.9, 660), (2.8, 680)]
    tk.y.k = [(0.0, 1150), (0.45, 1740), (0.7, 1560), (0.9, 1740), (2.8, 1740)]
    tk.rot.k = [(0.0, -30), (0.45, 40), (0.9, 90), (2.8, 95)]
    return Scene(2.8, bg=KITCHEN, actors=[k, m, tk], cam=Cam(CAM0, (530, 1200, 1.25), shake=(0.4, 0.7, 14)),
                 fg=[rec(0)], grade=GRADE,
                 items=[dict(XS("HE COOKED CHRISTMAS DINNER.", WHITE, 96, 0.0, (465, 360), ang=-3, wob=2, maxw=820),
                             pop=False),
                        dict(XS("*CLONK*", ICE, 84, 0.45, (650, 560), ang=8), until=1.2),
                        CS(["the turkey: FROZEN SOLID."], 1.1, 620, 46, bg=YELLOW)])


def scene1():
    mom = Human(MOM, x=430, y=1680, s=1.0, seed=1.0)
    mom.at(0.0, pose="hold", expr="neutral", talk=1.0).at(1.2, pose="facepalm", expr="sad")
    return Scene(2.5, bg=MOM_ROOM, actors=[mom], cam=Cam((540, 1000, 1.0), (520, 980, 1.06)),
                 fg=[rec(14), lower_third("MOM", "survivor", (200, 60, 70))], grade=GRADE,
                 items=[BS(["He has never", "cooked."], 0.1, (560, 330), 48, tail="left"),
                        XS("he microwaves CEREAL.", RED, 84, 1.2, (465, 560), ang=-3, wob=2, maxw=820)])


def scene2():
    k = Human(KENJI, x=320, y=1760, s=0.62, seed=2.0)
    k.at(0.0, pose="point", expr="intense").at(1.3, pose="hold", expr="shock")
    k.prop.set(0.0, hair_dryer)
    k.prop.set(1.3, melted_dryer)
    tk = Prop(turkey(), x=700, y=1760, s=0.9)
    tk.rot.k = [(0.0, 0), (1.3, 0), (1.4, 6), (1.5, -6), (1.6, 0)]
    return Scene(2.6, bg=KITCHEN, actors=[k, tk], cam=Cam((520, 1150, 1.12), (560, 1220, 1.22)),
                 fg=[rec(203)], grade=GRADE,
                 items=[dict(CS(["thawing it with a HAIR DRYER."], 0.05, 330, 46, bg=WHITE), until=1.3),
                        XS("4 HOURS LATER:", WHITE, 84, 1.3, (465, 330), ang=-3, wob=2),
                        CS(["turkey: still frozen.", "hair dryer: MELTED."], 1.5, 520, 46, bg=YELLOW)])


def scene3():
    g = Human(GERALD, x=420, y=1680, s=1.0, seed=3.0)
    g.at(0.0, pose="hips", expr="smug", talk=1.1).at(1.2, pose="present", expr="smug")
    bc = Prop(briefcase, x=760, y=1500, s=1.0)
    bc.z = 3
    sw = Prop(sandwich, x=760, y=1300, s=0.9)
    sw.z = 4
    sw.at(0.0, hide=1.3)
    sw.y.k = [(1.3, 1500), (1.6, 1300)]
    return Scene(2.6, bg=GERALD_ROOM, actors=[g, bc, sw], cam=Cam((540, 1000, 1.04), (540, 1000, 1.0)),
                 fg=[rec(9021), lower_third("GERALD", "ex-mayor, guest", (40, 110, 70))], grade=GRADE,
                 items=[BS(["I brought my", "OWN food."], 0.1, (420, 330), 48, tail="right"),
                        XS("(a sandwich. in a briefcase.)", WHITE, 64, 1.3, (465, 560), ang=3, wob=2, maxw=820)])


def scene4():
    p = Pigeon(x=520, y=1400, s=1.6, band=False, seed=4.0)
    p.at(0.0, talk=1.0)
    p.flap.append((1.4, 1.9))
    return Scene(2.4, bg=SILL, actors=[p], cam=Cam((540, 1000, 1.0), (540, 980, 1.06)),
                 fg=[rec(9204), lower_third("THE PIGEON", "plus-one (uninvited)", (90, 90, 120))], grade=GRADE,
                 items=[BS(["coo."], 0.1, (560, 330), 56, tail="left"),
                        XS("[translated: \"I came for the bread.\"]", WHITE, 60, 0.9, (465, 560), ang=-2, wob=2,
                           maxw=820)])


def scene5():
    k = Human(KENJI, x=780, y=1580, s=0.58, flip=True, seed=5.0)
    k.at(0.0, pose="present", expr="smug", talk=0.8).at(1.0, pose="cheer", expr="joy")
    mom = Human(MOM, x=150, y=1600, s=0.52, seed=5.3)
    mom.at(0.0, expr="neutral").at(1.0, expr="shock")
    g = Human(GERALD, x=960, y=1600, s=0.52, flip=True, seed=5.6)
    g.at(0.0, expr="smug").at(1.0, expr="shock")
    m = Cat(x=300, y=1520, s=0.3, hat="santa", seed=5.8)
    m.at(0.0, expr="sleep").at(1.0, expr="happy")
    m.z = 3
    tf = Prop(table_front, x=0, y=0)
    tf.z = 2
    dome = Prop(cloche(0.9), x=560, y=1520, s=0.8)
    dome.z = 5
    cups = [Prop(ramen, x=x, y=1520, s=0.85) for x in (420, 520, 620, 720)]
    for c in cups:
        c.z = 4
    return Scene(2.7, bg=DINING, actors=[mom, g, k, tf, m] + cups + [dome],
                 cam=Cam((540, 1150, 1.05), (540, 1180, 1.12)), fg=[rec(9999)], grade=GRADE,
                 items=[dict(CS(["DINNER IS SERVED."], 0.05, 330, 48, bg=WHITE), until=0.9),
                        XS("4 cups of RAMEN.", GOLD, 96, 0.9, (465, 330), ang=-3, wob=2, maxw=820),
                        CS(["(25 cents each.)"], 1.3, 500, 46, bg=YELLOW)])


def scene6():
    mom = Human(MOM, x=430, y=1680, s=1.0, seed=6.0)
    mom.at(0.0, pose="think", expr="neutral", talk=0.6).at(1.0, pose="cheer", expr="joy", talk=1.0)
    k = Human(KENJI, x=1000, y=1700, s=0.8, flip=True, seed=6.5)
    k.at(0.0, hide=1.6).at(1.6, x=860, move=0.3, pose="hold", expr="sad")
    k.prop.set(1.6, tissue)
    return Scene(2.9, bg=MOM_ROOM, actors=[mom, k], cam=Cam((540, 1000, 1.06), (560, 1000, 1.0)),
                 fg=[rec(10800), lower_third("MOM", "survivor", (200, 60, 70))], grade=GRADE,
                 items=[dict(BS(["Honestly?"], 0.1, (560, 330), 52, tail="left"), until=1.0),
                        BS(["Best Christmas", "in YEARS."], 1.0, (520, 330), 52, tail="left"),
                        XS("KENJI WINS. (he's crying.)", GOLD, 72, 1.7, (465, 600), ang=-3, wob=2, maxw=820)])


def scene7():
    k = Human(KENJI, x=330, y=1760, s=0.6, seed=7.0)
    k.at(0.0, pose="cheer", expr="joy", talk=1.0).at(1.4, pose="panic", expr="shock")
    m = Cat(x=800, y=1760, s=0.36, hat="santa", flip=True, seed=7.2)
    m.at(0.0, expr="smug", look=(-0.6, -0.2))
    tk = Prop(turkey(), x=560, y=1150, s=0.9)       # same throw as frame 1, so the replay feels continuous
    tk.z = 3
    tk.at(0.0, hide=1.4)
    tk.x.k = [(1.4, 520), (3.0, 560)]
    tk.y.k = [(1.4, 1500), (3.0, 1150)]
    tk.rot.k = [(1.4, 60), (3.0, -30)]
    return Scene(3.0, bg=KITCHEN, actors=[k, m, tk], cam=Cam((530, 1200, 1.15), CAM0),
                 fg=[rec(0)], grade=GRADE,
                 items=[dict(XS("NEXT YEAR: he cooks AGAIN.", WHITE, 84, 0.0, (465, 340), ang=-3, wob=2, maxw=820),
                             until=1.4),
                        XS("WORST XMAS DINNER?", WHITE, 92, 1.4, (465, 340), ang=-3, wob=2, maxw=820),
                        CS(["comment yours below."], 1.7, 520, 46, bg=YELLOW)])


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6(), scene7()]


# ---------------------------------------------------------------- score (public-domain carols)
def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("god_rest_ye", 0.0, st[1], style="tension", bpm=150, minor=True)
    m.cue("silent_night", st[1], st[2], style="musicbox", bpm=96)
    m.cue("god_rest_ye", st[2], st[3], style="tension", bpm=160, minor=True)
    m.cue("carol_of_the_bells", st[3], st[5], style="sneaky", bpm=176)
    m.cue("joy_to_the_world", st[5], st[7], style="triumph", bpm=132)
    m.cue("god_rest_ye", st[7], end, style="tension", bpm=150, minor=True)
    m.sfx("whoosh", 0.0, 0.6)
    m.sfx("thud", 0.45, 0.9)
    m.sfx("thud", 0.9, 0.6)
    m.sting(1.1, "sad", 0.6)
    m.sting(st[1] + 1.2, "question", 0.6)
    m.sfx("scratch", st[2] + 1.3, 0.7)
    m.sting(st[2] + 1.5, "sad", 0.7)
    m.sting(st[3] + 1.3, "ding", 0.6)
    m.sting(st[4] + 0.9, "question", 0.6)
    m.sfx("whoosh", st[4] + 1.4, 0.5)
    m.sfx("pop", st[5] + 0.9, 0.8)
    m.sting(st[5] + 1.3, "sad", 0.6)
    m.sting(st[6] + 1.0, "fanfare", 0.8)
    m.sting(st[6] + 1.7, "chime", 0.6)
    m.sfx("whoosh", st[7] + 1.4, 0.6)
    for t in st[1:]:
        m.sfx("whoosh", t - 0.12, 0.3)
    m.save(path, fade=0.1)


if __name__ == "__main__":
    run("ep43", scenes, score, check="--check" in sys.argv)
