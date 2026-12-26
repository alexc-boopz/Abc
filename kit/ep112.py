import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle
from ep100 import zzz
from ep104 import puppy_draw
from ep109 import loaf, UNI, tie
from ep111 import shop, counter, clipboard, stamp, flour, in_hand, INSP, FLY, TOP

# Part 112: THE CAT OPENED A NAP SPA. FORMAT: Mochi's POV (first-person captions from the cat, Kenji barely speaks).
# Pays off Part 111's vote (nobody voted, so the cat picked B: Mom shuts the bakery down). Boxing Day food coma:
# the cat opens MOCHI'S NAP SPA ($40 a nap, cash or tuna). Gerald (3 turkeys) is out in 4 seconds; waitlist 400
# (the pigeon, the puppy, Hana). The inspector comes back: "RULE 1: NO AN-" ... asleep on the cushion, 9 hours.
# Loop: the frame-1 bakery counter framing, Mom slams the stamp again, well rested: PASSED. Ending: the cat wins
# (his naps saved the bakery). Comment prompt: nap spa or bakery?

D = [3.0, 2.8, 2.8, 3.3, 3.0, 3.6, 3.8]
SNF = Snow(22, seed=1121, near=True)
SNB = Snow(40, seed=1122)
PERI, NAVY, PLUM, PINK, GOLD = (140, 150, 235), (40, 40, 100), (110, 50, 120), (255, 150, 200), (240, 190, 80)
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
SFLY = 1720


def mark(word, col=RED, t0=0.0):
    """Rubber-stamp imprint that thumps onto the counter top at t0."""
    def f(cv, t):
        if t < t0: return
        u = min(1, (t - t0) / .12)
        cv.save(); cv.rotate(-8); cv.scale(1.4 - .4 * u, 1.4 - .4 * u)
        cv.drawRoundRect(skia.Rect(-210, -62, 210, 62), 14, 14, strokep(col, 10))
        text(cv, word, 0, 26, 76, col)
        cv.restore()
    return f


def spa(cv, t):
    """Periwinkle nap spa: plum stripes, navy floor, gold MOCHI'S NAP SPA sign, round pink cushions, lights, tree."""
    room(cv, t, wall=PERI, floor=NAVY, y=SFLY - 100, window=True, night=True)
    for i in range(8):
        x = 30 + i * 150
        cv.drawRect(skia.Rect(x, 0, x + 34, SFLY - 100), fillp((120, 130, 220), 150))
    draw(cv, rrect(120, 1110, 720, 1250, 60), PLUM, w=8)
    text(cv, "MOCHI'S NAP SPA", 420, 1178, 70, GOLD, stroke=6)
    text(cv, "$40 / nap (cash or tuna)", 420, 1232, 36, WHITE, path=CB, stroke=4)
    string_lights(cv, t, [(-30, 110), (540, 160), (1110, 110)], sag=30, n_per=7, seed=112)
    xmas_tree(cv, t, 990, SFLY - 100, .5)


def cushion(cv, t, col=PINK):
    draw(cv, ell(0, 0, 260, 80), col, w=7)
    draw(cv, ell(0, -18, 200, 46), shade(col, 1.08), w=0, a=200)
    for a in (-1, 1): draw(cv, ell(a * 230, -10, 34, 30), shade(col, .85), w=5)


def street(cv, t):
    """Indigo snowy night street in front of the closed PIGEON'S bakery (butter-yellow front, dark window)."""
    sky(cv, (20, 24, 70), (70, 60, 140), 0, FLY)
    stars(cv, t, 60, 112, 800)
    moon(cv, 860, 260, 66)
    skyline(cv, t, base=1150, seed=12, col=(50, 45, 100))
    house(cv, t, x0=120, y0=FLY - 20, w=820, h=760, wall=(255, 226, 130), roof=(200, 40, 60), door=(20, 140, 150), window_lit=False)
    draw(cv, rrect(220, FLY - 760 + 40, 840, FLY - 760 + 140, 30), (20, 140, 150), w=7)
    text(cv, "PIGEON'S", 530, FLY - 760 + 118, 76, WHITE, stroke=5)
    lamp_post(cv, t, 1000, FLY + 40, 760)
    ground(cv, FLY - 20, (235, 242, 255), (190, 205, 235))


def closed_sign(cv, t):
    cv.save(); cv.rotate(4 * math.sin(t * 3))
    cv.drawPath(poly([(-60, -130), (0, -190), (60, -130)], close=False), strokep(INK, 6))
    draw(cv, rrect(-150, -130, 150, 10, 12), RED, w=7)
    text(cv, "CLOSED", 0, -38, 78, WHITE)
    cv.restore()


def baguette(cv, t):
    cv.save(); cv.rotate(-35)
    draw(cv, rrect(-30, -170, 30, 170, 30), (215, 150, 70), w=6)
    for k in range(4):
        cv.drawPath(poly([(-16, -110 + k * 70), (16, -80 + k * 70)], close=False), strokep((160, 95, 40), 6))
    cv.restore()


def tears(x, y, t0=0):
    def f(cv, t):
        if t < t0: return
        for i in range(6):
            u = ((t - t0) * 1.3 + i / 6) % 1
            for sgn in (-1, 1):
                cv.drawCircle(x + sgn * (40 + 120 * u), y - 40 + 260 * u * u - 80 * u, 14, fillp((110, 190, 255), int(240 * (1 - u))))
    return Prop(f, 0, 0, 1.0, z=9)


def curb(cv, t):
    draw(cv, rrect(-700, -40, 700, 300, 0), (215, 222, 240), w=8)
    draw(cv, blob([(-700, -30), (-300, -80), (100, -50), (500, -90), (700, -40), (700, 0), (-700, 0)]), (250, 252, 255), w=5)


def ticket_sign(t0=0.0):
    def f(cv, t):
        n = int(min(400, max(1, (t - t0) * 260)))
        draw(cv, rrect(-230, -90, 230, 90, 20), PLUM, w=8)
        text(cv, "WAITLIST: %d" % n, 0, 26, 70, GOLD)
    return f


def s0():
    """Hook: Mom (inspector blue) slams the stamp on the bakery counter: SHUT DOWN. Flour flies; Kenji jumps; the cat stares."""
    T = .35
    k = Human(UNI, 660, FLY - 40, .68, seed=.4, flip=True); k.z = 3
    k.at(-1, pose="panic", expr="shock").at(1.6, pose="facepalm", expr="sad")
    k.y.k = [(0, FLY - 40), (T, FLY - 40), (T + .15, FLY - 150), (T + .45, FLY - 40)]
    k.look.k = [(0, (-.9, -.2))]
    cn = Prop(counter, 540, FLY, 1.0, z=5)
    mk = Prop(mark("SHUT DOWN", RED, T), 560, TOP - 60, 1.0, z=6)
    m = Human(INSP, 230, FLY + 120, .78, seed=.8); m.z = 6
    m.at(-1, pose="point", expr="angry", talk=1.0).at(1.4, pose="hips", expr="smug")
    m.look.k = [(0, (.9, .3))]
    sp = Prop(stamp, 0, 0, .9, z=7)
    sp.x.k = [(-.4, 500), (T, 560), (99, 560)]; sp.y.k = [(-.4, 1050), (T - .05, TOP - 30), (T + .5, TOP - 30), (T + 1.0, 1250), (99, 1250)]
    sp.rot.k = [(-.4, -40), (T, 0), (99, 0)]
    c = Cat(820, TOP - 40, .38, hat="santa", seed=.3); c.z = 7; c.at(-1, expr="shock").at(1.5, expr="stare")
    c.look.k = [(0, (-.9, .2))]
    return Scene(D[0], bg=[(.9, shop)], actors=[k, cn, mk, m, sp, c, flour(T, 560, TOP - 30, 7), pow_(T, 560, TOP - 30, .45)], fg=[SNF], vig=40,
                 cam=Cam((540, 1300, 1.18), (545, 1300, 1.22), shake=(T, T + .3, 16)),
                 items=[dict(big("SHE SHUT US DOWN.", 0, 330, 150), pop=False),
                        dict(cap("(I'm the cat.)", 0, 500, 60, bg=WHITE), pop=False),
                        cap("(you didn't vote. I picked B.)", 1.3, 640, 50, bg=YELLOW)])


def s1():
    """Outside in the snow: Kenji sits on the curb crying into a baguette; the CLOSED sign swings; the cat sits beside him."""
    k = Human(UNI, 420, FLY + 210, .72, seed=.4); k.z = 4
    k.at(-1, pose="hold", expr="sad", talk=1.4)
    k.prop.set(-1, in_hand(baguette, -30, .9))
    k.look.k = [(0, (.2, .4))]
    cb = Prop(curb, 540, FLY + 130, 1.0, z=5)
    sg = Prop(closed_sign, 640, 1380, 1.0, z=3)
    c = Cat(760, FLY + 110, .42, flip=True, hat="santa", seed=.3); c.z = 6; c.at(-1, expr="stare")
    c.look.k = [(0, (-.9, -.3))]
    return Scene(D[1], bg=[(.9, street)], actors=[sg, k, cb, c, tears(420, 1460, .3)], fg=[SNB, SNF], vig=50,
                 cam=Cam((540, 1320, 1.08), (540, 1330, 1.14)),
                 items=[big("MY HUMAN CRIED", 0, 330, 150), big("INTO A BAGUETTE.", .7, 490, 140, YELLOW),
                        cap("(for 2 hours.)", 1.6, 650, 58, bg=WHITE)])


def s2():
    """Close-up on orange rays: the cat, smug, Santa hat and tie, unrolls the plan: so I opened A NAP SPA."""
    c = Cat(520, 1820, 1.0, hat="santa", acc=("tie",), seed=.3); c.z = 4
    c.at(-1, expr="smug").at(1.2, expr="happy")
    c.y.k = [(0, 1900), (.35, 1800), (99, 1800)]
    return Scene(D[2], bg=[(1.0, rays((255, 140, 50), (255, 205, 120), cy=1300))], actors=[c, sparkle(.9, 560, 1250, seed=5)], fg=[SNF], vig=60,
                 cam=Cam((540, 1170, 1.0), (540, 1180, 1.08)),
                 items=[big("SO I OPENED", 0, 330, 170), big("A NAP SPA.", .5, 510, 210, YELLOW),
                        cap("(for the Christmas food coma.)", 1.3, 690, 52, bg=WHITE)])


def s3():
    """The spa: Gerald waddles in holding his belly, flops onto the big pink cushion and is asleep. Kenji in a towel hands out tickets."""
    T = 1.3
    cu = Prop(cushion, 400, SFLY + 60, 1.25, z=3)
    g = Human(GERALD, 0, SFLY + 60, .7, seed=.9); g.z = 4
    g.x.k = [(0, -100), (T - .2, 180), (99, 200)]
    g.y.k = [(0, SFLY + 60), (T - .2, SFLY + 60), (T + .2, SFLY - 10), (99, SFLY - 10)]
    g.rot.k = [(0, 0), (T - .2, 0), (T + .2, 82), (99, 82)]
    g.at(-1, pose="hold", expr="worried", talk=.8, walk=T - .2).at(T, pose="idle", expr="sleep")
    g.look.k = [(0, (.9, 0))]
    c = Cat(870, SFLY + 40, .42, flip=True, hat="santa", acc=("tie",), seed=.3); c.z = 5; c.at(-1, expr="smug")
    return Scene(D[3], bg=[(.9, spa)], actors=[cu, g, c, zzz(600, 1450, T + .3)], fg=[SNF], vig=40,
                 cam=Cam((500, 1330, 1.08), (520, 1340, 1.14), shake=(T, T + .2, 8)),
                 items=[big("GERALD ATE", 0, 330, 160), big("3 TURKEYS.", 0, 490, 170, YELLOW, until=T + .1),
                        big("OUT IN 4 SECONDS.", T + .2, 490, 130, YELLOW)])


def s4():
    """The line out the door: the pigeon, the puppy and Hana with numbered tickets; WAITLIST counts up to 400."""
    p = Pigeon(200, SFLY + 20, .5, seed=.2); p.z = 4
    p.flap = [(.2, .6), (1.6, 1.9)]
    dg = Prop(lambda cv, t: puppy_draw(cv, t, 1.6), 450, SFLY + 60, .6, z=4)
    h = Human(HANA, 760, SFLY + 140, .62, seed=.6, flip=True); h.z = 4
    h.at(-1, pose="phone", expr="sleep").at(1.6, pose="beg", expr="worried", talk=.8)
    sg = Prop(ticket_sign(.2), 400, 1390, 1.0, z=6)
    return Scene(D[4], bg=[(.9, spa)], actors=[p, dg, h, sg, zzz(780, 1180, .2, .8)], fg=[SNF], vig=40,
                 cam=Cam((480, 1300, 1.06), (520, 1300, 1.1)),
                 items=[big("THE LINE:", 0, 330, 170), big("THE WHOLE TOWN.", .4, 500, 150, YELLOW),
                        cap("(everyone ate too much.)", 1.6, 1460, 56, bg=WHITE)])


def s5():
    """The inspector comes back: Mom points, RULE 1: NO AN-; the cat pats the cushion; she sits; instantly asleep. 9 hours."""
    T = 1.5
    cu = Prop(cushion, 400, SFLY + 60, 1.25, z=3)
    m = Human(INSP, 0, SFLY + 60, .72, seed=.8); m.z = 4
    m.x.k = [(0, 200), (T, 240), (T + .3, 200), (99, 210)]
    m.y.k = [(0, SFLY + 60), (T, SFLY + 60), (T + .3, SFLY - 10), (99, SFLY - 10)]
    m.rot.k = [(0, 0), (T, 0), (T + .3, 80), (99, 80)]
    m.at(-1, pose="point", expr="angry", talk=1.2).at(T, pose="idle", expr="sleep")
    m.prop.set(-1, in_hand(clipboard, 30, .7, side=1)); m.prop.set(T, None)
    m.look.k = [(0, (.9, .2))]
    c = Cat(870, SFLY + 40, .44, flip=True, hat="santa", acc=("tie",), seed=.3); c.z = 5
    c.at(-1, expr="stare").at(.9, expr="happy").at(T + .4, expr="smug")
    cb = Prop(clipboard, 0, 0, .7, z=6); cb.x.k = [(0, -400), (T, -400), (T + .01, 200), (T + .4, 120), (99, 120)]
    cb.y.k = [(0, 1400), (T + .01, 1400), (T + .4, SFLY + 90), (99, SFLY + 90)]; cb.rot.k = [(T, 0), (T + .4, 90), (99, 90)]
    return Scene(D[5], bg=[(.9, spa)], actors=[cu, m, cb, c, zzz(600, 1450, T + .4)], fg=[SNF], vig=40,
                 cam=Cam((500, 1330, 1.08), (500, 1320, 1.14), shake=(T + .3, T + .5, 8)),
                 items=[big("THE INSPECTOR", 0, 330, 150, until=T), big("CAME BACK.", .4, 500, 170, YELLOW, until=T),
                        cap("\"RULE 1: NO AN-\"", .9, 660, 60, bg=WHITE, until=T),
                        big("...ZZZ.", T + .2, 360, 220), cap("(she slept 9 hours.)", T + .8, 560, 64, bg=YELLOW)])


def s6():
    """Loop: frame-1 bakery counter framing. Mom, well rested, slams the stamp again: PASSED. Kenji cheers; the cat bows."""
    T = .5
    k = Human(UNI, 660, FLY - 40, .68, seed=.4, flip=True); k.z = 3
    k.at(-1, pose="beg", expr="worried").at(T + .2, pose="cheer", expr="joy", talk=.6)
    k.y.k = [(0, FLY - 40), (T + .2, FLY - 40), (T + .4, FLY - 140), (T + .7, FLY - 40)]
    k.look.k = [(0, (-.9, -.2))]
    cn = Prop(counter, 540, FLY, 1.0, z=5)
    mk = Prop(mark("PASSED", (30, 150, 70), T), 560, TOP - 60, 1.0, z=6)
    m = Human(INSP, 230, FLY + 120, .78, seed=.8); m.z = 6
    m.at(-1, pose="cheer", expr="joy", talk=.6).at(T + .6, pose="hips", expr="smile")
    m.look.k = [(0, (.9, .3))]
    sp = Prop(stamp, 0, 0, .9, z=7)
    sp.x.k = [(0, 500), (T, 560), (99, 560)]; sp.y.k = [(0, 1150), (T - .05, TOP - 30), (T + .5, TOP - 30), (T + 1.0, 1250), (99, 1250)]
    c = Cat(820, TOP - 40, .38, hat="santa", acc=("tie",), seed=.3); c.z = 7; c.at(-1, expr="stare").at(T + .3, expr="smug")
    return Scene(D[6], bg=[(.9, shop)], actors=[k, cn, mk, m, sp, c, pow_(T, 560, TOP - 30, .45), sparkle(T + .2, 600, 1250, seed=9)], fg=[SNF], vig=40,
                 cam=Cam((545, 1300, 1.22), (540, 1300, 1.18), shake=(T, T + .3, 12)),
                 items=[big("SHE WOKE UP NICE.", 0, 330, 150), big("PASSED!", T, 490, 200, YELLOW),
                        CS(["NAP SPA OR BAKERY?", "which do you open? comment"], 1.6, 660, 52)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("carol_of_the_bells", 0, s[1], style="tension", bpm=226)
    m.cue("silent_night", s[1], s[2], style="musicbox", bpm=110, minor=True)
    m.cue("jingle_bells", s[2], s[3], style="sneaky", bpm=200)
    m.cue("we_wish_you", s[3], s[4], style="jolly", bpm=220)
    m.cue("deck_the_halls", s[4], s[5], style="jolly", bpm=232)
    m.cue("silent_night", s[5], s[6], style="musicbox", bpm=124)
    m.cue("joy_to_the_world", s[6], end, style="triumph", bpm=218)
    m.sfx("whoosh", 0, .4); m.sfx("boom", .35, .55); m.sting(.5, "sad", .35); meow(m, 1.3, .3)
    m.sting(s[1] + .5, "sad", .3); m.sting(s[1] + 1.7, "question", .25)
    meow(m, s[2] + .3, .4); m.sting(s[2] + .6, "fanfare", .4)
    m.sfx("pop", s[3] + 1.4, .4); m.sting(s[3] + 1.6, "ding", .35)
    coo(m, s[4] + .3, .45); m.sting(s[4] + 1.0, "chime", .3); m.sting(s[4] + 1.7, "ding", .3)
    m.sting(s[5] + .9, "question", .35); m.sfx("pop", s[5] + 1.8, .4); meow(m, s[5] + 2.0, .3); m.sting(s[5] + 2.3, "sad", .3)
    m.sfx("boom", s[6] + .5, .5); m.sting(s[6] + .6, "fanfare", .45); meow(m, s[6] + 1.2, .35)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.05)


if __name__ == "__main__":
    run("ep112", scenes, score, check="--check" in sys.argv)
