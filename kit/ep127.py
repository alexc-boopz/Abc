import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import pow_, meow, rays, YELLOW, RED
from ep89 import coo
import ep115  # registers "mountain_king", "can_can", "march"... (public-domain / original tunes)
import ep117  # registers "nachtmusik", "minuet"

# Part 127: THIS PIGEON OWES $400. FORMAT: Classic (scheme: Kenji becomes a debt collector for 10%; DAY badges, fail,
# twist). Pays off Part 126's tease, option B: "the pigeon pays out his bets (he can't)". New Year's Eve rooftop.
# Hook: Kenji mid-pound on the pigeon's rooftop coop, IOU slips flying, the pigeon slams the shutter.
# DAY 1: the pigeon pays: ONE CRUMB ("it's vintage."). DAY 2: stakeout in a potted bush with binoculars; the pigeon
# walks right past in a fake-mustache disguise (fireworks behind). DAY 3: the piggy bank: one button. $0.00, broke.
# TWIST: Hana arrives: "HE OWES ME." (she won the bet). The pigeon points at Kenji: PAID IN FULL stamped on Kenji's tag.
# Kenji was the payment. Loop: frame-1 rooftop, Kenji (Hana's intern lanyard) pounding on the coop again, Hana watching.
# Ending: Hana wins. Prompt: what's a pigeon worth?

anim.POSES["binoc"] = ((92, -575), (92, -575))

music.CAROLS["funeral_march"] = dict(meter=2, tonic=9, melody=music.mel(   # original: a sneaky tiptoe theme
    "A4:.5 E4:.5 A4:.5 B4:.5 C5:1 B4:.5 A4:.5 G#4:.5 E4:.5 G#4:.5 B4:.5 A4:2 "
    "C5:.5 B4:.5 A4:.5 G#4:.5 A4:.5 B4:.5 C5:.5 D5:.5 E5:1 D5:.5 C5:.5 B4:2"),
    chords=music.chords("Am:2 E:2 E:2 Am:2 Am:2 E:2 Am:2 E:2"))

D = [3.3, 3.3, 3.5, 3.2, 3.0, 3.6, 3.2]
FLY = 1700
DUSK_T, DUSK_B = (120, 70, 160), (255, 140, 110)
SLATE, MINT, BRICK, LILAC, GOLD = (70, 72, 92), (120, 210, 180), (190, 90, 70), (190, 160, 235), (250, 200, 70)
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
INTERN = dict(KENJI, top=(90, 170, 230), top_sh=(60, 130, 190))


# ---------------------------------------------------------------- sets
def fireworks(cv, t, seed=3, n=4):
    rn = random.Random(seed)
    for i in range(n):
        x, y, c, ph = rn.uniform(120, 960), rn.uniform(250, 800), rn.choice([(255, 220, 90), (255, 110, 150), (120, 220, 255), (190, 255, 140)]), rn.uniform(0, 1.6)
        u = ((t + ph) % 1.6) / 1.1
        if u > 1: continue
        r = 40 + 150 * u
        for k in range(14):
            a = k * math.pi / 7
            cv.drawCircle(x + r * math.cos(a), y + r * math.sin(a) + 30 * u * u, 7 * (1 - u) + 2, fillp(c, int(255 * (1 - u))))


def rooftop(night=False):
    def f(cv, t):
        if night:
            sky(cv, (20, 22, 60), (60, 50, 110), 0, FLY)
            stars(cv, t, n=70, y1=1000)
            moon(cv, 870, 300, 60)
            fireworks(cv, t)
        else:
            sky(cv, DUSK_T, DUSK_B, 0, FLY)
            cv.drawCircle(300, 1150, 150, fillp((255, 210, 120), 200))
            clouds(cv, t, y=380, col=(255, 200, 220), a=90, speed=10)
            fireworks(cv, t, seed=9, n=2)
        skyline(cv, t, base=1330, seed=5, col=(70, 50, 120) if not night else (30, 30, 70))
        skyline(cv, t, base=1430, seed=11, col=(50, 40, 95) if not night else (24, 24, 55))
        # water tower (left)
        cv.drawPath(poly([(70, 1440), (110, 1180), (250, 1180), (290, 1440)], close=False), strokep(INK, 8))
        draw(cv, rrect(60, 950, 300, 1190, 30), (150, 90, 70), w=7)
        draw(cv, poly([(50, 960), (180, 860), (310, 960)]), (110, 60, 50), w=7)
        for i in range(4):
            cv.drawPath(poly([(60, 1000 + i * 55), (300, 1000 + i * 55)], close=False), strokep((120, 70, 55), 5))
        # parapet + tar roof
        draw(cv, rrect(-200, 1400, 1300, 1460, 6), BRICK, w=7)
        for i in range(-2, 12):
            cv.drawPath(poly([(i * 110, 1405), (i * 110, 1455)], close=False), strokep(shade(BRICK, .75), 4))
        ground(cv, 1460, SLATE, shade(SLATE, .6))
        # antenna
        cv.drawPath(poly([(980, 1400), (980, 1080)], close=False), strokep(INK, 7))
        for y in (1120, 1180):
            cv.drawPath(poly([(930, y), (1030, y)], close=False), strokep(INK, 6))
    return f


def coop(shut_at=(), sign="COO & CO. BETS"):
    """Mint pigeon coop on stilts with a red roof, a shutter window that slams, a little sign."""
    def f(cv, t):
        for sx in (-150, 150):
            draw(cv, rrect(sx - 14, -230, sx + 14, 0, 4), (130, 80, 50), w=5)
        draw(cv, rrect(-210, -560, 210, -220, 14), MINT, w=8)
        draw(cv, poly([(-250, -550), (0, -720), (250, -550)]), RED, w=8)
        for i in range(-3, 4):
            cv.drawPath(poly([(i * 60, -540), (i * 60, -230)], close=False), strokep(shade(MINT, .85), 4))
        draw(cv, rrect(-80, -480, 80, -330, 10), (30, 30, 40), w=6)                 # window hole
        shut = any(t >= a for a in shut_at)
        if shut:
            draw(cv, rrect(-90, -490, 90, -320, 10), (230, 150, 70), w=6)
            cv.drawPath(poly([(-90, -405), (90, -405)], close=False), strokep(INK, 5))
        draw(cv, rrect(-180, -300, 180, -240, 8), (255, 240, 200), w=5)
        text(cv, sign, 0, -258, 40, INK, path=CB)
    return f


def iou_storm(t0, x, y, n=9, seed=4):
    rn = random.Random(seed)
    ps = [(rn.uniform(-1, 1), rn.uniform(-1.3, -.2), rn.uniform(0, 6), rn.uniform(0, .5)) for _ in range(n)]

    def f(cv, t):
        for vx, vy, r, d in ps:
            u = t - t0 - d
            if u < 0: continue
            px, py = x + vx * 380 * u, y + vy * 380 * u + 200 * u * u
            cv.save(); cv.translate(px, py); cv.rotate(math.degrees(r + u * 4) % 360)
            draw(cv, rrect(-55, -32, 55, 32, 6), (255, 250, 235), w=4)
            text(cv, "IOU", 0, 14, 38, RED)
            cv.restore()
    return Prop(f, 0, 0, z=9)


def fist_bangs(x, y, times):
    def f(cv, t):
        for a in times:
            u = (t - a) / .25
            if 0 <= u < 1:
                text(cv, "BANG!", x + 30 * u, y - 60 * u, 70 + 40 * u, YELLOW, stroke=8)
    return Prop(f, 0, 0, z=10)


def crumb(cv, t, s=1.0):
    draw(cv, blob([(-34 * s, -10 * s), (-8 * s, -32 * s), (30 * s, -22 * s), (36 * s, 10 * s), (4 * s, 28 * s), (-30 * s, 18 * s)]), (230, 170, 90), w=5)
    for dx, dy in ((-10, -8), (12, 4), (0, 12)):
        cv.drawCircle(dx * s, dy * s, 4 * s, fillp((180, 120, 60)))


def crumb_hand(cv, hr, hl, t):
    cv.save(); cv.translate(hr[0], hr[1] - 50); crumb(cv, t, 1.4); cv.restore()


def binoc_hand(cv, hr, hl, t):
    x, y = hr
    for dx in (-36, 36):
        draw(cv, rrect(x + dx - 30, y - 40, x + dx + 30, y + 40, 12), (40, 40, 50), w=5)
        cv.drawCircle(x + dx, y - 40, 22, fillp((120, 200, 255)))
    draw(cv, rrect(x - 10, y - 20, x + 10, y + 10, 4), (70, 70, 80), w=3)


def bush(cv, t):
    """Big potted bush, leaves rustle."""
    draw(cv, poly([(-170, -260), (170, -260), (130, 0), (-130, 0)]), (200, 110, 70), w=8)
    for i, (dx, dy, r) in enumerate(((-120, -330, 120), (0, -420, 140), (120, -330, 120), (-60, -260, 110), (70, -250, 110))):
        draw(cv, ell(dx + 5 * math.sin(t * 6 + i), dy, r, r * .85), (60, 150, 80) if i % 2 else (80, 175, 95), w=6)


def disguise(px, py, flip=True):
    """Groucho glasses + mustache over the pigeon's head (head at the pigeon's local (74, -232) * s)."""
    def f(cv, t):
        sx = -1 if flip else 1
        cv.save(); cv.scale(sx, 1)
        for dx in (-6, 44):
            cv.drawPath(ell(dx, -10, 24, 22), strokep(INK, 7))
        cv.drawPath(poly([(16, -12), (22, -12)], close=False), strokep(INK, 6))
        draw(cv, ell(20, 0, 26, 20), (255, 200, 170), w=4)                         # nose
        draw(cv, blob([(-20, 24), (20, 14), (60, 26), (40, 40), (20, 30), (0, 40)]), (50, 35, 30), w=3)
        cv.restore()
    return f


def piggy(t0):
    """Piggy bank tipped upside down; at t0 it shakes and one button drops out."""
    def f(cv, t):
        cv.save()
        cv.translate(0, -120)
        if t > t0 - .6: cv.rotate(160 * smooth(min(1, (t - t0 + .6) / .3)) + 10 * math.sin(t * 40) * (t < t0 + .3))
        cv.translate(0, 120)
        draw(cv, ell(0, -120, 150, 115), (255, 160, 190), w=7)
        draw(cv, ell(140, -130, 40, 46), (255, 140, 175), w=6)
        cv.drawCircle(128, -140, 7, fillp(INK)); cv.drawCircle(152, -140, 7, fillp(INK))
        cv.drawCircle(60, -175, 9, fillp(INK))
        for dx in (-80, 70):
            draw(cv, rrect(dx - 22, -30, dx + 22, 10, 6), (255, 140, 175), w=5)
        draw(cv, rrect(-40, -240, 40, -226, 4), INK, w=0)
        cv.restore()
    return f


def button(cv, t):
    draw(cv, ell(0, 0, 42, 42), (120, 80, 200), w=6)
    for dx, dy in ((-12, -12), (12, -12), (-12, 12), (12, 12)):
        cv.drawCircle(dx, dy, 6, fillp(INK))


def broke(t0):
    def f(cv, t):
        if t < t0: return
        k = ease_out_back(min(1, (t - t0) / .3))
        cv.save(); cv.translate(540 + 8 * math.sin(t * 50) * (t < t0 + .6), 1090); cv.scale(k, k); cv.rotate(-4)
        text(cv, "$0.00", 0, 0, 230, RED, stroke=14)
        cv.restore()
    return Prop(f, 0, 0, z=11)


def slip_hand(cv, hr, hl, t):
    x, y = hr[0], hr[1] - 90
    cv.save(); cv.translate(x, y); cv.rotate(-8)
    draw(cv, rrect(-150, -100, 150, 100, 10), (255, 250, 235), w=6)
    text(cv, "IOU $400", 0, -20, 58, RED)
    text(cv, "to: HANA", 0, 55, 44, INK, path=CB)
    cv.restore()


def tag(paid_at=None, txt="KENJI"):
    """Cardboard tag hanging on Kenji's chest; at paid_at a red PAID IN FULL stamp lands on it."""
    def f(cv, t):
        cv.drawPath(poly([(-70, -180), (0, -110), (70, -180)], close=False), strokep(INK, 5))
        draw(cv, rrect(-130, -110, 130, 30, 10), (240, 210, 150), w=6)
        if paid_at is None or t < paid_at: text(cv, txt, 0, -25, 58, INK)
        if paid_at is not None and t >= paid_at:
            k = min(1, (t - paid_at) / .12)
            cv.save(); cv.rotate(-12); cv.scale(1.6 - .6 * k, 1.6 - .6 * k)
            draw(cv, rrect(-150, -90, 150, 10, 10), None, outline=RED, w=8)
            text(cv, "PAID IN", 0, -50, 50, RED); text(cv, "FULL", 0, 2, 50, RED)
            cv.restore()
    return f


def stamp(x, y, t_hit):
    def f(cv, t):
        u = t - t_hit
        yy = -420 if u < -.3 else (-420 + 420 * smooth(min(1, (u + .3) / .3)) if u < 0 else (0 if u < .3 else -300 * smooth(min(1, (u - .3) / .3))))
        cv.save(); cv.translate(0, yy)
        draw(cv, rrect(-26, -240, 26, -90, 10), (160, 100, 60), w=6)
        draw(cv, ell(0, -250, 60, 34), (190, 120, 70), w=6)
        draw(cv, rrect(-90, -90, 90, 0, 8), RED, w=7)
        cv.restore()
    return Prop(f, x, y, 1.0, z=12)


def lanyard(cv, t):
    cv.drawPath(poly([(-60, -190), (0, -110), (60, -190)], close=False), strokep((240, 82, 124), 8))
    draw(cv, rrect(-70, -110, 70, -20, 8), WHITE, w=5)
    text(cv, "INTERN", 0, -52, 36, (240, 82, 124))


def day(n, c):
    def f(cv, t):
        k = min(1, t / .18)
        cv.save(); cv.translate(180, 150); cv.rotate(-6); cv.scale(1.4 - .4 * k, 1.4 - .4 * k)
        draw(cv, rrect(-130, -55, 130, 55, 16), c, w=7)
        text(cv, f"DAY {n}", 0, 6, 76, WHITE, stroke=6)
        cv.restore()
    return f


# ---------------------------------------------------------------- scenes
def s0(loop=False):
    """Hook: Kenji pounds on the coop, IOUs burst out, the pigeon slams the shutter. Mochi watches from the ledge."""
    T = 1.3
    cp = Prop(coop([T] if not loop else [T + .2]), 760, FLY - 20, 1.0, z=2)
    p = Pigeon(760, FLY - 345, .42, flip=True, seed=.2); p.z = 3; p.hidden = [(T, 99)] if not loop else [(T + .2, 99)]
    p.flap = [(0, T)]; p.expr = Steps("angry")
    k = Human(INTERN if loop else KENJI, 380, FLY + 80, .78, seed=.4); k.z = 4
    k.at(-1, pose="point", expr="intense", talk=1.1).at(.45, pose="cheer", expr="intense").at(.9, pose="point", expr="intense", talk=.6)
    k.at(T + .2, pose="hips", expr="angry")
    k.look.k = [(0, (1, -.4))]
    k.rot.k = [(0, -6), (.15, 6), (.45, -6), (.6, 6), (.9, -6), (1.05, 4), (1.3, 0)]
    c = Cat(930, FLY + 150, .42, flip=True, seed=.3); c.z = 6; c.at(-1, expr="smug" if not loop else "happy")
    c.look.k = [(0, (-1, -.3))]
    acts = [cp, p, k, c, fist_bangs(640, 1250, [0, .45, .9]), pow_(T, 760, 1270, .5)]
    if loop:
        acts.append(Prop(lanyard, 380, FLY + 80 - 140, 1.0, z=5))
        h = Human(HANA, 210, FLY + 120, .6, seed=.9); h.z = 5
        h.at(-1, pose="hips", expr="smug").at(1.4, pose="point", expr="smile", talk=.7)
        acts.append(h)
    else:
        acts.append(iou_storm(0, 760, 1250))
    if not loop:
        items = [dict(big("THIS PIGEON", 0, 300, 170), pop=False), dict(big("OWES $400.", 0, 470, 190, YELLOW), pop=False),
                 cap("(kenji collects. for 10%.)", 1.6, 650, 56, bg=WHITE)]
        dur = D[0]
    else:
        items = [big("NOW HE COLLECTS", 0, 300, 140, until=1.4), big("FOR HANA.", 0, 460, 180, YELLOW, until=1.4),
                 CS(["WHAT'S A PIGEON", "WORTH? COMMENT"], 1.4, 520, 76)]
        dur = D[6]
    return Scene(dur, bg=[(1.0, rooftop())], actors=acts, vig=60, items=items,
                 cam=Cam((560, 1440, 1.3), (560, 1445, 1.36), shake=(T, T + .3, 12)))


def s1():
    """DAY 1: the shutter opens, the pigeon pushes out ONE CRUMB. Kenji holds it up: 'IT'S VINTAGE.'"""
    T = 1.0
    cp = Prop(coop(), 760, FLY - 20, 1.0, z=2)
    p = Pigeon(760, FLY - 345, .42, flip=True, seed=.2); p.z = 3
    cr = Prop(lambda cv, t: crumb(cv, t, 1.3), 0, 0, 1.0, z=6)
    cr.x.k = [(0, 740), (T, 740), (T + .4, 560)]; cr.y.k = [(0, 1250), (T, 1250), (T + .25, 1500), (T + .4, 1560)]
    cr.hidden = [(T + .9, 99)]
    k = Human(KENJI, 380, FLY + 80, .78, seed=.4); k.z = 4
    k.at(-1, pose="beg", expr="smile").at(T + .3, pose="beg", expr="shock").at(T + .9, pose="hold", expr="sad")
    k.prop.set(T + .9, crumb_hand)
    k.look.k = [(0, (1, -.4)), (T + .3, (.6, .6)), (T + .9, (.2, -.2))]
    return Scene(D[1], bg=[(1.0, rooftop())], actors=[cp, p, cr, k], fg=[day(1, RED)], vig=60,
                 cam=Cam((560, 1440, 1.3), (540, 1450, 1.38)),
                 items=[big("PAYMENT:", .3, 330, 160), big("ONE CRUMB.", T, 490, 180, YELLOW),
                        cap('("it\'s vintage.")', T + 1.1, 660, 60, bg=WHITE)])


def s2():
    """DAY 2, night: stakeout. Kenji in a potted bush with binoculars (looking the wrong way); the pigeon struts past
    in a fake mustache. Fireworks."""
    bs = Prop(bush, 300, FLY + 60, 1.0, z=5)
    k = Human(KENJI, 300, FLY - 170, .62, seed=.4); k.z = 4
    k.at(-1, pose="binoc", expr="intense"); k.prop.set(-1, binoc_hand)
    k.at(1.9, flip=True)
    s = .7
    p = Pigeon(0, FLY + 80, s, flip=True, seed=.2); p.z = 6
    p.x.k = [(0, 1250), (3.5, 560)]
    p.at(0, walk=3.6)
    gl = Prop(disguise(0, 0), 0, 0, s * 1.6, z=7)
    gl.x.k = [(0, 1250 - 80 * s), (3.5, 560 - 80 * s)]
    gl.y.k = [(0, FLY + 80 - 232 * s), (99, FLY + 80 - 232 * s)]
    c = Cat(880, FLY + 120, .36, flip=True, seed=.3); c.z = 3; c.at(-1, expr="stare")
    return Scene(D[2], bg=[(1.0, rooftop(night=True))], actors=[c, k, bs, p, gl], fg=[day(2, (60, 110, 200))], vig=80,
                 cam=Cam((560, 1440, 1.2), (580, 1450, 1.26)),
                 items=[big("STAKEOUT.", 0, 330, 180), cap("(he walked right past.)", 1.9, 800, 58, bg=WHITE)])


def s3():
    """DAY 3: caught! The pigeon shakes his piggy bank: one button. $0.00. Mochi bats the button away."""
    T = 1.2
    pg = Prop(piggy(T), 560, FLY + 40, .8, z=4)
    bt = Prop(button, 0, 0, 1.0, z=6)
    bt.x.k = [(0, 560), (T, 560), (T + .4, 620), (T + 1.3, 620), (T + 1.6, 1300)]
    bt.y.k = [(0, 1660), (T, 1660), (T + .4, 1790), (T + 1.3, 1790), (T + 1.6, 1500)]
    bt.hidden = [(-9, T)]
    p = Pigeon(820, FLY - 100, .7, flip=True, seed=.2); p.z = 3; p.flap = [(T - .5, T + .3)]
    k = Human(KENJI, 260, FLY + 80, .8, seed=.4); k.z = 5
    k.at(-1, pose="present", expr="intense").at(T + .3, pose="facepalm", expr="sad")
    k.look.k = [(0, (1, 0))]
    c = Cat(760, FLY + 140, .45, flip=True, seed=.3); c.z = 7; c.at(-1, expr="stare").at(T + 1.2, expr="happy")
    c.look.k = [(0, (-.6, .2))]
    return Scene(D[3], bg=[(1.0, rooftop())], actors=[pg, p, k, bt, c, broke(T + .5)], fg=[day(3, (230, 120, 40))], vig=60,
                 cam=Cam((540, 1450, 1.28), (540, 1455, 1.33), shake=(T + .5, T + .9, 10)),
                 items=[cap("(he's broke. he's a pigeon.)", T + 1.0, 660, 56, bg=WHITE)])


def s4():
    """TWIST, ray close-up: Hana, holding the IOU: 'HE OWES ME.'"""
    h = Human(HANA, 470, 1960, 1.05, seed=.9); h.z = 3
    h.at(-1, pose="hold", expr="smug", talk=1.0).at(1.3, pose="hold", expr="smile")
    h.prop.set(-1, slip_hand)
    h.y.k = [(0, 2400), (.3, 1940), (.4, 1960)]
    return Scene(D[4], bg=[(1.0, rays(LILAC, (255, 230, 255), 470, 1150))], actors=[h, pow_(.3, 470, 1300, .7)], vig=60,
                 cam=Cam((540, 1000, 1.0), (540, 1000, 1.06), shake=(.3, .5, 12)),
                 items=[big('"HE OWES ME."', .3, 330, 170, YELLOW), cap("(she won his bet.)", 1.2, 520, 60, bg=WHITE)])


def s5():
    """The pigeon points at Kenji. Stamp: PAID IN FULL on Kenji's tag. Hana leads Kenji away."""
    T = 1.1
    cp = Prop(coop(), 900, FLY - 20, .8, z=2)
    p = Pigeon(870, FLY + 80, .55, flip=True, seed=.2); p.z = 3; p.flap = [(.2, .7)]
    k = Human(KENJI, 470, FLY + 80, .78, seed=.4); k.z = 4
    k.at(-1, pose="shrug", expr="worried").at(T + .1, pose="panic", expr="shock").at(T + 1.2, pose="idle", expr="sad")
    k.x.k = [(0, 470), (T + 1.2, 470), (D[5], 240)]
    k.at(T + 1.2, walk=2.0)
    tg = Prop(tag(T), 0, FLY + 80 - 320, 1.15, z=6)
    tg.x.k = [(0, 470), (T + 1.2, 470), (D[5], 240)]
    h = Human(HANA, 230, FLY + 80, .7, seed=.9); h.z = 5
    h.at(-1, pose="hips", expr="smug").at(T + .6, pose="point", expr="joy", talk=.6)
    h.x.k = [(0, 230), (T + 1.2, 230), (D[5], 0)]
    h.at(T + 1.2, walk=2.0)
    st = stamp(470, FLY + 80 - 360, T)
    return Scene(D[5], bg=[(1.0, rooftop())], actors=[cp, p, h, k, tg, st, pow_(T, 470, FLY - 330, .5)], vig=60,
                 cam=Cam((540, 1440, 1.25), (500, 1450, 1.3), shake=(T, T + .3, 14)),
                 items=[big("HE PAID", .1, 300, 170), big("WITH KENJI.", .1, 470, 170, YELLOW),
                        cap("(kenji was the $400.)", T + .9, 640, 58, bg=WHITE)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s0(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("nachtmusik", 0, s[1], style="jolly", bpm=200)
    m.cue("nachtmusik", s[1], s[2], style="musicbox", bpm=170)
    m.cue("funeral_march", s[2], s[3], style="sneaky", bpm=160, minor=True)
    m.cue("funeral_march", s[3], s[4], style="tension", bpm=210, minor=True)
    m.cue("minuet", s[4], s[5], style="triumph", bpm=190)
    m.cue("minuet", s[5], s[6], style="jolly", bpm=220)
    m.cue("nachtmusik", s[6], end, style="jolly", bpm=200)
    for a in (0, .45, .9): m.sfx("thud", a, .5)
    m.sfx("slam", 1.3, .7); coo(m, 1.0, .6, f0=420); meow(m, 2.2, .3); m.sting(1.6, "ding", .3)
    m.sfx("pop", s[1] + 1.0, .4); m.sting(s[1] + 1.1, "sad", .35); m.sting(s[1] + 2.1, "ding", .3)
    coo(m, s[2] + 1.0, .4, f0=300); m.sfx("pop", s[2] + .4, .25); m.sfx("pop", s[2] + 1.6, .25); m.sting(s[2] + 1.9, "question", .35)
    m.sfx("whoosh", s[3] + .7, .4); m.sfx("pop", s[3] + 1.6, .5); m.sfx("boom", s[3] + 1.7, .4); m.sting(s[3] + 1.8, "sad", .45)
    meow(m, s[3] + 2.4, .4)
    m.sfx("whoosh", s[4] + .1, .4); m.sfx("slam", s[4] + .3, .5); m.sting(s[4] + .4, "fanfare", .45)
    coo(m, s[5] + .3, .6); m.sfx("slam", s[5] + 1.1, .8); m.sting(s[5] + 1.2, "sad", .4); m.sting(s[5] + 2.2, "chime", .3)
    for a in (0, .45, .9): m.sfx("thud", s[6] + a, .5)
    m.sting(s[6] + 1.4, "question", .35)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep127", scenes, score, check="--check" in sys.argv)
