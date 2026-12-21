import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep80 import purr
from ep88 import wall
from ep89 import coo, sparkle

# Part 91: THIS MAN THINKS HE'S A CAT. FORMAT: Interview / documentary, as a nature film hosted by the pigeon. Kenji is back in his
# own body (no votes, so both options win) but the cat instincts stayed. The cat got the human part: worrying at 3 AM.

D = [2.7, 3.0, 3.3, 3.0, 3.4, 3.5, 3.3, 4.0]
POSES["leap"] = ((235, -650), (235, -650)); POSES["loaf"] = ((60, -300), (60, -300)); POSES["mug"] = ((190, -430), (150, -270))
POSES["carry"] = ((235, -330), (110, -300)); POSES["bill"] = ((230, -610), (170, -300))
GREEN = (110, 200, 70)


class CatMan(Human):
    """Kenji's own body with cat leftovers: tail, whiskers, and a full-body leap. cut = hide everything below that y."""
    cut = None
    def __init__(self, x, y, s, flip=False, seed=.5):
        super().__init__(KENJI, x, y, s, flip, seed=seed); self.leap = Steps(False); self.cat = Steps(True); self.z = 4
    def render(self, cv, t):
        c = self.cut(t) if self.cut else None
        cv.save()
        if c: cv.clipRect(skia.Rect(-900, -900, 2400, c))
        super().render(cv, t); cv.restore()
    def draw(self, cv, t):
        lp = self.leap(t)[0]
        if self.cat(t)[0]:
            w = 74 if lp else 44; pts = [(80, -260)]; x, y, a = 80, -260, -.2
            for i in range(13):
                u = i / 12; a += (.17 + .03 * math.sin(t * 40) if lp else .2 + .22 * math.sin(t * 4 - u * 3.5) * u); x += 27 * math.cos(a); y -= 27 * math.sin(a); pts.append((x, y))
            p = poly(pts, close=False); cv.drawPath(p, strokep(INK, w + 14)); cv.drawPath(p, strokep(anim.CAT_C, w)); cv.drawPath(poly(pts[-4:], close=False), strokep(anim.PATCH, w))
        if lp:
            for d in (-1, 1):
                f = (d * (225 + 14 * math.sin(t * 34 + d)), -95 + 16 * math.sin(t * 30 + d * 2)); tube(cv, (d * 45, -255), (d * 160, -240), f, 60, KENJI["pants"])
                cv.save(); cv.translate(*f); cv.rotate(-d * 48); draw(cv, ell(0, 6, 56, 30), KENJI["shoes"], w=7); cv.restore()
            cv.save(); cv.clipRect(skia.Rect(-900, -1500, 900, -222)); super().draw(cv, t); cv.restore()
        else: super().draw(cv, t)
    def _head(self, cv, t, expr):
        super()._head(cv, t, expr)
        if self.cat(t)[0]:
            for d in (-1, 1):
                for k, dy in enumerate((34, 58)): cv.drawPath(poly([(d * 98, dy), (d * 218, dy - 18 + k * 30 + 5 * math.sin(t * 9 + k))], close=False), strokep(INK, 7))
            draw(cv, poly([(-15, 34), (15, 34), (0, 51)]), (255, 135, 155), w=4)


class Host(Pigeon):
    """The pigeon presenter: explorer helmet, bow tie, microphone."""
    def draw(self, cv, t):
        super().draw(cv, t); hx = 70 + 4 * math.sin((t + self.seed) * 1.7); hy = -232 + 2 * math.sin((t + self.seed) * 2.4)
        if self.talking(t):
            o = 24 * abs(math.sin(t * 14)); draw(cv, poly([(hx + 46, hy + 8), (hx + 96, hy + 18 + o), (hx + 44, hy + 30 + o * .5)]), (225, 150, 40), w=5); draw(cv, poly([(hx + 46, hy - 8), (hx + 106, hy + 6 - o * .3), (hx + 46, hy + 16)]), (250, 205, 70), w=5)
        draw(cv, blob([(hx - 66, hy - 28), (hx - 50, hy - 88), (hx, hy - 108), (hx + 50, hy - 88), (hx + 66, hy - 28)]), (240, 215, 150), w=7)
        cv.drawPath(poly([(hx - 60, hy - 40), (hx + 60, hy - 40)], close=False), strokep((130, 80, 50), 13)); draw(cv, ell(hx + 4, hy - 26, 98, 14), (240, 215, 150), w=7)
        for d in (-1, 1): draw(cv, poly([(74, -158), (74 + d * 38, -180), (74 + d * 38, -136)]), RED, w=5)


def lounge(cv, t):
    sky(cv, (255, 200, 50), (255, 180, 40), 0, 1600)
    for j in range(9):
        for i in range(9):
            x, y = -60 + i * 150 + (j % 2) * 75, 60 + j * 180; cv.drawPath(poly([(x, y - 46), (x + 32, y), (x, y + 46), (x - 32, y)]), fillp((255, 222, 110)))
    draw(cv, rrect(610, 800, 900, 1200, 18), WHITE, w=11); cv.save(); cv.clipPath(rrect(636, 826, 874, 1174, 6), doAntiAlias=True); sky(cv, (70, 90, 200), (190, 150, 240), 800, 1200)
    r = random.Random(4)
    for i in range(22): cv.drawCircle(r.uniform(630, 880) + 12 * math.sin(t * 2 + i), 820 + (r.uniform(0, 360) + t * r.uniform(60, 120)) % 360, r.uniform(5, 10), fillp(WHITE))
    cv.restore(); cv.drawPath(poly([(755, 826), (755, 1174)], close=False), strokep(WHITE, 14))
    ground(cv, 1600, (20, 165, 160), (12, 120, 125)); cv.drawRect(skia.Rect(-400, 1578, 1500, 1606), fillp(WHITE)); draw(cv, ell(480, 1880, 560, 130), (240, 80, 110), w=10); cv.drawPath(ell(480, 1880, 480, 100), strokep((255, 215, 120), 12))
    string_lights(cv, t, [(-60, 900), (480, 960), (1120, 890)], sag=30)


def film(cv, t):
    """Viewfinder corners + blinking REC."""
    for x, dx in ((50, 1), (1030, -1)):
        for y, dy in ((110, 1), (1870, -1)): cv.drawPath(poly([(x + dx * 90, y), (x, y), (x, y + dy * 90)], close=False), strokep(INK, 20)); cv.drawPath(poly([(x + dx * 90, y), (x, y), (x, y + dy * 90)], close=False), strokep(WHITE, 10))
    if (t * 1.6) % 1 < .65 or t < .1: draw(cv, ell(110, 175, 20, 20), (255, 40, 60), w=6)
    text(cv, "REC  WILD KENJI", 150, 175, 52, WHITE, stroke=11, align="l")


def cuke(cv, t):
    draw(cv, rrect(-170, -42, 170, 42, 42), (70, 160, 60), w=10)
    for i in range(4): cv.drawPath(poly([(-120 + i * 70, -16 + 26 * (i % 2)), (-85 + i * 70, -16 + 26 * (i % 2))], close=False), strokep((150, 215, 100), 9))
    draw(cv, ell(172, 0, 13, 13), (110, 200, 90), w=6)


def hops(k, t0, n, y0, h=150, p=.42, x=None):
    ks = [(t0, y0)]
    for i in range(n): ks += [(t0 + i * p + p * .5, y0 - h), (t0 + (i + 1) * p, y0)]
    return ks


def show(p, a=-9, b=99): p.hidden = [(-99, a), (b, 999)]; return p
def jig(q, a, f=.2, n=24): q.rot.k = [(i * f, a if i % 2 else -a) for i in range(n)]; return q


def s0():
    k = CatMan(345, 1900, 1.12); k.leap.set(-1, True); k.at(-1, pose="leap", expr="shock", talk=9); k.y.k = [(0, 1820), (.15, 1800), (.4, 1930)] + hops(k, .4, 5, 1930, 80); k.look.k = [(0, (.7, .9))]; jig(k, 6, .21)
    c = Prop(cuke, 610, 1915, 1.0, z=5); c.rot.k = [(i * .3, -8 if i % 2 else -14) for i in range(12)]
    m = Cat(820, 1960, .78, hat="santa", seed=1.0); m.z = 3; m.at(-1, expr="stare"); m.look.k = [(0, (-.9, 0)), (1.5, (-.9, 0)), (1.65, (0, 0))]
    return Scene(D[0], bg=[(.8, lounge)], actors=[k, c, m], fg=[film], vig=0, cam=Cam((480, 1230, 1.04), (480, 1235, 1.0), shake=(0, .6, 14)),
                 items=[dict(big("THIS MAN THINKS", 0, 330, 215), pop=False), dict(big("HE'S A CAT.", 0, 500, 260, YELLOW), pop=False), cap("(1 cucumber did this.)", 1.2, 685, 74, bg=WHITE)])


def leaves(front):
    def f(cv, t):
        r = random.Random(3 if front else 8)
        for i in range(13 if front else 24):
            x = -80 + i * 98 if front else r.uniform(-60, 1100); y = 2030 if front else r.uniform(850, 1900); L = r.uniform(330, 470) if front else r.uniform(260, 420)
            cv.save(); cv.translate(x, y); cv.rotate(r.uniform(-38, 38) + 4 * math.sin(t * 2 + i)); p = skia.Path(); p.moveTo(0, 0); p.quadTo(-120, -L * .55, 0, -L); p.quadTo(120, -L * .55, 0, 0)
            draw(cv, p, [(30, 150, 90), (60, 185, 80), (15, 120, 95)][i % 3] if front else [(25, 110, 100), (20, 130, 90)][i % 2], w=9); cv.drawPath(poly([(0, -20), (0, -L + 50)], close=False), strokep((160, 230, 120), 7, 170)); cv.restore()
    return f


def s1():
    T = 1.25
    p = Host(360, 1850, 1.85, seed=.2); p.z = 5; p.at(-1, talk=T + 1.0); p.y.k = [(0, 2150), (.25, 1850)]; p.look = None
    k = CatMan(690, 2700, 1.15); k.z = 3; k.at(-1, pose="idle", expr="smug").at(T + 1.0, expr="joy"); k.y.k = [(T, 2700), (T + .22, 2010)]; k.look.k = [(0, (-.9, .3))]
    flop = Prop(leaves(True), 0, 0, z=6)
    return Scene(D[1], bg=[(.6, lambda cv, t: (rays((255, 110, 160), (255, 140, 180), 480, 1100)(cv, t), leaves(False)(cv, t)))], actors=[p, k, flop], fg=[film], vig=0, cam=Cam((480, 1230, 1.0), (490, 1220, 1.08)),
                 items=[big("DEEP IN A LIVING ROOM...", 0, 385, 200, until=T), big("LIVES A WILD KENJI.", T, 385, 225, YELLOW), cap("\"he's behind me, isn't he.\"", T + .65, 575, 70, bg=WHITE)])


def s2():
    """The gift on the doormat."""
    T = 1.2
    m = Human(MOM, 765, 1900, 1.05, flip=True, seed=.3); m.z = 2; m.at(-1, pose="beg", expr="joy", talk=.9).at(T, pose="panic", expr="shock").at(T + .95, pose="hips", expr="angry", talk=.9)
    k = CatMan(-250, 1900, 1.05); k.z = 3; k.at(-1, walk=.8, pose="carry", expr="smug").at(T, pose="hips", expr="joy"); k.x.k = [(0, -250), (.85, 265)]
    g = Human(GERALD, 1000, 2010, .92, seed=.7); g.z = 6; g.at(-1, expr="smile", pose="idle", talk=9).at(T + .3, pose="wave"); g.rot.k = [(0, -90)]; g.x.k = [(0, 330), (.85, 850), (T - .1, 850), (T, 860)]; g.y.k = [(0, 1890), (T - .15, 1890), (T, 1905)]
    bow = Prop(lambda cv, t: ([draw(cv, poly([(0, 0), (d * 88, -58), (d * 88, 58)]), RED, w=8) for d in (-1, 1)], draw(cv, ell(0, 0, 24, 24), YELLOW, w=7)), 560, 1855, 1.0, z=7); show(bow, T)
    return Scene(D[2], bg=[(.8, wall((60, 190, 240), (95, 210, 250), (130, 60, 170)))], actors=[m, k, g, bow, pow_(T, 540, 1880, 1.4)], fg=[film], vig=0, cam=Cam((480, 1230, 1.0), (490, 1240, 1.05), shake=(T, T + .3, 16)),
                 items=[big("HE BRINGS MOM GIFTS.", 0, 385, 210, until=T), big("IT'S GERALD.", T, 385, 270, YELLOW), cap('"PUT HIM BACK."', T + .95, 575, 88, bg=WHITE)])


def bed(cv, t):
    draw(cv, rrect(-330, -620, 330, 0, 60), (240, 70, 110), w=11)
    for i in range(3):
        for j in range(2): cv.drawCircle(-190 + i * 190, -480 + j * 130, 15, fillp((180, 30, 80)))
    draw(cv, rrect(-370, -240, 370, 0, 40), WHITE, w=11); draw(cv, rrect(-250, -320, -10, -220, 40), (255, 240, 200), w=9); draw(cv, rrect(10, -320, 250, -220, 40), (255, 240, 200), w=9); draw(cv, rrect(-370, -170, 370, 30, 30), (120, 90, 230), w=11)
    cv.save(); cv.translate(230, -520); cv.rotate(8 + 4 * math.sin(t * 4)); draw(cv, rrect(-130, -60, 130, 60, 14), YELLOW, w=9); text(cv, "$900", 0, 0, 100, INK); cv.restore()


def s3():
    T = 1.15
    b = Prop(bed, 640, 1720, .95, z=1)
    k = CatMan(200, 1960, 1.0); k.at(-1, pose="think", expr="neutral").at(T - .15, pose="leap", expr="joy").at(T + .3, pose="loaf", expr="smug").at(T + .9, expr="sleep")
    k.look.k = [(0, (.9, -.2)), (.7, (.9, -.2)), (.85, (.6, 1))]; k.x.k = [(T - .15, 200), (T + .22, 480)]; k.y.k = [(T - .15, 1960), (T + .05, 1720), (T + .25, 2130), (T + .35, 2090)] + [(T + .4 + i * .05, 2090 + (4 if i % 2 else 0)) for i in range(34)]
    k.cut = lambda t: 1790 if t > T + .2 else None
    box = Prop(box_prop("BED", "(box only)", 470, 290), 480, 2010, 1.0, z=6); box.rot.k = [(T + .2, 0), (T + .3, 5), (T + .4, -4), (T + .5, 0)]
    return Scene(D[3], bg=[(.8, wall((60, 205, 150), (95, 225, 175), (250, 130, 50), "zig"))], actors=[b, k, box, pow_(T + .25, 480, 1800, 1.3)], fg=[film], vig=0, cam=Cam((480, 1230, 1.0), (485, 1260, 1.07)),
                 items=[big("MOM GOT HIM A BED.", 0, 385, 225, until=T), big("HE PICKED THE BOX.", T, 385, 225, YELLOW), cap("(prrrrrrrrr)", T + .8, 575, 82, bg=WHITE)])


def s4():
    """The laptop."""
    T, U = 1.1, 2.3
    h = Human(HANA, 765, 1960, 1.0, flip=True, seed=.7); h.z = 2; h.at(-1, pose="type", expr="smile", talk=.5).at(.35, pose="panic", expr="shock", talk=1.6).at(U, pose="shrug", expr="shock")
    k = CatMan(360, 700, 1.0); k.z = 5; k.at(-1, pose="loaf", expr="smug"); k.y.k = [(0, 1500), (.3, 1975), (.4, 1945)]; k.cut = lambda t: 1755 if t > .28 else None; k.look.k = [(0, (0, 0)), (T, (0, 0)), (T + .2, (0, -.9))]
    lap = Prop(lambda cv, t: (draw(cv, rrect(-230, -30, 230, 12, 14), (190, 200, 220), w=9), [draw(cv, rrect(-200 + i * 45, -24, -165 + i * 45, -4, 5), WHITE, w=4) for i in range(9)]), 360, 1775, 1.05, z=6)
    desk = Prop(lambda cv, t: (draw(cv, rrect(-700, 0, 700, 50, 10), (255, 205, 80), w=11), draw(cv, rrect(-560, 50, 560, 500, 6), (230, 150, 50), w=11)), 480, 1790, z=5.5)
    def mail(cv, t):
        n = int(max(0, t - T) * 26); draw(cv, rrect(-400, -150, 400, 170, 34), WHITE, w=11); cv.drawPath(rrect(-400, -150, 400, -62, 34), fillp((240, 70, 110))); text(cv, "TO: EVERYONE", 0, -106, 70, WHITE)
        for j in range(2):
            q = max(0, min(14, n - j * 14))
            if q: text(cv, "g" * q, -360, -8 + j * 90, 92, INK, align="l")
    em = Prop(mail, 470, 985, .95, z=9); show(em, T); em.s.k = [(T, .4), (T + .15, 1.08), (T + .25, .95)]; jig(em, 1.5, .3)
    return Scene(D[4], bg=[(.8, wall((255, 120, 170), (255, 150, 190), (90, 60, 160), "tile"))], actors=[h, k, lap, desk, em, pow_(.3, 360, 1740, 1.3)], fg=[film], vig=0, cam=Cam((480, 1230, 1.0), (485, 1225, 1.04), shake=(.28, .55, 14)),
                 items=[big("HE SAT ON HER LAPTOP.", 0, 385, 210, until=T), big("HE SENT AN EMAIL.", T, 385, 225, YELLOW, until=U), big('BOSS: "I AGREE."', U, 385, 235)])


def s5():
    """3 AM. The cat has human thoughts now."""
    T = 1.25
    def bg(cv, t):
        wall((52, 44, 130), (62, 54, 150), (30, 26, 90))(cv, t); glow(cv, 170, 1110, 330, (120, 130, 255), 90); moon(cv, 170, 1110, 80); stars(cv, t, 30, 4, 1500)
    c = Cat(480, 1960, 1.3, seed=1.0); c.z = 4; c.at(-1, expr="sleep").at(T, expr="shock"); c.tailspeed.k = [(0, .4)]
    c.y.k = [(T - .05, 2050), (T + .1, 1930), (T + .25, 1960)]; c.look.k = [(T, (0, 0)), (T + .8, (-.8, 0)), (T + 1.3, (.8, 0)), (T + 2, (0, 0))]
    hb = Prop(lambda cv, t: draw(cv, rrect(-460, -640, 460, 100, 70), (235, 120, 60), w=12), 480, 2000, z=2)
    pil = Prop(lambda cv, t: draw(cv, rrect(-330, -120, 330, 120, 80), WHITE, w=11), 480, 1590, z=3)
    bl = Prop(lambda cv, t: (draw(cv, blob([(-640, 0), (-300, -60 + 8 * math.sin(t * 3)), (0, -30), (300, -60 - 8 * math.sin(t * 3)), (640, 0), (640, 500), (-640, 500)]), (40, 190, 190), w=12), [draw(cv, ell(d * 105, -28, 62, 44), anim.CAT_C, w=9) for d in (-1, 1)]), 480, 1850, z=5)
    ck = Prop(lambda cv, t: (draw(cv, rrect(-150, -80, 150, 80, 24), (40, 30, 50), w=10), text(cv, "3:00", 0, 0, 120, (255, 70, 90))), 790, 1110, 1.0, z=3); ck.rot.k = [(0, 4)]
    return Scene(D[5], bg=[(.8, bg)], actors=[hb, pil, c, bl, ck], fg=[film], vig=70, cam=Cam((480, 1230, 1.0), (480, 1290, 1.16)),
                 items=[big("THE CAT GOT", 0, 355, 210, until=T), big("THE HUMAN PART.", 0, 535, 235, YELLOW, until=T), dict(CS(['WAITER: "ENJOY!"'], T, 350, 92), xy=(465, 350)), dict(CS(['ME: "YOU TOO!"'], T + .75, 500, 104, bg=YELLOW), xy=(465, 500)), cap("(that was in 2019.)", T + 1.45, 645, 72, bg=WHITE)])


def carrier(cv, t):
    draw(cv, rrect(-190, -270, 190, 0, 40), (70, 140, 250), w=11); cv.drawPath(rrect(-60, -330, 60, -262, 24), strokep(INK, 32)); cv.drawPath(rrect(-60, -330, 60, -262, 24), strokep(WHITE, 16)); draw(cv, rrect(-140, -220, 140, -40, 24), (30, 30, 60), w=9)
    for i in range(6): cv.drawPath(poly([(-115 + i * 46, -215), (-115 + i * 46, -45)], close=False), strokep(WHITE, 11))


def s6():
    T, U = 1.0, 2.2
    m = Human(MOM, 1300, 2010, 1.05, flip=True, seed=.3); m.z = 3; m.at(-1, pose="carry", expr="joy", talk=1.0).at(U, expr="joy", talk=.7); m.x.k = [(0, 1000), (.3, 780)]
    cr = Prop(carrier, 540, 1960, .9, z=5); cr.x.k = [(0, 790), (.3, 560)]; jig(cr, 4, .17)
    k = CatMan(240, 2010, 1.12); k.at(-1, pose="panic", expr="shock").at(T, pose="bill", expr="shout", talk=1.15).at(U, pose="hips", expr="intense"); k.look.k = [(0, (.9, 0))]; k.cat.set(T + .15, False)
    k.x.k = [(i * .05, 240 + (8 if i % 2 else -8)) for i in range(20)] + [(T, 240)]
    k.prop = Steps(None); k.prop.set(T, lambda cv, a, b, t: (cv.save(), cv.translate(*a), cv.rotate(10 * math.sin(t * 16)), draw(cv, rrect(-85, -175, 85, 10, 8), WHITE, w=8), text(cv, "RENT", 0, -120, 72, RED), text(cv, "$1,400", 0, -45, 54, INK), cv.restore()))
    tail = Prop(lambda cv, t: (lambda p: (cv.drawPath(p, strokep(INK, 60)), cv.drawPath(p, strokep(anim.CAT_C, 46))))(poly([(-120 + i * 24, 40 * math.sin(i * .6 + t * 14)) for i in range(11)], close=False)), 300, 1750, z=7)
    tail.x.k = [(T + .15, 330), (T + 1.0, 180)]; tail.y.k = [(T + .15, 1720), (T + .45, 1300), (T + 1.05, 2200)]; tail.rot.k = [(T + .15, 0), (T + 1.05, 560)]; show(tail, T + .15)
    return Scene(D[6], bg=[(.7, rays((120, 70, 220), (145, 95, 240), 480, 1250))], actors=[m, cr, k, tail, pow_(T + .15, 330, 1700, 1.2), sparkle(U, 240, 1500)], fg=[film], vig=0, cam=Cam((480, 1230, 1.0), (470, 1235, 1.05), shake=(T, T + .8, 9)),
                 items=[big('"VET DAY, HONEY!"', 0, 385, 235, until=T), big('"I\'M HUMAN! I PAY RENT!"', T, 385, 205, YELLOW, until=U), big("CURED. 1 SECOND.", U, 385, 235)])


def s7():
    T, U = 1.0, 1.75
    k = CatMan(345, 1900, 1.12); k.cat.set(-1, False); k.at(-1, pose="cheer", expr="joy", talk=.9).at(T + .25, pose="idle", expr="neutral").at(U, pose="leap", expr="shock", talk=9); k.cat.set(U, True); k.leap.set(U, True)
    k.look.k = [(T, (0, 0)), (T + .3, (.8, .9))]; k.y.k = [(0, 1900), (.2, 1860), (.4, 1900), (.6, 1860), (.8, 1900), (U - .02, 1900), (U + .14, 1760), (U + .4, 1930)] + hops(k, U + .4, 5, 1930, 80)
    k.rot.k = [(U, 0)] + [(U + .1 + i * .21, 6 if i % 2 else -6) for i in range(12)]
    c = Prop(cuke, 610, 1915, 1.0, z=5); c.x.k = [(T - .2, 1300), (U - .25, 610)]; c.rot.k = [(T - .2, 700), (U - .25, -14)] + [(U + i * .3, -8 if i % 2 else -14) for i in range(9)]
    m = Cat(820, 1960, .78, hat="santa", seed=1.0); m.z = 3; m.at(-1, expr="neutral").at(T, expr="smug").at(U + .6, expr="stare"); m.look.k = [(0, (-.9, 0))]
    return Scene(D[7], bg=[(.8, lounge)], actors=[k, c, m, pow_(U, 345, 1500, 1.7)], fg=[film], vig=0, cam=Cam((480, 1235, 1.0), (480, 1230, 1.04), shake=(U, U + .5, 14)),
                 items=[big("100% HUMAN AGAIN!", 0, 330, 225, until=U), big("...99%.", U, 385, 205, YELLOW), CS(["WHAT CAT THING", "DO YOU DO?"], U + .65, 580, 92)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def scream(m, t, d=.7, g=.4):
    np = music.np; tt = np.arange(int(d * music.SR)) / music.SR; u = tt / d; f = 720 + 520 * np.sin(np.pi * np.minimum(1, u * 1.2)) + 26 * np.sin(2 * np.pi * 9 * tt); ph = 2 * np.pi * np.cumsum(f) / music.SR
    m._add((np.sin(ph) + .4 * np.sin(2 * ph) + .2 * np.sin(3 * ph)) * np.minimum(1, u * 12) * (1 - u) ** .5 * .35, t, g)


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end); U = s[7] + 1.75
    m.cue("jingle_bells", 0, s[1], style="tension", bpm=228)
    m.cue("god_rest_ye", s[1], s[2], style="sneaky", bpm=150)
    m.cue("we_wish_you", s[2], s[2] + 1.15, style="jolly", bpm=212); m.cue("joy_to_the_world", s[2] + 1.3, s[3], style="sneaky", bpm=176, minor=True)
    m.cue("silent_night", s[3], s[3] + 1.1, style="triumph", bpm=150); m.cue("silent_night", s[3] + 1.4, s[4], style="musicbox", bpm=112)
    m.cue("deck_the_halls", s[4], s[5], style="jolly", bpm=226)
    m.cue("silent_night", s[5], s[5] + 1.2, style="musicbox", bpm=96); m.cue("carol_of_the_bells", s[5] + 1.25, s[6], style="sneaky", bpm=168)
    m.cue("jingle_bells", s[6], s[6] + 1.0, style="jolly", bpm=208); m.cue("carol_of_the_bells", s[6] + 1.0, s[6] + 2.2, style="tension", bpm=236); m.cue("joy_to_the_world", s[6] + 2.2, U - .3, style="triumph", bpm=206)
    m.cue("jingle_bells", U, end, style="tension", bpm=228)
    scream(m, .02, .9, .5); m.sfx("boom", .02, .8); m.sfx("pop", 1.2, .5); scream(m, 1.7, .5, .25)
    coo(m, s[1] + .1, .7); coo(m, s[1] + .65, .6, 320); m.sfx("whoosh", s[1] + 1.2, .6); m.sting(s[1] + 1.3, "question", .5); coo(m, s[1] + 1.95, .6, 260)
    m.sfx("slam", s[2] + 1.2, 1.1); m.sting(s[2] + 1.3, "sad", .4); m.sfx("pop", s[2] + 2.15, .6)
    m.sfx("whoosh", s[3] + 1.0, .7); m.sfx("slam", s[3] + 1.4, .8); purr(m, s[3] + 1.8, 1.1, .6)
    m.sfx("slam", s[4] + .3, 1.0); m.sfx("pop", s[4] + 1.1, .6)
    for i in range(14): m.sfx("pop", s[4] + 1.15 + i * .07, .22)
    m.sting(s[4] + 2.3, "ding", .6)
    m.sfx("boom", s[5] + 1.25, .8); m.sfx("pop", s[5] + 1.25, .5); m.sfx("pop", s[5] + 2.0, .6); m.sting(s[5] + 2.7, "sad", .45)
    m.sfx("whoosh", s[6] + .1, .5); scream(m, s[6] + 1.0, .6, .35); m.sfx("pop", s[6] + 1.15, 1.0); m.sfx("whoosh", s[6] + 1.3, .5); m.sting(s[6] + 2.2, "fanfare", .6)
    m.sting(s[7] + .1, "chime", .5); m.sfx("whoosh", s[7] + .85, .5); scream(m, U, .9, .5); m.sfx("boom", U, .9); m.sfx("pop", U + .65, .5); meow(m, U + 1.5, .5)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep91", scenes, score, check="--check" in sys.argv)
