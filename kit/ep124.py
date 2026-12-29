import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo
from ep121 import tub_back, tub_front
from ep123 import exam, table, VET, SKENJI, duck_in_hand
import ep119  # registers "tell" (William Tell finale)
import ep115  # registers "can_can"

# Part 124: THE PIGEON TOOK MY BATH. FORMAT: Pigeon rivalry. Pays off Part 123's vote (who gets the bath?): nobody
# voted, so Mochi picked: KENJI. Kenji finally relaxes in the vet's bubble tub ("FINALLY. ME TIME.") -> the pigeon
# cannonballs in: "...COO." (he booked it first). BATH DUEL, round 1: biggest splash -> the pigeon flaps and a wave
# wipes Kenji out (kenji 0, pigeon 1). In a new pink spa set the pigeon has opened "COO SPA" in Kenji's tub, Mochi is
# the first customer. Dr. Hana brings the bill: 400 TUNA, and everyone looks at Kenji. Back to the frame-1 exam room
# framing (loops): Kenji's new job is scrubbing the pigeon. Ending: the pigeon wins. Prompt: who wins round 2?

music.CAROLS["row_boat"] = dict(meter=3, tonic=0, melody=music.mel(   # "Row, Row, Row Your Boat" (1852)
    "C5:1.5 C5:1.5 C5:1 D5:.5 E5:1.5 E5:1 D5:.5 E5:1 F5:.5 G5:3 "
    "C6:.5 C6:.5 C6:.5 G5:.5 G5:.5 G5:.5 E5:.5 E5:.5 E5:.5 C5:.5 C5:.5 C5:.5 G5:1 F5:.5 E5:1 D5:.5 C5:3"),
    chords=music.chords("C:6 C:3 G:3 C:3 F:3 G:3 C:3"))

D = [3.2, 3.2, 3.4, 3.4, 3.2, 4.4]
FLY = 1700
PINK, ROSE, MINT, AQUA = (255, 190, 215), (240, 110, 160), (150, 230, 200), (90, 200, 235)
TKENJI = dict(KENJI, top=(140, 215, 250), top_sh=(105, 180, 225), pants=(140, 215, 250), hood=False)   # bath robe
TUBY = FLY - 330


# ---------------------------------------------------------------- props + sets
def tub(x, y, s=.55, z0=2):
    return Prop(tub_back, x, y, s, z=z0), Prop(tub_front, x, y, s, z=z0 + 4)


def turban(cv, t):
    """Towel turban for the pigeon, origin at the head centre."""
    draw(cv, blob([(-70, 10), (-80, -40), (-30, -90), (40, -95), (85, -40), (70, 10)]), (255, 255, 255), w=6)
    for k in range(3):
        cv.drawPath(poly([(-55 + k * 10, -10 - k * 25), (60 - k * 10, -20 - k * 25)], close=False), strokep((225, 225, 235), 6))


def wave(t0):
    """A big blue wave curling from right to left."""
    def f(cv, t):
        u = (t - t0) / .7
        if u < 0: return
        x = 1400 - 1900 * min(1, u)
        a = max(0, 1 - max(0, u - 1) * 2)
        if a <= 0: return
        p = blob([(x, 1950), (x + 40, 1300), (x + 200, 950), (x + 420, 900), (x + 560, 1020), (x + 470, 1080),
                  (x + 380, 1010), (x + 300, 1120), (x + 420, 1450), (x + 700, 1950)])
        draw(cv, p, AQUA, w=10, a=int(255 * a))
        for i in range(5):
            cv.drawPath(ell(x + 120 + i * 90, 940 + 25 * math.sin(i * 2 + t * 6), 34, 26), fillp(WHITE, int(230 * a)))
    return Prop(f, 0, 0, z=9)


def drops(t0, x, y, n=10):
    def f(cv, t):
        u = t - t0
        if not 0 <= u < 1.0: return
        for i in range(n):
            a = -math.pi * (0.1 + 0.8 * i / (n - 1))
            r = 520 * u
            cv.drawPath(ell(x + r * math.cos(a), y + r * math.sin(a) + 900 * u * u, 18, 26), fillp(AQUA, int(255 * (1 - u))))
    return Prop(f, 0, 0, z=9)


def flying_duck(t0, x0, y0, x1, y1):
    p = Prop(lambda cv, t: duck_in_hand(cv, (0, 0), (0, 0), t), 0, 0, 1.4, z=9)
    p.x.k = [(t0, x0), (t0 + .9, x1)]
    p.y.k = [(t0, y0), (t0 + .45, y0 - 380), (t0 + .9, y1)]
    p.rot.k = [(t0, 0), (t0 + .9, 300)]
    return p


def spa(cv, t):
    """Pink spa: mint tile wall, bamboo, candles, a round window with steam, pink tile floor."""
    sky(cv, PINK, shade(PINK, .9), 0, FLY - 100)
    for j in range(0, FLY - 100, 90):
        cv.drawPath(poly([(0, j), (W, j)], close=False), strokep(shade(PINK, .86), 4))
    for i in range(0, W, 90):
        cv.drawPath(poly([(i + (i // 90 % 2) * 45, 0), (i + (i // 90 % 2) * 45, FLY - 100)], close=False), strokep(shade(PINK, .9), 3))
    draw(cv, rrect(0, 1100, W, 1180, 0), MINT, w=6)                           # mint band
    draw(cv, ell(780, 760, 150, 150), (255, 250, 240), w=10)                   # round window + steam
    cv.save(); cv.clipPath(ell(780, 760, 140, 140), doAntiAlias=True)
    sky(cv, (170, 220, 255), (240, 250, 255), 600, 920)
    for k in range(4):
        cv.drawPath(ell(700 + k * 60, 820 - ((t * 60 + k * 50) % 260), 50, 30), fillp(WHITE, 150))
    cv.restore()
    for x in (70, 150):                                                        # bamboo
        for j in range(6):
            draw(cv, rrect(x, 900 + j * 130, x + 46, 1020 + j * 130, 10), (120, 190, 90), w=5)
    for x in (900, 980):                                                       # candles
        draw(cv, rrect(x - 22, 1040, x + 22, 1100, 6), WHITE, w=5)
        fl = 6 * math.sin(t * 9 + x)
        cv.drawPath(ell(x + fl * .3, 1020, 10, 18 + fl), fillp((255, 190, 60)))
        glow(cv, x, 1020, 50, (255, 220, 120), a=90)
    ground(cv, FLY - 100, (250, 160, 190), (220, 120, 160))
    for i in range(0, W + 200, 130):
        cv.drawPath(poly([(i, FLY - 100), (i - 120, H)], close=False), strokep((235, 135, 175), 6))


def spa_sign(cv, t):
    draw(cv, rrect(-230, -120, 230, 120, 24), WHITE, w=8)
    text(cv, "COO SPA", 0, -30, 84, ROSE, stroke=0)
    text(cv, "BATHS: 5 TUNA", 0, 70, 50, INK)


def receipt(t0):
    def f(cv, hr, hl, t):
        x, y = (hr[0] + hl[0]) / 2, (hr[1] + hl[1]) / 2
        L = 40 + 520 * smooth(min(1, max(0, (t - t0) / .5)))
        draw(cv, rrect(x - 80, y - 40, x + 80, y - 40 + L, 6), (255, 255, 250), w=5)
        for k in range(int(L // 60)):
            cv.drawPath(poly([(x - 55, y + k * 60), (x + 55, y + k * 60)], close=False), strokep((180, 180, 190), 6))
    return f


def brush_in_hand(cv, hr, hl, t):
    x, y = hr
    dx = 30 * math.sin(t * 14)
    cv.drawPath(poly([(x, y), (x + 60 + dx, y - 90)], close=False), strokep((190, 125, 70), 16))
    draw(cv, rrect(x + 30 + dx, y - 135, x + 130 + dx, y - 95, 10), (240, 120, 160), w=5)
    for i in range(5):
        cv.drawPath(poly([(x + 40 + dx + i * 20, y - 95), (x + 40 + dx + i * 20, y - 70)], close=False), strokep(INK, 4))


def bubbles_up(x, y):
    def f(cv, t):
        for i in range(7):
            u = (t * .6 + i / 7) % 1
            cv.drawPath(ell(x + 120 * math.sin(i * 2.1 + t), y - 500 * u, 20 + 8 * i % 3, 20 + 8 * i % 3), fillp(WHITE, int(200 * (1 - u))))
            draw(cv, ell(x + 120 * math.sin(i * 2.1 + t), y - 500 * u, 20 + 8 * i % 3, 20 + 8 * i % 3), None, w=3, a=int(200 * (1 - u)))
    return Prop(f, 0, 0, z=8)


# ---------------------------------------------------------------- scenes
def s0(loop=False):
    """Hook: Kenji splashes happily in the bubble tub on the exam table, a rubber duck flies.
    Loop: same framing, the pigeon is in the tub (turban) and Kenji scrubs him."""
    tb = Prop(table, 700, FLY + 60, 1.0, z=1)
    tbk, tfr = tub(640, TUBY, .62)
    c = Cat(250, FLY + 220, .5, seed=.3); c.z = 8
    c.look.k = [(0, (.9, -.5))]
    if not loop:
        k = Human(TKENJI, 620, TUBY - 20, .62, seed=.4); k.z = 4
        k.at(-1, pose="cheer", expr="joy", talk=.5).at(1.6, pose="wave", expr="smile")
        k.rot.k = [(i * .3, 4 if i % 2 else -4) for i in range(12)]
        c.at(-1, expr="smug").at(1.9, expr="happy")
        items = [dict(big("MOCHI PICKED:", 0, 300, 180), pop=False), dict(big("KENJI.", 0, 490, 240, YELLOW), pop=False),
                 cap("(you didn't vote.)", .7, 700, 60, bg=WHITE, until=1.9),
                 cap("(the cat voted twice.)", 1.9, 700, 60, bg=(160, 240, 220))]
        return Scene(D[0], bg=[(.9, exam)], actors=[tb, tbk, tfr, k, c, flying_duck(-.3, 760, TUBY - 260, 980, FLY + 120),
                                                   drops(-.2, 640, TUBY - 160), bubbles_up(640, TUBY - 160)],
                     vig=30, items=items, cam=Cam((600, 1140, 1.12), (605, 1150, 1.17)))
    p = Pigeon(640, TUBY - 110, .6, flip=True, seed=.2); p.z = 4
    tu = Prop(turban, 640 - 42, TUBY - 110 - 232 * .6 - 20, .6, z=5)
    k = Human(SKENJI, 0, 0, .6, seed=.4); k.z = 7
    k.x.k = [(0, 330)]; k.y.k = [(0, FLY + 40)]
    k.at(-1, pose="hold", expr="sad", prop=brush_in_hand)
    k.look.k = [(0, (.9, -.4))]
    c.at(-1, expr="smug").at(2.6, expr="happy")
    items = [big("NEW JOB:", 0, 300, 190, until=2.0), big("PIGEON WASHER.", 0, 480, 160, YELLOW, until=2.0),
             cap("(he still isn't clean.)", .9, 660, 58, bg=WHITE, until=2.0),
             big("ROUND 2?", 2.0, 300, 220), CS(["KENJI or THE PIGEON?", "COMMENT BELOW"], 2.4, 520, 70)]
    return Scene(D[5], bg=[(.9, exam)], actors=[tb, tbk, tfr, p, tu, k, c, bubbles_up(700, TUBY - 160)], vig=30, items=items,
                 cam=Cam((600, 1140, 1.12), (605, 1150, 1.17)))


def s1():
    """Closer: Kenji relaxes, FINALLY. ME TIME. -> the pigeon cannonballs into the tub. ...COO."""
    T = 1.2
    tb = Prop(table, 700, FLY + 60, 1.0, z=1)
    tbk, tfr = tub(640, TUBY, .62)
    k = Human(TKENJI, 560, TUBY - 20, .62, seed=.4); k.z = 4
    k.at(-1, pose="think", expr="sleep", talk=.9).at(T, pose="panic", expr="shock")
    k.look.k = [(0, (.9, -.3))]
    p = Pigeon(0, 0, .6, flip=True, seed=.2); p.z = 5
    p.x.k = [(0, 900), (T, 760)]; p.y.k = [(0, 300), (T, TUBY - 110)]; p.rot.k = [(0, -40), (T, 0)]
    p.flap = [(0, T)]
    return Scene(D[1], bg=[(.9, exam)], actors=[tb, tbk, tfr, k, p, pow_(T, 760, TUBY - 160, .6), drops(T, 700, TUBY - 160, 12)],
                 vig=30, cam=Cam((620, 1150, 1.22), (630, 1160, 1.28), shake=(T, T + .25, 12)),
                 items=[big("\"FINALLY.", 0, 300, 200, until=T), big("ME TIME.\"", .3, 480, 200, until=T),
                        big("\"...COO.\"", T + .1, 300, 240, YELLOW), cap("(he booked it first.)", T + .6, 500, 64, bg=WHITE)])


def s2():
    """Close-up on aqua rays: BATH DUEL, round 1: biggest splash. The pigeon flaps, a wave wipes Kenji out."""
    T = 1.5
    k = Human(TKENJI, 300, 2250, 1.0, seed=.4); k.z = 3
    k.at(-1, pose="cheer", expr="intense", talk=.6).at(T + .2, pose="panic", expr="shock")
    k.look.k = [(0, (.9, 0))]
    k.x.k = [(0, 300), (T + .2, 300), (T + .7, -500)]; k.rot.k = [(T + .2, 0), (T + .7, -60)]
    p = Pigeon(820, 2000, .95, flip=True, seed=.2); p.z = 4
    p.expr = Steps("angry")
    p.flap = [(T - .2, T + 1.2)]
    return Scene(D[2], bg=[(1.0, rays((30, 130, 190), (90, 200, 235), 540, 1300))],
                 actors=[k, p, drops(.5, 300, 1500, 6), wave(T)], vig=30,
                 cam=Cam((540, 1300, 1.0), (540, 1310, 1.06), shake=(T + .2, T + .6, 14)),
                 items=[big("ROUND 1:", 0, 300, 190, until=T + .2), big("BIGGEST SPLASH.", 0, 480, 150, YELLOW, until=T + .2),
                        big("KA-SPLOOSH.", T + .2, 300, 200, YELLOW), cap("(kenji: 0. pigeon: 1.)", T + .8, 500, 64, bg=WHITE)])


def s3():
    """New pink spa: the pigeon (turban) runs COO SPA in Kenji's tub; Mochi is the first customer.
    Kenji walks in wrapped in his robe and freezes."""
    tbk, tfr = tub(560, FLY + 40, .9)
    p = Pigeon(520, FLY - 150, .8, flip=True, seed=.2); p.z = 4
    tu = Prop(turban, 520 - 56, FLY - 150 - 232 * .8 - 26, .8, z=5)
    c = Cat(900, FLY + 200, .45, flip=True, seed=.3); c.z = 9
    c.at(-1, expr="sleep").at(2.2, expr="smug")
    sg = Prop(spa_sign, 760, 1290, .7, z=1)
    k = Human(TKENJI, 0, 0, .55, seed=.4); k.z = 8
    k.x.k = [(0, -100), (1.1, 260)]; k.y.k = [(0, FLY + 180)]
    k.at(-1, pose="idle", expr="neutral", walk=1.1).at(1.1, pose="panic", expr="shock")
    k.look.k = [(0, (.9, -.3))]
    return Scene(D[3], bg=[(.9, spa)], actors=[sg, tbk, tfr, p, tu, c, k, bubbles_up(560, FLY - 260)], vig=30,
                 cam=Cam((560, 1300, 1.02), (540, 1300, 1.08)),
                 items=[big("THE PIGEON", 0, 300, 190), big("OPENED A SPA.", .2, 480, 170, YELLOW),
                        cap("(in kenji's bath.)", 1.2, 660, 60, bg=WHITE, until=2.2),
                        cap("(customer #1: the cat.)", 2.2, 660, 60, bg=(160, 240, 220))])


def s4():
    """Spa: Dr. Hana marches in and unrolls the bill: 400 TUNA. Kenji facepalms."""
    T = 1.1
    hana = Human(VET, 0, 0, .6, flip=True, seed=.7); hana.z = 6
    hana.x.k = [(0, 1300), (1.0, 830)]; hana.y.k = [(0, FLY + 60)]
    hana.at(-1, pose="point", expr="angry", walk=1.0, talk=.5).at(T, pose="present", expr="smug", prop=receipt(T), talk=.6)
    hana.look.k = [(0, (-.8, 0))]
    k = Human(TKENJI, 280, FLY + 80, .6, seed=.4); k.z = 7
    k.at(-1, pose="shrug", expr="worried").at(T + .9, pose="facepalm", expr="sad")
    k.look.k = [(0, (.9, 0))]
    p = Pigeon(560, FLY - 200, .55, flip=True, seed=.2); p.z = 3
    p.flap = [(T + .9, T + 1.6)]
    tu = Prop(turban, 560 - 38, FLY - 200 - 232 * .55 - 18, .55, z=4)
    tbk, tfr = tub(560, FLY - 100, .62, z0=1)
    return Scene(D[4], bg=[(.9, spa)], actors=[tbk, tfr, p, tu, hana, k], vig=30,
                 cam=Cam((560, 1300, 1.02), (540, 1300, 1.07), shake=(T, T + .2, 8)),
                 items=[big("THE BILL:", 0, 300, 200), big("400 TUNA.", T, 480, 210, YELLOW),
                        cap("(guess who's paying.)", T + .9, 660, 60, bg=WHITE)])


scenes = [s0(), s1(), s2(), s3(), s4(), s0(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("row_boat", 0, s[1], style="jolly", bpm=200)
    m.cue("row_boat", s[1], s[1] + 1.2, style="musicbox", bpm=120)
    m.cue("tell", s[1] + 1.2, s[2], style="tension", bpm=230, minor=True)
    m.cue("tell", s[2], s[3], style="triumph", bpm=240)
    m.cue("can_can", s[3], s[4], style="sneaky", bpm=200)
    m.cue("row_boat", s[4], s[5], style="sneaky", bpm=180, minor=True)
    m.cue("row_boat", s[5], end, style="jolly", bpm=210)
    m.sfx("pop", .1, .3); m.sfx("whoosh", .0, .3); m.sting(.7, "ding", .3); meow(m, 1.9, .45)
    m.sfx("whoosh", s[1] + .5, .4); m.sfx("boom", s[1] + 1.2, .5); m.sting(s[1] + 1.3, "sad", .35); coo(m, s[1] + 1.4, .55)
    m.sfx("pop", s[2] + .5, .3); m.sfx("whoosh", s[2] + 1.4, .5); m.sfx("boom", s[2] + 1.7, .5); m.bed("rain", s[2] + 1.5, s[2] + 2.6, .4)
    m.sting(s[2] + 2.3, "fanfare", .3)
    m.sting(s[3] + 1.1, "question", .35); coo(m, s[3] + 1.6, .4, f0=420); meow(m, s[3] + 2.3, .4)
    m.sfx("slam", s[4] + .05, .3); m.sfx("scratch", s[4] + 1.1, .3); m.sting(s[4] + 1.2, "sad", .4); coo(m, s[4] + 2.0, .45)
    m.sting(s[5] + .9, "ding", .3); m.sting(s[5] + 2.1, "question", .4); coo(m, s[5] + 3.0, .4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .2)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep124", scenes, score, check="--check" in sys.argv)
