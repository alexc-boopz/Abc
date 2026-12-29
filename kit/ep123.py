import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo
from ep122 import carrier
from ep121 import tub_back, tub_front
import ep118  # registers "turkish" and "can"

# Part 123: DAY 1 AS A VET. FORMAT: You decide. Pays off Part 122's tease (Mochi at the vet / Kenji gets a real
# job): Mom's rule was "get a job", so Kenji gets one at the vet where Mochi is a patient, with a secret plan to free
# his cat. He catches a sliding carrier, whispers "THE PLAN: FREE MY CAT." -> a pigeon pops out ("wrong carrier.").
# Carrier 2 in the waiting room: Gerald, in a cone. The cat already escaped: he hired himself as the front-desk
# THERAPY CAT (40 tuna / hr, more than Kenji). Dr. Hana walks in: "BATH TIME." Back to the frame-1 exam room
# (loops), a bubble tub on the table: WHO GETS THE BATH? A: KENJI B: MOCHI. Ending: cliffhanger vote.

music.CAROLS["twinkle"] = dict(meter=4, tonic=0, melody=music.mel(   # "Twinkle, Twinkle, Little Star" (1761 tune)
    "C5:1 C5:1 G5:1 G5:1 A5:1 A5:1 G5:2 F5:1 F5:1 E5:1 E5:1 D5:1 D5:1 C5:2 "
    "G5:1 G5:1 F5:1 F5:1 E5:1 E5:1 D5:2 G5:1 G5:1 F5:1 F5:1 E5:1 E5:1 D5:2"),
    chords=music.chords("C:4 F:2 C:2 F:2 C:2 G:2 C:2 C:2 F:2 C:2 G:2 C:2 F:2 C:2 G:2"))

D = [3.2, 3.0, 3.2, 3.2, 3.0, 4.2]
FLY = 1700
LAV, SKYT, TANG, CREAM, SCRUB = (196, 178, 240), (150, 210, 245), (250, 160, 95), (255, 236, 205), (80, 200, 180)
SKENJI = dict(KENJI, top=SCRUB, top_sh=(55, 165, 150), pants=SCRUB, hood=False)
VET = dict(HANA, top=(250, 250, 252), top_sh=(210, 215, 228))


# ---------------------------------------------------------------- sets
def exam(cv, t):
    """Lavender exam room: sky tile band, a paw sign, a wall clock, sky/white checker floor."""
    sky(cv, LAV, shade(LAV, .9), 0, FLY - 100)
    for i in range(0, W + 120, 120):
        for j in range(4):
            draw(cv, rrect(i + (j % 2) * 60 - 60, 1150 + j * 110, i + (j % 2) * 60 + 50, 1250 + j * 110, 8), SKYT, w=4)
    draw(cv, rrect(90, 900, 330, 1110, 20), WHITE, w=8)                       # paw sign
    cv.drawPath(ell(210, 1030, 46, 38), fillp((240, 110, 150)))
    for k, (dx, dy) in enumerate(((-56, -40), (-20, -72), (20, -72), (56, -40))):
        cv.drawPath(ell(210 + dx, 1030 + dy, 16, 20), fillp((240, 110, 150)))
    text(cv, "VET", 290, 1095, 30, (240, 110, 150))
    draw(cv, ell(820, 1030, 75, 75), WHITE, w=8)                               # wall clock
    a = t * 2
    cv.drawPath(poly([(820, 1030), (820 + 50 * math.sin(a), 1030 - 50 * math.cos(a))], close=False), strokep(INK, 8))
    cv.drawPath(poly([(820, 1030), (820 + 32 * math.sin(a / 12), 1030 - 32 * math.cos(a / 12))], close=False), strokep(INK, 10))
    ground(cv, FLY - 100, (245, 250, 255), (220, 230, 240))
    for j in range(6):
        for i in range(12):
            if (i + j) % 2:
                y0 = FLY - 100 + j * 70; x0 = i * 100 - 60 + j * 14
                cv.drawPath(poly([(x0, y0), (x0 + 100, y0), (x0 + 114, y0 + 70), (x0 + 14, y0 + 70)]), fillp(SKYT, 210))


def table(cv, t):
    """Steel exam table, origin at the floor; top at -380."""
    for x in (-300, 300): draw(cv, rrect(x - 18, -360, x + 18, 0, 6), (170, 180, 195), w=6)
    draw(cv, rrect(-380, -400, 380, -350, 12), (215, 222, 235), w=8)


def waiting(cv, t):
    """Tangerine waiting room: cream stripes, a window, a chair row, wood floor."""
    sky(cv, TANG, shade(TANG, .9), 0, FLY - 100)
    for i in range(0, W + 180, 180):
        cv.drawRect(skia.Rect(i, 0, i + 60, FLY - 100), fillp(CREAM, 110))
    draw(cv, rrect(640, 700, 1000, 1050, 10), WHITE, w=8)
    cv.save(); cv.clipPath(rrect(660, 720, 980, 1030, 4), doAntiAlias=True)
    sky(cv, (130, 200, 255), (220, 240, 255), 720, 1030); clouds(cv, t, y=820, a=220, speed=25)
    skyline(cv, t, base=1030, col=(120, 150, 210), lit=(255, 240, 200)); cv.restore()
    for x in (60, 260, 460):                                                    # empty chairs
        draw(cv, rrect(x, 1350, x + 170, 1450, 16), (90, 130, 220), w=6)
        draw(cv, rrect(x, 1450, x + 170, 1500, 10), (70, 105, 190), w=6)
    ground(cv, FLY - 100, (180, 120, 80), (130, 85, 60))
    for i in range(0, W, 160):
        cv.drawPath(poly([(i, FLY - 100), (i - 60, H)], close=False), strokep((150, 98, 66), 6))


def desk(cv, t):
    """Front desk, origin at the floor."""
    draw(cv, rrect(-330, -330, 330, -290, 10), (250, 250, 245), w=8)
    draw(cv, rrect(-310, -290, 310, 0, 8), (90, 130, 220), w=8)
    text(cv, "THERAPY CAT", 0, -200, 64, WHITE, stroke=8)
    text(cv, "40 TUNA / HOUR", 0, -90, 64, (255, 225, 90), stroke=8)


def tuna_sign(cv, t):
    draw(cv, rrect(-200, -150, 200, 150, 14), WHITE, w=8)
    text(cv, "THERAPY CAT", 0, -70, 46, (240, 110, 150))
    text(cv, "40 TUNA", 0, 10, 70, INK)
    text(cv, "/ HOUR", 0, 80, 46, INK)


def nurse_cap(cv, t):
    draw(cv, poly([(-80, 0), (-60, -70), (60, -70), (80, 0)]), WHITE, w=6)
    cv.drawPath(ell(0, -36, 14, 12), fillp((240, 110, 150)))


def cone(cv, t):
    """Cone of shame (open ring around the head), origin at the head centre."""
    p = poly([(-120, -60), (-260, -260), (260, -260), (120, -60)])
    draw(cv, p, (255, 255, 255), w=7, a=150)


def stamp_prop(t0):
    def f(cv, t):
        u = (t - t0) % 1.0
        dy = -60 * abs(math.sin(u * math.pi))
        draw(cv, rrect(-30, -140 + dy, 30, -60 + dy, 10), (150, 90, 60), w=5)
        draw(cv, rrect(-55, -60 + dy, 55, -20 + dy, 6), (220, 60, 70), w=5)
    return f


def duck_in_hand(cv, hr, hl, t):
    x, y = hr
    draw(cv, ell(x, y - 20, 52, 36), (255, 220, 60), w=5); draw(cv, ell(x + 30, y - 65, 30, 28), (255, 220, 60), w=5)
    draw(cv, poly([(x + 56, y - 68), (x + 86, y - 60), (x + 56, y - 52)]), (255, 140, 40), w=3)
    cv.drawCircle(x + 36, y - 72, 5, fillp(INK))


def carrier_in_hand(cv, hr, hl, t):
    x, y = (hr[0] + hl[0]) / 2, (hr[1] + hl[1]) / 2
    cv.save(); cv.translate(x, y + 260); cv.scale(.75, .75); carrier()(cv, t); cv.restore()


def tub(x, y, s=.7):
    return Prop(tub_back, x, y, s, z=2), Prop(tub_front, x, y, s, z=6)


# ---------------------------------------------------------------- scenes
def s0(loop=False):
    """Hook: a carrier slides along the exam table and Kenji (scrubs) lunges to catch it.
    Loop: same framing, a bubble tub on the table, Kenji and Mochi point at each other: who gets the bath?"""
    tb = Prop(table, 700, FLY + 60, 1.0, z=1)
    k = Human(SKENJI, 0, 0, .62, seed=.4); k.z = 5
    k.y.k = [(0, FLY + 40)]
    if not loop:
        T = .55
        cr = Prop(carrier(), 0, 0, .7, z=3)
        cr.x.k = [(0, 1150), (T, 640)]; cr.y.k = [(0, FLY - 340)]; cr.rot.k = [(0, -8), (T, 0)]
        k.x.k = [(0, 180), (T, 400)]
        k.at(-1, pose="panic", expr="shock").at(T, pose="present", expr="joy", talk=.6).at(T + 1.4, pose="hold", expr="smug")
        k.look.k = [(0, (.9, -.1))]
        items = [dict(big("DAY 1", 0, 300, 220), pop=False), dict(big("AS A VET.", 0, 500, 200, YELLOW), pop=False),
                 cap("(mom said: get a job.)", .8, 700, 60, bg=WHITE, until=2.0),
                 cap("(he has a secret plan.)", 2.0, 700, 60, bg=(160, 240, 220))]
        return Scene(D[0], bg=[(.9, exam)], actors=[tb, cr, k, pow_(T, 640, FLY - 420, .5)], vig=30, items=items,
                     cam=Cam((540, 1230, 1.0), (545, 1240, 1.05), shake=(T, T + .2, 10)))
    tbk, tfr = tub(640, FLY - 330, .55)
    k.x.k = [(0, 400)]
    k.at(-1, pose="point", expr="shout", talk=.8).at(1.6, pose="beg", expr="worried")
    k.look.k = [(0, (-.9, .3))]
    c = Cat(140, FLY + 220, .5, seed=.3); c.z = 8
    c.at(-1, expr="shock").at(1.0, expr="stare")
    c.look.k = [(0, (.9, -.5))]
    hana = Human(VET, 0, 0, .6, flip=True, seed=.7); hana.z = 7
    hana.x.k = [(0, 990)]; hana.y.k = [(0, FLY + 20)]
    hana.at(-1, pose="hold", expr="smug", prop=duck_in_hand)
    items = [big("WHO GETS", 0, 300, 200, until=1e9), big("THE BATH?", 0, 480, 200, YELLOW),
             CS(["A: KENJI   B: MOCHI", "COMMENT BELOW"], 1.2, 680, 70)]
    return Scene(D[5], bg=[(.9, exam)], actors=[tb, tbk, tfr, hana, k, c], vig=30, items=items,
                 cam=Cam((540, 1230, 1.0), (545, 1240, 1.05)))


def s1():
    """Close-up on teal rays: Kenji whispers to the carrier. A pigeon pops out: ...COO."""
    T = 1.4
    k = Human(SKENJI, 380, 2250, 1.0, seed=.4); k.z = 3
    k.at(-1, pose="think", expr="intense", talk=1.2).at(T, pose="panic", expr="shock")
    k.look.k = [(0, (.8, .4)), (T, (.8, -.1))]
    p = Pigeon(0, 0, .8, flip=True, seed=.2); p.z = 4
    p.x.k = [(0, 830)]; p.y.k = [(0, 2050), (T, 2050), (T + .2, 1800)]; p.hidden = [(-9, T)]
    p.flap = [(T, T + .6)]
    cr = Prop(carrier(), 830, 2080, .9, z=5)
    return Scene(D[1], bg=[(1.0, rays((40, 160, 150), (110, 220, 200), 470, 1300))], actors=[p, cr, k, pow_(T, 830, 1700, .6)],
                 vig=30, cam=Cam((540, 1300, 1.0), (540, 1310, 1.08), shake=(T, T + .25, 10)),
                 items=[big("\"THE PLAN:", 0, 300, 180, until=T), big("FREE MY CAT.\"", 0, 480, 170, until=T),
                        big("\"...COO.\"", T, 300, 240, YELLOW), cap("(wrong carrier.)", T + .5, 500, 64, bg=WHITE)])


def s2():
    """Waiting room: carrier 2 is Gerald, sitting in a cone of shame."""
    g = Human(GERALD, 0, 0, .6, flip=True, seed=.5); g.z = 3
    g.x.k = [(0, 720)]; g.y.k = [(0, FLY + 20)]
    g.at(-1, pose="shrug", expr="sad", talk=.6).at(1.6, pose="wave", expr="smile")
    g.look.k = [(0, (-.8, 0))]
    cn = Prop(cone, 735, FLY + 20 - 395, .62, z=4)
    k = Human(SKENJI, 0, 0, .6, seed=.4); k.z = 5
    k.x.k = [(0, -100), (1.0, 260)]; k.y.k = [(0, FLY + 40)]
    k.at(-1, pose="hold", expr="smile", walk=1.0, prop=carrier_in_hand).at(1.0, pose="panic", expr="shock")
    k.look.k = [(0, (.9, 0))]
    return Scene(D[2], bg=[(.9, waiting)], actors=[g, cn, k], vig=30,
                 cam=Cam((540, 1300, 1.02), (550, 1300, 1.08)),
                 items=[big("CARRIER 2:", 0, 300, 190), big("GERALD?!", .9, 480, 230, YELLOW),
                        cap("(in a cone. don't ask.)", 1.6, 690, 60, bg=WHITE)])


def s3():
    """Front desk: Mochi in a nurse cap stamps forms; THERAPY CAT: 40 TUNA / HOUR."""
    c = Cat(640, FLY - 280, .5, flip=True, seed=.3); c.z = 3
    c.at(-1, expr="smug").at(1.8, expr="happy")
    c.look.k = [(0, (-.9, .2))]
    capp = Prop(nurse_cap, 650, FLY - 280 - 215, .55, z=4)
    dk = Prop(desk, 640, FLY + 60, 1.0, z=5)
    st = Prop(stamp_prop(.3), 470, FLY - 260, 1.0, z=6)
    sg = Prop(tuna_sign, 860, 1000, .8, z=2)
    k = Human(SKENJI, 0, 0, .6, seed=.4); k.z = 7
    k.x.k = [(0, 130)]; k.y.k = [(0, FLY + 120)]
    k.at(-1, pose="point", expr="shock", talk=.5).at(1.6, pose="facepalm", expr="sad")
    k.look.k = [(0, (.9, -.4))]
    return Scene(D[3], bg=[(.9, waiting)], actors=[c, capp, dk, st, k], vig=30,
                 cam=Cam((560, 1300, 1.02), (540, 1300, 1.08)),
                 items=[big("THE CAT", 0, 300, 200), big("HIRED HIMSELF.", 0, 480, 160, YELLOW),
                        cap("(he earns more than kenji.)", 1.4, 660, 56, bg=WHITE)])


def s4():
    """Exam room: Dr. Hana marches in holding a rubber duck. KENJI. BATH TIME."""
    T = 1.3
    hana = Human(VET, 0, 0, .62, flip=True, seed=.7); hana.z = 4
    hana.x.k = [(0, 1300), (1.0, 820)]; hana.y.k = [(0, FLY + 20)]
    hana.at(-1, pose="point", expr="angry", walk=1.0, talk=.6).at(T, pose="hold", expr="smug", prop=duck_in_hand, talk=.6)
    hana.look.k = [(0, (-.8, 0))]
    k = Human(SKENJI, 0, 0, .62, seed=.4); k.z = 5
    k.x.k = [(0, 300)]; k.y.k = [(0, FLY + 40)]
    k.at(-1, pose="hold", expr="worried").at(T, pose="panic", expr="shout")
    k.look.k = [(0, (.9, 0))]
    c = Cat(120, FLY + 220, .5, seed=.3); c.z = 8
    c.at(-1, expr="smug").at(T + .1, expr="shock")
    c.look.k = [(0, (.9, -.4))]
    return Scene(D[4], bg=[(.9, exam)], actors=[Prop(table, 700, FLY + 60, 1.0, z=1), hana, k, c], vig=30,
                 cam=Cam((560, 1300, 1.02), (540, 1300, 1.07), shake=(T, T + .2, 8)),
                 items=[big("DR. HANA:", 0, 300, 180, until=T), big("\"KENJI.\"", .4, 480, 200, until=T),
                        big("\"BATH TIME.\"", T, 300, 210, YELLOW), cap("(for ONE patient.)", T + .5, 500, 62, bg=WHITE)])


scenes = [s0(), s1(), s2(), s3(), s4(), s0(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("turkish", 0, s[1], style="tension", bpm=230)
    m.cue("twinkle", s[1], s[2], style="sneaky", bpm=190, minor=True)
    m.cue("twinkle", s[2], s[3], style="jolly", bpm=210)
    m.cue("can", s[3], s[4], style="triumph", bpm=220)
    m.cue("turkish", s[4], s[5], style="tension", bpm=240, minor=True)
    m.cue("twinkle", s[5], end, style="musicbox", bpm=200)
    m.sfx("whoosh", .1, .35); m.sfx("thud", .55, .4); m.sting(.9, "ding", .3); m.sting(2.0, "question", .3)
    m.sting(s[1] + 1.4, "sad", .4); m.sfx("pop", s[1] + 1.4, .4); coo(m, s[1] + 1.6, .5)
    m.sting(s[2] + .9, "question", .4); m.sfx("pop", s[2] + .9, .3)
    for i in range(3): m.sfx("thud", s[3] + .45 + i, .25)
    meow(m, s[3] + .4, .45); m.sting(s[3] + 1.4, "fanfare", .35)
    m.sfx("slam", s[4] + .05, .3); m.sting(s[4] + 1.3, "sad", .4); m.sfx("boom", s[4] + 1.3, .3); meow(m, s[4] + 1.5, .5)
    m.sting(s[5] + 1.2, "question", .4); meow(m, s[5] + 2.4, .4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .2)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep123", scenes, score, check="--check" in sys.argv)
