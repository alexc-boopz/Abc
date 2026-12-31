import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import pow_, meow, rays, YELLOW, RED
from ep89 import coo, sparkle
from ep84 import burst
import ep118  # registers "turkish" (Mozart, Rondo alla Turca, 1784)
import ep119  # registers "tell" (Rossini, William Tell finale, 1829)
import ep120  # registers "habanera" (Bizet, Carmen, 1875)

# Part 128: GIVE YOUR MONEY TO A PIGEON! FORMAT: Infomercial. Pays off Part 127's tease ("Kenji's first day as Hana's
# intern, or the pigeon opens a bank"): both. On his first day as Hana's intern, Kenji has to film the late-night ad for
# the pigeon's new bank, COO-OP BANK, in a forest-green marble bank lobby. Hook: Kenji mid-jump, coins flying, the
# pigeon in a banker's visor: "(the bank is one pigeon.)". 0% INTEREST! (he's not interested: the pigeon snores).
# BUT WAIT! FREE TOASTER! (the toast pops, the pigeon eats the gift). THE VAULT: *it's a teacup. ONLY $9.99 flashing.
# FIRST DEPOSIT: Gerald pours in his life savings ($41). LIVE ON AIR, Mochi walks along the counter, stares into the
# camera and pushes the teacup off. BANK: CLOSED. Loop: frame-1 lobby, Mochi sits on the coin pile in the visor while
# Kenji and the pigeon beg: NOW THE CAT IS THE BANK. Ending: Mochi wins. Prompt: would you bank with a cat?

D = [3.1, 3.1, 3.3, 3.0, 3.3, 3.7, 3.4]
FLY = 1700
CTOP = 1420                     # counter top (world y)
FOREST, FOREST_D, GOLD, CREAM, MAROON = (24, 96, 74), (12, 58, 46), (250, 200, 70), (245, 235, 210), (120, 30, 50)
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
COIN = (255, 196, 40)


# ---------------------------------------------------------------- sets
def bank(on_air=True):
    """Forest-green marble bank lobby: gold lattice wallpaper, cream columns, a gold teller grill, a blinking ON AIR light,
    maroon carpet with gold diamonds, a wood counter with gold COO-OP BANK letters."""
    def f(cv, t):
        sky(cv, FOREST, FOREST_D, 0, FLY)
        for i in range(-6, 14):                                  # diamond lattice
            cv.drawPath(poly([(i * 140, 0), (i * 140 + 900, FLY)], close=False), strokep(GOLD, 3, a=45))
            cv.drawPath(poly([(i * 140, 0), (i * 140 - 900, FLY)], close=False), strokep(GOLD, 3, a=45))
        for cx in (-60, 1140):                                   # columns
            draw(cv, rrect(cx - 110, 600, cx + 110, FLY + 40, 8), CREAM, w=7)
            for g in (-60, -20, 20, 60):
                cv.drawPath(poly([(cx + g, 640), (cx + g, FLY)], close=False), strokep(shade(CREAM, .8), 5))
            draw(cv, rrect(cx - 150, 560, cx + 150, 630, 10), shade(CREAM, .95), w=7)
        # teller grill behind counter
        draw(cv, rrect(600, 1080, 1060, CTOP, 6), (40, 120, 95), w=6)
        for gx in range(630, 1060, 45):
            cv.drawPath(poly([(gx, 1090), (gx, CTOP - 10)], close=False), strokep(GOLD, 6))
        draw(cv, rrect(590, 1060, 1070, 1100, 8), GOLD, w=6)
        # ON AIR light
        lit = on_air and int(t * 2.2) % 2 == 0
        draw(cv, rrect(760, 1150, 960, 1230, 16), (230, 40, 50) if lit else (110, 30, 40), w=6)
        if lit: glow(cv, 860, 1190, 130, (255, 60, 60), 70)
        text(cv, "ON AIR", 860, 1210, 52, WHITE if lit else (200, 150, 150))
        # carpet
        ground(cv, FLY - 160, MAROON, shade(MAROON, .6))
        for i in range(-2, 12):
            for j in range(4):
                x, y = i * 120 + (60 if j % 2 else 0), FLY - 100 + j * 110
                draw(cv, poly([(x, y - 22), (x + 30, y), (x, y + 22), (x - 30, y)]), GOLD, w=0, a=110)
    return f


def counter(x0=560, x1=1300, sign=True):
    def f(cv, t):
        draw(cv, rrect(x0, CTOP, x1, FLY + 60, 10), (140, 80, 45), w=8)
        draw(cv, rrect(x0 - 20, CTOP - 20, x1 + 20, CTOP + 26, 8), (180, 110, 60), w=7)
        cv.drawPath(poly([(x0 + 20, CTOP + 60), (x1 - 20, CTOP + 60)], close=False), strokep(GOLD, 6))
        if sign:
            text(cv, "COO-OP BANK", (x0 + min(x1, 900)) / 2, CTOP + 190, 64, GOLD, stroke=6)
    return Prop(f, 0, 0, z=1)


def visor_f(cv, t):
    """Green banker's visor on the pigeon's head (pigeon-local coords, head at (74, -232))."""
    draw(cv, rrect(20, -290, 128, -268, 8), (40, 40, 50), w=4)
    draw(cv, poly([(70, -290), (170, -300), (160, -270), (90, -268)]), (60, 200, 120), w=5, a=220)


def pigeon_v(x, y, s, flip=True, seed=.2, z=3):
    p = Pigeon(x, y, s, flip=flip, seed=seed); p.z = z
    v = Prop(visor_f, x, y, s, flip=flip, z=z + .1)
    return p, v


def coin(cv, x, y, r=26, rot=0.0):
    sq = abs(math.cos(rot))
    draw(cv, ell(x, y, r * max(.25, sq), r), COIN, w=5)
    if sq > .5: text(cv, "$", x, y + r * .4, r * 1.1, (200, 130, 20))


def coin_storm(t0, x, y, n=12, seed=4, spread=420):
    rn = random.Random(seed)
    ps = [(rn.uniform(-1, 1), rn.uniform(-1.4, -.4), rn.uniform(0, 6), rn.uniform(0, .5)) for _ in range(n)]

    def f(cv, t):
        for vx, vy, r, d in ps:
            u = t - t0 - d
            if u < 0 or u > 2.5: continue
            coin(cv, x + vx * spread * u, y + vy * spread * u + 420 * u * u, 28, r + u * 9)
    return Prop(f, 0, 0, z=9)


def sack_hand(cv, hr, hl, t):
    x, y = hr
    draw(cv, blob([(x - 70, y - 10), (x - 20, y - 60), (x + 30, y - 60), (x + 80, y - 10), (x + 60, y + 90), (x - 60, y + 90)]), (200, 170, 110), w=6)
    text(cv, "$", x + 5, y + 70, 80, (120, 80, 40))


def lanyard(cv, t):
    cv.drawPath(poly([(-60, -190), (0, -110), (60, -190)], close=False), strokep((240, 82, 124), 8))
    draw(cv, rrect(-70, -110, 70, -20, 8), WHITE, w=5)
    text(cv, "INTERN", 0, -52, 36, (240, 82, 124))


def sign_0(t0):
    """Big flashing 0% INTEREST! board on an easel."""
    def f(cv, t):
        if t < t0: return
        k = ease_out_back(min(1, (t - t0) / .3))
        cv.save(); cv.scale(k, k)
        cv.drawPath(poly([(-150, 0), (0, -420), (150, 0)], close=False), strokep((120, 70, 40), 12))
        lit = int(t * 5) % 2
        draw(cv, rrect(-230, -620, 230, -300, 20), GOLD if lit else WHITE, w=8)
        text(cv, "0%", 0, -420, 170, RED)
        text(cv, "INTEREST", 0, -330, 70, INK)
        cv.restore()
    return f


def zzz(t0, x, y):
    def f(cv, t):
        if t < t0: return
        for i in range(3):
            u = ((t - t0) * .8 + i / 3) % 1
            text(cv, "z", x + 60 * u + i * 10, y - 200 * u, 50 + 40 * u, WHITE, stroke=6)
    return Prop(f, 0, 0, z=10)


def toaster(t_pop):
    def f(cv, t):
        draw(cv, rrect(-150, -200, 150, 0, 40), (200, 210, 225), w=8)
        cv.drawPath(poly([(-110, -150), (110, -150)], close=False), strokep((240, 250, 255), 10))
        draw(cv, rrect(-100, -214, -20, -196, 6), INK, w=0); draw(cv, rrect(20, -214, 100, -196, 6), INK, w=0)
        draw(cv, rrect(150, -120, 185, -90, 6), (60, 60, 70), w=4)
        if t < t_pop:                                            # toast peeking
            draw(cv, rrect(-95, -250, -25, -200, 10), (230, 170, 90), w=5)
        # FREE ribbon
        cv.save(); cv.rotate(-12)
        draw(cv, rrect(-120, -110, 60, -50, 8), RED, w=5); text(cv, "FREE", -30, -62, 50, WHITE)
        cv.restore()
    return f


def toast_f(cv, t):
    draw(cv, blob([(-50, -60), (0, -80), (50, -60), (50, 50), (-50, 50)]), (230, 170, 90), w=6)
    draw(cv, rrect(-36, -50, 36, 38, 12), (255, 225, 160), w=0)


def teacup(label=True):
    def f(cv, t):
        draw(cv, ell(0, -6, 150, 26), WHITE, w=6)                # saucer
        draw(cv, poly([(-110, -170), (110, -170), (80, -30), (-80, -30)]), (255, 250, 245), w=7)
        cv.drawPath(ell(132, -110, 42, 44), strokep(INK, 22)); cv.drawPath(ell(132, -110, 42, 44), strokep(WHITE, 10))
        draw(cv, ell(0, -170, 110, 22), (230, 220, 210), w=6)
        for dx in (-40, 0, 40):                                 # pink flowers
            cv.drawCircle(dx, -110, 14, fillp((255, 150, 190)))
        if label:
            draw(cv, rrect(-80, -96, 80, -54, 8), GOLD, w=4); text(cv, "VAULT", 0, -63, 38, INK)
    return f


def coins_in_cup(t0):
    def f(cv, t):
        if t < t0: return
        n = min(6, int((t - t0) * 8))
        for i in range(n):
            coin(cv, -70 + i * 28, -180 - (i % 2) * 14, 24, 0)
    return f


def pedestal(cv, t):
    draw(cv, rrect(-130, 0, 130, 360, 10), CREAM, w=7)
    draw(cv, rrect(-170, -20, 170, 30, 10), shade(CREAM, .9), w=7)
    for sx in (-330, 330):                                       # velvet rope posts
        draw(cv, rrect(sx - 14, 80, sx + 14, 360, 6), GOLD, w=5)
        cv.drawCircle(sx, 70, 24, fillp(GOLD))
    cv.drawPath(poly([(-330, 110), (-200, 200), (-130, 150)], close=False), strokep((190, 30, 60), 22))
    cv.drawPath(poly([(330, 110), (200, 200), (130, 150)], close=False), strokep((190, 30, 60), 22))


def jar_hand(t_pour):
    def f(cv, hr, hl, t):
        x, y = hr
        tilt = 0 if t < t_pour - .3 else 110 * smooth(min(1, (t - t_pour + .3) / .3))
        cv.save(); cv.translate(x - 10, y - 320); cv.rotate(tilt)
        draw(cv, rrect(-60, -90, 60, 60, 18), (200, 235, 255), w=6, a=230)
        draw(cv, rrect(-66, -110, 66, -84, 6), (200, 90, 60), w=5)
        for i in range(4): coin(cv, -30 + 20 * i, 30 - 18 * (i % 2), 18, 1.3)
        text(cv, "LIFE SAVINGS", 0, -30, 26, INK, path=CB)
        cv.restore()
    return f


def pour(t0, x, y, y1, n=10):
    def f(cv, t):
        for i in range(n):
            u = (t - t0 - i * .09)
            if 0 <= u < .5:
                coin(cv, x + 10 * math.sin(i * 2), y + (y1 - y) * (u / .5) ** 2, 22, i + u * 8)
    return Prop(f, 0, 0, z=9)


def scatter(t0, x, y, n=16, seed=7):
    rn = random.Random(seed)
    ps = [(rn.uniform(-1, 1), rn.uniform(-1.2, -.3), rn.uniform(0, 6)) for _ in range(n)]

    def f(cv, t):
        u = t - t0
        if u < 0: return
        for vx, vy, r in ps:
            px = x + vx * 600 * min(u, 1.2)
            py = min(FLY + 120, y + vy * 600 * u + 1400 * u * u)
            coin(cv, px, py, 26, r + u * 10 * (py < FLY + 120))
    return Prop(f, 0, 0, z=9)


def coin_pile(cv, t):
    rn = random.Random(2)
    for row in range(5):
        w = 300 - row * 55
        for i in range(int(w / 34)):
            coin(cv, -w + i * 68 + rn.uniform(-6, 6), -20 - row * 34, 30, 0)


def price(t0, x, y, label="$9.99", s=1.0):
    b = burst(label, 120, 170, YELLOW, RED)
    def f(cv, t):
        if t < t0: return
        k = ease_out_back(min(1, (t - t0) / .3)) * (1 + .06 * math.sin(t * 18))
        cv.save(); cv.translate(x, y); cv.rotate(-10 + 6 * math.sin(t * 9)); cv.scale(k * s, k * s)
        if int(t * 6) % 2: b(cv, t)
        else: burst(label, 120, 170, RED, YELLOW)(cv, t)
        text(cv, "ONLY", 0, -100, 46, INK)
        cv.restore()
    return Prop(f, 0, 0, z=11)


# ---------------------------------------------------------------- scenes
def s0(loop=False):
    """Hook: Kenji mid-jump with a sack, coins flying; the pigeon in a visor on the counter. Mochi at the counter end."""
    acts = [counter()]
    p, v = pigeon_v(740, CTOP, .7)
    acts += [p, v]
    k = Human(KENJI, 330, FLY + 80, .78, seed=.4); k.z = 4
    if not loop:
        k.at(-1, pose="cheer", expr="shout", talk=1.6).at(1.5, pose="present", expr="joy", talk=.8)
        k.prop.set(-1, sack_hand)
        k.y.k = [(0, FLY - 40), (.35, FLY + 80), (.45, FLY + 80)]
        k.look.k = [(0, (1, -.3))]
        p.flap = [(.2, .9)]
        c = Cat(910, CTOP, .36, flip=True, seed=.3); c.z = 6; c.at(-1, expr="stare")
        c.look.k = [(0, (-1, -.6)), (1.2, (-1, .2))]
        acts += [k, c, Prop(lanyard, 330, FLY + 80 - 140, .78 / .78, z=5), coin_storm(-.4, 560, 1250)]
        items = [dict(big("GIVE YOUR MONEY", 0, 300, 150), pop=False), dict(big("TO A PIGEON!", 0, 460, 180, YELLOW), pop=False),
                 cap("(the bank is one pigeon.)", 1.4, 640, 58, bg=WHITE)]
        dur = D[0]
    else:
        k.at(-1, pose="beg", expr="sad", talk=.8).at(1.6, pose="beg", expr="worried")
        k.y.k = [(0, FLY - 40), (.35, FLY + 80), (.45, FLY + 80)]
        k.look.k = [(0, (1, -.4))]
        p.x.k = [(0, 620)]; v.x.k = [(0, 620)]; p.s.k = [(0, .6)]; v.s.k = [(0, .6)]
        p.flap = [(0, .6), (1.6, 2.0)]
        pile = Prop(coin_pile, 800, CTOP, 1.0, z=5)
        c = Cat(800, CTOP - 150, .42, flip=True, seed=.3); c.z = 6; c.at(-1, expr="smug").at(1.6, expr="happy")
        c.look.k = [(0, (-1, .3))]
        cv_ = Prop(lambda cv, t: (draw(cv, rrect(-70, -235, 70, -212, 8), (40, 40, 50), w=4),
                                  draw(cv, poly([(-80, -235), (-130, -190), (110, -190), (80, -235)]), (60, 200, 120), w=5, a=220)),
                   800, CTOP - 150, 1.0, z=7)
        acts += [k, pile, c, cv_, Prop(lanyard, 330, FLY + 80 - 140, 1.0, z=5), coin_storm(-.4, 760, 1300, n=8, seed=9)]
        items = [big("NOW THE CAT", 0, 300, 160, until=1.6), big("IS THE BANK.", 0, 460, 170, YELLOW, until=1.6),
                 CS(["WOULD YOU BANK", "WITH A CAT?"], 1.6, 440, 80)]
        dur = D[6]
    return Scene(dur, bg=[(1.0, bank())], actors=acts, vig=60, items=items,
                 cam=Cam((560, 1440, 1.3), (560, 1445, 1.36), shake=(.35, .6, 10)))


def s1():
    """0% INTEREST! The sign pops up flashing; the pigeon falls asleep."""
    acts = [counter()]
    p, v = pigeon_v(780, CTOP, .65); p.at(1.3, rot=-25, move=.4); v.at(1.3, rot=-25, move=.4)
    acts += [p, v, zzz(1.6, 760, 1150)]
    sg = Prop(sign_0(.15), 560, FLY + 40, .9, z=3)
    k = Human(KENJI, 260, FLY + 80, .78, seed=.4); k.z = 4
    k.at(-1, pose="present", expr="joy", talk=1.2).at(1.6, pose="shrug", expr="worried")
    k.look.k = [(0, (1, -.3)), (1.6, (1, -.6))]
    acts += [sg, k, Prop(lanyard, 260, FLY + 80 - 140, 1.0, z=5)]
    return Scene(D[1], bg=[(1.0, bank())], actors=acts, vig=60,
                 cam=Cam((560, 1440, 1.28), (560, 1450, 1.34)),
                 items=[big("0% INTEREST!", .15, 330, 180, YELLOW), cap("(he's not interested.)", 1.5, 520, 60, bg=WHITE)])


def s2():
    """BUT WAIT! FREE TOASTER! The toast pops, the pigeon flaps up and eats the gift."""
    T = 1.5
    acts = [counter()]
    ts = Prop(toaster(T), 700, CTOP, .9, z=3)
    tst = Prop(toast_f, 0, 0, 1.0, z=6)
    tst.x.k = [(0, 630), (T, 630), (T + .5, 760)]; tst.y.k = [(0, CTOP - 190), (T, CTOP - 190), (T + .3, CTOP - 330), (T + .5, CTOP - 300)]
    tst.rot.k = [(T, 0), (T + .5, 200)]
    tst.hidden = [(-9, T), (T + .6, 99)]
    p, v = pigeon_v(920, CTOP, .62)
    for a in (p, v):
        a.x.k = [(0, 920), (T + .1, 920), (T + .5, 820)]; a.y.k = [(0, CTOP), (T + .1, CTOP), (T + .45, CTOP - 230), (T + .9, CTOP)]
    p.flap = [(T, T + 1.0)]
    k = Human(KENJI, 300, FLY + 80, .78, seed=.4); k.z = 4
    k.at(-1, pose="point", expr="shout", talk=1.3).at(T + .5, pose="facepalm", expr="sad")
    k.look.k = [(0, (1, -.3))]
    acts += [ts, p, v, tst, k, Prop(lanyard, 300, FLY + 80 - 140, 1.0, z=5), pow_(T, 640, 1000, .4)]
    return Scene(D[2], bg=[(1.0, bank())], actors=acts, vig=60,
                 cam=Cam((580, 1430, 1.3), (600, 1430, 1.36), shake=(T, T + .25, 10)),
                 items=[big("BUT WAIT!", 0, 300, 170, until=.9), big("FREE TOASTER!", .9, 300, 160, YELLOW),
                        cap("(he ate the gift.)", T + .7, 470, 60, bg=WHITE)])


def s3():
    """Ray close-up: THE VAULT: a teacup on a pedestal behind velvet ropes. Fine print. ONLY $9.99 flashing."""
    pd = Prop(pedestal, 540, 1350, 1.0, z=2)
    cup = Prop(teacup(), 540, 1330, 1.3, z=3)
    cup.y.k = [(0, 1000), (.3, 1330), (.4, 1310), (.5, 1330)]
    return Scene(D[3], bg=[(1.0, rays((40, 140, 100), (250, 220, 120), 540, 1150))],
                 actors=[pd, cup, sparkle(.4, 540, 1200), price(1.0, 790, 1050, s=.9)], vig=60,
                 cam=Cam((540, 1000, 1.0), (540, 1010, 1.06), shake=(.3, .5, 10)),
                 items=[big("THE VAULT:", 0, 330, 180), big("100% SAFE.", .4, 490, 160, YELLOW),
                        cap("*it's a teacup.", 1.5, 640, 54, bg=WHITE)])


def s4():
    """FIRST DEPOSIT: Gerald pours his LIFE SAVINGS jar into the teacup on the counter. Kenji cheers."""
    T = 1.4
    acts = [counter()]
    cup = Prop(teacup(), 760, CTOP, .7, z=3)
    cc = Prop(coins_in_cup(T + .2), 760, CTOP, .7, z=3.5)
    g = Human(GERALD, 980, FLY + 80, .78, flip=True, seed=.7); g.z = 4
    g.x.k = [(0, 1250), (1.0, 980)]; g.at(0, walk=1.0)
    g.at(-1, pose="point", expr="smile").at(T + .6, pose="point", expr="sad")
    g.prop.set(-1, jar_hand(T))
    k = Human(KENJI, 280, FLY + 80, .78, seed=.4); k.z = 4
    k.at(-1, pose="present", expr="joy", talk=1.0).at(T + .4, pose="cheer", expr="joy")
    k.look.k = [(0, (1, -.2))]
    acts += [cup, cc, g, k, Prop(lanyard, 280, FLY + 80 - 140, 1.0, z=5), pour(T, 760, CTOP - 330, CTOP - 120)]
    return Scene(D[4], bg=[(1.0, bank())], actors=acts, vig=60,
                 cam=Cam((600, 1430, 1.28), (600, 1440, 1.33)),
                 items=[big("FIRST DEPOSIT!", 0, 300, 160), cap("(all 41 dollars of it.)", T + .6, 470, 60, bg=WHITE)])


def s5():
    """Counter close-up, live on air: Mochi walks along the counter, stops, stares into the camera, then pushes the
    teacup off. Coins everywhere. BANK: CLOSED."""
    T = 2.0
    acts = [counter(200, 1400, sign=False)]
    cup = Prop(teacup(), 0, 0, .9, z=3)
    cup.x.k = [(0, 660), (T, 660), (T + .5, 860)]; cup.y.k = [(0, CTOP), (T, CTOP), (T + .2, CTOP - 40), (T + .6, FLY + 400)]
    cup.rot.k = [(T, 0), (T + .6, 140)]
    cc = Prop(coins_in_cup(-1), 0, 0, .9, z=3.5)
    cc.x.k = cup.x.k; cc.y.k = cup.y.k; cc.rot.k = cup.rot.k
    c = Cat(0, CTOP, .55, seed=.3); c.z = 5
    c.x.k = [(0, 60), (1.0, 380), (T - .2, 380), (T, 450)]
    c.at(0, walk=1.0).at(-1, expr="neutral").at(1.0, expr="stare").at(T + .3, expr="smug")
    c.look.k = [(0, (1, 0)), (1.0, (0, 0)), (T + .3, (1, .4))]
    acts += [cup, cc, c, scatter(T + .3, 860, CTOP - 80), pow_(T + .5, 860, 1700, .6)]
    return Scene(D[5], bg=[(1.0, bank())], actors=acts, vig=70,
                 cam=Cam((560, 1400, 1.45), (580, 1420, 1.5), shake=(T + .5, T + .9, 14)),
                 items=[big("LIVE ON AIR...", 0, 300, 160, until=T + .2), cap("(he looked right at us.)", 1.1, 470, 56, bg=WHITE, until=T + .2),
                        big("BANK: CLOSED.", T + .5, 330, 180, RED)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s0(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("turkish", 0, s[1], style="jolly", bpm=210)
    m.cue("turkish", s[1], s[2], style="musicbox", bpm=180)
    m.cue("tell", s[2], s[3], style="triumph", bpm=200)
    m.cue("tell", s[3], s[4], style="jolly", bpm=190)
    m.cue("turkish", s[4], s[5], style="jolly", bpm=220)
    m.cue("habanera", s[5], s[6], style="sneaky", bpm=150, minor=True)
    m.cue("turkish", s[6], end, style="jolly", bpm=210)
    m.sfx("boom", .35, .4); coo(m, .4, .6, f0=420); m.sting(1.4, "ding", .3); meow(m, 2.3, .3)
    m.sting(s[1] + .2, "fanfare", .4); coo(m, s[1] + 1.4, .4, f0=260); m.sting(s[1] + 1.6, "sad", .35)
    m.sting(s[2] + .1, "fanfare", .35); m.sfx("pop", s[2] + 1.5, .6); coo(m, s[2] + 1.8, .5); m.sting(s[2] + 2.2, "sad", .35)
    m.sfx("whoosh", s[3] + .1, .4); m.sfx("slam", s[3] + .3, .5); m.sting(s[3] + .5, "chime", .35); m.sting(s[3] + 1.5, "question", .3)
    m.sfx("pop", s[4] + 1.6, .3); m.sfx("pop", s[4] + 1.8, .3); m.sting(s[4] + 1.9, "ding", .35)
    meow(m, s[5] + 1.4, .4); m.sfx("whoosh", s[5] + 2.0, .4); m.sfx("boom", s[5] + 2.5, .6); m.sting(s[5] + 2.6, "sad", .5)
    for a in (2.6, 2.75, 2.9, 3.05): m.sfx("pop", s[5] + a, .25)
    m.sfx("boom", s[6] + .35, .4); meow(m, s[6] + 1.6, .4); m.sting(s[6] + 1.6, "question", .35)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep128", scenes, score, check="--check" in sys.argv)
