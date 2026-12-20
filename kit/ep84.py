import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep72 import coo
from ep80 import purr
from ep82 import Chick, loaf, peep

# Part 84: RENT A DAD, $5. FORMAT: Infomercial. The two fired dads (Kenji and the pigeon, in fake moustaches) sell themselves
# on a used-DAD lot. Every demo of a dad skill goes wrong on air; everyone wants a refund; the chicks pay 1 worm for forever.

VIOLET, MINT, PAPER, STACHE = (112, 62, 196), (110, 232, 196), (255, 252, 240), (112, 62, 34)
SN, SNF = Snow(90, seed=284), Snow(28, seed=285, near=True)
POSES["whack"] = ((240, -620), (120, -330)); POSES["whack2"] = ((250, -330), (120, -330)); POSES["guns"] = ((290, -430), (290, -430))
POSES["reach"] = ((300, -640), (110, -300)); POSES["nap"] = ((90, -250), (90, -250)); POSES["slap"] = ((150, -280), (290, -560))


def santa(cv, y=-185, s=1.0):
    cv.save(); cv.translate(0, y); cv.rotate(-7); cv.scale(s, s)
    draw(cv, blob([(-140, 0), (-90, -130), (40, -210), (190, -120), (150, -90), (140, 0)]), (236, 40, 60), w=9); draw(cv, rrect(-165, -34, 165, 34, 34), WHITE, w=9); draw(cv, ell(186, -96, 40, 40), WHITE, w=8); cv.restore()


def stache(cv, x=0, y=58, s=1.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s); draw(cv, blob([(-104, 8), (-70, -26), (-24, -20), (0, -6), (24, -20), (70, -26), (104, 8), (58, 24), (0, 10), (-58, 24)]), STACHE, w=7); cv.restore()


class Dad(Human):
    """Kenji with a fake moustache (and a Santa hat)."""
    hat, fuzz = False, True
    def _head(self, cv, t, expr):
        super()._head(cv, t, expr)
        if self.fuzz: stache(cv)
        if self.hat: santa(cv)


DADK = dict(KENJI, hood=False, top=(250, 250, 255), top_sh=(210, 216, 240), tie=(230, 50, 70), mustache=False)


class DadPigeon(Pigeon):
    def draw(self, cv, t):
        super().draw(cv, t)
        hx = 70 + (28 * ((((t + self.seed) * 8) / (2 * math.pi)) % 1) if self.walking(t) else 4 * math.sin((t + self.seed) * 1.7)); stache(cv, hx + 50, -202 + 2 * math.sin((t + self.seed) * 2.4), .62)


def burst(label, size=150, r=170, col=YELLOW, tc=RED, n=13):
    def f(cv, t):
        draw(cv, poly([((r if i % 2 == 0 else r * .8) * math.cos(i * math.pi / n), (r if i % 2 == 0 else r * .8) * math.sin(i * math.pi / n)) for i in range(2 * n)]), col, w=10); text(cv, label, 0, 0, size, tc)
    return f


def tag(l, w=360, h=120, size=84, col=RED, tc=WHITE):
    def f(cv, t): draw(cv, rrect(-w / 2, -h / 2, w / 2, h / 2, 14), col, w=10); text(cv, l, 0, 0, size, tc)
    return f


def slap(p, t0, s=1.0, r=-8):
    p.hidden = [(-99, t0)]; p.s.k = [(t0, s * 2.6), (t0 + .12, s * .9), (t0 + .22, s), (99, s)]; p.rot.k = [(0, r)]; return p
def jig(q, a, f=.2, n=24, p=0): q.rot.k = [(i * f, a if (i + p) % 2 else -a) for i in range(n)]; return q
def show(p, a=-9, b=99): p.hidden = [(-99, a), (b, 999)]; return p


def lot(dusk=False):
    """Used-dad lot: pennants, balloons, a giant price board, snowy plum asphalt."""
    top, bot = ((92, 50, 150), (255, 130, 120)) if dusk else (MINT, (236, 255, 190))
    def f(cv, t):
        sky(cv, top, bot, 100, 1650); clouds(cv, t, 720, WHITE, 90 if dusk else 220, 22)
        for x, y, s, c in ((-70, 1640, 1.0, (70, 190, 170)), (210, 1650, .7, (90, 210, 180)), (960, 1640, 1.1, (70, 190, 170))):
            c = shade(c, .5) if dusk else c; draw(cv, poly([(x - 170 * s, y), (x, y - 520 * s), (x + 170 * s, y)]), c, w=0); draw(cv, poly([(x - 56 * s, y - 350 * s), (x, y - 520 * s), (x + 56 * s, y - 350 * s), (x, y - 385 * s)]), WHITE, w=0)
        for y0, sd in ((640, 0), (790, 2)):
            for i in range(13):
                x = -60 + i * 98; y = y0 + 60 * math.sin(math.pi * (i + .5) / 13); k = 14 * math.sin(t * 5 + i + sd)
                draw(cv, poly([(x, y), (x + 80, y + 4), (x + 40 + k, y + 92)]), [(255, 60, 90), YELLOW, (40, 120, 255), WHITE][(i + sd) % 4], w=7)
            cv.drawPath(poly([(-60 + i * 98, y0 + 60 * math.sin(math.pi * min(1, (i + .5) / 13))) for i in range(13)], close=False), strokep(INK, 8))
        ground(cv, 1640, VIOLET, (70, 36, 140)); cv.drawPath(blob([(-200, 1660), (150, 1600), (500, 1640), (850, 1596), (1300, 1660), (500, 1700)]), fillp(WHITE))
        for x in (120, 470, 820): cv.drawPath(poly([(x, 1760), (x - 80, 2200)], close=False), strokep((255, 240, 150), 16))
        SN(cv, t)
    return f


def balloons(x, y, seed=0):
    def f(cv, t):
        for i, c in enumerate(((255, 60, 100), YELLOW, (40, 140, 255))):
            bx = (i - 1) * 88 + 14 * math.sin(t * 2 + i + seed); by = -430 - (i == 1) * 80 + 10 * math.sin(t * 3 + i); cv.drawPath(poly([(0, 0), (bx, by)], close=False), strokep(INK, 6)); draw(cv, ell(bx, by - 60, 60, 74), c, w=9); cv.drawPath(ell(bx - 20, by - 84, 13, 20), fillp(WHITE, 190))
    return Prop(f, x=x, y=y, z=1)


D = [2.6, 3.0, 3.0, 3.0, 2.5, 3.3, 3.3, 3.8]


def s0():
    """The lot: a price sticker lands on his face, mid-shout."""
    k = Dad(DADK, 400, 2060, 1.3, seed=.4); k.z = 3; k.at(-1, pose="panic", expr="shock", talk=.9).at(1.0, pose="guns", expr="joy", talk=2); k.look.k = [(0, (.8, -.2)), (1, (0, 0))]; jig(k, 4, .2, 6); k.rot.k += [(9, 0)]
    p = DadPigeon(830, 1830, 1.35, flip=True, seed=.4); p.z = 4; p.flap = [(-1, 9)]; p.y.k = [(i * .2, 1830 - (80 if i % 2 == 0 else 0)) for i in range(14)]; jig(p, 6)
    st = Prop(burst("$5"), x=640, y=1060, s=1.0, z=5); st.s.k = [(0, 1.15), (.12, .9), (.25, 1.0), (9, 1.0)]; st.rot.k = [(0, 26), (.15, 12), (9, 12)]
    n = slap(Prop(tag("NO REFUNDS", 400, 120, 92, (40, 90, 240)), 385, 1680, z=5), .95)
    return Scene(D[0], bg=[(.9, lot())], actors=[balloons(60, 1760), k, p, st, n, pow_(.95, 385, 1680, 1.0)], fg=[SNF], vig=0, cam=Cam((480, 1240, 1.12), (480, 1200, 1.0), shake=(0, .4, 16)),
                 items=[dict(big("RENT A DAD! ONLY $5!", 0, 345, 205), pop=False), dict(cap("(slightly used.)", 0, 490, 66, bg=WHITE), pop=False)])


def s1():
    """Demo 1: he guards the thermostat."""
    T = 1.15
    def hall(cv, t):
        sky(cv, (70, 170, 255), (150, 215, 255), 0, 1650)
        for x in range(-100, 1200, 130): cv.drawRect(skia.Rect(x, 0, x + 60, 1650), fillp((90, 186, 255)))
        draw(cv, rrect(-100, 1560, 1200, 1650, 4), WHITE, w=10); ground(cv, 1650, (255, 150, 60), (230, 110, 40))
        for i in range(9): x = 20 + i * 120; draw(cv, poly([(x - 34, 600), (x + 34, 600), (x, 690 + 40 * (i % 3))]), (226, 246, 255), w=7)
    def thermo(cv, t):
        hot = t < T; draw(cv, ell(0, 0, 165, 165), WHITE, w=13); cv.drawPath(ell(0, 0, 128, 128), strokep((255, 90, 60) if hot and t > .7 else (50, 130, 255), 20)); text(cv, str(4 + (int((t - .7) * 8) if .7 < t < T else 0)) + "°", 8, 4, 140, INK)
    h = Human(dict(HANA, top=(255, 90, 150)), 190, 2010, 1.02, seed=.4); h.z = 3; h.at(-1, pose="cold", expr="worried").at(.45, pose="reach").at(T, pose="panic", expr="shock"); h.look.k = [(0, (.8, -.6)), (9, (.8, -.2))]
    k = Dad(DADK, 1300, 2060, 1.2, seed=.4); k.z = 4; k.x.k = [(0, 1500), (T - .25, 1500), (T, 705), (9, 705)]; k.at(-1, pose="reach", expr="shout", talk=0).at(T, pose="hips", expr="shout", talk=1.0).at(T + 1.0, pose="point", expr="smug"); k.flip.set(-1, True); k.look.k = [(0, (.8, 0))]
    def sweater(cv, t):
        draw(cv, blob([(-150, -120), (0, -140), (150, -120), (230, 70), (150, 100), (128, 20), (130, 170), (-130, 170), (-128, 20), (-150, 100), (-230, 70)]), (40, 190, 110), w=11)
        for y in (-50, 30, 110): cv.drawPath(poly([(-120 + i * 30, y + (16 if i % 2 else -16)) for i in range(9)], close=False), strokep(YELLOW if y == 30 else WHITE, 13))
    w = Prop(sweater, x=200, y=1480, s=1.1, z=5); w.hidden = [(-9, T + 1.0)]; w.x.k = [(T + 1.0, 620), (T + 1.25, 200), (9, 200)]; w.y.k = [(T + 1.0, 1500), (T + 1.25, 1400), (9, 1425)]; w.rot.k = [(T + 1, 200), (T + 1.25, 6), (9, 6)]
    return Scene(D[1], bg=[(.8, hall)], actors=[Prop(thermo, 290, 1085, z=1), h, k, w, pow_(T, 600, 1200, 1.6)], vig=0, cam=Cam((475, 1210, 1.0), (475, 1210, 1.07), shake=(T, T + .35, 22)),
                 items=[big("HE GUARDS THE HEAT!", 0, 385, 205, until=T), big('"WHO TOUCHED IT?!"', T, 385, 220, YELLOW), cap('"wear a SWEATER."', T + 1.0, 560, 68, bg=WHITE)])


def s2():
    """Demo 2: asleep in front of the TV."""
    T = 1.7
    def den(cv, t):
        sky(cv, (96, 20, 80), (170, 40, 100), 0, 1650)
        for y in range(80, 1650, 150):
            for x in range(-40, 1200, 150): cv.drawPath(ell(x + (y // 150 % 2) * 75, y, 20, 20), fillp((200, 70, 120), 150))
        ground(cv, 1650, (30, 150, 150), (20, 110, 120)); xmas_tree(cv, t, 60, 1700, .95)
        glow(cv, 480, 1300, 620, (120, 220, 255), int(60 + 45 * abs(math.sin(t * 9)) * abs(math.sin(t * 5.3))))
    k = Dad(DADK, 400, 1985, 1.12, seed=.2); k.z = 3; k.at(-1, pose="nap", expr="sleep").at(T, pose="point", expr="shout", talk=1.0); k.rot.k = [(0, -7), (.6, -10), (1.2, -7), (T, -9), (T + .1, 3), (9, 0)]; k.look.k = [(0, (.8, .5))]
    def back(cv, t): draw(cv, blob([(-330, 60), (-340, -560), (0, -690), (340, -560), (330, 60)]), (255, 150, 40), w=13)
    def front(cv, t):
        draw(cv, rrect(-300, -40, 300, 260, 40), (255, 130, 30), w=13)
        for d in (-1, 1): draw(cv, rrect(d * 330 - 75, -190, d * 330 + 75, 280, 70), (255, 168, 70), w=13)
    def remote(cv, t): draw(cv, rrect(-95, -30, 95, 30, 16), INK, w=0); [cv.drawPath(ell(-66 + i * 34, 0, 10, 10), fillp(RED if i == 0 else WHITE)) for i in range(5)]
    c = Cat(1200, 1960, .95, flip=True, hat="santa", seed=1.0); c.z = 6; c.x.k = [(0, 1250), (.25, 1250), (1.2, 800), (9, 800)]; c.walks = [(.25, 1.2)]; c.at(-1, expr="smug").at(T, expr="shock"); c.look.k = [(0, (.9, 0))]
    r = Prop(remote, x=720, y=1555, z=7); r.x.k = [(0, 720), (1.2, 720), (1.5, 800), (T, 800), (9, 800)]; r.y.k = [(0, 1555), (1.2, 1555), (1.5, 1800), (T, 1800), (T + .2, 1330), (T + .5, 1830), (9, 1830)]; r.rot.k = [(T, 0), (T + .5, 300), (9, 300)]
    def zz(cv, t):
        if t < T:
            for i in range(3): u = (t * .7 + i / 3) % 1; text(cv, "Z", 620 + 150 * u, 1080 - 240 * u, 90 + 70 * u, WHITE, stroke=12)
    return Scene(D[2], bg=[(.8, den)], actors=[Prop(back, 400, 1760, z=1), k, Prop(front, 400, 1780, z=4), c, r, Prop(zz, 0, 0, z=8), pow_(T, 470, 1250, 2.0)], vig=0, cam=Cam((475, 1230, 1.0), (475, 1210, 1.07), shake=(T, T + .4, 24)),
                 items=[big("HE WATCHES THE TV!", 0, 385, 210, until=T), big('"I WAS WATCHING THAT!"', T, 385, 220, YELLOW), cap("(he was not.)", T + .6, 545, 70, bg=WHITE)])


def s3():
    """Demo 3: he fixes the sink, on air."""
    T = 1.3
    def kitchen(cv, t):
        sky(cv, (255, 220, 60), (255, 236, 130), 0, 2000)
        for y in range(600, 1500, 120): cv.drawRect(skia.Rect(-100, y, 1200, y + 8), fillp((255, 250, 200)))
        for x in range(-60, 1200, 120): cv.drawRect(skia.Rect(x, 600, x + 8, 1500), fillp((255, 250, 200)))
        draw(cv, rrect(-100, 1330, 1200, 1390, 8), WHITE, w=12); draw(cv, rrect(-100, 1390, 1200, 2300, 0), (230, 60, 90), w=12)
        cv.drawPath(rrect(560, 1440, 900, 2100, 10), strokep((160, 30, 70), 12)); tube(cv, (730, 1330), (730, 1110), (640, 1170), 46, (190, 205, 225), ow=9)
    k = Dad(DADK, 300, 2060, 1.15, seed=.4); k.z = 3; k.at(-1, pose="whack", expr="smile")
    for i in range(3): k.at(.2 + i * .36, pose="whack2").at(.38 + i * .36, pose="whack")
    k.at(T, pose="shrug", expr="joy", talk=.1); k.y.k = [(0, 2060), (T, 2060), (T + 1.2, 1960), (9, 1960)]; k.look.k = [(0, (.7, -.1))]
    def wrench(cv, hr, hl, t): cv.save(); cv.translate(*hr); cv.rotate(-40 if hr[1] < -450 else 50); draw(cv, rrect(-22, -230, 22, 40, 14), (150, 170, 200), w=9); draw(cv, poly([(-64, -310), (-24, -270), (24, -270), (64, -310), (70, -220), (22, -190), (-22, -190), (-70, -220)]), (150, 170, 200), w=9); cv.restore()
    k.prop.set(-1, wrench); k.prop.set(T, None)
    r = random.Random(3); P = [(r.uniform(-1, 1), r.uniform(0, 1), r.uniform(20, 46)) for _ in range(46)]
    def jet(cv, t):
        if t < T: return
        g = min(1, (t - T) / .15); tube(cv, (730, 1330), (750, 1000), (730, 1330 - 600 * g), 130 + 20 * math.sin(t * 30), (90, 200, 255), ow=12); cv.drawPath(poly([(715, 1300), (718, 1330 - 560 * g)], close=False), strokep(WHITE, 24))
        for a, b, s in P:
            u = (t * 1.5 + b) % 1
            if t - T > u * .5: draw(cv, ell(730 + a * 620 * u, 760 - 260 * u * (1 - u) * 2 + 900 * u * u, s, s * 1.2), (120, 215, 255), w=7)
    def lvl(t): return 2150 - 520 * smooth((t - T - .1) / 1.1)
    def water(cv, t):
        if t < T: return
        y = lvl(t); cv.drawPath(poly([(-200, 2600)] + [(x, y + 20 * math.sin(x * .016 + t * 7)) for x in range(-200, 1301, 40)] + [(1300, 2600)]), fillp((40, 150, 255), 215)); cv.drawPath(poly([(x, y + 20 * math.sin(x * .016 + t * 7)) for x in range(-200, 1301, 40)], close=False), strokep(WHITE, 16))
    p = DadPigeon(1250, 1500, 1.05, flip=True, seed=.4); p.z = 6; p.x.k = [(0, 1300), (T + .4, 1300), (D[3], 720)]; p.y.k = [(T + i * .1, lvl(T + i * .1) + 40 + 14 * math.sin(i)) for i in range(20)]
    def ring(cv, t): cv.save(); cv.translate(p.x(t), p.y(t) - 30); draw(cv, ell(0, 0, 190, 62), (255, 120, 180), w=11); [cv.drawPath(ell(-120 + i * 60, 4, 15, 13), fillp(WHITE)) for i in range(5)]; cv.restore()
    return Scene(D[3], bg=[(.85, kitchen)], actors=[k, Prop(jet, 0, 0, z=2), Prop(water, 0, 0, z=5), p, Prop(ring, 0, 0, z=7), pow_(T, 730, 1250, 1.4)], vig=0, cam=Cam((475, 1230, 1.0), (475, 1210, 1.05), shake=(T, T + .6, 24)),
                 items=[big("HE FIXES THE SINK!", 0, 385, 210, until=T), big("NOW IT'S A POOL!", T, 385, 235, YELLOW), cap("(no extra charge.)", T + .6, 545, 66, bg=WHITE)])


def s4():
    """But wait: a second dad."""
    T = 1.05
    def box(cv, t):
        draw(cv, rrect(-300, -330, 300, 0, 12), (40, 190, 240), w=13); draw(cv, rrect(-46, -330, 46, 0, 0), YELLOW, w=9); text(cv, "DAD #2", 0, -160, 150, WHITE, stroke=14)
    def lid(cv, t): draw(cv, rrect(-340, -90, 340, 0, 12), (20, 150, 220), w=13); [draw(cv, ell(d * 70, -130, 74, 46), YELLOW, w=10) for d in (-1, 1)]
    b = Prop(box, 470, 1960, z=4, s=1.15); jig(b, 3, .09, 12); b.rot.k += [(9, 0)]
    l = Prop(lid, 470, 1590, z=5, s=1.15); l.y.k = [(0, 1590), (T, 1590), (T + .45, 300), (9, 300)]; l.x.k = [(T, 470), (T + .5, 1300), (9, 1300)]; l.rot.k = [(T, 0), (T + .5, 220), (9, 220)]
    p = DadPigeon(420, 1960, 2.1, seed=.4); p.z = 3; p.hidden = [(-9, T)]; p.y.k = [(T, 2100), (T + .25, 1600), (T + .4, 1690), (9, 1690)]; p.flap = [(T, T + .8)]
    f = slap(Prop(burst("FREE", 130, 190, YELLOW, RED), 790, 1330, z=6), T + .55, 1.0, 14)
    return Scene(D[4], bg=[(.6, rays((250, 40, 120), (255, 96, 160)))], actors=[b, l, p, f, pow_(T, 470, 1480, 2.0)], vig=0, cam=Cam((475, 1230, 1.0), (475, 1210, 1.06), shake=(T, T + .35, 22)),
                 items=[big("BUT WAIT!", 0, 385, 260, until=T), big("2ND DAD FREE!", T, 385, 240, YELLOW), cap("(left for bread. twice.)", T + .7, 560, 64, bg=WHITE)])


def s5():
    """The dad joke, then the refund."""
    A, B = 1.0, 2.25
    c = Cat(475, 2010, 1.75, seed=1.0); c.z = 3; c.hidden = [(A, B)]; c.talks = [(0, .8)]; c.at(-1, expr="neutral").at(A, expr="stare"); c.s.k = [(0, 1.7), (B, 1.75), (D[5], 2.0)]
    k = Dad(DADK, 475, 2180, 1.6, seed=.4); k.z = 3; show(k, A, B); k.at(-1, pose="guns", expr="joy", talk=9); jig(k, 5, .16)
    st = slap(Prop(tag("REFUND.", 560, 210, 170, RED), 475, 1730, z=6), B + .35, 1.15, -8)
    g, h = rays((30, 190, 120), (80, 220, 150)), rays((255, 120, 20), (255, 156, 60))
    return Scene(D[5], bg=[(.6, lambda cv, t: (h if A <= t < B else g)(cv, t))], actors=[c, k, st, pow_(B + .4, 475, 1730, 1.8)], vig=0, cam=Cam((475, 1230, 1.0), (475, 1230, 1.05), shake=(B + .4, B + .7, 24)),
                 items=[big('"I\'M HUNGRY."', 0, 385, 230, until=A), big('"HI HUNGRY, I\'M DAD!"', A, 385, 225, YELLOW, until=B)])


def s6():
    """Dusk: every customer sent them back. Three small customers show up."""
    T = 1.5
    k = Dad(DADK, 285, 1960, 1.08, seed=.4); k.z = 3; k.at(-1, pose="idle", expr="sad").at(T + .35, pose="cheer", expr="joy", talk=.6); k.look.k = [(0, (.2, .8)), (9, (.2, .8))]
    p = DadPigeon(790, 1850, 1.4, flip=True, seed=.4); p.z = 3; p.flap = [(T + .35, 9)]
    R = [slap(Prop(tag("RETURNED", 330, 104, 84), 270, 1600, z=4), .25, 1, -10), slap(Prop(tag("RETURNED", 330, 104, 70), 800, 1680, z=4), .55, .85, 8)]
    for q in R: q.hidden.append((T + .35, 99))
    ch = [Chick(190 + 285 * i, 2060, 1.05, i, z=6, loud=False) for i in range(3)]
    for i, q in enumerate(ch): q.y.k = [(0, 2500), (T, 2500), (T + .25 + i * .08, 1965), (9, 1965)]; q.talks = [(T + .4, 9)]; jig(q, 6, .3, p=i)
    def worm(cv, t):
        pts = [(-110 + i * 22, 22 * math.sin(i * .9 + t * 9)) for i in range(11)]; cv.drawPath(poly(pts, close=False), strokep(INK, 58)); cv.drawPath(poly(pts, close=False), strokep((255, 130, 150), 40)); x, y = pts[-1]; [cv.drawPath(ell(x + d, y - 6, 5, 7), fillp(INK)) for d in (-9, 9)]
    w = Prop(worm, 475, 1640, s=1.1, z=7); w.y.k = [(0, 2300), (T + .1, 2300), (T + .4, 1640), (9, 1640)]
    def hearts(cv, t):
        if t < T + .5: return
        for i in range(8):
            u = (t * .5 + i / 8) % 1; x = 60 + i * 118; y = 1500 - 620 * u; s = 34 + 10 * (i % 3); q = skia.Path(); q.moveTo(x, y + s); q.cubicTo(x - 2 * s, y - s * .3, x - s * .9, y - 1.5 * s, x, y - s * .4); q.cubicTo(x + s * .9, y - 1.5 * s, x + 2 * s, y - s * .3, x, y + s); draw(cv, q, RED, w=7)
    return Scene(D[6], bg=[(.9, lot(True))], actors=[Prop(hearts, 0, 0, z=2), k, p, w] + R + ch, fg=[SNF], vig=0, cam=Cam((475, 1210, 1.0), (475, 1210, 1.08)),
                 items=[big("5 RENTALS. 5 REFUNDS.", 0, 385, 205, until=T), big('"HOW LONG FOR 1 WORM?"', T, 385, 215, until=T + .95), big('"...FOREVER."', T + .95, 385, 250, YELLOW)])


def s7():
    """Loop: same lot, new product."""
    T = 1.0
    g = Human(GERALD, 400, 2060, 1.3, seed=.4); g.z = 3; g.at(-1, pose="panic", expr="shock", talk=.9).at(1.3, pose="guns", expr="joy"); g.look.k = [(0, (.8, -.2)), (1.2, (0, 0))]
    g.rot.k = [(i * .2, 4 if i % 2 else -4) for i in range(6)] + [(9, 0)]
    p = DadPigeon(830, 1830, 1.35, flip=True, seed=.4); p.z = 4; p.flap = [(-1, 9)]; p.y.k = [(i * .2, 1830 - (80 if i % 2 == 0 else 0)) for i in range(22)]; jig(p, 6)
    st = slap(Prop(burst("$3"), x=625, y=1060, z=5), .25, 1.0, 12)
    n = slap(Prop(tag("VINTAGE", 360, 120, 96, (40, 90, 240)), 385, 1680, z=5), T)
    ch = [Chick(130 + 340 * i, 1985, .85, i, z=6, loud=False) for i in range(3)]
    for i, q in enumerate(ch): q.talks = [(1.5, 9)]; jig(q, 6, .3, p=i)
    return Scene(D[7], bg=[(.9, lot())], actors=[balloons(60, 1760), g, p, st, n, pow_(.25, 625, 1060, 1.0)] + ch, fg=[SNF], vig=0, cam=Cam((480, 1200, 1.0), (480, 1240, 1.1), shake=(.25, .6, 14)),
                 items=[big("RENT A GRANDPA! $3!", 0, 345, 205, YELLOW), CS(["WHAT DOES YOUR DAD", "ALWAYS SAY?"], 1.45, 545, 68, bg=WHITE)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def snore(m, t, g=.5):
    d = .6; tt = np.arange(int(d * music.SR)) / music.SR; u = tt / d; m._add(np.sign(np.sin(2 * np.pi * np.cumsum(70 + 25 * u) / music.SR)) * np.sin(np.pi * u) * (.5 + .5 * np.sin(2 * np.pi * 28 * tt)) * .3, t, g)


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("deck_the_halls", 0, s[1], style="triumph", bpm=216)
    m.cue("carol_of_the_bells", s[1], s[1] + 1.1, style="sneaky", bpm=184)
    m.cue("carol_of_the_bells", s[1] + 1.15, s[2], style="tension", bpm=226)
    m.cue("silent_night", s[2], s[2] + 1.65, style="musicbox", bpm=126)
    m.cue("god_rest_ye", s[2] + 1.75, s[3], style="triumph", bpm=212)
    m.cue("we_wish_you", s[3], s[3] + 1.3, style="jolly", bpm=206)
    m.cue("joy_to_the_world", s[3] + 1.35, s[4], style="jolly", bpm=220)
    m.cue("jingle_bells", s[4] + 1.05, s[5], style="triumph", bpm=224)
    m.cue("we_wish_you", s[5], s[5] + 2.2, style="sneaky", bpm=190)
    m.cue("deck_the_halls", s[6], s[6] + 1.45, style="musicbox", bpm=120, minor=True)
    m.cue("joy_to_the_world", s[6] + 1.9, s[7], style="triumph", bpm=196)
    m.cue("deck_the_halls", s[7], end, style="triumph", bpm=216)
    m.sfx("slam", .02, .9); m.sting(.25, "ding", .5); coo(m, .4, .5); m.sfx("slam", .97, .8)
    m.sfx("slam", s[1] + 1.15, 1.0); m.sfx("whoosh", s[1] + 2.1, .7); m.sfx("thud", s[1] + 2.4, .7)
    snore(m, s[2] + .05); snore(m, s[2] + .95); m.sfx("boom", s[2] + 1.7, .8); meow(m, s[2] + 1.85, .6)
    for i in range(3): m.sfx("slam", s[3] + .25 + i * .36, .7)
    m.sfx("boom", s[3] + 1.3, .8); m.bed("rain", s[3] + 1.3, s[4], 2.0); coo(m, s[3] + 2.0, .5)
    for i in range(6): m.sfx("pop", s[4] + .1 + i * .16, .5)
    m.sfx("boom", s[4] + 1.05, .7); coo(m, s[4] + 1.25, .6); m.sting(s[4] + 1.6, "ding", .6)
    meow(m, s[5] + .1, .7); m.sfx("pop", s[5] + 1.0, .6); m.sfx("slam", s[5] + 2.62, 1.1); m.sting(s[5] + 2.7, "sad", .3)
    m.sfx("slam", s[6] + .27, .6); m.sfx("slam", s[6] + .57, .6); m.sfx("wind", s[6], .5); peep(m, s[6] + 1.6, 8); m.sting(s[6] + 2.45, "chime", .7)
    m.sfx("slam", s[7] + .27, .9); coo(m, s[7] + .5, .5); m.sfx("slam", s[7] + 1.0, .8); m.sting(s[7] + 1.5, "ding", .5); peep(m, s[7] + 1.7, 10, .22)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep84", scenes, score, check="--check" in sys.argv)
