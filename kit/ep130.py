import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import pow_, meow, rays, YELLOW, RED
from ep89 import coo, sparkle
import ep116  # registers "lullaby" (Brahms, Wiegenlied, 1868) and "ode"
import ep117  # registers "nachtmusik" (Mozart, 1787) and "minuet"
import ep119  # registers "entertainer" (Joplin, 1902) and "tell" (Rossini, 1829)
import ep120  # registers "habanera" (Bizet, 1875)

# Part 130: I LIVE WITH GERALD NOW. FORMAT: Mochi's POV. Pays off Part 129's tease ("Kenji tries to get Mochi back
# from Gerald's apartment"). Told by Mochi in first-person captions, camera at cat height, in Gerald's fancy
# apartment. Hook: Gerald fanning the cat on a velvet cushion, a shrimp flying in. Kenji's face at the 3rd-floor
# window with a COME HOME sign -> his ladder tips, he drops out of frame (2nd floor now). DING DONG: Kenji in a fake
# mustache with a TUNA PIZZA. Close-up: tuna pizza or the heated pillow? The cat picks BOTH: Kenji moves in, and
# both humans fan the cat. Ending: Mochi wins. Loop: the frame-1 framing, now with two fans; the pigeon eyes the
# pizza. Prompt: one human or two?

D = [3.2, 3.4, 3.4, 3.0, 3.4, 3.6]
FLY = 1700
BURG, CREAM, GOLD, MINT, MUST, SKY = (128, 36, 58), (245, 230, 200), (230, 188, 80), (110, 215, 185), (226, 176, 60), (150, 205, 255)
PARQ = (170, 110, 62)
WIN = (360, 620, 760, 1300)      # lounge window glass
STX, STY = 600, FLY + 170        # stool (the cat's throne)


# ---------------------------------------------------------------- sets
def lounge(cv, t):
    """Gerald's fancy lounge: burgundy wall with gold pinstripes, a cream wainscot, a tall arched window onto a
    sunny city, a gold-framed portrait of Gerald, a swaying potted palm and a herringbone parquet floor."""
    sky(cv, BURG, shade(BURG, .85), 0, FLY - 100)
    for i in range(0, W + 120, 120):
        cv.drawRect(skia.Rect(i, 0, i + 5, 1300), fillp(GOLD, 90))
    x0, y0, x1, y1 = WIN
    arch = skia.Path(); arch.moveTo(x0, y1); arch.lineTo(x0, y0 + 200)
    arch.arcTo(skia.Rect(x0, y0, x1, y0 + 400), 180, 180, False); arch.lineTo(x1, y1); arch.close()
    cv.save(); cv.clipPath(arch, doAntiAlias=True)
    sky(cv, SKY, (225, 242, 255), y0, y1); clouds(cv, t, y=760, a=230, speed=22)
    skyline(cv, t, base=1250, col=(120, 150, 200), lit=(255, 240, 190))
    cv.restore()
    cv.drawPath(arch, strokep(GOLD, 18)); cv.drawPath(arch, strokep(INK, 5))
    # portrait of Gerald (bald, grey mustache, monocle)
    draw(cv, rrect(70, 700, 290, 980, 10), GOLD, w=8)
    draw(cv, rrect(92, 722, 268, 958, 4), (60, 90, 80), w=3)
    draw(cv, ell(180, 830, 56, 64), (250, 205, 170), w=4)
    draw(cv, blob([(140, 870), (180, 858), (220, 870), (200, 885), (180, 878), (160, 885)]), (200, 200, 200), w=3)
    cv.drawPath(ell(202, 818, 16, 16), strokep(GOLD, 5))
    draw(cv, rrect(120, 900, 240, 958, 20), (40, 40, 60), w=3)
    # palm
    for i in range(5):
        a = -2.4 + i * .45 + .05 * math.sin(t * 1.6 + i)
        tip = (970 + 230 * math.cos(a), 900 + 230 * math.sin(a))
        draw(cv, blob([(970, 900), ((970 + tip[0]) / 2 + 30, (900 + tip[1]) / 2 - 30), tip, ((970 + tip[0]) / 2 - 30, (900 + tip[1]) / 2 + 20)]), (70, 160, 90), w=5)
    cv.drawPath(poly([(970, 900), (975, 1200)], close=False), strokep((110, 80, 50), 14))
    draw(cv, poly([(900, 1200), (1050, 1200), (1030, 1330), (920, 1330)]), (210, 110, 70), w=6)
    lower(cv, t)


def lower(cv, t):
    """Wainscot, parquet and rug (drawn again in front of Kenji at the window)."""
    wainscot(cv, t)
    ground(cv, FLY - 100, PARQ, shade(PARQ, .7))
    for j in range(7):
        y = FLY - 100 + j * 60
        for i in range(-2, 14):
            x = i * 100 + (j % 2) * 50
            cv.drawPath(poly([(x, y), (x + 50, y + 60)], close=False), strokep(shade(PARQ, .78), 4))
    draw(cv, ell(600, FLY + 180, 430, 80), (60, 110, 170), w=6)


def wainscot(cv, t):
    cv.drawRect(skia.Rect(-400, 1300, W + 400, FLY - 100), fillp(CREAM))
    cv.drawPath(poly([(-400, 1300), (W + 400, 1300)], close=False), strokep(INK, 6))
    cv.drawRect(skia.Rect(-400, 1296, W + 400, 1316), fillp(GOLD))
    for i in range(-1, 6):
        cv.drawPath(rrect(i * 230 + 30, 1345, i * 230 + 200, FLY - 140, 8), strokep(shade(CREAM, .8), 6))


def hall(cv, t):
    """Gerald's mustard entry hall: a deep-green front door (peephole, brass knocker), a coat stand with
    a bowler hat, a GERALD doormat."""
    sky(cv, MUST, shade(MUST, .88), 0, FLY - 100)
    for i in range(0, W + 90, 90):
        cv.drawPath(poly([(i, 0), (i, FLY - 100)], close=False), strokep(shade(MUST, .92), 22))
    # doorway (the landing outside: cool grey)
    cv.save(); cv.clipPath(rrect(380, 640, 780, FLY - 100, 4), doAntiAlias=True)
    sky(cv, (150, 160, 180), (110, 120, 140), 640, FLY - 100)
    cv.drawRect(skia.Rect(380, 1350, 780, FLY - 100), fillp((90, 95, 110)))
    cv.restore()
    cv.drawPath(rrect(362, 622, 798, FLY - 92, 6), strokep(CREAM, 24)); cv.drawPath(rrect(350, 610, 810, FLY - 86, 6), strokep(INK, 5))
    # coat stand + bowler
    cv.drawPath(poly([(150, 900), (150, FLY - 100)], close=False), strokep((110, 70, 40), 16))
    for sd in (-1, 1): cv.drawPath(poly([(150, 940), (150 + sd * 60, 900)], close=False), strokep((110, 70, 40), 10))
    draw(cv, ell(150, 880, 80, 16), (40, 40, 45), w=5); draw(cv, blob([(95, 880), (110, 815), (150, 800), (190, 815), (205, 880)]), (40, 40, 45), w=5)
    draw(cv, blob([(100, 960), (150, 940), (200, 960), (215, 1250), (85, 1250)]), (150, 60, 70), w=6)
    ground(cv, FLY - 100, (150, 90, 70), (110, 70, 55))
    draw(cv, rrect(400, FLY - 70, 760, FLY + 20, 10), (120, 160, 90), w=6)
    text(cv, "GERALD", 580, FLY - 2, 56, CREAM)


def front_door(t_open):
    """Deep-green door swinging open on its left hinge."""
    def f(cv, t):
        k = smooth(min(1, max(0, (t - t_open) / .35)))
        w = 400 * (1 - k) + 60 * k
        draw(cv, poly([(0, 0), (w, 30 * k), (w, 990 - 30 * k), (0, 1020)]), (30, 110, 80), w=8)
        if k < .5:
            cv.drawCircle(w - 40, 520, 16, fillp(GOLD)); cv.drawPath(ell(w - 40, 520, 16, 16), strokep(INK, 4))
            cv.drawCircle(w / 2, 260, 14, fillp((30, 30, 40)))
            cv.drawPath(ell(w / 2, 360, 36, 36), strokep(GOLD, 9))
    return Prop(f, 380, 640, 1.0, z=6)


def ding_dong(t0, x=560, y=520):
    def f(cv, t):
        u = t - t0
        if 0 <= u < 1.0:
            for i, s in enumerate(("DING", "DONG")):
                if u > i * .3: text(cv, s, x + i * 140 - 70, y - 40 * (u - i * .3) + i * 80, 96, (255, 80, 110), stroke=12, scol=WHITE)
    return Prop(f, 0, 0, z=10)


# ---------------------------------------------------------------- props
def stool(cv, t):
    """A low gold stool with a mint velvet cushion (origin at the floor)."""
    for sd in (-1, 1):
        cv.drawPath(poly([(sd * 120, 0), (sd * 100, -150)], close=False), strokep(INK, 26))
        cv.drawPath(poly([(sd * 120, 0), (sd * 100, -150)], close=False), strokep(GOLD, 14))
    draw(cv, rrect(-160, -190, 160, -140, 14), GOLD, w=6)
    draw(cv, blob([(-190, -180), (-150, -250), (0, -268), (150, -250), (190, -180), (0, -160)]), MINT, w=6)
    for sd in (-1, 1): draw(cv, ell(sd * 190, -185, 18, 22), GOLD, w=4)


def fan_hand(cv, hr, hl, t):
    """A big palm-leaf fan waving in the right hand."""
    x, y = hr
    a = 28 * math.sin(t * 7)
    cv.save(); cv.translate(x, y); cv.rotate(-30 + a)
    cv.drawPath(poly([(0, 0), (0, -170)], close=False), strokep(INK, 14)); cv.drawPath(poly([(0, 0), (0, -170)], close=False), strokep((150, 100, 50), 8))
    leaf = blob([(0, -160), (-130, -240), (-150, -360), (-60, -440), (0, -450), (60, -440), (150, -360), (130, -240)])
    draw(cv, leaf, (120, 200, 110), w=6)
    for k in range(-3, 4):
        cv.drawPath(poly([(0, -170), (k * 42, -430 + abs(k) * 20)], close=False), strokep((80, 150, 80), 5))
    cv.restore()


def sign_hand(cv, hr, hl, t):
    """COME HOME cardboard sign held in both hands."""
    x = (hr[0] + hl[0]) / 2; y = min(hr[1], hl[1])
    cv.save(); cv.translate(x, y + 5); cv.rotate(4 * math.sin(t * 3))
    draw(cv, rrect(-240, -55, 240, 50, 10), (215, 170, 110), w=7)
    text(cv, "COME HOME", 0, 30, 78, RED, path=ANTON)
    cv.restore()


def pizza_box(open_=False):
    def f(cv, t):
        if open_:
            draw(cv, poly([(-170, -40), (170, -40), (150, -230), (-150, -230)]), (230, 205, 160), w=6)
            draw(cv, ell(0, -20, 150, 40), (240, 170, 70), w=5)
            for dx in (-80, -10, 60):
                draw(cv, blob([(dx - 20, -30), (dx + 20, -36), (dx + 40, -20), (dx, -8)]), (255, 140, 150), w=3)
        draw(cv, rrect(-170, -40, 170, 20, 6), (230, 205, 160), w=6)
        if not open_:
            draw(cv, rrect(-170, -70, 170, -40, 6), (240, 215, 170), w=6)
            text(cv, "TUNA", 0, -2, 46, RED)
    return f


def pizza_hand(cv, hr, hl, t):
    x = (hr[0] + hl[0]) / 2; y = min(hr[1], hl[1]) + 20
    cv.save(); cv.translate(x, y); pizza_box()(cv, t); cv.restore()


def fan_pair_hand(cv, hr, hl, t):
    fan_hand(cv, hr, hl, t + .4)


def shrimp(t0, a, b, h=300):
    """A shrimp treat flying in an arc from a to b, landing at t0 + .6."""
    def f(cv, t):
        u = min(1, max(0, (t - t0) / .6))
        x = a[0] + (b[0] - a[0]) * u; y = a[1] + (b[1] - a[1]) * u - h * 4 * u * (1 - u)
        cv.save(); cv.translate(x, y); cv.rotate(u * 360 if u < 1 else 0)
        draw(cv, blob([(-40, 0), (-20, -28), (20, -30), (40, -8), (26, 14), (-10, 18)]), (255, 150, 120), w=5)
        for k in range(3): cv.drawPath(poly([(-14 + k * 16, -24), (-10 + k * 16, 14)], close=False), strokep((220, 100, 90), 4))
        draw(cv, poly([(-40, 0), (-70, -20), (-66, 20)]), (255, 120, 100), w=4)
        cv.restore()
    return Prop(f, 0, 0, z=9)


def ladder(cv, t):
    for sd in (-1, 1): cv.drawPath(poly([(sd * 170, 0), (sd * 150, 400)], close=False), strokep((190, 190, 200), 18))
    for k in range(4): cv.drawPath(poly([(-165, k * 100 + 40), (165, k * 100 + 40)], close=False), strokep((190, 190, 200), 12))


def glass_front(cv, t):
    """Covers Kenji below the window sill and puts a glass shine over him."""
    lower(cv, t)
    x0, y0, x1, y1 = WIN
    for k in range(2):
        cv.drawPath(poly([(x0 + 60 + k * 90, y1 - 40), (x0 + 200 + k * 90, y0 + 260)], close=False), strokep(WHITE, 16, a=70))
    cv.drawPath(poly([((x0 + x1) / 2, y0 + 30), ((x0 + x1) / 2, y1)], close=False), strokep(GOLD, 12))


def heat_pillow(cv, t):
    draw(cv, blob([(-150, 0), (-120, -80), (0, -96), (120, -80), (150, 0), (120, 50), (0, 60), (-120, 50)]), (255, 150, 90), w=7)
    cv.drawPath(rrect(-50, -30, 50, 10, 10), fillp((255, 90, 60)))
    for k in range(3):
        xx = -70 + k * 70
        p = [(xx + 14 * math.sin(i * .9 + t * 6 + k), -120 - i * 22) for i in range(6)]
        cv.drawPath(poly(p, close=False), strokep((255, 120, 80), 8))


def slice_(cv, t):
    draw(cv, poly([(0, 110), (-110, -90), (110, -90)]), (245, 200, 90), w=7)
    draw(cv, blob([(-120, -90), (0, -120), (120, -90), (110, -70), (-110, -70)]), (210, 150, 80), w=6)
    for dx, dy in ((-30, -40), (30, -20), (0, 30)):
        draw(cv, blob([(dx - 22, dy), (dx + 20, dy - 8), (dx + 30, dy + 8), (dx - 8, dy + 14)]), (255, 140, 150), w=3)


class StacheKenji(Human):
    """Kenji with a fake black mustache (falls off at off_t)."""
    def __init__(self, *a, off_t=99, **k):
        super().__init__(KENJI, *a, **k); self.off_t = off_t

    def _head(self, cv, t, expr):
        super()._head(cv, t, expr)
        if t < self.off_t:
            draw(cv, blob([(-110, 60), (-60, 30), (0, 48), (60, 30), (110, 60), (80, 90), (30, 72), (0, 84), (-30, 72), (-80, 90)]), (35, 28, 30), w=4)


def mochi(x=STX, y=STY - 250, s=.62, flip=True):
    c = Cat(x, y, s, flip=flip, seed=.3); c.z = 6
    return c


CAM0 = Cam((560, 1350, 1.0), (565, 1360, 1.05))


# ---------------------------------------------------------------- scenes
def s0(loop=False):
    """Hook: Mochi on the velvet cushion, Gerald fanning him, a shrimp flying in. Loop: two humans fanning."""
    st = Prop(stool, STX, STY, 1.0, z=5)
    c = mochi()
    g = Human(GERALD, 210, FLY + 60, .66, seed=.7); g.z = 4
    if not loop:
        g.at(-1, pose="point", expr="joy", prop=fan_hand).at(1.6, pose="present", expr="smile", talk=.6).at(2.3, pose="point", expr="joy")
        g.look.k = [(0, (1, -.1))]
        c.at(-1, expr="smug").at(1.2, expr="happy").at(2.2, expr="smug"); c.look.k = [(0, (-.6, -.5)), (.8, (-.2, .2))]
        acts = [st, g, c, shrimp(-.3, (140, 1250), (STX - 20, STY - 330), 260), pow_(.35, STX - 20, STY - 330, .3)]
        items = [dict(big("I LIVE WITH", 0, 320, 170), pop=False), dict(big("GERALD NOW.", 0, 500, 200, YELLOW), pop=False),
                 cap("(he fans me. hourly.)", 1.2, 680, 58, bg=WHITE, until=2.2),
                 cap("(kenji who?)", 2.2, 680, 64, bg=(255, 170, 200))]
        return Scene(D[0], bg=[(.9, lounge)], actors=acts, vig=30, items=items, cam=CAM0)
    g.at(-1, pose="point", expr="joy", prop=fan_hand)
    g.look.k = [(0, (1, -.1))]
    k = Human(KENJI, 950, FLY + 80, .66, flip=True, seed=.4); k.z = 7
    k.at(-1, pose="point", expr="joy", prop=fan_pair_hand, talk=.5)
    k.look.k = [(0, (-1, -.1))]
    c.at(-1, expr="happy").at(2.0, expr="smug"); c.look.k = [(0, (0, 0)), (2.0, (-.9, .5))]
    box = Prop(pizza_box(True), 330, FLY + 230, .8, z=8)
    p = Pigeon(-150, FLY + 240, .55, seed=.2); p.z = 9
    p.x.k = [(0, -200), (1.8, -200), (2.8, 110)]; p.at(1.8, walk=1.0)
    acts = [st, g, k, c, box, p]
    items = [big("I LIVE WITH", 0, 320, 170, until=1.8), big("2 HUMANS NOW.", 0, 500, 180, YELLOW, until=1.8),
             CS(["ONE HUMAN OR TWO?", "COMMENT BELOW"], 1.8, 400, 84)]
    return Scene(D[5], bg=[(.9, lounge)], actors=acts, vig=30, items=items, cam=CAM0)


def s1():
    """Kenji's face at the 3rd-floor window with a COME HOME sign; the ladder tips and he drops out of frame."""
    T = 1.8
    k = Human(KENJI, 560, 1476, .85, seed=.4); k.z = 3
    k.at(-1, pose="hold", expr="sad", prop=sign_hand, talk=1.0).at(T, pose="panic", expr="shock", prop=None)
    k.look.k = [(0, (-.5, .4))]
    k.y.k = [(0, 1476), (T, 1476), (T + .5, 2400)]; k.rot.k = [(0, 0), (T - .2, 0), (T, -8), (T + .5, 20)]
    ld = Prop(ladder, 560, 1240, 1.0, z=2)
    ld.y.k = [(0, 1240), (T, 1240), (T + .5, 2000)]; ld.rot.k = [(0, 0), (T - .2, 0), (T + .5, 14)]
    gl = Prop(glass_front, 0, 0, 1.0, z=5)
    c = Cat(900, FLY + 250, .6, flip=True, seed=.3); c.z = 8
    c.at(-1, expr="stare").at(T + .3, expr="smug"); c.look.k = [(0, (-.8, -.8))]
    return Scene(D[1], bg=[(.9, lounge)], actors=[ld, k, gl, c], vig=30,
                 cam=Cam((560, 1340, 1.0), (560, 1330, 1.04), shake=(T + .3, T + .5, 8)),
                 items=[big("MY OLD HUMAN", 0, 1010, 160), big("FOUND ME.", 0, 1170, 170, YELLOW, until=T + .3),
                        cap("(3rd floor.)", .9, 1330, 60, bg=WHITE, until=T + .3),
                        big("...", T + .3, 1170, 170, YELLOW), cap("(2nd floor now.)", T + .5, 1330, 62, bg=(255, 170, 200))])


def s2():
    """DING DONG. Gerald opens the door: Kenji in a fake mustache with a TUNA pizza."""
    T = .5
    k = StacheKenji(580, FLY - 100, .6, seed=.4); k.z = 3
    k.at(-1, pose="hold", expr="smug", prop=pizza_hand).at(.9, pose="hold", expr="joy", talk=.8)
    k.look.k = [(0, (-.7, 0))]
    g = Human(GERALD, 180, FLY + 60, .64, seed=.7); g.z = 7
    g.x.k = [(0, 250), (T, 180)]
    g.at(-1, pose="hips", expr="neutral").at(1.2, pose="think", expr="worried")
    g.look.k = [(0, (1, 0))]
    c = Cat(960, FLY + 230, .52, flip=True, seed=.3); c.z = 8
    c.at(-1, expr="stare").at(2.3, expr="shock"); c.look.k = [(0, (-.9, -.5))]
    c.y.k = [(0, FLY + 230), (2.3, FLY + 230), (2.45, FLY + 170), (2.6, FLY + 230)]
    return Scene(D[2], bg=[(.9, hall)], actors=[k, front_door(T), g, c, ding_dong(0)], vig=30,
                 cam=Cam((560, 1340, 1.0), (570, 1350, 1.06)),
                 items=[big("\"PIZZA!\"", .9, 300, 230, YELLOW),
                        cap("(it's kenji. in a mustache.)", 1.5, 500, 56, bg=WHITE, until=2.3),
                        cap("(the pizza is TUNA.)", 2.3, 500, 64, bg=(255, 170, 200))])


def s3():
    """Ray close-up: tuna pizza... or the heated pillow? The cat's eyes go left, right; then smug."""
    c = Cat(540, 1800, 1.15, seed=.3); c.z = 3
    c.at(-1, expr="stare").at(2.0, expr="smug")
    c.look.k = [(0, (-.9, -.6)), (1.1, (-.9, -.6)), (1.3, (.9, -.6)), (2.0, (0, 0))]
    sl = Prop(slice_, 250, 860, 1.5, z=5); sl.y.k = [(0, 860), (1.5, 840), (3, 860)]; sl.rot.k = [(0, -8), (1.5, 8), (3, -8)]
    hp = Prop(heat_pillow, 790, 930, 1.35, z=5); hp.y.k = [(0, 940), (1.5, 920), (3, 940)]
    return Scene(D[3], bg=[(1.0, rays((30, 140, 120), (120, 225, 190), 540, 1250))],
                 actors=[c, sl, hp, sparkle(2.0, 540, 1100, d=.9)], vig=30,
                 cam=Cam((540, 1150, 1.0), (540, 1160, 1.06)),
                 items=[big("TUNA PIZZA...", 0, 300, 170, until=1.1), big("...OR HEATED", 1.1, 300, 160, YELLOW, until=2.0),
                        big("PILLOW?", 1.1, 460, 170, YELLOW, until=2.0),
                        big("I'M A CAT.", 2.0, 300, 190), big("I PICK BOTH.", 2.0, 460, 170, YELLOW)])


def s4():
    """Back in the lounge: Kenji (mustache off) walks in with the pizza, drops it, grabs a fan. HOME MOVED IN."""
    T = 1.5
    st = Prop(stool, STX, STY, 1.0, z=5)
    c = mochi(); c.at(-1, expr="smug").at(T + .6, expr="happy"); c.look.k = [(0, (.9, 0)), (T, (0, .3))]
    g = Human(GERALD, 210, FLY + 60, .66, seed=.7); g.z = 4
    g.at(-1, pose="shrug", expr="shock", talk=.6).at(T, pose="point", expr="smile", prop=fan_hand)
    g.look.k = [(0, (1, 0))]
    k = Human(KENJI, 1400, FLY + 80, .66, flip=True, seed=.4); k.z = 7
    k.x.k = [(0, 1400), (T - .3, 950)]
    k.at(0, walk=T - .3).at(-1, pose="hold", expr="joy", prop=pizza_hand).at(T - .2, pose="point", expr="joy", prop=fan_pair_hand)
    k.look.k = [(0, (-1, -.1))]
    box = Prop(pizza_box(True), 430, FLY + 230, .8, z=8)
    box.x.k = [(0, 900), (T - .3, 900), (T, 330)]; box.y.k = [(0, FLY - 300), (T - .3, FLY - 300), (T - .1, FLY - 420), (T, FLY + 230)]
    box.hidden = [(-9, T - .3)]
    return Scene(D[4], bg=[(.9, lounge)], actors=[st, g, k, c, box, pow_(T, 330, FLY + 180, .4)], vig=30,
                 cam=Cam((580, 1350, 1.02), (560, 1360, 1.05), shake=(T, T + .2, 8)),
                 items=[big("I DIDN'T GO HOME.", 0, 320, 150, until=T), big("HOME MOVED IN.", T, 320, 160, YELLOW),
                        cap("(with pizza.)", T + .3, 500, 62, bg=WHITE, until=2.5),
                        cap("(now i have 2 fans.)", 2.5, 500, 62, bg=(255, 170, 200))])


scenes = [s0(), s1(), s2(), s3(), s4(), s0(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("lullaby", 0, s[1], style="musicbox", bpm=110)
    m.cue("nachtmusik", s[1], s[2], style="jolly", bpm=180)
    m.cue("habanera", s[2], s[3], style="sneaky", bpm=150)
    m.cue("lullaby", s[3], s[4], style="tension", bpm=130, minor=True)
    m.cue("tell", s[4], s[5], style="triumph", bpm=190)
    m.cue("lullaby", s[5], end, style="jolly", bpm=120)
    m.sfx("whoosh", .0, .3); m.sfx("pop", .35, .5); meow(m, 1.3, .3); m.sting(2.2, "ding", .3)
    m.sting(s[1] + .9, "question", .3); m.sfx("whoosh", s[1] + 1.8, .5); m.sfx("boom", s[1] + 2.2, .5); m.sting(s[1] + 2.4, "sad", .35)
    m.sting(s[2] + .0, "chime", .35)
    m.sfx("slam", s[2] + .5, .4); m.sting(s[2] + .9, "fanfare", .3); m.sting(s[2] + 2.3, "ding", .35); meow(m, s[2] + 2.35, .35)
    m.sting(s[3] + 1.1, "question", .3); m.sting(s[3] + 2.0, "chime", .4)
    m.sfx("whoosh", s[4] + 1.2, .3); m.sfx("pop", s[4] + 1.5, .5); m.sting(s[4] + 1.6, "fanfare", .4); meow(m, s[4] + 2.5, .35)
    m.sting(s[5] + 1.8, "question", .35); coo(m, s[5] + 2.4, .4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep130", scenes, score, check="--check" in sys.argv)
