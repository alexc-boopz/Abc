import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music

# Part 37: Butler for Christmas (option B of Part 36's vote). FORMAT: Classic (DAY badges, fail, twist).
# Ending: the pigeon wins (gets the butler job). Sets: Gerald's mansion hall (green, gold, tree),
# the snowy garden. Hook: mid-walk with a wobbling tower of plates. Loops: last shot = first framing.

FLOOR_Y = 1520
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
GOLD = (255, 205, 70)


# ---------------------------------------------------------------- sets
def hall(cv, t):
    room(cv, t, wall=(46, 96, 72), floor=(120, 40, 46), y=FLOOR_Y, window=True, night=True)
    # gold picture frame: Gerald's portrait
    draw(cv, rrect(110, 330, 430, 760, 10), GOLD, w=8)
    cv.drawRect(skia.Rect(140, 360, 400, 730), fillp((60, 50, 70)))
    draw(cv, ell(270, 520, 80, 95), (250, 215, 185), w=5)
    cv.drawPath(poly([(225, 575), (315, 575)], close=False), strokep((225, 225, 230), 16))
    text(cv, "ME", 270, 690, 44, GOLD, path=CB)
    # chandelier
    cv.drawPath(poly([(540, 0), (540, 150)], close=False), strokep(GOLD, 6))
    glow(cv, 540, 190, 220, (255, 220, 140), int(70 + 20 * math.sin(t * 3)))
    draw(cv, rrect(430, 160, 650, 200, 18), GOLD, w=5)
    for i in range(5):
        x = 450 + i * 45
        cv.drawCircle(x, 150, 9, fillp((255, 250, 210)))
    string_lights(cv, t, [(0, 260), (540, 300), (W, 260)], sag=40, n_per=10)
    xmas_tree(cv, t, 900, FLOOR_Y - 10, 0.75)



HALL = [(0.0, hall), (1.0, Snow(0))]


def garden_sky(cv, t):
    sky(cv, (20, 22, 62), (90, 64, 130), 0, 1500)
    stars(cv, t)
    moon(cv, 820, 260, 60)


def mansion_back(cv, t):
    draw(cv, rrect(80, 700, 1000, 1480, 6), (245, 240, 228), w=8)
    draw(cv, poly([(40, 710), (540, 420), (1040, 710)]), (90, 100, 150), w=8)
    for i in range(4):
        wx = 140 + i * 210
        glow(cv, wx + 55, 900, 100, (255, 200, 110), 70)
        draw(cv, rrect(wx, 830, wx + 110, 980, 6), (255, 222, 140), w=6)
    string_lights(cv, t, [(40, 710), (540, 430), (1040, 710)], sag=0, n_per=8)
    wreath(cv, 540, 620, 60)


def garden_ground(cv, t):
    ground(cv, 1480, (238, 242, 252), (180, 192, 222))
    snow_piles(cv, 1490)


GARDEN = [(0.0, garden_sky), (0.6, mansion_back), (1.0, garden_ground), (1.0, Snow(140, seed=4))]


# ---------------------------------------------------------------- props
def plate_tray(cv, hr, hl, t):
    x, y = (hr[0] + hl[0]) / 2, min(hr[1], hl[1])
    draw(cv, rrect(x - 150, y - 16, x + 150, y + 10, 8), (210, 210, 220), w=5)
    lean = 10 * math.sin(t * 5)
    for i in range(7):
        px = x + lean * i * 0.9 + 4 * math.sin(t * 9 + i)
        py = y - 16 - i * 26
        draw(cv, ell(px, py - 10, 90, 16), WHITE, w=5)


def phone_in_hand(cv, hr, hl, t):
    x, y = hr
    glow(cv, x - 10, y - 130, 140, (140, 200, 255), 90)
    draw(cv, rrect(x - 55, y - 250, x + 45, y - 20, 18), (30, 30, 40), w=6)
    cv.drawPath(rrect(x - 45, y - 235, x + 35, y - 40, 10), fillp((120, 220, 140)))
    text(cv, "$40", x - 5, y - 140, 48, INK, path=CB)


def spoon(cv, hr, hl, t):
    x, y = hl
    cv.drawPath(poly([(x, y), (x - 40, y - 120)], close=False), strokep((205, 205, 215), 12))
    draw(cv, ell(x - 46, y - 140, 24, 34), (215, 215, 225), w=5)


def turkey(cv, t):
    draw(cv, ell(0, -70, 150, 90), (200, 120, 50), w=7)
    draw(cv, ell(-30, -100, 70, 35), (230, 160, 80), w=0)
    for sd in (-1, 1):
        cv.drawPath(poly([(sd * 110, -110), (sd * 170, -190)], close=False), strokep((220, 150, 80), 26))
        cv.drawCircle(sd * 178, -200, 20, fillp(WHITE))
    draw(cv, ell(0, 0, 190, 26), (220, 220, 230), w=6)


def turkey_in_hands(cv, hr, hl, t):
    x, y = (hr[0] + hl[0]) / 2, min(hr[1], hl[1])
    cv.save()
    cv.translate(x, y)
    cv.scale(0.8, 0.8)
    turkey(cv, t)
    cv.restore()


def broom(cv, hr, hl, t):
    x, y = hr
    cv.drawPath(poly([(x, y - 200), (x + 10, y + 260)], close=False), strokep((150, 100, 60), 14))
    draw(cv, poly([(x - 50, y + 250), (x + 70, y + 250), (x + 100, y + 380), (x - 80, y + 380)]), (230, 200, 90), w=6)


def bowtie(cv, t):
    draw(cv, poly([(0, 0), (-40, -26), (-40, 26)]), INK, w=0)
    draw(cv, poly([(0, 0), (40, -26), (40, 26)]), INK, w=0)
    cv.drawCircle(0, 0, 10, fillp(INK))


def tray_on_head(cv, t):
    draw(cv, rrect(-130, -14, 130, 10, 8), (210, 210, 220), w=5)
    for i in range(5):
        draw(cv, ell(3 * math.sin(t * 2 + i), -24 - i * 24, 80, 14), WHITE, w=5)


def tree_prop(cv, t):
    xmas_tree(cv, t, 0, 0, 0.9)


def cushion(cv, t):
    draw(cv, rrect(-130, -60, 130, 0, 26), (190, 40, 60), w=6)
    for x in (-110, 110):
        cv.drawCircle(x, -30, 12, fillp(GOLD))


def day(n, task, t=0.0):
    return [XS(f"DAY {n}", GOLD, 110, t, (300, 250), ang=-4, wob=2),
            CS([task], t + 0.2, 410, 44, bg=WHITE, maxw=700)]


# ---------------------------------------------------------------- scenes
def hall_cast(seed=0.0):
    g = Human(GERALD, x=830, y=1700, s=0.5, seed=seed + 2)
    cu = Prop(cushion, x=170, y=1760, s=1.0)
    m = Cat(x=170, y=1700, s=0.34, hat="santa", seed=seed + 1)
    return g, cu, m


def scene0():
    g, cu, m = hall_cast()
    g.at(0.0, pose="point", expr="shout", flip=True, talk=0.7).at(1.4, pose="hips", expr="smug")
    k = Human(KENJI, x=300, y=1720, s=0.56, seed=0.0)
    k.at(0.0, x=500, move=1.6, walk=1.6, pose="hold", expr="worried")
    k.prop.set(0.0, plate_tray)
    m.at(0.0, expr="smug")
    return Scene(2.8, bg=HALL, actors=[cu, m, g, k],
                 cam=Cam((520, 1080, 1.18), (540, 1060, 1.08)),
                 items=[dict(XS("BUTLER FOR CHRISTMAS", WHITE, 88, 0.0, (465, 230), ang=-3, wob=2, maxw=840), pop=False),
                        CS(["you didn't vote.", "Mochi picked B."], 1.0, 420, 44, bg=(255, 225, 40))])


def scene1():
    g = Human(GERALD, x=760, y=1700, s=0.6, seed=3.0, flip=True)
    g.at(0.0, pose="point", expr="smug", talk=0.8).at(1.3, pose="panic", expr="shock")
    k = Human(KENJI, x=330, y=1720, s=0.6, seed=1.0)
    k.at(0.0, pose="idle", expr="neutral").at(1.0, pose="phone", expr="smug", talk=0.6)
    k.prop.set(1.0, phone_in_hand)
    return Scene(2.6, bg=HALL, actors=[g, k], cam=Cam((540, 1150, 1.12), (540, 1150, 1.2), shake=(1.3, 1.6, 10)),
                 items=day(1, "\"Polish the silver.\"") +
                 [XS("SOLD IT. $40.", (120, 255, 150), 96, 1.0, (465, 620), ang=4, wob=3)])


def scene2():
    tr = Prop(tree_prop, x=640, y=FLOOR_Y + 120, s=1.0)
    tr.rot.k = [(0.0, 0), (1.2, 0), (1.25, -6), (1.35, 6), (1.8, 84)]
    m = Cat(x=640, y=FLOOR_Y + 120 - 520, s=0.3, hat="santa", seed=4.0)
    m.at(0.0, expr="happy").at(1.2, expr="shock")
    m.at(1.4, x=250, y=1700, move=0.5).at(1.9, expr="smug")
    k = Human(KENJI, x=330, y=1740, s=0.55, seed=2.0)
    k.at(0.0, pose="cheer", expr="joy").at(1.3, pose="panic", expr="shock").at(2.2, pose="facepalm", expr="sad")
    k.at(1.4, x=180, move=0.3)
    return Scene(3.2, bg=[(0.0, lambda cv, t: room(cv, t, wall=(46, 96, 72), floor=(120, 40, 46), y=FLOOR_Y))],
                 actors=[tr, k, m], cam=Cam((540, 1150, 1.05), (540, 1160, 1.08), shake=(1.8, 2.3, 18)),
                 items=day(2, "\"Decorate the tree.\"") +
                 [XS("*CRASH*", (255, 120, 90), 120, 1.8, (520, 640), ang=-6, wob=4)])


def scene3():
    g = Human(GERALD, x=820, y=1720, s=0.5, seed=5.0, flip=True)
    g.at(0.0, pose="present", expr="joy").at(1.3, pose="panic", expr="shout")
    k = Human(KENJI, x=-80, y=1720, s=0.56, seed=3.0)
    k.at(0.0, x=380, move=0.9, walk=0.9, pose="hold", expr="smile").at(0.95, pose="panic", expr="shock", rot=-14, move=0.2)
    k.prop.set(0.0, turkey_in_hands); k.prop.set(0.95, None)
    tk = Prop(turkey, x=420, y=1250, s=0.5)
    tk.z = 3
    tk.x.k = [(0.95, 420), (1.6, 770)]
    tk.y.k = [(0.95, 1250), (1.25, 300), (1.6, 520)]
    tk.rot.k = [(0.95, 0), (1.6, 520)]
    tk.s.k = [(0.95, 0.5), (1.6, 0.18)]
    tk.at(0.0, hide=0.95).at(1.62, hide=9)
    return Scene(2.8, bg=HALL, actors=[g, k, tk], cam=Cam((540, 1100, 1.06), (540, 1080, 1.1), shake=(1.55, 1.9, 12)),
                 items=day(3, "\"Serve the turkey.\"") +
                 [XS("*YEET*", WHITE, 120, 1.0, (300, 640), ang=-8, wob=4),
                  XS("*CRASH*", (255, 120, 90), 70, 1.6, (700, 820), ang=6, wob=3)])


def scene4():
    tk = Prop(turkey, x=380, y=1560, s=0.6)
    p = Pigeon(x=640, y=1580, s=0.6, flip=True, seed=6.0)
    p.flap = [(0.0, 0.6)]
    p.y.k = [(0.0, 1200), (0.6, 1580)]
    p.x.k = [(0.0, 900), (0.6, 640)]
    bt = Prop(bowtie, x=600, y=1430, s=0.8)
    bt.z = 3
    bt.at(0.0, hide=1.6)
    g = Human(GERALD, x=900, y=1760, s=0.5, seed=8.0, flip=True)
    g.at(0.0, x=860, move=0.3, pose="panic", expr="shock").at(1.0, pose="point", expr="joy", talk=0.8)
    return Scene(3.0, bg=GARDEN, actors=[tk, p, bt, g], fg=[Snow(70, seed=31, near=True)],
                 cam=Cam((560, 1280, 1.12), (580, 1300, 1.2)),
                 items=[CS(["meanwhile, outside:", "the turkey: fine."], 0.05, 360, 42, bg=WHITE),
                        BS(["You. Bird.", "You're HIRED."], 1.0, (560, 640), 46, tail="right"),
                        XS("NEW BUTLER", GOLD, 100, 1.7, (465, 860), ang=-4, wob=3)])


def scene5():
    g, cu, m = hall_cast(seed=1.0)
    g.at(0.0, pose="hips", expr="joy", flip=True)
    m.at(0.0, expr="happy")
    p = Pigeon(x=300, y=1720, s=0.55, seed=9.0)
    p.at(0.0, x=500, move=1.6, walk=1.6)
    bt = Prop(bowtie, x=320, y=1720 - 62, s=0.55)
    bt.z = 3
    bt.x.k = [(0.0, 320), (1.6, 520)]
    tray = Prop(tray_on_head, x=300 + 40, y=1720 - 165, s=0.8)
    tray.z = 3
    tray.x.k = [(0.0, 340), (1.6, 540)]
    g.at(0.0, x=930, move=0.1)
    k = Human(KENJI, x=700, y=1780, s=0.5, seed=4.0)
    k.at(0.0, pose="idle", expr="sad", flip=True)
    k.prop.set(0.0, broom)
    return Scene(3.8, bg=HALL, actors=[cu, m, g, k, p, bt, tray],
                 cam=Cam((540, 1060, 1.08), (520, 1080, 1.18)),
                 items=[CS(["the pigeon got the job.", "Kenji got the broom."], 0.05, 260, 44, bg=WHITE, maxw=720),
                        XS("WORSE BUTLER?", WHITE, 100, 1.2, (465, 480), ang=-3, wob=3),
                        CS(["Kenji or the pigeon?", "comment below."], 1.5, 650, 42, bg=(255, 225, 40), maxw=700)])


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5()]


# ---------------------------------------------------------------- score (public-domain carols)
def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("deck_the_halls", 0.0, st[2], style="jolly", bpm=150)
    m.cue("god_rest_ye", st[2], st[3], style="tension", bpm=150, minor=True)
    m.cue("deck_the_halls", st[3], st[4], style="sneaky", bpm=160)
    m.cue("joy_to_the_world", st[4], st[5], style="triumph", bpm=130)
    m.cue("deck_the_halls", st[5], end, style="musicbox", bpm=120)
    m.sting(st[1] + 1.0, "ding")                 # SOLD IT
    m.sfx("scratch", st[1] + 1.3, 0.6)
    m.sfx("boom", st[2] + 1.8, 1.0)              # tree crash
    m.sfx("whoosh", st[3] + 0.95, 0.8)           # yeet
    m.sfx("thud", st[3] + 1.6, 0.6)
    m.sting(st[4] + 1.7, "fanfare", 0.8)         # NEW BUTLER
    m.sting(st[5] + 0.1, "sad", 0.8)
    m.sting(st[5] + 1.5, "question")
    for t in st[1:]:
        m.sfx("whoosh", t - 0.12, 0.35)
    m.save(path, fade=0.15)


if __name__ == "__main__":
    run("ep37", scenes, score, check="--check" in sys.argv)
