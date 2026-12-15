import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music

# Part 44: Kenji goes caroling. FORMAT: Infomercial (3 AM live TV ad, VHS bug, phone-number strip, flashing price).
# Hook: Kenji mid-belt into a candy-cane mic, music notes flying, Mochi's ears flat: "IS YOUR CHRISTMAS TOO QUIET?"
# CAROLS-TO-GO: Kenji sings at YOUR door, $49.99 now $4.99 (per note). Live demo at Mom's door: "JIIIINGLE-" *SLAM*,
# roof snow drops on him, DOORS SLAMMED: 1. BUT WAIT, THERE'S MORE: a backup singer (the pigeon, "coo.").
# Fine print: Kenji knows 1 song. Half of it. First caller: Gerald, "$100..." "...for just the PIGEON."
# Order board: PIGEON 9,999 / KENJI 0; the pigeon's sold-out Christmas tour, manager Mochi (tie, 20%),
# Kenji carries the mic stand (roadie). Loop: back to the frame-1 studio shot, Kenji belts again; comment prompt.
# Ending: the pigeon wins. Sets: purple TV studio (rotating starburst), snowy night street at Mom's door,
# the pigeon's concert stage (spotlight, red curtain).

FLOOR_Y = 1560
GOLD = (255, 205, 70)
RED = (230, 50, 60)
YELLOW = (255, 225, 40)
CYAN = (90, 230, 255)
PINK = (255, 90, 170)
COMIC = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"


# ---------------------------------------------------------------- sets
def studio(cv, t):
    sky(cv, (90, 40, 150), (40, 20, 90), 0, H)
    cx, cy = 540, 760
    for i in range(16):                                   # rotating starburst
        a0 = (i / 16) * 2 * math.pi + t * 0.35
        a1 = a0 + math.pi / 16
        cv.drawPath(poly([(cx, cy), (cx + 2000 * math.cos(a0), cy + 2000 * math.sin(a0)),
                          (cx + 2000 * math.cos(a1), cy + 2000 * math.sin(a1))]), fillp((150, 70, 210), 110))
    string_lights(cv, t, [(-50, 230), (540, 320), (W + 50, 230)], sag=30, n_per=11, seed=3)
    xmas_tree(cv, t, 960, FLOOR_Y - 10, 0.8)
    # glossy stage floor
    ground(cv, FLOOR_Y, (60, 40, 110), (25, 15, 60))
    for i in range(7):
        cv.drawPath(poly([(i * 180 - 40, FLOOR_Y), (i * 300 - 400, H + 100)], close=False), strokep((90, 70, 160), 4))
    cv.drawRect(skia.Rect(-600, FLOOR_Y - 14, W + 600, FLOOR_Y + 6), fillp(GOLD))
    for x in (160, 920):                                  # spotlights sweeping
        a = math.sin(t * 1.3 + x) * 0.25
        p = poly([(x, -50), (x + 60, -50), (x + 30 + 900 * math.sin(a) + 260, FLOOR_Y),
                  (x + 30 + 900 * math.sin(a) - 260, FLOOR_Y)])
        cv.drawPath(p, fillp((255, 250, 200), 34))


STUDIO = [(1.0, studio)]


def street(cv, t):
    sky(cv, (20, 30, 75), (70, 70, 140), 0, H)
    stars(cv, t, 60, 3, 900)
    moon(cv, 180, 260, 60)
    skyline(cv, t, 1250, col=(35, 40, 85), lit=(255, 220, 130))
    house(cv, t, x0=360, y0=1500, w=680, h=760)
    lamp_post(cv, t, 130, 1520, 820)
    ground(cv, 1500, (235, 240, 255), (190, 200, 235))
    snow_piles(cv, 1520, seed=6)


STREET = [(1.0, street)]


def concert(cv, t):
    sky(cv, (30, 10, 30), (10, 5, 20), 0, H)
    for i in range(0, W + 200, 70):                       # red curtain folds
        sway = 8 * math.sin(t * 1.5 + i * 0.05)
        cv.drawRect(skia.Rect(i + sway, 0, i + 40 + sway, 1250), fillp((170, 20, 40)))
        cv.drawRect(skia.Rect(i + 40 + sway, 0, i + 70 + sway, 1250), fillp((130, 10, 30)))
    string_lights(cv, t, [(-50, 180), (540, 260), (W + 50, 180)], sag=30, n_per=11, seed=9)
    ground(cv, 1250, (120, 70, 40), (70, 40, 25))
    cv.drawRect(skia.Rect(-600, 1240, W + 600, 1262), fillp(GOLD))
    # spotlight on center stage
    p = poly([(500, -50), (580, -50), (800, 1500), (280, 1500)])
    cv.drawPath(p, fillp((255, 250, 210), 60))
    cv.drawOval(skia.Rect(260, 1420, 820, 1560), fillp((255, 250, 210), 70))
    # crowd silhouettes (bobbing)
    for i in range(12):
        x = -40 + i * 100
        y = 1820 + 18 * math.sin(t * 6 + i * 1.7)
        cv.drawCircle(x, y - 120, 55, fillp((15, 10, 25)))
        cv.drawOval(skia.Rect(x - 80, y - 70, x + 80, y + 200), fillp((15, 10, 25)))
    Snow(70, seed=21)(cv, t)                              # stage snow


CONCERT = [(1.0, concert)]


# ---------------------------------------------------------------- props
def candy_mic(cv, hr, hl, t):
    x, y = hr
    for i in range(5):                                    # candy-cane stick
        c = RED if i % 2 == 0 else WHITE
        draw(cv, rrect(x - 12, y - 20 + i * 24, x + 12, y + 4 + i * 24, 4), c, w=4)
    draw(cv, ell(x, y - 50, 36, 40), (200, 200, 215), w=6)
    for k in range(3):
        cv.drawPath(poly([(x - 28, y - 62 + k * 14), (x + 28, y - 62 + k * 14)], close=False), strokep((120, 120, 140), 3))


def phone_in_hand(cv, hr, hl, t):
    x, y = hr
    glow(cv, x - 10, y - 130, 160, (140, 200, 255), 100)
    draw(cv, rrect(x - 55, y - 250, x + 45, y - 20, 18), (30, 30, 40), w=6)
    cv.drawPath(rrect(x - 45, y - 235, x + 35, y - 40, 10), fillp((160, 215, 255)))


def mic_stand(cv, hr, hl, t):
    x, y = hr
    cv.drawPath(poly([(x - 120, y + 120), (x + 60, y - 380)], close=False), strokep((60, 60, 70), 14))
    draw(cv, ell(x + 70, y - 410, 30, 34), (200, 200, 215), w=5)


def note(color, seed=0):
    def f(cv, t):
        wig = 8 * math.sin(t * 9 + seed)
        draw(cv, ell(0, wig, 34, 26), color, w=5)
        cv.drawPath(poly([(28, wig), (28, wig - 120)], close=False), strokep(INK, 9))
        draw(cv, poly([(28, wig - 120), (80, wig - 95), (80, wig - 70), (28, wig - 92)]), color, w=5)
    return f


def fly_notes(t0, x0, y0, n=4, dur=1.6):
    out = []
    cols = [GOLD, CYAN, PINK, (120, 255, 140)]
    for i in range(n):
        p = Prop(note(cols[i % 4], i), x=x0, y=y0, s=0.9)
        p.z = 6
        st = t0 + i * 0.35
        p.at(0.0, hide=st)
        dx = [-260, 220, -120, 300][i % 4]
        p.x.k = [(st, x0), (st + dur, x0 + dx)]
        p.y.k = [(st, y0), (st + dur, y0 - 700)]
        p.rot.k = [(st, 0), (st + dur, (-1) ** i * 40)]
        out.append(p)
    return out


def product_box(cv, t):
    """CAROLS-TO-GO box on a pedestal."""
    draw(cv, rrect(-130, -170, 130, 0, 10), (240, 240, 245), w=7)                 # pedestal
    glow(cv, 0, -330, 220, GOLD, 90 + int(40 * math.sin(t * 6)))
    draw(cv, rrect(-170, -500, 170, -170, 14), RED, w=8)
    draw(cv, rrect(-170, -360, 170, -300, 0), (40, 140, 70), w=0)                 # ribbon
    draw(cv, rrect(-30, -500, 30, -170, 0), (40, 140, 70), w=0)
    text(cv, "CAROLS", 0, -400, 64, WHITE, stroke=8)
    text(cv, "TO-GO", 0, -220, 64, GOLD, stroke=8)


def door_panel(open_t, close_t):
    """A door that swings open (narrows) at open_t and slams at close_t. Origin = bottom-left hinge."""
    def f(cv, t):
        if open_t <= t < close_t:
            k = smooth(min(1, (t - open_t) / 0.2))
        elif t >= close_t:
            k = 1 - smooth(min(1, (t - close_t) / 0.08))
        else:
            k = 0
        w = 190 * (1 - 0.85 * k)
        draw(cv, rrect(0, -420, w, 0, 6), (120, 70, 50), w=7)
        if k < 0.5:
            cv.drawCircle(w - 30, -210, 9, fillp((255, 215, 60)))
            wreath(cv, w / 2, -330, 46)
    return f


def doorway(cv, t):
    draw(cv, rrect(0, -420, 190, 0, 6), (255, 210, 130), w=7)                     # warm lit hall behind the door
    glow(cv, 95, -200, 160, (255, 210, 130), 90)


def snow_clump(cv, t):
    draw(cv, blob([(-110, 0), (-120, -60), (-40, -110), (60, -100), (120, -50), (100, 0)]), (250, 252, 255), w=6)


def scarf_tiny(cv, t):
    draw(cv, rrect(-60, -20, 60, 20, 12), RED, w=5)
    draw(cv, rrect(20, 0, 50, 80, 8), RED, w=5)


def order_board(cv, t):
    draw(cv, rrect(-330, -330, 330, 0, 16), (20, 20, 28), w=9)
    for row, (name, n, col) in enumerate([("PIGEON", min(9999, int(max(0, t - 0.2) * 9000)), (90, 255, 120)),
                                           ("KENJI", 0, (255, 70, 70))]):
        y = -230 + row * 140
        text(cv, name, -170, y + 30, 64, WHITE, stroke=0)
        text(cv, f"{n:,}", 170, y + 30, 72, col, stroke=0)
        glow(cv, 170, y, 90, col, 50)


# ---------------------------------------------------------------- TV overlays (screen space, inside the safe area)
def tv(price=False, live=True):
    def f(cv, t):
        for y in range(0, H, 6):                          # scanlines
            cv.drawRect(skia.Rect(0, y, W, y + 2), fillp((0, 0, 0), 38))
        if live:
            draw(cv, rrect(40, 60, 230, 140, 12), RED, w=5)
            text(cv, "LIVE", 135, 125, 56, WHITE, stroke=0)
            text(cv, "3:00 AM", 380, 125, 50, WHITE, stroke=6)
        draw(cv, rrect(40, 170, 760, 250, 10), (20, 20, 40), w=5)
        on = int(t * 3) % 2 == 0
        text(cv, "CALL 1-800-CAROLS", 400, 232, 58, YELLOW if on else WHITE, stroke=0)
    return f


GRADE = (40, 0, 60, 18)
CAM0 = (540, 1150, 1.15)


# ---------------------------------------------------------------- scenes
def scene0():
    k = Human(KENJI, x=360, y=1750, s=0.62)
    k.at(0.0, pose="point", expr="shout", talk=2.6)
    k.prop.set(0.0, candy_mic)
    m = Cat(x=760, y=1730, s=0.44, hat="santa", flip=True)
    m.at(0.0, expr="shock", look=(-0.6, -0.2)).at(1.2, expr="stare")
    notes = fly_notes(-0.6, 560, 1250, 4, 1.5)
    return Scene(2.7, bg=STUDIO, actors=[k, m] + notes, cam=Cam(CAM0, (540, 1170, 1.22), shake=(0.0, 0.5, 10)),
                 fg=[tv()], grade=GRADE,
                 items=[dict(XS("IS YOUR CHRISTMAS TOO QUIET?", WHITE, 92, 0.0, (465, 400), ang=-3, wob=2, maxw=820),
                             pop=False),
                        CS(["(he sings at your door.)"], 1.1, 640, 46, bg=YELLOW)])


def scene1():
    k = Human(KENJI, x=280, y=1700, s=0.6, seed=1.0)
    k.at(0.0, pose="present", expr="smug", talk=1.2).at(1.4, pose="cheer", expr="joy")
    box = Prop(product_box, x=740, y=1600, s=0.85)
    box.y.k = [(0.0, 2300), (0.35, 1600)]
    return Scene(2.7, bg=STUDIO, actors=[k, box], cam=Cam((540, 1080, 1.05), (560, 1100, 1.12)),
                 fg=[tv()], grade=GRADE,
                 items=[dict(XS("$49.99", WHITE, 90, 0.2, (300, 380), ang=-4, wob=0), until=0.9),
                        XS("$4.99", YELLOW, 130, 0.9, (330, 390), ang=-6, wob=5),
                        dict(XS("NOW", RED, 70, 0.9, (700, 380), ang=8, wob=3)),
                        CS(["(per NOTE.)"], 1.6, 560, 48, bg=WHITE)])


def scene2():
    door_x = 360 + 680 * 0.28
    mom = Human(MOM, x=door_x + 95, y=1500, s=0.5, seed=2.0)
    mom.at(0.0, hide=1.0).at(1.0, pose="hips", expr="angry")
    mom.at(1.75, hide=5)
    dw = Prop(doorway, x=door_x, y=1500)
    dp = Prop(door_panel(1.0, 1.75), x=door_x, y=1500)
    dp.z = 2
    k = Human(KENJI, x=820, y=1640, s=0.62, flip=True, seed=2.3)
    k.z = 3
    k.at(0.0, pose="point", expr="shout", talk=1.6).at(1.8, pose="cold", expr="sad")
    k.prop.set(0.0, candy_mic)
    k.prop.set(1.8, None)
    sc = Prop(snow_clump, x=820, y=600, s=1.2)
    sc.z = 4
    sc.at(0.0, hide=1.85)
    sc.y.k = [(1.85, 700), (2.1, 1170)]
    return Scene(2.9, bg=STREET, actors=[dw, mom, dp, k, sc],
                 fg=[Snow(90, seed=3, near=True)],
                 cam=Cam((620, 1150, 1.0), (640, 1180, 1.08), shake=(1.75, 2.0, 16)),
                 items=[dict(BS(["JIIIIIINGLE", "BELLLLLS—"], 0.1, (420, 370), 50, tail="right"), until=1.75),
                        dict(XS("*SLAM*", WHITE, 110, 1.75, (420, 460), ang=-8), until=2.3),
                        CS(["DOORS SLAMMED: 1"], 2.1, 600, 50, bg=YELLOW)])


def scene3():
    k = Human(KENJI, x=330, y=1720, s=0.6, seed=3.0)
    k.at(0.0, pose="cheer", expr="joy", talk=0.9).at(1.3, pose="present", expr="smug")
    p = Pigeon(x=1200, y=900, s=1.0, band=False, seed=3.0)
    p.x.k = [(0.0, 1250), (0.9, 760)]
    p.y.k = [(0.0, 700), (0.9, 1720)]
    p.flap.append((0.0, 1.0))
    p.at(1.4, talk=0.6)
    scarf = Prop(scarf_tiny, x=1250, y=700, s=1.0)
    scarf.x.k = [(0.0, 1305), (0.9, 815)]
    scarf.y.k = [(0.0, 540), (0.9, 1560)]
    scarf.z = 5
    return Scene(2.8, bg=STUDIO, actors=[k, p, scarf], cam=Cam((540, 1100, 1.05), (560, 1150, 1.15)),
                 fg=[tv()], grade=GRADE,
                 items=[XS("BUT WAIT, THERE'S MORE!", YELLOW, 92, 0.0, (465, 380), ang=-4, wob=3, maxw=820),
                        dict(CS(["a BACKUP SINGER!"], 0.6, 560, 48, bg=WHITE), until=1.4),
                        BS(["coo."], 1.4, (640, 640), 60, tail="right")])


def scene4():
    k = Human(KENJI, x=450, y=1900, s=1.0, seed=4.0)
    k.at(0.0, pose="hips", expr="smug", talk=0.8).at(1.0, pose="shrug", expr="smile")
    return Scene(2.6, bg=STUDIO, actors=[k], cam=Cam((520, 1000, 1.0), (520, 1000, 1.05)),
                 fg=[tv()], grade=GRADE,
                 items=[BS(["100% real", "singing!"], 0.0, (560, 380), 48, tail="left"),
                        CS(["*fine print: Kenji knows 1 song.", "*half of it.", "*refunds: lol."], 0.9, 640, 38,
                           bg=WHITE)])


def scene5():
    k = Human(KENJI, x=300, y=1720, s=0.6, seed=5.0)
    k.at(0.0, pose="phone", expr="joy", talk=0.6).at(1.4, pose="panic", expr="shock")
    k.prop.set(0.0, phone_in_hand)
    k.prop.set(1.4, None)
    g = Human(GERALD, x=780, y=1720, s=0.56, flip=True, seed=5.5)
    g.at(0.0, pose="phone", expr="smug", talk=1.8)
    g.prop.set(0.0, phone_in_hand)
    return Scene(2.9, bg=STUDIO, actors=[k, g], cam=Cam((540, 1120, 1.08), (540, 1140, 1.14)),
                 fg=[tv()], grade=GRADE,
                 items=[dict(CS(["FIRST CALLER: GERALD (ex-mayor)"], 0.0, 340, 42, bg=YELLOW), until=1.4),
                        dict(BS(["I'll pay $100..."], 0.3, (560, 520), 50, tail="right"), until=1.4),
                        XS("\"...for just the PIGEON.\"", WHITE, 84, 1.4, (465, 420), ang=-3, wob=2, maxw=820)])


def scene6():
    p = Pigeon(x=540, y=1440, s=1.15, seed=6.0)
    p.at(0.0, talk=2.8)
    p.flap.append((1.6, 2.1))
    scarf = Prop(scarf_tiny, x=603, y=1255, s=1.3)
    scarf.z = 5
    m = Cat(x=840, y=1440, s=0.34, hat="santa", acc=("tie", "glasses"), flip=True, seed=6.3)
    m.at(0.0, expr="smug")
    k = Human(KENJI, x=170, y=1460, s=0.5, seed=6.6)
    k.at(0.0, pose="hold", expr="sad", walk=2.8)
    k.x.k = [(0.0, 220), (2.8, 300)]
    k.prop.set(0.0, mic_stand)
    board = Prop(order_board, x=465, y=1000, s=0.9)
    return Scene(2.9, bg=CONCERT, actors=[board, k, p, scarf, m],
                 cam=Cam((540, 1050, 1.0), (540, 1080, 1.06)),
                 items=[XS("THE PIGEON: SOLD OUT.", GOLD, 92, 0.6, (465, 330), ang=-3, wob=2, maxw=820),
                        CS(["manager: the cat (20%)", "roadie: Kenji"], 1.4, 480, 40, bg=WHITE)])


def scene7():
    k = Human(KENJI, x=360, y=1750, s=0.62, seed=7.0)
    k.at(0.0, pose="cheer", expr="sad", talk=0.8).at(1.0, pose="point", expr="shout", talk=1.8)
    k.prop.set(1.0, candy_mic)
    m = Cat(x=760, y=1730, s=0.44, hat="santa", flip=True, seed=7.2)
    m.at(0.0, expr="stare", look=(-0.6, -0.2)).at(1.0, expr="shock")
    notes = fly_notes(1.4, 560, 1250, 3, 1.5)
    return Scene(3.0, bg=STUDIO, actors=[k, m] + notes, cam=Cam((540, 1170, 1.2), CAM0),
                 fg=[tv()], grade=GRADE,
                 items=[dict(XS("He's still taking calls.", WHITE, 80, 0.0, (465, 400), ang=-3, wob=2, maxw=820),
                             until=1.0),
                        XS("WOULD YOU OPEN THE DOOR?", YELLOW, 88, 1.0, (465, 400), ang=-3, wob=2, maxw=820),
                        CS(["comment YES or NO."], 1.3, 640, 46, bg=WHITE)])


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6(), scene7()]


# ---------------------------------------------------------------- score (public-domain carols)
def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("jingle_bells", 0.0, st[2], style="triumph", bpm=168)
    m.cue("jingle_bells", st[2], st[2] + 1.75, style="jolly", bpm=120, transpose=1)
    m.cue("god_rest_ye", st[2] + 1.75, st[3], style="tension", bpm=150, minor=True)
    m.cue("deck_the_halls", st[3], st[5], style="jolly", bpm=176)
    m.cue("carol_of_the_bells", st[5], st[6], style="sneaky", bpm=170)
    m.cue("joy_to_the_world", st[6], st[7], style="triumph", bpm=140)
    m.cue("jingle_bells", st[7], end, style="triumph", bpm=168)
    for i in range(4):
        m.sfx("pop", 0.0 + i * 0.35, 0.5)
    m.sting(1.1, "question", 0.5)
    m.sting(st[1] + 0.9, "ding", 0.7)
    m.sting(st[1] + 1.6, "ding", 0.5)
    m.sfx("slam", st[2] + 1.75, 1.0)
    m.sfx("thud", st[2] + 2.1, 0.7)
    m.sting(st[2] + 2.1, "sad", 0.6)
    m.sfx("whoosh", st[3] + 0.2, 0.6)
    m.sting(st[3] + 0.0, "fanfare", 0.7)
    m.sting(st[4] + 0.9, "question", 0.5)
    m.sfx("scratch", st[5] + 1.4, 0.7)
    m.sting(st[6] + 0.6, "fanfare", 0.8)
    m.bed("crowd", st[6], st[7], 0.6)
    for i in range(3):
        m.sfx("pop", st[7] + 1.4 + i * 0.35, 0.5)
    for t in st[1:]:
        m.sfx("whoosh", t - 0.12, 0.3)
    m.save(path, fade=0.1)


if __name__ == "__main__":
    run("ep44", scenes, score, check="--check" in sys.argv)
