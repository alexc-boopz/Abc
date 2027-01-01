import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import pow_, meow, rays, YELLOW, RED
from ep89 import coo, sparkle
import ep115  # registers "mountain_king" (Grieg, 1875), "march" and "can_can" (Offenbach, 1858)
import ep118  # registers "turkish" (Mozart, 1783)
import ep122  # registers "weasel" (Pop! Goes the Weasel, 1850s) and "elise"

# Part 131: ONE BATHROOM. TWO MEN. FORMAT: You decide. Pays off Part 130's tease, option A ("Kenji and Gerald are
# roommates now, one bathroom"). Hook: Kenji and Gerald mid-sprint at 7:00 AM from both ends of a lilac hallway;
# they collide at the door. The door says OCCUPIED: "5 MORE MINUTES." Who's in there? Mochi, on the toilet, in
# reading glasses, reading CAT NEWS (he has a litter box). He flushes. Again. And again (14 times; a $412 water bill
# flies in). Stand-off in the hall with toothbrushes drawn like swords. Ending: cliffhanger vote, who goes in next,
# A) Kenji or B) Gerald? Loop: the frame-1 hallway framing, both mid-sprint again.

D = [3.0, 3.2, 3.4, 3.4, 3.0, 3.8]
FLY = 1700
LILAC, LIL2, PLUM, CREAM, TEAL, MINT = (200, 170, 230), (178, 146, 214), (110, 60, 120), (248, 236, 214), (40, 150, 150), (170, 235, 215)
RUNNER = (210, 70, 80)
DX0, DX1, DY0 = 380, 700, 760        # bathroom door in the hall
BLUE = (70, 130, 220)


# ---------------------------------------------------------------- sets
def hallway(cv, t):
    """Gerald's lilac hallway: wavy wallpaper stripes, a white bathroom door with a WC plaque and an OCCUPIED
    slider, a wall clock at 7:00, two framed tiny pictures, a red runner carpet."""
    sky(cv, LILAC, shade(LILAC, .86), 0, FLY - 100)
    for i in range(-1, 14):
        x = i * 90
        pts = [(x + 14 * math.sin(j * .7), j * 60) for j in range(0, 28)]
        cv.drawPath(poly(pts, close=False), strokep(LIL2, 18))
    # picture rail + wainscot
    cv.drawRect(skia.Rect(-400, 1290, W + 400, FLY - 100), fillp(PLUM))
    cv.drawRect(skia.Rect(-400, 1280, W + 400, 1296), fillp(CREAM))
    for i in range(-2, 8):
        cv.drawPath(rrect(i * 200 + 20, 1330, i * 200 + 170, FLY - 140, 8), strokep(shade(PLUM, 1.25), 6))
    # door frame + door (the door itself is a Prop so it can open)
    cv.drawRect(skia.Rect(DX0 - 30, DY0 - 30, DX1 + 30, FLY - 96), fillp(CREAM))
    cv.drawPath(rrect(DX0 - 30, DY0 - 30, DX1 + 30, FLY - 96, 4), strokep(INK, 5))
    cv.drawRect(skia.Rect(DX0, DY0, DX1, FLY - 100), fillp((40, 45, 60)))
    # wall clock 7:00
    cx, cy = 180, 1040
    draw(cv, ell(cx, cy, 92, 92), (250, 250, 245), w=7)
    cv.drawPath(ell(cx, cy, 80, 80), strokep(TEAL, 6))
    for k in range(12):
        a = k * math.pi / 6
        cv.drawCircle(cx + 66 * math.cos(a), cy + 66 * math.sin(a), 6, fillp(INK))
    cv.drawPath(poly([(cx, cy), (cx, cy - 62)], close=False), strokep(INK, 8))
    cv.drawPath(poly([(cx, cy), (cx - 38, cy + 22)], close=False), strokep(INK, 11))
    sec = t * 6
    cv.drawPath(poly([(cx, cy), (cx + 60 * math.sin(sec), cy - 60 * math.cos(sec))], close=False), strokep(RED, 4))
    # framed pictures: a fish and a mustache
    draw(cv, rrect(820, 900, 980, 1070, 6), (230, 188, 80), w=6); draw(cv, rrect(836, 916, 964, 1054, 3), (150, 210, 240), w=3)
    draw(cv, blob([(860, 985), (900, 960), (935, 985), (900, 1010)]), (255, 150, 80), w=4)
    draw(cv, poly([(935, 985), (955, 965), (955, 1005)]), (255, 150, 80), w=4)
    # floor + runner
    ground(cv, FLY - 100, (150, 105, 80), (110, 75, 60))
    draw(cv, poly([(-200, FLY + 60), (W + 200, FLY + 60), (W + 200, FLY + 240), (-200, FLY + 240)]), RUNNER, w=6)
    for i in range(-2, 16):
        cv.drawPath(poly([(i * 90, FLY + 80), (i * 90 + 40, FLY + 150), (i * 90, FLY + 220)], close=False), strokep((245, 200, 90), 6))


def bath_door(t_open=99, occ=True):
    """White bathroom door with a WC plaque and an OCCUPIED/VACANT slider; swings open at t_open."""
    def f(cv, t):
        k = smooth(min(1, max(0, (t - t_open) / .35)))
        w = (DX1 - DX0) * (1 - k) + 50 * k
        h = FLY - 100 - DY0
        draw(cv, poly([(0, 0), (w, 24 * k), (w, h - 24 * k), (0, h)]), (252, 250, 246), w=7)
        if k < .4:
            for r in (rrect(40, 50, w - 40, 380, 8), rrect(40, 450, w - 40, h - 60, 8)):
                cv.drawPath(r, strokep(shade(CREAM, .85), 6))
            draw(cv, rrect(w / 2 - 70, 150, w / 2 + 70, 250, 14), TEAL, w=5)
            text(cv, "WC", w / 2, 228, 74, WHITE)
            lab, col = ("OCCUPIED", RED) if occ else ("VACANT", (60, 180, 90))
            draw(cv, rrect(w / 2 - 120, 300, w / 2 + 120, 350, 10), col, w=4)
            text(cv, lab, w / 2, 341, 40, WHITE)
            cv.drawCircle(w - 46, 500, 20, fillp((230, 188, 80))); cv.drawPath(ell(w - 46, 500, 20, 20), strokep(INK, 4))
    return Prop(f, DX0, DY0, 1.0, z=1)


def bathroom(cv, t):
    """Mint-and-white checker tiles, a sunny frosted window, a round mirror, a towel ring and a plant."""
    sky(cv, MINT, shade(MINT, .9), 0, FLY - 60)
    for j in range(0, 30):
        for i in range(-4, 16):
            if (i + j) % 2 == 0:
                cv.drawRect(skia.Rect(i * 90, 1050 + j * 90, i * 90 + 90, 1050 + j * 90 + 90), fillp(WHITE, 200))
    cv.drawRect(skia.Rect(-400, 1040, W + 400, 1056), fillp(TEAL))
    # frosted window with sun
    draw(cv, rrect(120, 380, 440, 760, 12), (255, 246, 200), w=8)
    glow(cv, 280, 520, 150, (255, 230, 140), a=160)
    cv.drawPath(poly([(280, 380), (280, 760)], close=False), strokep(WHITE, 12))
    cv.drawPath(poly([(120, 570), (440, 570)], close=False), strokep(WHITE, 12))
    # round mirror
    draw(cv, ell(850, 560, 130, 150), (200, 230, 240), w=9)
    cv.drawPath(poly([(790, 480), (860, 420)], close=False), strokep(WHITE, 14, a=170))
    # towel ring + towel
    cv.drawPath(ell(160, 930, 40, 40), strokep((230, 188, 80), 8))
    draw(cv, blob([(110, 960), (210, 960), (230, 1130), (90, 1130)]), (255, 150, 180), w=6)
    ground(cv, FLY - 60, (235, 235, 240), (200, 200, 215))
    for i in range(-4, 16):
        cv.drawPath(poly([(i * 110, FLY - 60), (i * 110 - 60, H + 200)], close=False), strokep((205, 205, 220), 4))


def toilet(cv, t):
    """White toilet, origin at the floor; seat top at about -330."""
    draw(cv, rrect(40, -660, 270, -360, 20), WHITE, w=7)                      # tank
    draw(cv, rrect(20, -690, 290, -640, 14), WHITE, w=6)                      # tank lid
    draw(cv, blob([(-40, -340), (-10, -160), (120, -40), (190, -40), (230, -180), (260, -340)]), WHITE, w=7)   # bowl
    draw(cv, rrect(60, -50, 200, 0, 10), WHITE, w=6)
    draw(cv, ell(110, -340, 180, 36), (240, 240, 250), w=7)                   # seat


def handle(t0s):
    """Flush handle on the tank: pushes down at every t in t0s."""
    def f(cv, t):
        push = any(0 <= t - a < .25 for a in t0s)
        a = 28 if push else 0
        cv.save(); cv.translate(70, -600); cv.rotate(a)
        cv.drawPath(poly([(0, 0), (-80, 0)], close=False), strokep(INK, 20)); cv.drawPath(poly([(0, 0), (-80, 0)], close=False), strokep((200, 200, 210), 12))
        cv.restore()
    return f


def swirl(t0s, x, y):
    """Blue water swirl + drops rising after each flush."""
    def f(cv, t):
        for a in t0s:
            u = (t - a) / .7
            if 0 <= u < 1:
                for k in range(6):
                    ang = k * 1.05 + u * 9
                    r = 110 * (1 - u) + 20
                    cv.drawCircle(x + r * math.cos(ang), y - 20 + .3 * r * math.sin(ang) - 200 * u * (k % 2), 16 * (1 - u) + 4, fillp(BLUE, 220))
    return Prop(f, 0, 0, z=9)


def newspaper(cv, t):
    """CAT NEWS held up at paw height (origin at its bottom centre)."""
    wob = 3 * math.sin(t * 2)
    cv.save(); cv.rotate(wob)
    draw(cv, rrect(-190, -250, 190, 0, 6), (245, 242, 230), w=6)
    text(cv, "CAT NEWS", 0, -180, 62, INK)
    cv.drawPath(poly([(-160, -160), (160, -160)], close=False), strokep(INK, 4))
    for k in range(4):
        cv.drawPath(poly([(-160, -125 + k * 30), (20, -125 + k * 30)], close=False), strokep((150, 150, 150), 8))
    draw(cv, rrect(40, -140, 160, -40, 4), (255, 190, 110), w=3)
    draw(cv, blob([(60, -90), (100, -115), (140, -90), (100, -65)]), (120, 160, 220), w=3)
    cv.restore()


def bill(t0, a, b):
    """A $412 WATER BILL fluttering in from the left."""
    def f(cv, t):
        u = min(1, max(0, (t - t0) / .5))
        if t < t0: return
        x = a[0] + (b[0] - a[0]) * smooth(u); y = a[1] + (b[1] - a[1]) * smooth(u) + 20 * math.sin(t * 6)
        cv.save(); cv.translate(x, y); cv.rotate(-10 + 14 * math.sin(t * 4) + (1 - u) * 180)
        draw(cv, rrect(-150, -190, 150, 190, 8), WHITE, w=6)
        text(cv, "WATER", 0, -110, 56, BLUE); text(cv, "BILL", 0, -50, 56, BLUE)
        text(cv, "$412", 0, 80, 100, RED)
        cv.drawPath(poly([(-110, 120), (110, 120)], close=False), strokep(INK, 4))
        cv.restore()
    return Prop(f, 0, 0, z=10)


def brush_hand(cv, hr, hl, t):
    """A toothbrush held up like a sword."""
    x, y = hr
    cv.save(); cv.translate(x, y); cv.rotate(-20 + 6 * math.sin(t * 5))
    cv.drawPath(poly([(0, 20), (0, -230)], close=False), strokep(INK, 22)); cv.drawPath(poly([(0, 20), (0, -230)], close=False), strokep((90, 200, 240), 14))
    draw(cv, rrect(-14, -300, 18, -225, 6), WHITE, w=5)
    for k in range(4): cv.drawPath(poly([(-12, -290 + k * 18), (16, -290 + k * 18)], close=False), strokep((120, 220, 255), 4))
    cv.restore()


def towel_hand(cv, hr, hl, t):
    """A towel over the arm (Gerald's)."""
    x, y = hr
    draw(cv, blob([(x - 30, y - 20), (x + 40, y - 30), (x + 50, y + 140), (x - 20, y + 150)]), (120, 200, 255), w=5)


def spark_eyes(t0, x0, x1, y):
    """An electric zap line between two stares."""
    def f(cv, t):
        if t < t0: return
        pts = []
        for i in range(11):
            u = i / 10
            pts.append((x0 + (x1 - x0) * u, y + (0 if i in (0, 10) else 40 * math.sin(i * 2.3 + t * 40))))
        cv.drawPath(poly(pts, close=False), strokep(YELLOW, 14)); cv.drawPath(poly(pts, close=False), strokep(WHITE, 5))
    return Prop(f, 0, 0, z=9)


CAM0 = Cam((540, 1330, 1.0), (545, 1340, 1.05))


# ---------------------------------------------------------------- scenes
def s0(loop=False):
    """Hook: Kenji and Gerald mid-sprint from both ends of the hall; they collide at the door. Loop: sprint again, vote."""
    door = bath_door(occ=True)
    k = Human(KENJI, 250, FLY + 150, .68, seed=.4); k.z = 5
    g = Human(GERALD, 880, FLY + 150, .68, flip=True, seed=.7); g.z = 5
    c = Cat(540, FLY + 250, .42, seed=.3); c.z = 7
    if not loop:
        T = 1.35
        k.x.k = [(0, 250), (T, 470), (T + .3, 330)]; g.x.k = [(0, 880), (T, 660), (T + .3, 800)]
        k.rot.k = [(0, 12), (T, 12), (T + .15, -14), (T + .5, -4)]; g.rot.k = [(0, -12), (T, -12), (T + .15, 14), (T + .5, 4)]
        k.at(-1, pose="panic", expr="shout", walk=T).at(T, pose="facepalm", expr="shock")
        g.at(-1, pose="panic", expr="intense", walk=T).at(T, pose="shrug", expr="shock")
        k.look.k = [(0, (1, 0))]; g.look.k = [(0, (-1, 0))]
        c.x.k = [(0, 1250), (9, 1250)]   # offstage in the hook
        items = [dict(big("ONE BATHROOM.", 0, 300, 180), pop=False), dict(big("TWO MEN.", 0, 480, 200, YELLOW), pop=False),
                 cap("(7:00 am. every day.)", T + .15, 660, 60, bg=WHITE)]
        return Scene(D[0], bg=[(.9, hallway)], actors=[door, k, g, c, pow_(T, 565, FLY - 500, .5)], vig=30, items=items,
                     cam=Cam((540, 1330, 1.0), (545, 1340, 1.05), shake=(T, T + .25, 12)))
    k.x.k = [(0, 220), (3.8, 360)]; g.x.k = [(0, 900), (3.8, 760)]
    k.rot.k = [(0, 12)]; g.rot.k = [(0, -12)]
    k.at(-1, pose="panic", expr="shout", walk=3.8); g.at(-1, pose="panic", expr="intense", walk=3.8)
    k.look.k = [(0, (1, 0))]; g.look.k = [(0, (-1, 0))]
    c.at(-1, expr="smug"); c.look.k = [(0, (0, -.4)), (1.5, (-.8, -.4)), (2.5, (.8, -.4))]
    items = [big("WHO GOES IN NEXT?", 0, 300, 150),
             CS(["A) KENJI   B) GERALD"], .5, 470, 74, bg=YELLOW),
             CS(["COMMENT A OR B"], 1.2, 610, 64, bg=WHITE)]
    return Scene(D[5], bg=[(.9, hallway)], actors=[door, k, g, c], vig=30, items=items, cam=CAM0)


def s1():
    """At the door, both pounding. The door talks: '5 MORE MINUTES.' WHO'S IN THERE??"""
    door = bath_door(occ=True)
    k = Human(KENJI, 280, FLY + 120, .7, seed=.4); k.z = 5
    g = Human(GERALD, 820, FLY + 120, .7, flip=True, seed=.7); g.z = 5
    k.at(-1, pose="point", expr="angry", talk=1.0).at(1.3, pose="beg", expr="worried").at(2.3, pose="shrug", expr="shock")
    g.at(-1, pose="point", expr="angry").at(1.3, pose="think", expr="worried").at(2.3, pose="shrug", expr="shock")
    k.rot.k = [(i * .12, 4 if i % 2 else -4) for i in range(10)] + [(1.3, 0)]
    g.rot.k = [(i * .12 + .06, -4 if i % 2 else 4) for i in range(10)] + [(1.3, 0)]
    k.look.k = [(0, (1, -.3)), (2.3, (1, 0))]; g.look.k = [(0, (-1, -.3)), (2.3, (-1, 0))]
    door.x.k = [(i * .1, DX0 + (5 if i % 2 else -5)) for i in range(12)] + [(1.3, DX0)]
    return Scene(D[1], bg=[(.9, hallway)], actors=[door, k, g], vig=30,
                 cam=Cam((540, 1300, 1.02), (540, 1280, 1.1)),
                 items=[big("BANG BANG BANG", 0, 300, 150, until=1.3),
                        dict(BS(["5 MORE MINUTES."], 1.3, (470, 470), 58, tail="left"), until=2.3),
                        big("WHO'S IN THERE??", 2.3, 300, 160, YELLOW)])


def s2():
    """The reveal: Mochi on the toilet in reading glasses, reading CAT NEWS."""
    wc = Prop(toilet, 560, FLY + 80, 1.15, z=2)
    c = Cat(640, FLY + 80 - 390, .85, flip=True, acc=("glasses",), seed=.3); c.z = 4
    c.at(-1, expr="stare").at(1.6, expr="smug"); c.look.k = [(0, (0, .5)), (1.6, (-.9, -.2))]
    np_ = Prop(newspaper, 630, FLY - 300, 1.1, z=6)
    np_.y.k = [(0, FLY - 300), (1.5, FLY - 300), (1.75, FLY - 190)]
    return Scene(D[2], bg=[(.9, bathroom)], actors=[wc, c, np_, sparkle(0, 650, FLY - 600, d=.8)], vig=30,
                 cam=Cam((560, 1320, 1.0), (580, 1300, 1.08)),
                 items=[dict(big("IT'S THE CAT.", 0, 300, 180)),
                        cap("(reading the news.)", .7, 480, 60, bg=WHITE, until=1.75),
                        cap("(he has a litter box.)", 1.75, 480, 60, bg=(255, 170, 200))])


def s3():
    """Close: Mochi flushes. Again. And again. 14 TIMES. A $412 water bill flies in."""
    fl = [.5, 1.1, 1.6, 2.0, 2.3, 2.55, 2.75, 2.95]
    wc = Prop(toilet, 460, FLY + 260, 1.55, z=2)
    hd = Prop(handle(fl), 460, FLY + 260, 1.55, z=3)
    c = Cat(700, FLY + 260 - 520, .8, flip=True, acc=("glasses",), seed=.3); c.z = 4
    c.at(-1, expr="stare").at(1.2, expr="happy").at(2.4, expr="smug")
    c.look.k = [(0, (-.9, -.2)), (1.0, (-.9, .6))]
    return Scene(D[3], bg=[(1.0, bathroom)], actors=[wc, hd, c, swirl(fl, 630, FLY - 260), bill(2.3, (-300, 1100), (250, 1150))],
                 vig=30, cam=Cam((540, 1350, 1.0), (540, 1370, 1.05)),
                 items=[big("FLUSH.", .5, 300, 190, until=1.1), big("FLUSH. FLUSH.", 1.1, 300, 170, YELLOW, until=2.0),
                        big("14 TIMES.", 2.0, 300, 200),
                        cap("(he just likes it.)", 2.0, 480, 60, bg=WHITE)])


def s4():
    """Stand-off in the hall, toothbrushes drawn like swords; a spark between their eyes. The door opens..."""
    door = bath_door(t_open=2.2, occ=False)
    k = Human(KENJI, 250, FLY + 120, .72, seed=.4); k.z = 5
    g = Human(GERALD, 850, FLY + 120, .72, flip=True, seed=.7); g.z = 5
    k.at(-1, pose="point", expr="intense", prop=brush_hand).at(2.2, pose="panic", expr="shock", prop=brush_hand)
    g.at(-1, pose="point", expr="intense", prop=brush_hand).at(2.2, pose="panic", expr="shock", prop=brush_hand)
    k.look.k = [(0, (1, 0)), (2.2, (.6, -.4))]; g.look.k = [(0, (-1, 0)), (2.2, (-.6, -.4))]
    c = Cat(540, FLY + 250, .45, seed=.3); c.z = 7
    c.hidden = [(-9, 2.35)]; c.y.k = [(0, FLY - 90), (2.35, FLY - 90), (3.0, FLY + 250)]; c.s.k = [(0, .3), (2.35, .3), (3.0, .45)]; c.at(2.35, walk=.65)
    c.at(-1, expr="smug"); c.look.k = [(0, (0, .3))]
    return Scene(D[4], bg=[(.9, hallway)], actors=[door, k, g, c, spark_eyes(.5, 420, 690, FLY - 540)], vig=30,
                 cam=Cam((540, 1300, 1.12), (540, 1320, 1.0), shake=(.5, .9, 6)),
                 items=[big("THE DOOR OPENS.", 0, 300, 160, until=2.2), cap("(only one gets in.)", .6, 480, 60, bg=WHITE, until=2.2),
                        big("VACANT.", 2.2, 300, 200, YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s0(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("can_can", 0, s[1], style="jolly", bpm=210)
    m.cue("mountain_king", s[1], s[2], style="tension", bpm=170, minor=True)
    m.cue("elise", s[2], s[3], style="musicbox", bpm=120)
    m.cue("weasel", s[3], s[4], style="sneaky", bpm=190)
    m.cue("mountain_king", s[4], s[5], style="tension", bpm=200, minor=True)
    m.cue("can_can", s[5], end, style="jolly", bpm=210)
    m.sfx("whoosh", .0, .3); m.sfx("boom", 1.35, .5); m.sting(1.5, "sad", .3)
    for i in range(9): m.sfx("thud", s[1] + i * .13, .35)
    m.sting(s[1] + 1.3, "question", .3); m.sting(s[1] + 2.3, "question", .35)
    m.sting(s[2] + .05, "chime", .4); meow(m, s[2] + 1.0, .3); m.sting(s[2] + 1.75, "ding", .35)
    for a in [.5, 1.1, 1.6, 2.0, 2.3, 2.55, 2.75, 2.95]: m.sfx("whoosh", s[3] + a, .3)
    m.sting(s[3] + 2.0, "fanfare", .3); m.sfx("scratch", s[3] + 2.3, .3)
    m.sfx("scratch", s[4] + .5, .3); m.sfx("slam", s[4] + 2.2, .4); m.sting(s[4] + 2.25, "chime", .35); meow(m, s[4] + 2.6, .35)
    m.sting(s[5] + .5, "question", .3); m.sting(s[5] + 1.2, "ding", .3)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep131", scenes, score, check="--check" in sys.argv)
