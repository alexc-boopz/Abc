import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music

# Part 36: Homeless (+1 cat), CHRISTMAS EDITION. FORMAT: You decide (comments pick Part 37).
# First episode on the frame-by-frame animation engine (anim.py): rigged characters that
# breathe, blink, talk, walk and wave bendy arms; layered night backgrounds with glowing
# lights, falling snow and camera moves. Score: music.py, public-domain carols.
# Research playbook (README "What works"): mid-action frame 1 with faces, no setup scene,
# a gag every ~2 s (one inside 5-8 s), ~20 s, comment vote ending, last shot = first shot.

NIGHT = ((16, 18, 58), (88, 58, 128))
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
GROUND_Y = 1500


# ---------------------------------------------------------------- sets
def night_sky(cv, t):
    sky(cv, *NIGHT, 0, 1500)
    stars(cv, t)
    moon(cv, 860, 250, 64)
    clouds(cv, t, 420, a=40)


def far_city(cv, t):
    skyline(cv, t, 1330, col=(44, 40, 92))


def snowy_ground(cv, t):
    ground(cv, GROUND_Y, (238, 242, 252), (180, 192, 222))
    snow_piles(cv, GROUND_Y + 10)


def moms_house(cv, t):
    house(cv, t, 470, GROUND_Y, 600, 820)
    lamp_post(cv, t, 120, GROUND_Y + 10, 820)


STREET = [(0.0, night_sky), (0.3, far_city), (1.0, moms_house), (1.0, snowy_ground), (1.0, Snow(150, seed=3))]


def hotel_front(cv, t):
    x0, x1, top = 110, 1000, 380
    draw(cv, rrect(x0, top, x1, GROUND_Y, 6), (150, 58, 70), w=8)
    cv.drawRect(skia.Rect(x1 - 120, top, x1, GROUND_Y), fillp((125, 45, 58)))
    draw(cv, rrect(x0, top, x1, GROUND_Y, 6), None, w=8)
    for j in range(3):
        for i in range(4):
            wx, wy = x0 + 70 + i * 205, top + 200 + j * 190
            glow(cv, wx + 50, wy + 55, 90, (255, 200, 110), 60)
            draw(cv, rrect(wx, wy, wx + 110, wy + 120, 6), (255, 222, 140), w=6)
    draw(cv, rrect(x0 - 20, top - 120, x1 + 20, top + 10, 16), (35, 25, 40), w=8)
    glow(cv, 555, top - 55, 260, (255, 200, 80), 70)
    text(cv, "HOTEL", 555, top - 58, 110, (255, 214, 90), stroke=0)
    string_lights(cv, t, [(x0, top + 40), (555, top + 70), (x1, top + 40)], sag=25, n_per=9)
    # door frame (the door itself is an actor so it can swing shut)
    draw(cv, rrect(430, GROUND_Y - 430, 690, GROUND_Y, 8), (240, 200, 120), w=7)
    draw(cv, rrect(450, GROUND_Y - 410, 670, GROUND_Y, 6), (255, 220, 150), w=5)
    xmas_tree(cv, t, 560, GROUND_Y - 40, 0.55)
    wreath(cv, 560, GROUND_Y - 520, 55)


HOTEL = [(0.0, night_sky), (0.3, far_city), (1.0, hotel_front), (1.0, snowy_ground), (1.0, Snow(130, seed=5))]


def park(cv, t):
    for x, s in ((180, 1.0), (900, 0.8)):
        draw(cv, poly([(x - 150 * s, 1450), (x + 150 * s, 1450), (x, 1000 - 200 * s)]), (40, 110, 80), w=6)
        draw(cv, poly([(x - 120 * s, 1250), (x + 120 * s, 1250), (x, 900 - 200 * s)]), (50, 130, 90), w=6)
        cv.drawOval(skia.Rect(x - 120 * s, 980 - 200 * s, x + 120 * s, 1060 - 200 * s), fillp(WHITE, 220))
    lamp_post(cv, t, 760, GROUND_Y + 10, 900)
    # bench
    draw(cv, rrect(170, 1270, 830, 1320, 10), (160, 104, 62), w=7)
    draw(cv, rrect(170, 1170, 830, 1215, 10), (160, 104, 62), w=7)
    cv.drawRect(skia.Rect(170, 1262, 830, 1276), fillp(WHITE))
    for x in (240, 760):
        draw(cv, rrect(x - 16, 1320, x + 16, GROUND_Y, 4), (60, 60, 72), w=5)


PARK = [(0.0, night_sky), (0.3, far_city), (1.0, park), (1.0, snowy_ground), (1.0, Snow(160, seed=7))]


def windy_lot(cv, t):
    sky(cv, (70, 80, 130), (150, 150, 190), 0, 1500)
    for k in range(9):
        y = 260 + k * 120
        x = (t * 900 + k * 260) % 1600 - 300
        cv.drawPath(poly([(x, y), (x + 360, y - 30)], close=False), strokep(WHITE, 6, 150))


WINDY = [(0.0, windy_lot), (0.3, far_city), (1.0, snowy_ground), (1.0, Snow(220, seed=9, wind=500))]


def phone_glow_room(cv, t):
    sky(cv, (20, 18, 40), (50, 30, 70), 0, H)
    glow(cv, 600, 980, 420, (120, 180, 255), 70)


def split_bg(cv, t):
    sky(cv, (40, 120, 190), (20, 50, 110), 0, H)
    cv.save()
    cv.clipRect(skia.Rect(540, 0, W, H))
    sky(cv, (240, 180, 80), (150, 80, 20), 0, H)
    cv.restore()
    cv.drawRect(skia.Rect(532, 0, 548, H), fillp(WHITE))


def split_sets(cv, t):
    # A: the pigeon's nest on a branch
    draw(cv, rrect(-40, 1390, 520, 1430, 18), (110, 75, 45), w=6)
    draw(cv, blob([(80, 1330), (270, 1300), (460, 1330), (420, 1410), (120, 1410)]), (150, 110, 60), w=7)
    for k in range(8):
        cv.drawPath(poly([(110 + k * 45, 1320), (140 + k * 45, 1400)], close=False), strokep((110, 80, 40), 7))
    # B: Gerald's mansion
    draw(cv, rrect(600, 980, 1040, 1300, 6), (245, 240, 228), w=7)
    draw(cv, poly([(570, 990), (820, 820), (1070, 990)]), (90, 100, 150), w=7)
    for i in range(4):
        draw(cv, rrect(630 + i * 105, 1040, 680 + i * 105, 1300, 4), WHITE, w=5)
    string_lights(cv, t, [(570, 990), (820, 830), (1070, 990)], sag=0, n_per=6)


SPLIT = [(0.0, split_bg), (1.0, split_sets), (1.0, Snow(90, seed=11))]


# ---------------------------------------------------------------- props
def hoodie(cv, t):
    draw(cv, blob([(-90, -40), (-40, -70), (40, -70), (90, -40), (100, 70), (-100, 70)]), KENJI["top"], w=6)
    draw(cv, ell(0, -70, 40, 22), KENJI["top_sh"], w=5)


def lambo(cv, t):
    draw(cv, blob([(-100, 10), (-60, -30), (40, -45), (100, -10), (110, 15)]), (255, 205, 40), w=5)
    for x in (-60, 60):
        draw(cv, ell(x, 18, 22, 22), INK, w=0)


def tiny_blanket(cv, t):
    draw(cv, rrect(-170, -40, 170, 20, 18), (90, 160, 255), w=6)
    for k in range(4):
        cv.drawPath(poly([(-120 + k * 80, -36), (-120 + k * 80, 16)], close=False), strokep((70, 130, 220), 8))


def door_leaf(cv, t):
    draw(cv, rrect(0, -410, 220, 0, 6), (120, 70, 50), w=7)
    cv.drawCircle(190, -200, 10, fillp((255, 215, 60)))


def cardboard(label):
    def f(cv, t):
        draw(cv, rrect(-150, -190, 150, 0, 6), (206, 150, 92), w=7)
        cv.drawRect(skia.Rect(80, -190, 150, 0), fillp((186, 130, 76)))
        draw(cv, rrect(-150, -190, 150, 0, 6), None, w=7)
        text(cv, label, 0, -95, 40, INK, path=CB)
    return f


def phone_in_hand(cv, hr, hl, t):
    x, y = hr
    glow(cv, x - 10, y - 130, 160, (140, 200, 255), 100)
    draw(cv, rrect(x - 55, y - 250, x + 45, y - 20, 18), (30, 30, 40), w=6)
    cv.drawPath(rrect(x - 45, y - 235, x + 35, y - 40, 10), fillp((160, 215, 255)))
    draw(cv, ell(x, y - 30, 30, 30), KENJI["skin"], w=6)


def zzz(cv, t):
    for i in range(3):
        k = (t * 0.8 + i / 3) % 1
        text(cv, "z", 40 * k, -60 - 150 * k, 30 + 30 * k, WHITE, stroke=8)


# ---------------------------------------------------------------- cast per scene
def curb_cast(seed=0.0, mochi_expr="neutral"):
    k = Human(KENJI, x=400, y=1560, s=0.56, seed=seed)
    k.at(0.0, pose="cold", expr="shock")
    box = Prop(box_prop("FREE", "(bites)", 560, 330), x=420, y=1620, s=0.82)
    box.z = 2
    m = Cat(x=740, y=1625, s=0.42, hat="santa", seed=seed + 1)
    m.at(0.0, expr=mochi_expr)
    return k, box, m


def scene0():
    k, box, m = curb_cast(seed=0.0)
    hood = Prop(hoodie, x=900, y=850, s=0.7)
    hood.z = 3
    hood.x.k = [(0.0, 900), (0.55, 420)]
    hood.y.k = [(0.0, 850), (0.25, 720), (0.55, 1330)]
    hood.rot.k = [(0.0, 0), (0.55, -300)]
    hood.at(0.56, hide=9)
    car = Prop(lambo, x=900, y=850, s=0.6)
    car.z = 3
    car.x.k = [(0.0, 900), (0.3, 900), (0.85, 560)]
    car.y.k = [(0.0, 850), (0.3, 850), (0.55, 700), (0.85, 1330)]
    car.rot.k = [(0.3, 0), (0.85, 260)]
    car.at(0.0, hide=0.3).at(0.86, hide=9)
    k.at(0.6, expr="sad")
    m.at(1.2, expr="stare")
    return Scene(2.2, bg=STREET, actors=[k, box, m, hood, car], fg=[Snow(80, seed=21, near=True)],
                 cam=Cam((540, 1180, 1.32), (540, 1150, 1.12), shake=(0.0, 0.35, 16)),
                 items=[dict(XS("MOM KICKED HIM OUT", WHITE, 92, 0.0, (465, 230), ang=-3, wob=2, maxw=840), pop=False),
                        CS(["a week before Christmas.", "his cat came too."], 0.9, 410, 44, bg=(255, 200, 120))])


def scene1():
    k, box, m = curb_cast(seed=1.0)
    k.at(0.0, pose="hips", expr="smug", talk=0.9).at(1.0, pose="beg", expr="worried")
    m.at(0.0, expr="stare")
    m.look.set(0.0, (-1.0, 0.0))
    return Scene(2.0, bg=STREET, actors=[k, box, m], fg=[Snow(80, seed=22, near=True)],
                 cam=Cam((480, 1250, 1.25), (470, 1250, 1.32)),
                 items=[BS(["Relax.", "I have a plan."], 0.05, (330, 380), 44, tail="left"),
                        XS("he has $3.", (255, 225, 40), 96, 1.0, (465, 660), ang=4, wob=3)])


def scene2():
    k = Human(KENJI, x=-80, y=1600, s=0.6, seed=2.0)
    k.at(0.0, x=250, move=0.9, walk=0.9, expr="joy").at(0.9, expr="smile", pose="present")
    k.at(1.5, expr="shock", pose="idle").at(1.55, x=230, move=0.15)
    m = Cat(x=-200, y=1600, s=0.42, hat="santa", seed=3.0)
    m.at(0.0, x=380, move=0.6, walk=0.6).at(0.6, x=560, move=0.7, walk=0.7, expr="smug").at(1.3, hide=9)
    door = Prop(door_leaf, x=450, y=GROUND_Y, s=1.0)
    door.at(0.0, hide=1.45)                       # open until the cat is in, then it slams
    return Scene(2.6, bg=HOTEL, actors=[door, m, k], fg=[Snow(70, seed=23, near=True)],
                 cam=Cam((500, 1120, 1.06), (470, 1180, 1.14), shake=(1.45, 1.8, 14)),
                 items=[CS(["PETS: FREE", "HUMANS: $400", "(holiday rate)"], 0.05, 470, 46, bg=WHITE),
                        XS("*door closes*", WHITE, 70, 1.5, (465, 760), ang=-4, wob=3)])


def scene3():
    p = Pigeon(x=520, y=1268, s=0.62, mask=True, seed=4.0)
    bl = Prop(tiny_blanket, x=500, y=1290, s=1.0)
    bl.z = 1
    k = Human(KENJI, x=-60, y=1590, s=0.5, seed=4.0)
    k.at(0.0, x=170, move=0.6, walk=0.6, expr="joy", pose="present").at(0.8, expr="angry", pose="hips")
    p.at(0.8, mask=False, expr="angry")
    return Scene(2.0, bg=PARK, actors=[p, bl, k], fg=[Snow(80, seed=24, near=True)],
                 cam=Cam((500, 1200, 1.12), (520, 1220, 1.2)),
                 items=[CS(["the bench?"], 0.05, 380, 46, bg=WHITE),
                        XS("TAKEN.", (255, 120, 200), 120, 0.8, (465, 600), ang=-5, wob=3)])


def scene4():
    k = Human(KENJI, x=260, y=1600, s=0.5, seed=5.0)
    k.at(0.0, pose="present", expr="joy").at(0.6, pose="panic", expr="shock").at(1.6, pose="cold", expr="sad")
    boxes = []
    for i, (lbl, y) in enumerate((("KENJI TOWER", 1600), ("FLOOR 2", 1410), ("PENTHOUSE", 1220))):
        b = Prop(cardboard(lbl), x=660, y=y, s=1.0)
        b.x.k = [(0.0, 660), (0.55, 660), (1.25 - i * 0.1, 1500)]
        b.y.k = [(0.0, y), (0.55, y), (1.25 - i * 0.1, y - 500 - i * 150)]
        b.rot.k = [(0.55, 0), (1.25, 140 + i * 60)]
        boxes.append(b)
    last = Prop(cardboard("(Mochi's)"), x=700, y=1610, s=0.9)
    last.z = 2
    last.at(0.0, hide=1.35)
    m = Cat(x=700, y=1530, s=0.3, hat="santa", seed=6.0)
    m.at(0.0, hide=1.35).at(1.35, expr="sleep")
    z = Prop(zzz, x=760, y=1400, s=1.0)
    z.z = 3
    z.at(0.0, hide=1.45)
    return Scene(2.6, bg=WINDY, actors=boxes + [m, last, z, k], fg=[Snow(120, seed=25, near=True, wind=700)],
                 cam=Cam((540, 1150, 1.0), (540, 1180, 1.06), shake=(0.6, 1.1, 14)),
                 items=[XS("KENJI TOWER", WHITE, 90, 0.05, (465, 280), ang=-3, wob=2),
                        XS("*WHOOSH*", WHITE, 90, 0.7, (520, 600), ang=8, wob=4)])


def scene5():
    k = Human(KENJI, x=400, y=1960, s=1.0, seed=6.0)
    k.at(0.0, pose="phone", expr="shock").at(1.2, expr="joy")
    k.prop.set(0.0, phone_in_hand)
    k.look.set(0.0, (0.9, -0.3))
    return Scene(2.4, bg=[(0.0, phone_glow_room), (1.0, Snow(60, seed=13))], actors=[k],
                 cam=Cam((540, 960, 1.0), (540, 940, 1.06)),
                 items=[XS("2 OFFERS", (255, 225, 40), 110, 0.05, (465, 230), ang=-3, wob=2),
                        CS(["THE PIGEON:", "\"my nest. 1 bread/day.\""], 0.5, 430, 38, bg=(210, 240, 255)),
                        CS(["GERALD (ex-mayor):", "\"be my butler.\""], 1.2, 610, 38, bg=(255, 235, 190))])


def scene6():
    p = Pigeon(x=260, y=1335, s=0.8, seed=7.0)
    p.at(0.4, talk=0.8)
    g = Human(GERALD, x=800, y=1720, s=0.55, seed=7.0)
    g.at(0.0, pose="present", expr="smug", talk=1.0).at(1.4, pose="hips")
    return Scene(3.4, bg=SPLIT, actors=[p, g],
                 cam=Cam((540, 960, 1.0), (540, 980, 1.05)), vig=80,
                 items=[XS("A", (90, 200, 255), 170, 0.05, (250, 300), wob=3),
                        XS("B", (255, 190, 60), 170, 0.25, (700, 300), wob=3),
                        CS(["pigeon roommate"], 0.4, 520, 34, bg=WHITE, x=260, maxw=400),
                        CS(["Gerald's butler"], 0.6, 520, 34, bg=WHITE, x=690, maxw=400),
                        XS("YOU DECIDE.", WHITE, 100, 1.3, (465, 700), ang=-3, wob=3)])


def scene7():
    k, box, m = curb_cast(seed=0.0)
    k.at(0.0, expr="sad", pose="cold")
    m.at(0.0, expr="stare")
    return Scene(3.0, bg=STREET, actors=[k, box, m], fg=[Snow(80, seed=21, near=True)],
                 cam=Cam((540, 1150, 1.12), (540, 1180, 1.32)),
                 items=[XS("A or B?", WHITE, 130, 0.05, (465, 250), ang=-3, wob=3),
                        CS(["comment below.", "winner = next episode."], 0.5, 440, 46, bg=(255, 225, 40), maxw=700),
                        dict(img=text_block([("not financial advice.", (230, 230, 245))], 32, font=ARCH, stroke=4,
                                            shadow=False, maxw=700), t=1.2, xy=(SX, 590), pop=False)])


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6(), scene7()]


# ---------------------------------------------------------------- Christmas score (music.py, public-domain carols)
def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("jingle_bells", 0.0, st[5], style="musicbox", bpm=112, minor=True)
    m.bed("wind", 0.0, end, 0.5)
    m.sting(st[5] + 0.02, "chime")
    m.cue("jingle_bells", st[5], st[6], style="jolly", bpm=160)
    m.cue("carol_of_the_bells", st[6], st[7], style="tension", bpm=165)
    m.sting(st[7] - 0.12, "question")
    m.cue("jingle_bells", st[7], end, style="musicbox", bpm=112, minor=True)
    m.sfx("slam", 0.0, 1.0)
    m.sfx("whoosh", 0.02, 0.8)
    m.sfx("whoosh", 0.32, 0.7)
    m.sfx("thud", 0.56, 0.5)
    m.sfx("thud", 0.86, 0.5)
    m.sting(st[1] + 1.0, "sad")              # "he has $3."
    m.sfx("slam", st[2] + 1.45, 0.9)         # hotel door slams
    m.sfx("scratch", st[3] + 0.8, 0.7)       # TAKEN.
    m.sfx("wind", st[4] + 0.5, 1.0)          # *WHOOSH*
    m.sting(st[6] + 1.3, "ding", 0.8)        # YOU DECIDE.
    for t in st[1:]:
        m.sfx("whoosh", t - 0.12, 0.35)
    m.save(path, fade=0.15)


if __name__ == "__main__":
    run("ep36", scenes, score, check="--check" in sys.argv)
