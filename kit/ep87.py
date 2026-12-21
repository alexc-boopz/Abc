import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep72 import coo
from ep85 import tick

# Part 87: MY HUMAN IS A TABLE. FORMAT: Mochi's POV. Kenji's back is locked at 90 degrees, so Mom puts a tablecloth on
# him. He gets promoted to footstool, lamp and ping pong table, can't reach the cookie on his own back, and then Mochi
# does what cats do to every table. The turkey falls on his foot, CRACK, he is cured, and dinner is on Mom. Grounded.

SN = Snow(26, seed=587)
POSES["slam"] = ((95, -330), (95, -330)); POSES["knock"] = ((215, -330), (150, -270)); POSES["paddle"] = ((230, -430), (120, -300))
D = [2.9, 3.0, 1.25, 1.25, 1.75, 3.6, 4.0, 3.5, 3.8]


# ---------------------------------------------------------------- food and furniture (origin = base)
def turkey(cv, t=0):
    draw(cv, ell(0, -14, 165, 26), (225, 232, 245), w=8)
    for d in (-1, 1):
        cv.drawPath(poly([(d * 95, -80), (d * 160, -135)], close=False), strokep(INK, 34)); cv.drawPath(poly([(d * 95, -80), (d * 160, -135)], close=False), strokep((250, 240, 220), 20))
        draw(cv, ell(d * 165, -140, 20, 20), (250, 240, 220), w=6)
    draw(cv, blob([(-125, -40), (-100, -130), (0, -170), (100, -130), (125, -40), (0, -14)]), (214, 122, 48), w=9)
    for d in (-1, 1): draw(cv, ell(d * 88, -66, 46, 40), (190, 98, 36), w=7)
    cv.drawPath(ell(-34, -128, 34, 13), fillp((255, 205, 140), 200))


def candle(cv, t=0):
    f = 6 * math.sin(t * 21); glow(cv, 0, -165, 60, (255, 200, 80), 130)
    draw(cv, rrect(-17, -120, 17, 0, 6), (240, 60, 80), w=7); draw(cv, blob([(-15, -140), (f, -195), (15, -140), (0, -124)]), (255, 205, 60), w=5)


def glass(cv, t=0):
    draw(cv, poly([(-36, -105), (36, -105), (26, 0), (-26, 0)]), (200, 235, 255), w=7); draw(cv, poly([(-31, -62), (31, -62), (25, -4), (-25, -4)]), (150, 60, 160), w=0)


def cookie(cv, t=0):
    draw(cv, ell(0, -42, 54, 50), (226, 160, 88), w=8)
    for x, y in ((-22, -58), (16, -66), (24, -28), (-12, -26)): cv.drawCircle(x, y, 9, fillp((96, 52, 32)))


class TableK(Human):
    """Kenji stuck bent over at 90 degrees, facing right. Things stand on his back at local y = -432."""
    cloth = ((235, 60, 80), (255, 250, 240)); shade_ = False; reach = False
    def draw(self, cv, t):
        S = self.st; e = self.expr(t)[0]; br = math.sin((t + self.seed) * 2.6); wob = 5 * math.sin(t * 24)
        cv.save(); cv.translate(60, 0); shadow(cv, 0, 0, 300)
        cv.restore()
        for d in (-1, 1):
            wk = 26 * math.sin(t * 13 + d) if self.walking(t) else 0
            fx = -140 + d * 52 + wk
            tube(cv, (-150 + d * 34, -300), (-168 + d * 48 + wob * .4, -150), (fx, -18), 60, S["pants"])
            draw(cv, ell(fx + 12, -10, 54, 27), S["shoes"]); cv.drawPath(rrect(fx - 38, -2, fx + 62, 12, 6), fillp(S["sole"]))
        def arm(dx):
            if self.reach:
                a = t * 11 + dx; h = (40 + 70 * math.cos(a) + dx * 30, -470 + 26 * math.sin(a))
            else: h = (165 + dx * 60 + 10 * math.sin(t * 7 + dx), -118 + 4 * br)
            tube(cv, (150 + dx * 20, -330), (190 + dx * 70, -250 if not self.reach else -480), h, 46, S["top"]); draw(cv, ell(*h, 31, 31), S["skin"], w=6)
        arm(-1)
        body = blob([(-215, -370), (-120, -428), (60, -428), (195, -400), (215, -320), (150, -262), (-60, -262), (-200, -268), (-232, -310)])
        draw(cv, body, S["top"], w=8); cv.save(); cv.clipPath(body, doAntiAlias=True); cv.drawRect(skia.Rect(-250, -300, 230, -240), fillp(S["top_sh"])); cv.restore(); draw(cv, body, None, w=8)
        if self.cloth:
            a, b = self.cloth; p = skia.Path(); p.moveTo(-255, -440); p.lineTo(185, -440)
            xs = [185 - i * 55 for i in range(9)]
            for i in range(8): p.quadTo(xs[i] - 27, -262 + 9 * math.sin(t * 5 + i), xs[i + 1], -308)
            p.close(); draw(cv, p, b, w=8); cv.save(); cv.clipPath(p, doAntiAlias=True)
            for i in range(9):
                for j in range(4):
                    if (i + j) % 2: cv.drawRect(skia.Rect(-255 + i * 50, -440 + j * 45, -205 + i * 50, -395 + j * 45), fillp(a))
            cv.restore(); draw(cv, p, None, w=8)
        arm(1)
        cv.save(); cv.translate(312, -318 + 4 * br); cv.rotate(6 + 3 * math.sin(t * 5)); 
        if self.shade_: glow(cv, 0, 60, 330, (255, 235, 140), 170)
        self._head(cv, t, e)
        if self.shade_:
            draw(cv, poly([(-90, -330), (90, -330), (210, -70), (-210, -70)]), (255, 205, 80), w=10)
            for x in range(-180, 181, 45): cv.drawPath(ell(x, -70, 9, 16), fillp((230, 70, 110)))
        cv.restore()


def onback(f, k, lx, s=1.0, z=6, t0=None):
    """A thing standing on the table `k` at local x `lx`; with t0 it slams down from above at t0."""
    x, y = k.x(0) + lx * k.s(0), k.y(0) - 436 * k.s(0)
    p = Prop(f, x, y, s, z=z)
    if t0 is not None: p.y.k = [(t0 - .3, y - 130), (t0, y), (t0 + .09, y - 18), (t0 + .18, y)]
    return p


def dining(cv, t):
    sky(cv, (28, 84, 215), (52, 120, 240), 0, 1560)
    for j in range(8):
        for i in range(9):
            x, y = -60 + i * 150 + (j % 2) * 75, 60 + j * 200; cv.drawPath(poly([(x, y - 38), (x + 26, y), (x, y + 38), (x - 26, y)]), fillp((86, 150, 255)))
    draw(cv, rrect(690, 860, 1010, 1210, 20), WHITE, w=10); cv.save(); cv.clipPath(rrect(712, 882, 988, 1188, 8), doAntiAlias=True)
    sky(cv, (255, 140, 120), (255, 205, 150), 880, 1190); cv.translate(500, 500); SN(cv, t); cv.restore()
    cv.drawPath(poly([(850, 882), (850, 1188)], close=False), strokep(WHITE, 14))
    string_lights(cv, t, [(-60, 830), (420, 860), (1120, 800)], sag=40)
    ground(cv, 1560, (255, 196, 60), (240, 150, 30)); cv.drawRect(skia.Rect(-400, 1536, 1500, 1570), fillp(WHITE))
    for i in range(12): cv.drawPath(poly([(i * 130 - 100, 1570), (i * 190 - 420, 2400)], close=False), strokep((225, 150, 40), 6))


def wallset(a, b, fl, dots=False):
    def f(cv, t):
        sky(cv, a, a, 0, 1560)
        for i in range(14):
            if dots:
                for j in range(9): cv.drawCircle(-80 + i * 120 + (j % 2) * 60, 80 + j * 170, 24, fillp(b))
            else: cv.drawRect(skia.Rect(-200 + i * 140, 0, -130 + i * 140, 1560), fillp(b))
        ground(cv, 1560, fl, shade(fl, .75)); cv.drawRect(skia.Rect(-400, 1540, 1500, 1566), fillp(WHITE))
    return f


def base(expr="shock", x=365, y=2020, s=1.12, talk=9):
    k = TableK(KENJI, x, y, s, seed=.5); k.z = 5; k.at(-1, expr=expr, talk=talk); return k


def s0():
    k = base("shock"); k.look.k = [(0, (.2, -.8))]; tick(k, 30, .11, 1)
    m = Human(MOM, 215, 1900, 1.2, seed=.3); m.z = 3; m.at(-1, pose="slam", expr="joy", talk=3)
    tk = onback(turkey, k, -150, .95, t0=.22)
    c = Cat(k.x(0) + 112, k.y(0) - 436 * 1.12, .5, hat="santa", seed=1.0); c.z = 7; c.at(-1, expr="stare").at(1.6, expr="smug")
    return Scene(D[0], bg=[(.9, dining)], actors=[m, k, c, tk, pow_(.22, 220, 1440, 1.1)], vig=0, cam=Cam((470, 1230, 1.06), (470, 1240, 1.0), shake=(.0, .6, 14)),
                 items=[dict(big("MY HUMAN IS A TABLE.", 0, 345, 215), pop=False), dict(cap("(his back locked.)", 0, 520, 76), pop=False, until=1.5), cap('MOM: "FINALLY USEFUL!"', 1.5, 520, 72, bg=WHITE)])


def s1():
    """Hana knocks on him."""
    T = 1.35
    k = base("worried", 365, 2030, talk=0); k.at(T, expr="shout", talk=1.6); k.look.k = [(0, (-.8, -.4)), (T, (-.8, -.6))]
    h = Human(HANA, 200, 1890, 1.2, seed=.1); h.z = 3; h.at(-1, pose="knock", expr="smile", talk=1.2).at(T + .1, pose="think", expr="neutral").at(T + .8, expr="smug", talk=.7)
    h.rot.k = [(0, 0), (.25, 5), (.4, 0), (.55, 5), (.7, 0), (.85, 5), (1.0, 0)]
    c = Cat(k.x(0) + 112, k.y(0) - 488, .5, hat="santa", seed=1.0); c.z = 7; c.at(-1, expr="neutral")
    return Scene(D[1], bg=[(.8, wallset((120, 215, 90), (145, 232, 110), (225, 80, 150)))], actors=[h, k, c] + [pow_(q, 440, 1490, .45) for q in (.25, .55, .85)], vig=0, cam=Cam((470, 1230, 1.0), (490, 1250, 1.07), shake=(T, T + .3, 10)),
                 items=[big('"IS IT OAK?"', 0, 385, 250, until=T), big('"I\'M KENJI!"', T, 385, 250, YELLOW), cap("(soft wood. very soft.)", T + .7, 560, 70, bg=WHITE)])


def s2():
    """Footstool."""
    k = base("sad", 500, 2030, 1.0, talk=0); k.cloth = None
    def arm(cv, t):
        draw(cv, rrect(-200, -760, 200, -40, 90), (240, 70, 90), w=11); draw(cv, rrect(-240, -350, 240, -20, 60), (255, 100, 115), w=11)
    ch = Prop(arm, 150, 2010, 1.05, z=1); seat = Prop(lambda cv, t: draw(cv, rrect(-240, -330, 240, -10, 60), (255, 100, 115), w=11), 150, 2010, 1.05, z=3)
    g = Human(GERALD, 170, 1960, 1.0, seed=.1); g.z = 2; g.at(-1, pose="cheer", expr="joy")
    def legs(cv, t):
        for d in (0, 1):
            tube(cv, (0, 40 + d * 20), (130, -90 + d * 20), (285, -30), 58, GERALD["pants"]); w = 7 * math.sin(t * 9 + d * 2)
            cv.save(); cv.translate(300 + d * 60, -52); cv.rotate(w); draw(cv, ell(0, -20, 34, 62), (255, 205, 70), w=8); cv.restore()
    l = Prop(legs, 210, 1660, 1.0, z=7)
    return Scene(D[2], bg=[(.8, wallset((130, 70, 205), (150, 92, 228), (60, 200, 190), True))], actors=[ch, g, seat, k, l], vig=0, cam=Cam((470, 1230, 1.08), (470, 1230, 1.02)),
                 items=[dict(big("THEN A FOOTSTOOL.", 0, 385, 225), pop=False)])


def s3():
    """Lamp."""
    k = base("worried", 330, 2040, 1.2, talk=0); k.cloth = None; k.shade_ = True
    c = Cat(k.x(0) - 60, k.y(0) - 512, .62, acc=("glasses",), seed=1.0); c.z = 7
    def book(cv, t):
        draw(cv, poly([(-120, -70), (0, -44), (120, -70), (120, 60), (0, 86), (-120, 60)]), (240, 80, 60), w=9); text(cv, "NAPS", 0, 6, 62, WHITE)
    b = Prop(book, c.x(0), c.y(0) - 50, .9, z=8); tick(b, 12, .2, 3)
    return Scene(D[3], bg=[(.8, wallset((20, 40, 95), (28, 52, 118), (90, 60, 150)))], actors=[k, c, b], vig=0, cam=Cam((480, 1230, 1.0), (480, 1240, 1.06)),
                 items=[dict(big("THEN A LAMP.", 0, 385, 260, YELLOW), pop=False)])


def s4():
    """Ping pong."""
    k = base("shock", 400, 2050, 1.05, talk=0); k.cloth = ((30, 160, 90), (40, 180, 105)); k.look.k = [(0, (-1, -.5))] + [(.2 + i * .3, ((1 if i % 2 else -1), -.8)) for i in range(7)]
    m = Human(MOM, 130, 1900, 1.0, seed=.3); m.z = 3; m.at(-1, pose="paddle", expr="intense", talk=2)
    def pad(cv, hr, hl, t): cv.save(); cv.translate(*hr); cv.rotate(20 + 30 * math.sin(t * 10.5)); draw(cv, rrect(-9, -50, 9, 10, 4), (190, 130, 80), w=6); draw(cv, ell(0, -100, 62, 66), RED, w=9); cv.restore()
    m.prop.set(-1, pad)
    p = Pigeon(775, 1430, .9, flip=True, band=True, seed=.2); p.z = 3; p.flap = [(-1, 9)]; p.y.k = [(i * .3, 1400 if i % 2 else 1450) for i in range(9)]
    def net(cv, t): draw(cv, rrect(-8, -90, 8, 0, 4), WHITE, w=6)
    n = onback(net, k, -20, 1.0)
    b = Prop(lambda cv, t: draw(cv, ell(0, 0, 25, 25), WHITE, w=7), 300, 1400, z=9)
    b.x.k = [(i * .3, 730 if i % 2 else 310) for i in range(8)]
    b.y.k = [(i * .15, (1330 if i % 2 == 0 else (1545 if i % 4 == 1 else 1545))) for i in range(15)]
    return Scene(D[4], bg=[(.8, rays((255, 120, 60), (255, 190, 60), 470, 1400))], actors=[m, p, k, n, b], vig=0, cam=Cam((470, 1230, 1.0), (470, 1235, 1.06)),
                 items=[dict(big("THEN THIS.", 0, 385, 270), pop=False), cap("(the pigeon won 11-2.)", .65, 590, 70, bg=WHITE)])


def s5():
    """The cookie on his own back."""
    T = 2.35
    k = base("intense", 440, 2030, 1.02, talk=0); k.cloth = None; k.reach = True; k.walks = [(-1, T)]; k.at(T, expr="sad", talk=1.0); k.look.k = [(0, (-1, -.8))]
    k.flip.k = [(-99, False)] + [(.55 + i * .3, i % 2 == 0) for i in range(6)]
    ck = Prop(cookie, 420, 2030 - 440, 1.1, z=6); ck.hidden = [(T, 99)]; tick(ck, 30, .15, 5)
    c = Cat(400, 1590, .62, hat="santa", seed=1.0); c.z = 7; c.hidden = [(-9, T - .3)]; c.y.k = [(T - .3, 900), (T, 1588), (T + .08, 1570), (T + .16, 1588)]; c.at(-1, expr="stare").at(T, expr="happy", talk=.9)
    crumbs = []
    for i in range(7):
        q = Prop(lambda cv, t: draw(cv, ell(0, 0, 12, 10), (226, 160, 88), w=5), 400, 1450, z=8); q.hidden = [(-9, T + .1)]; q.x.k = [(T + .1, 400), (T + .8, 400 + (i - 3) * 95)]; q.y.k = [(T + .1, 1460), (T + .35, 1370 - 20 * (i % 3)), (T + .8, 1760)]; crumbs.append(q)
    return Scene(D[5], bg=[(.8, rays((20, 175, 165), (90, 225, 200), 420, 1500))], actors=[k, ck, c] + crumbs, vig=0, cam=Cam((450, 1230, 1.0), (440, 1240, 1.07), shake=(T, T + .25, 12)),
                 items=[big("THE LAST COOKIE IS", 0, 345, 200, until=T), big("ON HIS OWN BACK.", 0, 520, 200, YELLOW, until=T), big("I HELPED.", T, 385, 270)])


def s6():
    """Cat law: tables must be empty."""
    ts = (1.15, 1.75, 2.75)
    k = base("worried", 375, 2060, 1.1, talk=0); k.at(ts[0], expr="shock").at(2.2, expr="shout", talk=1.8); k.look.k = [(0, (-.9, -.7))]
    y0 = 2060 - 480
    c = Cat(545, y0, .62, hat="santa", seed=1.0); c.z = 6; c.at(-1, expr="stare")
    c.x.k = [(0, 550), (.9, 520), (1.5, 530), (2.6, 510), (9, 505)]
    th = []
    for f, x, s, t0 in ((glass, 140, 1.0, ts[0]), (candle, 205, 1.0, ts[1]), (turkey, 360, .0, ts[2])):
        if s == 0: s = .75; x = 345
        p = Prop(f, x, y0, s, z=7); p.x.k = [(t0 - .3, x), (t0, 105), (t0 + .12, 60), (t0 + .6, 10)]; p.y.k = [(t0, y0), (t0 + .12, y0 + 20), (t0 + .32, y0 + 260), (t0 + .5, y0 + 760)]; p.rot.k = [(t0, 0), (t0 + .5, -150)]; th.append(p)
    th[0].x.k = [(ts[0] - .3, 140)] + th[0].x.k[1:]
    th[2].x.k = [(0, 345), (ts[2] - .55, 345), (ts[2], 140), (ts[2] + .12, 80), (ts[2] + .6, 30)]
    def paw(cv, t):
        cx = c.x(t)
        for p, t0, off in zip(th, ts, (45, 25, 135)):
            if t0 - .45 < t < t0 + .1:
                q = smooth((t - t0 + .45) / .15); hx = lerp(cx - 70, p.x(t) + off, q); tube(cv, (cx - 60, y0 - 90), ((cx + hx) / 2, y0 - 130), (hx, y0 - 55), 44, anim.CAT_C); draw(cv, ell(hx, y0 - 55, 32, 30), WHITE, w=7)
    pw = Prop(paw, 0, 0, z=8)
    m = Human(MOM, 215, 1880, 1.05, seed=.3); m.z = 3; m.at(-1, pose="hips", expr="smile").at(ts[0], expr="worried").at(2.05, pose="panic", expr="shock", talk=2)
    m.look.k = [(0, (.6, .5))]
    return Scene(D[6], bg=[(.9, dining)], actors=[m, k, c, pw] + th, vig=0, cam=Cam((450, 1230, 1.0), (430, 1250, 1.1), shake=(ts[2] + .4, ts[2] + .8, 16)),
                 items=[big("CATS HAVE 1 LAW:", 0, 385, 225, until=1.0), big("TABLES MUST BE", 1.0, 345, 210, until=2.1), big("EMPTY.", 1.0, 520, 230, YELLOW, until=2.1), big('"NOT THE TURKEY!"', 2.1, 385, 220), cap("(it's the law.)", 2.95, 560, 74, bg=WHITE)])


def s7():
    """Turkey on the toe, CRACK, cured. Dinner is on Mom."""
    T, U = .5, 1.95
    k = base("shock", 330, 2030, 1.12); k.hidden = [(T, 99)]
    u = Human(KENJI, 330, 2050, 1.2, seed=.5); u.z = 5; u.hidden = [(-9, T), (U, 99)]; u.at(T, pose="cheer", expr="joy", talk=1.6); u.y.k = [(T, 2050), (T + .22, 1880), (T + .45, 2050), (T + .7, 1960), (T + .95, 2050)]; u.rot.k = [(T, 45), (T + .16, -10), (T + .3, 0)]
    tk = Prop(turkey, 265, 2030, .8, z=7); tk.x.k = [(0, 215), (T - .1, 240), (T + .3, 560), (U - .1, 800), (9, 800)]; tk.y.k = [(0, 1700), (.3, 2000), (T, 2000), (T + .45, 1050), (U - .4, 700), (U - .05, 700)]; tk.hidden = [(U, 99)]; tk.rot.k = [(T, 0), (U, 720)]
    c = Cat(800, 2050, .72, flip=True, hat="santa", seed=1.0); c.z = 6; c.at(-1, expr="smug").at(T, expr="shock"); c.hidden = [(-9, T), (U, 99)]
    m = Human(MOM, 420, 2110, 1.32, seed=.3); m.z = 5; m.hidden = [(-9, U)]; m.at(U, pose="hips", expr="intense").at(U + .7, expr="angry", talk=.8); m.rot.k = [(U, 5), (U + .1, -3), (U + .2, 0)]
    def gravy(cv, t):
        turkey(cv, t)
        for x, w in ((-110, 34), (-40, 28), (55, 32), (118, 26)):
            h = min(1, max(0, (t - U) / 1.0)) * (90 + (x % 50)); draw(cv, rrect(x - w / 2, -30, x + w / 2, h, 14), (150, 84, 36), w=6)
    hd = Prop(gravy, 420, 2110 - 1.32 * 725, 1.3, z=7); hd.hidden = [(-9, U)]
    c2 = Cat(830, 2030, .6, flip=True, hat="santa", seed=1.0); c2.z = 6; c2.hidden = [(-9, U)]; c2.at(-1, expr="smug")
    def bg(cv, t): (rays((255, 205, 40), (255, 245, 150), 380, 1450) if t < U else rays((200, 30, 70), (240, 70, 90), 420, 1250))(cv, t)
    return Scene(D[7], bg=[(.8, bg)], actors=[k, u, tk, c, m, hd, c2, pow_(T, 330, 1500, 1.5), pow_(U, 420, 1130, 1.4)], vig=0, cam=Cam((470, 1230, 1.0), (470, 1220, 1.06), shake=(T, U + .4, 16)),
                 items=[big("*CRACK*", .42, 385, 280, until=1.05), big("HE'S FIXED!!", 1.05, 385, 250, YELLOW, until=U), big("DINNER IS ON MOM.", U, 345, 225), cap("(literally.)", U + .7, 500, 74, bg=WHITE)])


def s8():
    """Loop: the first shot again. This time it is a punishment."""
    k = base("sad", talk=0); k.at(.3, expr="worried", talk=.8).at(3.45, expr="shock", talk=1); k.look.k = [(0, (-.6, -.6)), (3.3, (.2, -.8))]
    m = Human(MOM, 215, 1900, 1.2, seed=.3); m.z = 3; m.at(-1, pose="point", expr="angry", talk=1.2).at(1.5, pose="hips", expr="smug").at(3.2, pose="cheer", expr="joy")
    c = Cat(k.x(0) + 112, k.y(0) - 488, .5, hat="santa", seed=1.0); c.z = 7; c.at(-1, expr="smug").at(1.6, expr="stare")
    c.look.k = [(0, (0, 0)), (1.6, (0, 0)), (1.9, (-1, .3))]
    g = onback(glass, k, -120, 1.1); g.x.k = [(2.2, g.x(0)), (3.0, g.x(0) - 70), (9, g.x(0) - 70)]
    y0 = k.y(0) - 488
    def paw(cv, t):
        if t < 1.9: return
        cx = c.x(t); hx = lerp(cx - 50, g.x(t) + 45, smooth((t - 1.9) / .3)); tube(cv, (cx - 40, y0 - 70), ((cx + hx) / 2, y0 - 105), (hx, y0 - 50), 34, anim.CAT_C); draw(cv, ell(hx, y0 - 50, 26, 24), WHITE, w=6)
    return Scene(D[8], bg=[(.9, dining)], actors=[m, k, c, g, Prop(paw, 0, 0, z=8)], vig=0, cam=Cam((470, 1240, 1.0), (470, 1230, 1.06)),
                 items=[big("GROUNDED. AS A TABLE.", 0, 345, 205, YELLOW), CS(["WHAT FURNITURE", "WOULD YOU BE?"], 1.3, 540, 76)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7(), s8()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("we_wish_you", 0, s[1], style="jolly", bpm=208)
    m.cue("god_rest_ye", s[1], s[2], style="sneaky", bpm=184)
    m.cue("deck_the_halls", s[2], s[3], style="jolly", bpm=226)
    m.cue("silent_night", s[3], s[4], style="musicbox", bpm=126)
    m.cue("jingle_bells", s[4], s[5], style="triumph", bpm=236)
    m.cue("carol_of_the_bells", s[5], s[5] + 2.35, style="tension", bpm=210)
    m.cue("jingle_bells", s[5] + 2.4, s[6], style="musicbox", bpm=160)
    m.cue("god_rest_ye", s[6], s[6] + 2.1, style="sneaky", bpm=160)
    m.cue("carol_of_the_bells", s[6] + 2.1, s[7] + .45, style="tension", bpm=228, minor=True)
    m.cue("joy_to_the_world", s[7] + .6, s[7] + 1.95, style="triumph", bpm=220)
    m.cue("silent_night", s[7] + 2.0, s[8], style="sneaky", bpm=150, minor=True)
    m.cue("we_wish_you", s[8], end, style="jolly", bpm=208)
    m.sfx("slam", .2, 1.1)
    for t in (.25, .55, .85): m.sfx("thud", s[1] + t, .9)
    m.sting(s[1] + 2.05, "ding", .5)
    m.sfx("pop", s[2] + .02, .8); m.sfx("pop", s[3] + .02, .8); m.sting(s[3] + .05, "chime", .4)
    for i in range(6): m.sfx("pop", s[4] + .15 + i * .3, .9)
    coo(m, s[4] + .8, .6)
    for i in range(6): m.sfx("whoosh", s[5] + .5 + i * .3, .4)
    m.sfx("thud", s[5] + 2.35, .8); meow(m, s[5] + 2.6, .5); m.sting(s[5] + 2.5, "sad", .3)
    for t in (1.15, 1.75, 2.75): m.sfx("whoosh", s[6] + t - .05, .6); m.sfx("slam", s[6] + t + .5, .8 if t < 2 else 1.2)
    m.sting(s[6] + 1.0, "ding", .4)
    m.sfx("slam", s[7] + .45, 1.3); m.sfx("scratch", s[7] + .5, .6); m.sting(s[7] + 1.05, "fanfare", .5); m.sfx("boom", s[7] + 1.95, 1.0); m.sting(s[7] + 2.5, "sad", .4)
    m.sting(s[8] + 1.3, "question", .4); meow(m, s[8] + 2.2, .4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep87", scenes, score, check="--check" in sys.argv)
