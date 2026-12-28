import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import pow_, meow, rays, YELLOW, RED
from ep89 import coo, sparkle
from ep84 import burst, slap, jig
from ep108 import card, paw

# Part 120: RANKING HOMES I CAN'T AFFORD. FORMAT: Tier list / ranking. Pays off Part 119's tease ("Kenji and Gerald
# go apartment hunting, the pigeon is the realtor"): homeless after Mom recycled the box, Kenji ranks the places the
# pigeon realtor shows him on a sidewalk tier board. PENTHOUSE ($9,000/mo) -> he puts it in S... he has $4 (and a moth);
# the cat's paw swipes it to F. STUDIO: it's a closet (the bed is a shelf, Gerald already lives in it). THE NEST
# (rent: 2 fries): Kenji puts it in F and the realtor pecks him (took it personally). Then Mochi sweeps every card off
# the board and slaps up his own: MOCHI'S HOUSE, S tier (he bought it. with tuna.). Loop: the frame-1 sidewalk, Kenji
# signs a lease: RENT: 1 BELLY RUB / HOUR. Ending: Mochi wins. Comment prompt: what tier is your home?

music.CAROLS["habanera"] = dict(meter=2, tonic=2, melody=music.mel(       # Bizet, Carmen: Habanera (1875)
    "D5:.75 C#5:.25 C5:.5 C5:.5 B4:.75 Bb4:.25 A4:.5 A4:.5 "
    "G4:.75 F4:.25 E4:.5 F4:.25 E4:.25 D4:1 R:1"),
    chords=music.chords("Dm:2 Dm:2 A7:2 Dm:2"))
music.CAROLS["walkup"] = dict(meter=4, tonic=0, melody=music.mel(         # original bouncy "open house" tune
    "C5:.5 E5:.5 G5:.5 E5:.5 F5:.5 D5:.5 B4:1 "
    "C5:.5 E5:.5 G5:.5 A5:.5 G5:.5 E5:.5 C5:1 "
    "A4:.5 C5:.5 F5:.5 E5:.5 D5:.5 B4:.5 G4:1 "
    "C5:.5 D5:.5 E5:.5 G5:.5 C6:1 R:1"),
    chords=music.chords("C:2 G7:2 C:2 C:2 F:2 G7:2 C:2 C:2"))

D = [3.0, 3.0, 2.9, 3.2, 3.1, 3.3, 3.6]
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
TEAL, PEACH, SAND, PLUM, GRASS = (60, 190, 200), (250, 170, 130), (215, 205, 190), (120, 60, 120), (120, 200, 90)
TIERS = [("S", (240, 60, 70)), ("A", (255, 150, 40)), ("B", (60, 170, 240)), ("F", (130, 130, 150))]
BX, BY, BS = 470, 1450, .82
WALK = 1640


def street(cv, t):
    """Sunny sidewalk: teal-to-peach sky, drifting clouds, a peach/cream skyline, a sand sidewalk, an OPEN HOUSE sign."""
    sky(cv, TEAL, (255, 225, 190), 0, WALK)
    clouds(cv, t, y=260, a=110, speed=18)
    skyline(cv, t, base=WALK - 120, seed=120, col=(250, 190, 160), lit=(255, 250, 235))
    skyline(cv, t, base=WALK, seed=121, col=PEACH, lit=(255, 240, 210))
    ground(cv, WALK, SAND, (170, 160, 150))
    for i in range(9):
        x = -100 + i * 160
        cv.drawPath(poly([(x, WALK), (x * 1.6 - 380, H + 200)], close=False), strokep((185, 175, 165), 5))
    cv.drawRect(skia.Rect(-600, WALK - 10, W + 600, WALK + 10), fillp((160, 150, 140)))
    # OPEN HOUSE sign on a post (right)
    cv.drawRect(skia.Rect(982, 1120, 996, WALK), fillp((120, 80, 50)))
    draw(cv, rrect(905, 1110, 1075, 1250, 10), PLUM, w=6)
    text(cv, "OPEN", 990, 1160, 48, WHITE); text(cv, "HOUSE", 990, 1220, 48, YELLOW)


def board(cv, t):
    """Whiteboard tier list on an easel."""
    for sx in (-1, 1):
        draw(cv, poly([(sx * 300, 380), (sx * 330, 560), (sx * 300, 560), (sx * 270, 380)]), (150, 100, 60), w=5)
    draw(cv, rrect(-440, -470, 440, 420, 16), (245, 248, 252), w=10)
    text(cv, "PLACES TO LIVE", 0, -420, 56, PLUM, path=CB)
    for i, (l, c) in enumerate(TIERS):
        y = -300 + i * 190
        draw(cv, rrect(-420, y - 85, -280, y + 85, 10), c, w=6); text(cv, l, -350, y + 2, 110, WHITE, stroke=8)
        cv.drawPath(poly([(-270, y + 92), (420, y + 92)], close=False), strokep((190, 195, 210), 4))


def slot(row, col=0):
    return BX + (-80 + col * 330) * BS, BY + (-300 + row * 190) * BS


def moth(cv, t):
    f = abs(math.sin(t * 22))
    for sd in (-1, 1):
        cv.save(); cv.scale(sd, 1)
        draw(cv, ell(40, -10 - 20 * f, 44, 28 + 14 * (1 - f)), (190, 180, 165), w=5)
        cv.restore()
    draw(cv, ell(0, 0, 14, 34), (120, 105, 90), w=5)
    for sd in (-1, 1): cv.drawPath(poly([(sd * 4, -30), (sd * 22, -60)], close=False), strokep(INK, 4))


def pockets(cv, hr, hl, t):
    for x, y in (hr, hl):
        draw(cv, poly([(x - 34, y - 6), (x + 34, y - 6), (x + 24, y + 50), (x - 24, y + 50)]), WHITE, w=5)


def coins(cv, t):
    text(cv, "$4", 0, 0, 120, (60, 160, 80), stroke=10, scol=WHITE)


def penthouse(cv, t):
    """A tall glassy tower with a gold top, on rays."""
    draw(cv, poly([(-180, 0), (180, 0), (150, -900), (-150, -900)]), (120, 200, 235), w=8)
    for r in range(11):
        for c in range(4):
            cv.drawRect(skia.Rect(-120 + c * 62, -860 + r * 76, -80 + c * 62, -810 + r * 76), fillp((230, 250, 255), 200))
    draw(cv, poly([(-170, -900), (170, -900), (0, -1060)]), (250, 200, 60), w=8)
    glow(cv, 0, -980, 120, (255, 240, 150), 120)


def closet_back(cv, t):
    """Inside of a closet: dark plum, a hanger rail with hangers, a STUDIO sign."""
    draw(cv, rrect(-230, -880, 230, 0, 8), (70, 40, 75), w=0)
    cv.drawRect(skia.Rect(-230, -700, 230, -688), fillp((200, 200, 210)))
    for i in range(5):
        x = -170 + i * 85 + 6 * math.sin(t * 3 + i)
        cv.drawPath(poly([(x - 34, -640), (x, -688), (x + 34, -640), (x - 34, -640)], close=False), strokep((220, 220, 230), 5))
    draw(cv, rrect(-160, -300, 160, -250, 6), (230, 230, 235), w=4)     # the shelf ("the bed")
    draw(cv, ell(-110, -320, 46, 22), WHITE, w=4)                       # tiny pillow


def closet_front(cv, t):
    """Door frame + open door + a broom."""
    for x0, x1 in ((-290, -230), (230, 290)):
        draw(cv, rrect(x0, -940, x1, 0, 4), (175, 120, 70), w=6)
    draw(cv, rrect(-290, -950, 290, -880, 4), (175, 120, 70), w=6)
    draw(cv, poly([(290, -930), (440, -980), (440, 40), (290, 0)]), (200, 145, 90), w=6)   # open door
    cv.drawCircle(410, -460, 14, fillp((250, 210, 70)))
    cv.drawPath(poly([(-205, -10), (-150, -520)], close=False), strokep((150, 100, 50), 12))
    draw(cv, poly([(-240, 0), (-170, 0), (-180, -120), (-215, -120)]), (240, 210, 90), w=5)


def flat_room(cv, t):
    room(cv, t, wall=(170, 150, 200), floor=(110, 120, 140), y=1750, window=False)
    draw(cv, rrect(640, 1250, 980, 1440, 10), (255, 255, 255), w=6)
    text(cv, "STUDIO", 810, 1320, 60, PLUM); text(cv, "$2,000/mo", 810, 1390, 44, RED, path=CB)


def nest_back(cv, t):
    draw(cv, ell(0, -40, 360, 140), (130, 85, 45), w=8)
    cv.drawPath(ell(0, -80, 300, 70), fillp((80, 50, 30)))


def nest_front(cv, t):
    body = poly([(-370, -60), (370, -60), (300, 80), (-300, 80)])
    draw(cv, body, (150, 100, 55), w=8)
    rn = __import__("random").Random(7)
    for _ in range(26):
        x, y = rn.uniform(-330, 330), rn.uniform(-50, 60)
        cv.drawPath(poly([(x - 60, y), (x + 60, y + rn.uniform(-20, 20))], close=False), strokep((200, 150, 90), 6))


def branch(cv, t):
    sky(cv, (255, 190, 120), (255, 120, 140), 0, H)
    clouds(cv, t, y=500, a=90, speed=14, seed=3)
    skyline(cv, t, base=1900, seed=44, col=(200, 80, 110), lit=(255, 220, 150))
    cv.drawPath(poly([(-200, 1880), (1300, 1760)], close=False), strokep((90, 55, 35), 70))
    for x, y in ((150, 1860), (800, 1790), (1000, 1775)):
        draw(cv, ell(x, y - 50, 70, 32), GRASS, w=5)


def lease(cv, hr, hl, t):
    x, y = (hr[0] + hl[0]) / 2, (hr[1] + hl[1]) / 2
    cv.save(); cv.translate(x, 0); cv.scale(-1, 1); cv.translate(-x, 0)     # Kenji is flipped: un-mirror the text
    draw(cv, rrect(x - 110, y - 150, x + 110, y + 40, 6), (255, 252, 235), w=5)
    text(cv, "LEASE", x, y - 110, 44, INK)
    for j in range(3): cv.drawRect(skia.Rect(x - 80, y - 70 + j * 28, x + 80, y - 62 + j * 28), fillp((180, 180, 190)))
    cv.drawCircle(x + 60, y + 10, 18, fillp((245, 150, 170)))          # paw-print signature
    cv.restore()


def tag_fp(s, col=PLUM):
    def f(cv, t):
        draw(cv, rrect(-130, -30, 130, 30, 10), col, w=5)
        text(cv, s, 0, 2, 38, WHITE)
    return f


def realtor(x, y, s, flip=True):
    p = Pigeon(x, y, s, flip=flip, seed=.2); p.z = 6
    return p


def on_board(lbl, row, c=(255, 250, 170), z=4, r=-6):
    x, y = slot(row)
    q = Prop(card(lbl, c), x, y, BS, z=z); q.rot.k = [(0, r)]
    return q


# ---------------------------------------------------------------- scenes
def s0(loop=False):
    """Hook: Kenji throws a PENTHOUSE card into S; the pigeon realtor flaps on the board. (Loop: Kenji signs the lease.)"""
    bd = Prop(board, BX, BY, BS, z=1)
    p = realtor(BX + 250, BY - 380, .34)
    p.flap = [(.1, .9)] if not loop else [(2.2, 2.8)]
    tg = Prop(tag_fp("REALTOR"), BX + 290, BY - 300, .6, z=7)
    c = Cat(140, 2020, .5, hat="crown" if loop else None, seed=.3); c.z = 7
    if not loop:
        T = .45
        sx, sy = slot(0)
        cd = Prop(card("PENT-|HOUSE", (200, 235, 255)), 0, 0, BS, z=5)
        cd.x.k = [(-.6, 900), (T, sx), (99, sx)]; cd.y.k = [(-.6, 1250), (T * .4, 1000), (T, sy), (99, sy)]
        cd.rot.k = [(-.6, 220), (T, -6), (99, -6)]
        k = Human(KENJI, 930, 2050, .72, flip=True, seed=.4); k.z = 4
        k.at(-1, pose="point", expr="shout", talk=T + .3).at(T + .9, pose="cheer", expr="joy", talk=.8)
        k.look.k = [(0, (-.9, -.5))]
        c.at(-1, expr="stare").at(1.6, expr="smug")
        acts = [bd, cd, k, p, tg, c, pow_(T, sx, sy, .5)]
        items = [dict(big("RANKING HOMES", 0, 300, 170), pop=False), dict(big("I CAN'T AFFORD.", 0, 470, 160, YELLOW), pop=False),
                 cap("(realtor: the pigeon.)", 1.1, 640, 58, bg=WHITE)]
        cam = Cam((540, 1260, 1.0), (550, 1250, 1.04), shake=(T, T + .25, 10))
    else:
        cd = on_board("MOCHI'S|HOUSE", 0, (255, 200, 230))
        jig(cd, 3, .3)
        k = Human(KENJI, 900, 2050, .72, flip=True, seed=.4); k.z = 4
        k.prop.set(-1, lease)
        k.at(-1, pose="hold", expr="worried", talk=.8).at(1.4, pose="hold", expr="smile")
        k.look.k = [(0, (-.9, .3))]
        c.at(-1, expr="smug").at(1.5, expr="happy")
        acts = [bd, cd, k, p, tg, c]
        items = [big("RENT:", 0, 300, 190, until=1.6), big("1 BELLY RUB / HR.", 0, 470, 140, YELLOW, until=1.6),
                 cap("(signed: the cat.)", .6, 630, 56, bg=WHITE, until=1.6),
                 CS(["WHAT TIER IS", "YOUR HOME?"], 1.6, 470, 84)]
        cam = Cam((540, 1260, 1.0), (550, 1250, 1.04))
    return Scene(D[6] if loop else D[0], bg=[(.9, street)], actors=acts, vig=0, items=items, cam=cam)


def s1():
    """Close-up: the penthouse, $9,000/mo burst; then Kenji turns out his pockets: $4 and a moth flies out."""
    T = 1.2
    tw = Prop(penthouse, 540, 1950, 1.0, z=1); tw.hidden = [(T, 99)]
    b = Prop(burst("$9,000", 90, 190), 760, 1500, 1.0, z=3); jig(b, 8, .2, 12); b.hidden = [(T, 99)]
    k = Human(KENJI, 540, 2050, 1.0, seed=.4); k.z = 3; k.hidden = [(-99, T)]
    k.prop.set(-1, pockets)
    k.at(-1, pose="shrug", expr="sad").at(T + 1.1, pose="shrug", expr="worried", talk=.6)
    co = Prop(coins, 540, 1080, 1.0, z=5); co.hidden = [(-99, T + .1)]; co.s.k = [(T + .1, .3), (T + .3, 1.1), (T + .4, 1.0)]
    mo = Prop(moth, 0, 0, .9, z=6); mo.hidden = [(-99, T + .7)]
    mo.x.k = [(T + .7, 640), (T + 1.1, 760), (T + 1.5, 620), (T + 1.9, 800)]
    mo.y.k = [(T + .7, 1500), (T + 1.1, 1300), (T + 1.5, 1150), (T + 1.9, 980)]
    return Scene(D[1], bg=[(1.0, rays((80, 150, 240), (170, 215, 255), cx=540, cy=1250))], actors=[tw, b, k, co, mo, pow_(T + .1, 540, 1080, .5)],
                 vig=60, cam=Cam((540, 1150, 1.0), (540, 1170, 1.06), shake=(T, T + .3, 10)),
                 items=[big("PENTHOUSE.", 0, 320, 200, until=T), big("$9,000/MONTH.", 0, 500, 150, YELLOW, until=T),
                        big("HE HAS $4.", T, 320, 200), cap("(and a moth.)", T + .8, 500, 62, bg=WHITE)])


def s2():
    """Board: Mochi's paw swipes PENTHOUSE from S down to F. Kenji: shock."""
    P = .9
    bd = Prop(board, BX, BY, BS, z=1)
    (sx, sy), (fx, fy) = slot(0), slot(3)
    cd = Prop(card("PENT-|HOUSE", (200, 235, 255)), sx, sy, BS, z=5); cd.rot.k = [(0, -6)]
    cd.x.k = [(0, sx), (P + .2, sx), (P + .5, fx), (99, fx)]; cd.y.k = [(0, sy), (P + .2, sy), (P + .5, fy), (99, fy)]
    pw = Prop(paw, 0, 0, .8, z=6); pw.x.k = [(0, -700), (P, -700), (P + .2, sx - 170), (P + .5, fx - 170), (P + .9, -700)]
    pw.y.k = [(0, sy), (P + .2, sy), (P + .5, fy), (99, fy)]
    k = Human(KENJI, 930, 2050, .72, flip=True, seed=.4); k.z = 4
    k.at(-1, pose="hips", expr="smug", talk=.7).at(P + .4, pose="panic", expr="shock").at(P + 1.0, pose="facepalm", expr="sad")
    k.look.k = [(0, (-.9, -.5)), (P + .3, (-.9, .4))]
    p = realtor(BX + 260, BY - 400, .34); p.flap = [(P + .3, P + .9)]
    return Scene(D[2], bg=[(.9, street)], actors=[bd, cd, pw, k, p, pow_(P + .5, fx, fy, .5)], vig=30,
                 cam=Cam((540, 1250, 1.0), (520, 1250, 1.04), shake=(P + .45, P + .7, 10)),
                 items=[big('"S TIER."', 0, 330, 230, until=P + .4),
                        big("THE CAT:", P + .4, 320, 180), big("F.", P + .4, 500, 260, YELLOW)])


def s3():
    """STUDIO: it's a closet. Kenji squeezed inside, shivering; then Gerald pops up off the shelf: already lives there."""
    T = 1.6
    cb = Prop(closet_back, 470, 1760, 1.0, z=1)
    k = Human(KENJI, 470, 1760, .62, seed=.4); k.z = 2
    k.at(-1, pose="cold", expr="worried").at(T, pose="panic", expr="shock")
    k.rot.k = [(j * .14, 3 if j % 2 else -3) for j in range(14)] + [(T, 0)]
    g = Human(GERALD, 0, 0, .5, flip=True, seed=.7); g.z = 3; g.hidden = [(-99, T - .1)]
    g.x.k = [(0, 400)]; g.y.k = [(T - .1, 1500), (T + .15, 1400), (T + .3, 1440)]
    g.at(-1, pose="wave", expr="smile", talk=1.0)
    cf = Prop(closet_front, 470, 1760, 1.0, z=4)
    p = realtor(830, 1760, .4); p.flap = [(.2, .6)]
    return Scene(D[3], bg=[(1.0, flat_room)], actors=[cb, k, g, cf, p, pow_(T, 400, 1350, .4)], vig=50,
                 cam=Cam((540, 1250, 1.0), (520, 1270, 1.06), shake=(T, T + .25, 8)),
                 items=[big("STUDIO:", 0, 320, 200, until=T), big("IT'S A CLOSET.", 0, 500, 160, YELLOW, until=T),
                        cap("(the bed is a shelf.)", .7, 670, 56, bg=WHITE, until=T),
                        big("GERALD:", T, 320, 200), big("ALREADY HERE.", T, 500, 160, YELLOW),
                        cap('"hi neighbor."', T + .5, 670, 58, bg=WHITE)])


def s4():
    """THE NEST: rent 2 fries. Kenji sits in it and gives a thumbs down ("F"); the realtor dive-pecks his head."""
    T = 1.5
    nb = Prop(nest_back, 520, 1770, 1.0, z=1)
    k = Human(KENJI, 520, 1890, .7, seed=.4); k.z = 2
    k.at(-1, pose="cold", expr="sad").at(.9, pose="point", expr="smug", talk=.5).at(T + .1, pose="panic", expr="shout", talk=.6)
    nf = Prop(nest_front, 520, 1770, 1.0, z=3)
    p = Pigeon(0, 0, .45, flip=True, seed=.2); p.z = 5
    p.x.k = [(0, 900), (T - .3, 900), (T, 600), (T + .4, 900)]
    p.y.k = [(0, 1820), (T - .3, 1820), (T, 1050), (T + .4, 1500), (99, 1500)]
    p.flap = [(T - .35, T + .5)]
    fr = Prop(tag_fp("RENT: 2 FRIES", RED), 830, 1300, 1.0, z=4); jig(fr, 5, .3); fr.hidden = [(T, 99)]
    return Scene(D[4], bg=[(1.0, branch)], actors=[nb, k, nf, p, fr, pow_(T, 600, 1080, .55)], vig=40,
                 cam=Cam((540, 1300, 1.02), (540, 1280, 1.08), shake=(T, T + .3, 14)),
                 items=[big("THE NEST.", 0, 330, 210, until=T), big('"F TIER."', .9, 510, 170, YELLOW, until=T),
                        big("PECK.", T, 330, 230, YELLOW), cap("(the realtor took it personally.)", T + .4, 520, 52, bg=WHITE)])


def s5():
    """Mochi jumps up and sweeps every card off the board, then slaps up his own: MOCHI'S HOUSE, S tier."""
    P, Q = .6, 1.4
    bd = Prop(board, BX, BY, BS, z=1)
    cards = [("PENT-|HOUSE", 3, 0, (200, 235, 255)), ("CLOSET", 2, 0, (255, 250, 170)), ("THE|NEST", 3, 1, (220, 255, 200))]
    acts = [bd]
    for i, (l, row, col, c) in enumerate(cards):
        x, y = slot(row, col)
        q = Prop(card(l, c), x, y, BS, z=4)
        q.x.k = [(0, x), (P + .1 * i, x), (P + .6 + .1 * i, x - 300 + 200 * i)]
        q.y.k = [(0, y), (P + .1 * i, y), (P + .7 + .1 * i, 2400)]
        q.rot.k = [(0, -6), (P + .1 * i, -6), (P + .7 + .1 * i, 120 + 60 * i)]
        acts.append(q)
    sx, sy = slot(0)
    mh = slap(Prop(card("MOCHI'S|HOUSE", (255, 200, 230)), sx, sy, BS, z=5), Q)
    c = Cat(0, 0, .5, hat="crown", seed=.3); c.z = 7
    c.x.k = [(0, 140), (P - .2, 140), (P + .1, 520), (Q, 520), (Q + .3, 160)]
    c.y.k = [(0, 2020), (P - .2, 2020), (P, 1500), (P + .2, 1700), (Q, 2020), (99, 2020)]
    c.at(-1, expr="stare").at(P, expr="shock").at(P + .3, expr="smug")
    k = Human(KENJI, 930, 2050, .72, flip=True, seed=.4); k.z = 4
    k.at(-1, pose="think", expr="worried").at(P + .3, pose="panic", expr="shock").at(Q + .3, pose="point", expr="shout", talk=.8)
    k.look.k = [(0, (-.9, -.2))]
    acts += [mh, c, k, pow_(Q, sx, sy, .5), sparkle(Q + .1, sx, sy)]
    return Scene(D[5], bg=[(.9, street)], actors=acts, vig=0,
                 cam=Cam((540, 1260, 1.0), (545, 1255, 1.05), shake=(P + .1, P + .4, 12)),
                 items=[big("THE CAT", 0, 320, 210, until=Q), big("DISAGREES.", 0, 500, 190, YELLOW, until=Q),
                        big("S: HIS HOUSE.", Q, 320, 170, YELLOW), cap("(he bought it. with tuna.)", Q + .5, 500, 56, bg=WHITE)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s0(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("walkup", 0, s[1], style="jolly", bpm=200)
    m.cue("habanera", s[1], s[2], style="sneaky", bpm=150)
    m.cue("walkup", s[2], s[3], style="tension", bpm=210, minor=True)
    m.cue("habanera", s[3], s[4], style="musicbox", bpm=140)
    m.cue("walkup", s[4], s[5], style="sneaky", bpm=200, minor=True)
    m.cue("walkup", s[5], s[6], style="triumph", bpm=210)
    m.cue("walkup", s[6], end, style="jolly", bpm=200)
    m.sfx("whoosh", .1, .4); m.sfx("slam", .45, .6); m.sting(.55, "ding", .3); coo(m, 1.0, .4)
    m.sting(s[1] + .2, "fanfare", .35); m.sting(s[1] + 1.25, "sad", .35); m.sfx("pop", s[1] + 1.3, .5); m.sfx("whoosh", s[1] + 1.9, .25)
    m.sfx("whoosh", s[2] + 1.05, .4); m.sfx("thud", s[2] + 1.4, .6); m.sting(s[2] + 1.5, "sad", .3); meow(m, s[2] + 1.8, .35)
    m.sfx("pop", s[3] + 1.6, .6); m.sting(s[3] + 1.7, "ding", .3)
    coo(m, s[4] + .4, .4); m.sfx("whoosh", s[4] + 1.2, .4); m.sfx("thud", s[4] + 1.5, .7); coo(m, s[4] + 1.7, .5)
    meow(m, s[5] + .5, .5); m.sfx("whoosh", s[5] + .7, .5); m.sfx("slam", s[5] + 1.4, .6); m.sting(s[5] + 1.5, "fanfare", .4)
    meow(m, s[6] + 1.4, .35); m.sting(s[6] + 1.6, "question", .35)
    for t in s[1:]: m.sfx("whoosh", t - .12, .2)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep120", scenes, score, check="--check" in sys.argv)
