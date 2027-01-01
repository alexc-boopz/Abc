import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import pow_, meow, rays, YELLOW, RED
from ep89 import coo, sparkle
from ep84 import burst
from ep128 import coin, coin_pile, coin_storm
import ep115  # registers "can_can" (Offenbach, Galop infernal, 1858) and "march" (original)
import ep116  # registers "ode" (Beethoven, Ode to Joy, 1824)
import ep117  # registers "minuet" (Petzold, Minuet in G, 1725)

# Part 129: I WANT MY $41 BACK. FORMAT: Against the clock. Pays off Part 128's tease ("the cat runs the bank, or Gerald
# wants his 41 dollars back"): both. New Year's morning, the cat's bank is now a cardboard box in Kenji's living room
# and it closes at noon: 30 seconds left. Hook: Gerald mid-slam on the box, coins flying, Mochi in the banker's visor
# on the coin pile. WITHDRAWAL? -> Mochi stamps DENIED. TRY 1: the form -> FEE: $41 (exactly his savings). TRY 2: a
# laser pointer -> the cat is at work and doesn't move (the pigeon does). TRY 3: beg -> the cat yawns. 0:00: BANK
# CLOSED... so Gerald lifts the whole box, cat and all, and walks out: HE WITHDREW THE WHOLE BANK. Ending: Gerald wins.
# Loop: the frame-1 framing, now Kenji slams the empty spot: I WANT MY CAT BACK. 0:30 again. Prompt: who keeps the cat?

D = [3.0, 3.0, 3.2, 3.0, 2.9, 3.6, 3.4]
ST = list(np.cumsum([0] + D[:-1]))
FLY = 1700
TEAL, TEAL_D, PEACH, WOOD, PLUM = (38, 140, 150), (20, 88, 100), (255, 190, 150), (176, 112, 70), (120, 50, 110)
BOXX, BOXY, BOXW, BOXH = 770, FLY + 60, 340, 290
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
T_CLOSE = ST[5] + .4


def left_at(si, t):
    if si == 6:
        return max(0.0, 30 - t * 1.0)
    return max(0.0, 30 - (ST[si] + t) * (30 / T_CLOSE))


def timer(si, x=540, y=185):
    """Screen-space countdown badge: a gold alarm clock + m:ss; red and blinking under 10 s."""
    def f(cv, t):
        left = left_at(si, t); s = int(math.ceil(left)); blink = int(t * 6) % 2
        cv.save(); cv.translate(x, y)
        draw(cv, rrect(-200, -66, 200, 66, 30), (30, 24, 50), w=10)
        cv.drawCircle(-135, 0, 46, fillp((255, 200, 60))); cv.drawPath(ell(-135, 0, 46, 46), strokep(INK, 6))
        a = t * 6
        cv.drawPath(poly([(-135, 0), (-135 + 32 * math.sin(a), -32 * math.cos(a))], close=False), strokep(INK, 6))
        cv.drawPath(poly([(-135, 0), (-135, -24)], close=False), strokep(INK, 6))
        lab = "CLOSED" if left <= 0 and si != 6 else f"{s // 60}:{s % 60:02d}"
        col = (255, 70, 80) if (left <= 10 and si != 6) else (255, 230, 80)
        if left <= 10 and si != 6 and left > 0 and not blink: col = WHITE
        text(cv, lab, 45, 34, 96 if len(lab) <= 4 else 70, col)
        cv.restore()
    return f


# ---------------------------------------------------------------- sets
def livingroom(cv, t):
    """New Year's morning living room turned bank: teal wall with pale stripes, pennant garland and streamers,
    a sunny window, EMPLOYEE OF THE MONTH frame, a BANK OF MOCHI cardboard sign with a paw, wood floor, lilac rug."""
    sky(cv, TEAL, TEAL_D, 0, FLY)
    for i in range(-4, 16):
        cv.drawRect(skia.Rect(i * 110, 0, i * 110 + 44, FLY), fillp(WHITE, 22))
    # window with morning sun
    draw(cv, rrect(110, 880, 430, 1240, 12), (255, 235, 180), w=8)
    glow(cv, 270, 1000, 160, (255, 240, 180), 90)
    cv.drawCircle(330, 980, 50, fillp((255, 220, 110)))
    for xx in (270,):
        cv.drawPath(poly([(xx, 880), (xx, 1240)], close=False), strokep(WOOD, 12))
    cv.drawPath(poly([(110, 1060), (430, 1060)], close=False), strokep(WOOD, 12))
    # pennant garland
    pts = [(80 + i * 95, 780 + 40 * math.sin(i / 12 * math.pi)) for i in range(13)]
    cols = [(255, 90, 110), (255, 210, 70), (120, 220, 160), (190, 140, 250)]
    cv.drawPath(poly(pts, close=False), strokep(INK, 4))
    for i, (px, py) in enumerate(pts[:-1]):
        sw = 4 * math.sin(t * 3 + i)
        draw(cv, poly([(px + 10, py), (px + 85, py + 4), (px + 48 + sw, py + 95)]), cols[i % 4], w=4)
    # streamers
    for i, sx in enumerate((620, 900, 1120)):
        p = [(sx + 18 * math.sin(k * .9 + t * 2 + i), 800 + k * 40) for k in range(9)]
        cv.drawPath(poly(p, close=False), strokep(cols[(i + 1) % 4], 10))
    # employee of the month (cat portrait)
    draw(cv, rrect(470, 900, 610, 1060, 8), (230, 190, 90), w=7)
    draw(cv, rrect(488, 918, 592, 1020, 4), (250, 240, 225), w=3)
    draw(cv, ell(540, 980, 36, 30), (250, 250, 250), w=4)
    draw(cv, poly([(510, 962), (518, 930), (530, 958)]), (250, 250, 250), w=4)
    draw(cv, poly([(550, 958), (562, 930), (570, 962)]), (250, 250, 250), w=4)
    text(cv, "#1", 500, 1050, 30, INK)
    # floor + rug
    ground(cv, FLY - 160, WOOD, shade(WOOD, .65))
    for i in range(0, 8):
        cv.drawPath(poly([(-300, FLY - 160 + i * 70), (1500, FLY - 160 + i * 70)], close=False), strokep(shade(WOOD, .8), 4))
    draw(cv, ell(560, FLY + 130, 520, 90), (190, 150, 235), w=6)


def bankbox(cv, t):
    box_prop("BANK", "OF MOCHI", BOXW, BOXH)(cv, t)


def stamp(t0):
    """A paper on the box top and a rubber stamp that slams down at t0, leaving DENIED."""
    def f(cv, t):
        draw(cv, poly([(-120, -6), (110, -14), (120, 20), (-115, 26)]), WHITE, w=4)
        if t >= t0 + .12:
            cv.save(); cv.rotate(-8)
            cv.drawPath(rrect(-100, -22, 100, 26, 6), strokep(RED, 6))
            text(cv, "DENIED", 0, 18, 40, RED)
            cv.restore()
        u = t - t0
        y = -330 if u < -.3 else (-330 + 330 * smooth(min(1, (u + .3) / .3)) if u < .12 else -330 * smooth(min(1, (u - .12) / .4)))
        if u < .7:
            draw(cv, rrect(-60, y - 40, 60, y, 6), (200, 40, 50), w=5)
            draw(cv, rrect(-22, y - 150, 22, y - 40, 8), (120, 80, 50), w=5)
            cv.drawCircle(0, y - 160, 34, fillp((120, 80, 50))); cv.drawPath(ell(0, y - 160, 34, 34), strokep(INK, 5))
    return f


def visor(cv, t):
    """Green banker's visor for the cat (cat-local, scaled with the cat)."""
    draw(cv, rrect(-70, -430, 70, -407, 8), (40, 40, 50), w=4)
    draw(cv, poly([(-80, -430), (-130, -385), (110, -385), (80, -430)]), (60, 200, 120), w=5, a=220)


def cat_v(x, y, s, flip=True, z=6):
    c = Cat(x, y, s, flip=flip, seed=.3); c.z = z
    v = Prop(visor, x, y, s, flip=flip, z=z + .1)
    return c, v


def follow(a, b):
    """b copies a's position keyframes."""
    b.x.k = list(a.x.k); b.y.k = list(a.y.k)


def form_hand(cv, hr, hl, t):
    x, y = hr
    n = min(1, t / .5)
    h = 80 + 420 * smooth(n)
    draw(cv, rrect(x - 70, y - 60, x + 70, y - 60 + h, 6), WHITE, w=5)
    for i in range(int(h / 34)):
        cv.drawPath(poly([(x - 50, y - 30 + i * 34), (x + (50 if i % 3 else 10), y - 30 + i * 34)], close=False), strokep((150, 150, 170), 5))
    text(cv, "FORM 41-B", x, y - 72, 30, INK, path=CB)


def laser_hand(cv, hr, hl, t):
    x, y = hr
    draw(cv, rrect(x - 12, y - 60, x + 60, y - 30, 10), (60, 60, 80), w=4)
    cv.drawCircle(x + 64, y - 45, 8, fillp((255, 40, 40)))


def red_dot(path, t0=0):
    def f(cv, t):
        u = t - t0
        if u < 0: return
        k = (u * 1.3) % 1 * (len(path) - 1); i = int(k); fr = k - i
        a, b = path[i], path[min(i + 1, len(path) - 1)]
        x, y = lerp(a, b, smooth(fr))
        glow(cv, x, y, 90, (255, 40, 40), 150)
        cv.drawCircle(x, y, 28, fillp((255, 30, 30))); cv.drawPath(ell(x, y, 28, 28), strokep(WHITE, 6)); cv.drawCircle(x, y, 10, fillp(WHITE))
    return Prop(f, 0, 0, z=12)


def fee_sign(t0, x, y):
    b = burst("$41", 130, 180, YELLOW, RED)
    def f(cv, t):
        if t < t0: return
        k = ease_out_back(min(1, (t - t0) / .3)) * (1 + .05 * math.sin(t * 16))
        cv.save(); cv.translate(x, y); cv.rotate(8); cv.scale(k, k)
        b(cv, t); text(cv, "FEE:", 0, -115, 54, INK)
        cv.restore()
    return Prop(f, 0, 0, z=11)


def tear(x, y, t0):
    def f(cv, t):
        u = (t - t0) % .8
        if t < t0: return
        draw(cv, ell(x + 6 * u, y + 160 * u, 12, 18), (120, 200, 255), w=3)
    return Prop(f, 0, 0, z=10)


def yawn_z(t0, x, y):
    def f(cv, t):
        if t < t0: return
        for i in range(3):
            u = ((t - t0) * .8 + i / 3) % 1
            text(cv, "z", x + 60 * u + i * 10, y - 180 * u, 50 + 40 * u, WHITE, stroke=6)
    return Prop(f, 0, 0, z=10)


def bank_set(acts, t_lift=None, gone=False):
    """Box + coin pile + Mochi (visor) on top. Returns (box, pile, cat, visor)."""
    box = Prop(bankbox, BOXX, BOXY, 1.0, z=3)
    pile = Prop(coin_pile, BOXX - 95, BOXY - BOXH, .5, z=6.5)
    c, v = cat_v(BOXX + 60, BOXY - BOXH + 4, .5)
    acts += [box, pile, c, v]
    return box, pile, c, v


CAM = Cam((560, 1400, 1.3), (560, 1410, 1.35))


# ---------------------------------------------------------------- scenes
def s0(loop=False):
    """Hook: Gerald mid-slam on the box, coins flying, the cat banker staring. Kenji behind him."""
    acts = []
    k = Human(KENJI, 190, FLY + 80, .74, seed=.4); k.z = 2
    if not loop:
        box, pile, c, v = bank_set(acts)
        box.y.k = [(0, BOXY - 14), (.12, BOXY), (.3, BOXY)]
        c.at(-1, expr="stare"); c.look.k = [(0, (-1, -.3))]
        g = Human(GERALD, 470, FLY + 80, .78, seed=.7); g.z = 5
        g.at(-1, pose="point", expr="angry", talk=1.5).at(1.6, pose="hips", expr="angry")
        g.rot.k = [(0, 6), (.2, 0)]
        g.look.k = [(0, (1, -.4))]
        k.at(-1, pose="panic", expr="worried").at(1.4, pose="shrug", expr="worried")
        k.look.k = [(0, (1, 0))]
        acts += [k, g, coin_storm(-.45, BOXX, BOXY - BOXH - 40, n=12, seed=3, spread=380), pow_(.0, 640, 1470, .45)]
        items = [dict(big("I WANT MY", 0, 340, 150), pop=False), dict(big("$41 BACK.", 0, 500, 190, YELLOW), pop=False),
                 cap("(the bank is a cat now.)", 1.3, 660, 58, bg=WHITE)]
        cam = Cam((560, 1400, 1.3), (560, 1410, 1.36), shake=(0, .35, 12))
        t_i = 0
        dur = D[0]
    else:
        g = None
        k.x.k = [(0, 470)]; k.s.k = [(0, .78)]; k.z = 5
        k.at(-1, pose="point", expr="shout", talk=1.5).at(1.6, pose="beg", expr="sad")
        k.rot.k = [(0, 6), (.2, 0)]
        k.look.k = [(0, (1, -.2))]
        p = Pigeon(BOXX, FLY + 40, .6, flip=True, seed=.2); p.z = 4
        p.x.k = [(0, 1150), (1.0, BOXX)]; p.at(0, walk=1.0)
        acts += [k, p, coin_storm(-.45, BOXX, FLY - 60, n=6, seed=8, spread=300), tear(430, 1270, 1.7)]
        items = [big("I WANT MY", 0, 340, 150, until=1.6), big("CAT BACK.", 0, 500, 190, YELLOW, until=1.6),
                 CS(["WHO KEEPS THE CAT?", "KENJI or GERALD?"], 1.6, 440, 80)]
        cam = Cam((560, 1400, 1.3), (560, 1410, 1.36), shake=(0, .35, 12))
        dur = D[6]
    return Scene(dur, bg=[(1.0, livingroom)], actors=acts, vig=60, items=items, cam=cam,
                 fg=[timer(6 if loop else 0)])


def s1():
    """Kenji asks for a withdrawal; the cat stamps DENIED."""
    T = 1.3
    acts = []
    box, pile, c, v = bank_set(acts)
    c.at(-1, expr="neutral").at(T, expr="smug"); c.look.k = [(0, (-1, 0))]
    st = Prop(stamp(T), BOXX + 20, BOXY - BOXH, 1.0, z=7)
    k = Human(KENJI, 420, FLY + 80, .78, seed=.4); k.z = 5
    k.at(-1, pose="present", expr="smile", talk=1.1).at(T + .2, pose="panic", expr="shock")
    k.look.k = [(0, (1, -.3))]
    g = Human(GERALD, 170, FLY + 80, .74, seed=.7); g.z = 2
    g.at(-1, pose="hips", expr="angry")
    acts += [st, k, g, pow_(T + .1, BOXX + 20, BOXY - BOXH, .4)]
    return Scene(D[1], bg=[(1.0, livingroom)], actors=acts, vig=60, fg=[timer(1)],
                 cam=Cam((600, 1390, 1.32), (620, 1390, 1.4), shake=(T + .1, T + .4, 10)),
                 items=[big("WITHDRAWAL,", 0, 340, 150), big("PLEASE?", 0, 500, 160, YELLOW, until=T + .1),
                        big("DENIED.", T + .15, 500, 180, RED), cap("(the cat has rules.)", T + .5, 660, 58, bg=WHITE)])


def s2():
    """TRY 1: the form. It unrolls to the floor. FEE: $41 (exactly his savings). Gerald facepalms."""
    T = 1.6
    acts = []
    box, pile, c, v = bank_set(acts)
    c.at(-1, expr="stare").at(T, expr="smug"); c.look.k = [(0, (-1, .2))]
    k = Human(KENJI, 440, FLY + 80, .78, seed=.4); k.z = 5
    k.at(-1, pose="present", expr="joy", talk=.8).at(T + .3, pose="shrug", expr="worried")
    k.prop.set(-1, form_hand); k.prop.set(T + .3, None)
    k.look.k = [(0, (1, -.2))]
    g = Human(GERALD, 180, FLY + 80, .74, seed=.7); g.z = 2
    g.at(-1, pose="hips", expr="smile").at(T + .2, pose="facepalm", expr="sad")
    acts += [k, g, fee_sign(T, 700, 1190)]
    return Scene(D[2], bg=[(1.0, livingroom)], actors=acts, vig=60, fg=[timer(2)],
                 cam=Cam((580, 1400, 1.3), (580, 1410, 1.36), shake=(T, T + .25, 8)),
                 items=[big("TRY 1: THE FORM.", 0, 340, 140), cap("(the fee is exactly $41.)", T + .4, 500, 58, bg=WHITE)])


def s3():
    """Ray close-up: TRY 2: laser pointer. The dot zips around; the cat banker doesn't move. The pigeon does."""
    c, v = cat_v(540, 1700, 1.2, flip=True, z=3)
    c.at(-1, expr="stare"); c.look.k = [(0, (0, 0)), (1.0, (-.3, 0)), (1.6, (0, 0))]
    dot = red_dot([(250, 1350), (840, 1250), (300, 1000), (830, 1550), (250, 1350)], 0)
    p = Pigeon(-200, 1520, .8, seed=.2); p.z = 8
    p.x.k = [(0, -300), (1.7, -300), (2.6, 1400)]; p.y.k = [(0, 1500), (2.1, 1420), (2.6, 1520)]
    p.flap = [(1.7, 2.7)]
    return Scene(D[3], bg=[(1.0, rays((220, 70, 90), (255, 150, 120), 500, 1250))],
                 actors=[c, v, dot, p], vig=60, fg=[timer(3)],
                 cam=Cam((540, 1150, 1.0), (540, 1160, 1.05)),
                 items=[big("TRY 2: LASER.", 0, 340, 150), cap("(he's at work.)", .9, 540, 60, bg=WHITE, until=1.9),
                        cap("(the pigeon is not.)", 1.9, 540, 60, bg=WHITE)])


def s4():
    """TRY 3: BEG. Kenji and Gerald on their knees; the cat yawns and falls asleep. Timer red."""
    acts = []
    box, pile, c, v = bank_set(acts)
    c.at(-1, expr="neutral").at(1.2, expr="sleep")
    k = Human(KENJI, 470, FLY + 80, .78, seed=.4); k.z = 5
    k.at(-1, pose="beg", expr="sad", talk=1.4)
    k.look.k = [(0, (1, -.3))]
    k.y.k = [(0, FLY + 80), (.3, FLY + 140)]
    g = Human(GERALD, 230, FLY + 80, .74, seed=.7); g.z = 4
    g.at(-1, pose="beg", expr="sad")
    g.y.k = [(0, FLY + 80), (.4, FLY + 130)]
    acts += [k, g, yawn_z(1.3, BOXX + 110, BOXY - BOXH - 250), tear(500, 1300, .6)]
    return Scene(D[4], bg=[(1.0, livingroom)], actors=acts, vig=60, fg=[timer(4)],
                 cam=Cam((580, 1410, 1.3), (600, 1400, 1.4)),
                 items=[big("TRY 3: BEG.", 0, 340, 160), cap("(the cat yawned.)", 1.3, 500, 60, bg=WHITE)])


def s5():
    """0:00 BANK CLOSED. Gerald steps behind the box, lifts the whole bank (cat and all) and walks out."""
    T = 1.0
    acts = []
    box, pile, c, v = bank_set(acts)
    c.at(-1, expr="sleep").at(T + .6, expr="shock")
    g = Human(GERALD, 470, FLY + 80, .78, seed=.7); g.z = 2
    g.x.k = [(0, 470), (T, 760), (T + .9, 760), (D[5], 1450)]
    g.y.k = [(0, FLY + 80), (T, FLY - 10)]
    g.at(0, walk=T).at(T + .9, walk=2.0).at(-1, pose="idle", expr="smug").at(T, pose="hold", expr="smug")
    for a in (box, pile, c, v):
        y0 = a.y(0)
        a.x.k = [(0, a.x(0)), (T + .9, a.x(0)), (D[5], a.x(0) + 690)]
        a.y.k = [(0, y0), (T + .5, y0), (T + .8, y0 - 130)]
    k = Human(KENJI, 250, FLY + 80, .78, seed=.4); k.z = 5
    k.at(-1, pose="idle", expr="worried").at(T + .9, pose="panic", expr="shock", talk=1.2)
    k.look.k = [(0, (1, 0))]
    acts += [g, k]
    return Scene(D[5], bg=[(1.0, livingroom)], actors=acts, vig=60, fg=[timer(5)],
                 cam=Cam((580, 1400, 1.3), (640, 1400, 1.32)),
                 items=[big("BANK: CLOSED.", 0, 340, 160, RED, until=T + .6),
                        big("GERALD WITHDREW", T + .6, 340, 140), big("THE WHOLE BANK.", T + .6, 500, 150, YELLOW),
                        cap("(technically legal.)", T + 1.6, 660, 58, bg=WHITE)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s0(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("can_can", 0, s[1], style="tension", bpm=200, minor=True)
    m.cue("march", s[1], s[2], style="sneaky", bpm=150)
    m.cue("can_can", s[2], s[3], style="jolly", bpm=210)
    m.cue("minuet", s[3], s[4], style="musicbox", bpm=150)
    m.cue("can_can", s[4], s[5], style="tension", bpm=240, minor=True)
    m.cue("ode", s[5], s[6], style="triumph", bpm=170)
    m.cue("can_can", s[6], end, style="tension", bpm=200, minor=True)
    m.sfx("slam", .0, .6); m.sfx("boom", .05, .4); m.sting(1.3, "question", .3); meow(m, 2.2, .3)
    m.sfx("whoosh", s[1] + T1 - .2, .3); m.sfx("slam", s[1] + T1 + .1, .6); m.sting(s[1] + T1 + .2, "sad", .35)
    m.sfx("whoosh", s[2] + .2, .3); m.sfx("pop", s[2] + 1.6, .5); m.sting(s[2] + 1.7, "ding", .35); m.sting(s[2] + 2.2, "sad", .3)
    m.sting(s[3] + .9, "chime", .3); m.sfx("whoosh", s[3] + 1.8, .4); coo(m, s[3] + 2.0, .5, f0=420)
    m.sting(s[4] + .5, "sad", .3); meow(m, s[4] + 1.2, .35)
    m.sfx("boom", s[5] + .05, .5); m.sting(s[5] + 1.6, "fanfare", .4); meow(m, s[5] + 1.7, .4)
    m.sfx("slam", s[6] + .0, .6); m.sting(s[6] + 1.6, "question", .35); coo(m, s[6] + 1.1, .3)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


T1 = 1.3

if __name__ == "__main__":
    run("ep129", scenes, score, check="--check" in sys.argv)
