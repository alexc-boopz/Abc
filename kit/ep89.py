import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep85 import tick
from ep88 import Ghost, wall

# Part 89: HE SWAPPED BODIES WITH A PIGEON. FORMAT: Pigeon rivalry. The ghost from Part 88 moves in and sneezes: Kenji is in
# the pigeon, the pigeon is in Kenji, and the pigeon is much better at being Kenji. Swapping back hits the cat instead.

SN, SN2 = Snow(120, seed=89), Snow(26, seed=9, near=True)
POSES["wings"] = ((205, -250), (205, -250)); POSES["paw"] = ((60, -520), (120, -290)); POSES["mug"] = ((190, -430), (150, -270))
D = [2.9, 2.6, 3.0, 3.2, 3.1, 3.0, 3.7, 4.1]
HAIR = [(-160, -20), (-215, -120), (-150, -150), (-205, -250), (-90, -215), (-85, -320), (-10, -235), (40, -330), (75, -230), (175, -290), (140, -165), (220, -150), (158, -40), (120, -120), (60, -80), (30, -140), (-20, -70), (-60, -140), (-110, -60)]


def hair(cv, x, y, s):
    cv.save(); cv.translate(x, y); cv.scale(s, s); draw(cv, poly(HAIR), KENJI["hair"], w=7 / s * .9); cv.restore()


class BirdBrain(Human):
    """The pigeon inside Kenji's body: round orange eyes, jerky head bobs, arms held like wings."""
    def __init__(self, x, y, s, flip=False, tie=False, seed=.5):
        st = dict(KENJI); st["eye"] = (255, 140, 40)
        if tie: st["tie"] = (40, 90, 220)
        super().__init__(st, x, y, s, flip, seed=seed); self.pose = Steps("wings"); self.expr = Steps("neutral")
    def _head(self, cv, t, expr):
        u = (t * 2.1) % 1; j = 34 * (smooth(u / .16) if u < .5 else 1 - smooth((u - .5) / .3)); n = int(t * 1.05 + .3)
        cv.save(); cv.translate(j - 12, 0); cv.rotate((0, 17, -5, 20, -14)[n % 5]); super()._head(cv, t, expr)
        for d in (-1, 1):
            draw(cv, ell(d * 62, -20, 45, 47), (255, 150, 50), w=7); cv.drawCircle(d * 62, -20, 15, fillp(INK)); cv.drawCircle(d * 62 - 6, -27, 5, fillp(WHITE))
        if not self.talking(t): cv.drawPath(ell(0, 85, 32, 12), fillp(KENJI["skin"])); draw(cv, poly([(-15, 76), (15, 76), (0, 98)]), (250, 180, 120), w=5)
        cv.restore()


class CatBrain(Human):
    """The cat inside Kenji's body: green slit eyes, whiskers, ears of hair."""
    def __init__(self, x, y, s, flip=False):
        super().__init__(KENJI, x, y, s, flip, seed=.5); self.expr = Steps("neutral")
    def _head(self, cv, t, expr):
        super()._head(cv, t, "neutral")
        for d in (-1, 1):
            draw(cv, ell(d * 62, -20, 40, 44), (130, 205, 95), w=7); cv.drawPath(ell(d * 62, -18, 9, 32), fillp(INK))
            cv.save(); cv.clipPath(ell(d * 62, -20, 42, 46), doAntiAlias=True); cv.drawRect(skia.Rect(d * 62 - 50, -80, d * 62 + 50, -26), fillp(KENJI["skin"])); cv.restore()
            cv.drawPath(poly([(d * 62 - 40, -26), (d * 62 + 40, -26)], close=False), strokep(INK, 9))
            for k, dy in enumerate((40, 62)): cv.drawPath(poly([(d * 80, dy), (d * 190, dy - 14 + k * 22)], close=False), strokep(INK, 5))
        cv.drawPath(ell(0, 85, 36, 12), fillp(KENJI["skin"])); draw(cv, poly([(-14, 48), (14, 48), (0, 64)]), (255, 135, 155), w=4)
        p = skia.Path(); p.moveTo(-32, 72); p.quadTo(-16, 98, 0, 72); p.quadTo(16, 98, 32, 72); cv.drawPath(p, strokep(INK, 8))


class PigeonK(Pigeon):
    """Kenji inside the pigeon: his spiky hair, human eyes, hoodie, a screaming beak."""
    look = (0, 0)
    def draw(self, cv, t):
        t += .055          # frame 1: beak open, wing up
        super().draw(cv, t)
        e = self.expr(t)[0]; hx = 70 + 4 * math.sin((t + self.seed) * 1.7); hy = -232 + 2 * math.sin((t + self.seed) * 2.4)
        b = ell(0, -120, 125, 82); cv.save(); cv.clipPath(b, doAntiAlias=True); cv.drawPath(ell(72, -112, 78, 100), fillp(KENJI["top"])); cv.drawPath(poly([(38, -160), (30, -100)], close=False), strokep(WHITE, 5)); cv.restore(); draw(cv, b, None, w=7)
        draw(cv, ell(hx, hy, 62, 58), GREYH, w=7); talk = self.talking(t); o = (16 + 30 * abs(math.sin(t * 15))) if talk else (18 if e == "shock" else 3)
        draw(cv, poly([(hx + 28, hy + 14), (hx + 92, hy + 18 + o), (hx + 26, hy + 34 + o * .6)]), (235, 160, 40), w=5); draw(cv, poly([(hx + 24, hy - 2), (hx + 104, hy + 10 - o * .3), (hx + 28, hy + 22)]), (250, 205, 70), w=5)
        for d in (-1, 1):
            ex, ey = hx + 14 + d * 23, hy - 16
            if e == "joy": q = skia.Path(); q.moveTo(ex - 16, ey + 6); q.quadTo(ex, ey - 22, ex + 16, ey + 6); cv.drawPath(q, strokep(INK, 7)); continue
            draw(cv, ell(ex, ey, 20, 25), WHITE, w=5); cv.drawCircle(ex + 5, ey + 3, 7 if e == "shock" else 11, fillp((60, 100, 190))); cv.drawCircle(ex + 5, ey + 3, 5, fillp(INK))
            a, c = ((-34, -46) if d < 0 else (-46, -34)) if e == "sad" else ((-46, -34) if d < 0 else (-34, -46)); cv.drawPath(poly([(ex - 16, hy + a - 6), (ex + 16, hy + c - 6)], close=False), strokep(INK, 7))
        hair(cv, hx, hy - 10, .4)


GREYH = (152, 158, 175)


class CatK(Cat):
    """Kenji inside the cat."""
    def draw(self, cv, t):
        super().draw(cv, t); hair(cv, 0, -350, .92 + .02 * math.sin(t * 6))
        for d in (-1, 1): cv.drawPath(poly([(d * 30, -416), (d * 100, -390)], close=False), strokep(INK, 10))


def plaza(cv, t):
    sky(cv, (90, 215, 225), (255, 236, 190), 0, 1500); clouds(cv, t, 760, a=220)
    for i, (x, h, c) in enumerate(((-150, 620, (255, 140, 120)), (90, 480, (255, 200, 80)), (330, 700, (150, 110, 215)), (560, 520, (255, 125, 165)), (790, 660, (70, 165, 205)), (1020, 560, (255, 165, 90)))):
        draw(cv, rrect(x, 1500 - h, x + 225, 1520, 6), c, w=8); draw(cv, poly([(x - 14, 1500 - h), (x + 112, 1390 - h), (x + 239, 1500 - h)]), WHITE, w=8)
        for j in range(3):
            for k in range(2): draw(cv, rrect(x + 36 + k * 92, 1550 - h + j * 140, x + 98 + k * 92, 1630 - h + j * 140, 8), (255, 244, 170), w=6)
    string_lights(cv, t, [(-60, 760), (460, 850), (1120, 740)], sag=50)
    ground(cv, 1500, (240, 250, 255), (180, 215, 245)); cv.drawPath(ell(500, 1890, 680, 170), fillp((255, 255, 255))); SN(cv, t)


def office(cv, t):
    wall((255, 150, 110), (255, 172, 132), (90, 60, 150))(cv, t)
    draw(cv, rrect(330, 760, 660, 1080, 10), (120, 215, 240), w=12); cv.drawPath(poly([(495, 760), (495, 1080)], close=False), strokep(INK, 10)); xmas_tree(cv, t, 480, 1590, .62)


def park(cv, t):
    sky(cv, (150, 120, 235), (255, 175, 200), 0, 1500)
    for i in range(6): x = -80 + i * 230; draw(cv, poly([(x - 120, 1500), (x, 980 + 70 * (i % 2)), (x + 120, 1500)]), (50, 130, 130) if i % 2 else (70, 160, 145), w=8); draw(cv, poly([(x - 50, 1190 + 70 * (i % 2)), (x, 980 + 70 * (i % 2)), (x + 50, 1190 + 70 * (i % 2))]), WHITE, w=6)
    ground(cv, 1500, (225, 240, 255), (175, 195, 240)); SN(cv, t)


def kitchen(cv, t):
    wall((95, 200, 160), (125, 220, 180), (240, 100, 90), "tile")(cv, t)
    draw(cv, rrect(-60, 900, 420, 940, 6), (190, 120, 70), w=8)
    for i, c in enumerate(((235, 70, 90), (255, 205, 70), (70, 130, 220))): draw(cv, rrect(30 + i * 120, 800, 110 + i * 120, 900, 14), c, w=8)
    string_lights(cv, t, [(-60, 640), (480, 720), (1120, 620)], sag=40)


def sparkle(t0, x, y, d=1.1, seed=3):
    rn = __import__("random").Random(seed); ps = [(rn.uniform(0, 6.28), rn.uniform(250, 1100), rn.uniform(18, 46), rn.choice((YELLOW, (120, 255, 220), (255, 130, 200), WHITE))) for _ in range(46)]
    def f(cv, t):
        u = (t - t0) / d
        if 0 <= u < 1:
            for a, v, r, c in ps:
                q = v * (1 - (1 - u) ** 2); px, py, r2 = x + q * math.cos(a), y + q * math.sin(a), r * (1 - u) + 2
                cv.drawPath(poly([(px, py - r2), (px + r2 * .3, py - r2 * .3), (px + r2, py), (px + r2 * .3, py + r2 * .3), (px, py + r2), (px - r2 * .3, py + r2 * .3), (px - r2, py), (px - r2 * .3, py - r2 * .3)]), fillp(c))
    return Prop(f, 0, 0, z=10)


def s0():
    p = PigeonK(270, 1960, 1.75, seed=.4); p.z = 5; p.at(-1, expr="shock", talk=9); p.flap = [(-1, 1.5), (2.0, 9)]
    p.y.k = [(0, 1880), (.35, 1800), (.75, 1960), (1.1, 1870), (1.5, 1960), (9, 1960)]; p.x.k = [(0, 250), (.4, 285), (.8, 255), (1.3, 275), (9, 262)]
    b = BirdBrain(735, 2010, 1.0); b.z = 4; b.at(1.55, talk=.5)
    return Scene(D[0], bg=[(.9, plaza)], actors=[p, b], fg=[SN2], vig=30, cam=Cam((480, 1230, 1.04), (490, 1235, 1.0), shake=(0, .8, 14)),
                 items=[dict(big("HE SWAPPED BODIES", 0, 330, 225), pop=False), dict(big("WITH A PIGEON.", 0, 495, 225, YELLOW), pop=False), cap('"coo."', 1.55, 665, 84, bg=WHITE, x=610)])


def s1():
    T = 1.1
    g = Ghost(480, 2060, 1.22); g.z = 4; g.at(-1, expr="scared", pose="mouth").at(T, expr="scream", pose="boo").at(1.75, expr="bored", pose="down", talk=.4); g.look.k = [(0, (0, -.8)), (T, (0, 0)), (1.75, (0, 0)), (1.95, (.9, .3))]
    g.y.k = [(0, 2060), (T - .1, 1980), (T + .08, 2110), (1.6, 2060)]; g.rot.k = [(0, 0), (T - .1, -9), (T + .1, 8), (1.6, 0)]
    k = Human(KENJI, 100, 2040, .72, seed=.5); k.z = 6; k.at(-1, pose="shrug", expr="worried"); k.hidden = [(T + .1, 99)]
    p = Pigeon(850, 2040, .95, flip=True); p.z = 6; p.hidden = [(T + .1, 99)]
    pk = PigeonK(120, 2040, 1.0); pk.z = 6; pk.hidden = [(-9, T + .1)]; pk.at(-1, expr="shock", talk=9); bb = BirdBrain(850, 2050, .7, flip=True); bb.z = 6; bb.hidden = [(-9, T + .1)]
    return Scene(D[1], bg=[(.8, rays((40, 90, 230), (80, 130, 255), 480, 1400))], actors=[g, k, p, pk, bb, sparkle(T, 480, 1560)], vig=0, cam=Cam((480, 1230, 1.0), (480, 1240, 1.05), shake=(T, T + .5, 24)),
                 items=[big("THE GHOST MOVED IN...", 0, 385, 210, until=T), big("ACHOO!!!", T, 385, 300, YELLOW, until=1.75), big('"...OOPS."', 1.75, 385, 270)])


def s2():
    T, U = .95, 1.85
    b = BirdBrain(270, 2030, 1.12, tie=True); b.z = 5; b.at(T, talk=.55)
    g = Human(GERALD, 725, 2020, 1.02, seed=.2); g.z = 4; g.at(-1, pose="point", expr="neutral", talk=.8, flip=True).at(T + .3, expr="shock", pose="shrug").at(U, pose="cheer", expr="joy", talk=1)
    def stamp(cv, t):
        q = ease_out_back(min(1, max(0, (t - U - .3) / .18))); 
        if t < U + .3: return
        cv.rotate(-9); cv.scale(2.2 - 1.2 * q, 2.2 - 1.2 * q); draw(cv, rrect(-330, -92, 330, 72, 20), RED, w=12); text(cv, "PROMOTED!", 0, 44, 138, WHITE)
    return Scene(D[2], bg=[(.8, office)], actors=[b, g, Prop(stamp, 465, 1790, z=8), pow_(U + .3, 465, 1770, 2)], vig=0, cam=Cam((480, 1230, 1.0), (470, 1235, 1.06), shake=(U + .3, U + .6, 16)),
                 items=[big("BIRD GOES TO WORK.", 0, 385, 215, until=T), big('"COO."', T, 385, 260, until=U), big('"GENIUS!!"', U, 385, 270, YELLOW)])


def s3():
    T, U = 1.05, 2.1
    h = Human(HANA, 745, 1990, .98, seed=.7); h.z = 3; h.at(-1, pose="present", expr="joy", flip=True, talk=.6)
    for i in range(5): h.at(.25 + i * .5, pose="wave" if i % 2 else "present")
    p = PigeonK(270, 2010, 1.7, seed=.1); p.z = 5; p.at(-1, expr="shock").at(T - .1, talk=.95).at(U, expr="joy", talk=.6); p.flap = [(.2, U - .2)]; p.y.k = [(0, 2010), (.3, 1960), (.6, 2010), (T, 1940), (T + .4, 2010)]
    crumbs = []
    for i in range(6):
        def cr(cv, t): draw(cv, rrect(-34, -30, 34, 30, 12), (240, 190, 110), w=7); cv.drawRect(skia.Rect(-20, -16, 20, -6), fillp((255, 228, 170)))
        a = .05 + i * .32; c = Prop(cr, 640, 1500, 1.2, z=7); c.x.k = [(a, 620), (a + .32, 400), (a + .75, 330 - i * 40)]; c.y.k = [(a, 1480), (a + .32, 1570), (a + .5, 1500), (a + .75, 2010)]; c.rot.k = [(a, 0), (a + .75, 400)]; c.hidden = [(-9, a), (a + 1.2, 99)]; crumbs.append(c)
    return Scene(D[3], bg=[(.8, park)], actors=[h, p] + crumbs, fg=[SN2], vig=20, cam=Cam((480, 1230, 1.0), (450, 1240, 1.08)),
                 items=[big("KENJI GETS BREAD.", 0, 385, 215, until=T), big('"I HAVE A DEGREE!"', T, 385, 215, RED, until=U), big('"...IS IT SOURDOUGH?"', U, 385, 205, YELLOW)])


def s4():
    T, U = 1.0, 2.1
    m = Human(MOM, 245, 2020, 1.08, seed=.3); m.z = 4; m.at(-1, pose="point", expr="neutral", talk=.9).at(T, pose="beg", expr="joy", talk=1.0); m.look.k = [(0, (.8, 0))]
    b = BirdBrain(745, 2030, 1.0, flip=True); b.z = 3
    def toast(cv, t): 
        draw(cv, ell(0, 0, 170, 34), WHITE, w=8); draw(cv, rrect(-80, -120, 80, -8, 30), (230, 160, 80), w=8); draw(cv, rrect(-58, -100, 58, -26, 18), (255, 215, 140), w=0)
    ts = Prop(lambda cv, t: (draw(cv, rrect(-700, 10, 700, 330, 10), (255, 205, 90), w=10), toast(cv, t)), 500, 1865, 1.0, z=6)
    ar = Prop(lambda cv, t: draw(cv, poly([(-26, -170), (26, -170), (26, -90), (64, -90), (0, -10), (-64, -90), (-26, -90)]), RED, w=9), 500, 1700, 1.0, z=9); ar.y.k = [(U + i * .15, 1735 if i % 2 else 1690) for i in range(9)]; ar.hidden = [(-9, U)]
    return Scene(D[4], bg=[(.8, kitchen)], actors=[m, b, ts, ar], vig=0, cam=Cam((480, 1230, 1.0), (485, 1250, 1.06)),
                 items=[big("MOM TOLD A STORY.", 0, 385, 215, until=T), big('"FINALLY! HE LISTENS!"', T, 385, 205, YELLOW), cap("(he wants the toast.)", U, 555, 74, bg=WHITE)])


def s5():
    T = 1.15
    def board(cv, t):
        draw(cv, rrect(-400, -330, 400, 330, 34), (40, 34, 80), w=12)
        text(cv, "KENJI: 29 YEARS", 0, -240, 76, WHITE); draw(cv, rrect(-350, -205, -322, -115, 10), (255, 112, 60), w=6); text(cv, "$12", -235, -128, 92, (255, 170, 120))
        text(cv, "PIGEON: 3 DAYS", 0, 20, 76, WHITE)
        q = smooth((t - T) / .6); w = 700 * q
        if t > T: draw(cv, rrect(-350, 60, -330 + w, 190, 14), (60, 200, 130), w=8); text(cv, "$%s" % format(int(48000 * q), ","), 0, 164, 104, WHITE, stroke=9)
        if t > T + .75: text(cv, "+ A PARKING SPOT", 0, 275, 66, YELLOW)
    p = PigeonK(230, 2010, 1.45, seed=.1); p.z = 5; p.at(-1, expr="neutral").at(T, expr="shock", talk=1.6); p.flap = [(T, 9)]
    b = BirdBrain(735, 2050, .8, tie=True); b.z = 4
    return Scene(D[5], bg=[(.8, rays((255, 95, 130), (255, 130, 155), 480, 1200))], actors=[p, b, Prop(board, 480, 1100, .92, z=2)], vig=0, cam=Cam((480, 1230, 1.0), (480, 1235, 1.05), shake=(T, T + .6, 9)),
                 items=[big("WHO'S BETTER AT IT?", 0, 385, 215, until=T), big('"MY OWN LIFE?!"', T, 385, 230, YELLOW)])


def s6():
    """Swap back: the sneeze also hits the cat."""
    T, U = 1.15, 2.2
    p = PigeonK(200, 2030, 1.3, seed=.1); p.z = 5; p.at(-1, expr="sad", talk=1); p.flap = [(-1, T)]; p.hidden = [(T, 99)]
    g = Ghost(560, 1900, .95); g.z = 3; g.at(-1, expr="scared", pose="mouth").at(T, expr="scream", pose="boo"); g.hidden = [(T + .45, 99)]; g.rot.k = [(0, 0), (T - .1, 9), (T + .1, -9)]
    c0 = Cat(810, 2060, .72, hat="santa", seed=1.0); c0.z = 6; c0.at(-1, expr="stare"); c0.hidden = [(T, 99)]; c0.x.k = [(0, 1100), (.7, 810)]; c0.at(0, walk=.7)
    pg = Pigeon(790, 2010, 1.3, flip=True); pg.z = 4; pg.hidden = [(-9, T + .45), (U, 99)]
    k = CatBrain(330, 2040, 1.15); k.z = 5; k.hidden = [(-9, T + .45), (U, 99)]; k.at(-1, pose="paw")
    ck = CatK(480, 2060, 1.5, seed=1.0); ck.z = 7; ck.hidden = [(-9, U)]; ck.at(-1, expr="shock", talk=9); ck.x.k = [(U + i * .06, 480 + (9 if i % 2 else -9)) for i in range(26)]
    def bg(cv, t): (rays((120, 60, 220), (155, 95, 245), 480, 1300) if t < U else rays((255, 150, 30), (255, 185, 70), 480, 1300))(cv, t)
    return Scene(D[6], bg=[(.8, bg)], actors=[p, g, c0, pg, k, ck, sparkle(T, 520, 1500, seed=8), pow_(U, 480, 1500, 2.2)], vig=0, cam=Cam((480, 1230, 1.0), (480, 1235, 1.05), shake=(T, T + .5, 24)),
                 items=[big('"SWAP US BACK!!"', 0, 385, 230, until=T), big("ACHOO!!!", T, 385, 300, YELLOW, until=T + .5), big("...IS HE FIXED?", T + .5, 385, 235, until=U), big('"NOT THE CAT!!"', U, 385, 255, YELLOW)])


def s7():
    k = CatBrain(705, 2010, 1.02); k.z = 4; k.at(-1, pose="paw").at(2.2, pose="idle")
    def lick(cv, hr, hl, t): 
        if t < 2.2: draw(cv, ell(8, -470 + 8 * math.sin(t * 12), 18, 26), (255, 120, 140), w=5); draw(cv, ell(hr[0], hr[1] + 8 * math.sin(t * 12), 32, 30), KENJI["skin"], w=6)
    k.prop.set(-1, lick)
    c = CatK(255, 2020, 1.12, seed=1.0); c.z = 5; c.at(-1, expr="shock", talk=9); c.y.k = [(0, 1960), (.3, 2020), (.6, 1960), (.9, 2020), (9, 2020)]
    def tie(cv, t): draw(cv, rrect(-95, -80, 95, 60, 14), (120, 70, 40), w=8); draw(cv, rrect(-34, -106, 34, -80, 10), None, w=10); draw(cv, rrect(-16, -26, 16, 6, 4), YELLOW, w=5)
    pg = Pigeon(-200, 2130, .95); pg.z = 8; pg.x.k = [(1.0, -200), (3.7, 1250)]; pg.at(0, walk=9); bc = Prop(tie, 0, 2110, .7, z=9); bc.x.k = [(1.0, -120), (3.7, 1330)]
    return Scene(D[7], bg=[(.9, plaza)], actors=[k, c, pg, bc], fg=[SN2], vig=30, cam=Cam((480, 1235, 1.0), (480, 1230, 1.04)),
                 items=[big("NOW HE'S THE CAT.", 0, 330, 220), cap("(the pigeon kept the job.)", 1.1, 480, 66, bg=WHITE), CS(["WHO WOULD YOU", "SWAP WITH?"], 2.1, 655, 72)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def coo(m, t, g=.5, f0=360):
    np = music.np; d = .5; tt = np.arange(int(d * music.SR)) / music.SR; u = tt / d
    f = f0 + 90 * np.sin(np.pi * u) + 14 * np.sin(2 * np.pi * 22 * tt); ph = 2 * np.pi * np.cumsum(f) / music.SR
    m._add((np.sin(ph) + .25 * np.sin(2 * ph)) * np.sin(np.pi * u) ** .6 * .4, t, g)


def achoo(m, t, g=.8):
    np = music.np; d = .5; tt = np.arange(int(d * music.SR)) / music.SR; r = np.random.default_rng(4)
    m._add(np.convolve(r.standard_normal(len(tt)), np.ones(5) / 5, "same") * np.exp(-tt * 9) * .7 + np.sin(2 * np.pi * np.cumsum(900 * np.exp(-tt * 5)) / music.SR) * np.exp(-tt * 7) * .3, t, g)


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("we_wish_you", 0, s[1], style="triumph", bpm=226)
    m.cue("silent_night", s[1], s[1] + 1.05, style="tension", bpm=150, minor=True)
    m.cue("silent_night", s[1] + 1.8, s[2], style="musicbox", bpm=140)
    m.cue("deck_the_halls", s[2], s[2] + 1.85, style="sneaky", bpm=198)
    m.cue("joy_to_the_world", s[2] + 1.85, s[3], style="triumph", bpm=224)
    m.cue("god_rest_ye", s[3], s[4], style="jolly", bpm=206)
    m.cue("silent_night", s[4], s[5], style="musicbox", bpm=132)
    m.cue("carol_of_the_bells", s[5], s[5] + 1.15, style="sneaky", bpm=190)
    m.cue("jingle_bells", s[5] + 1.15, s[6], style="triumph", bpm=236)
    m.cue("carol_of_the_bells", s[6], s[6] + 1.15, style="tension", bpm=214)
    m.cue("jingle_bells", s[6] + 2.2, s[7], style="triumph", bpm=226, minor=True)
    m.cue("we_wish_you", s[7], end, style="jolly", bpm=226)
    m.sfx("boom", .02, .8); coo(m, 1.55, .8)
    for a in (.1, .45, .85): coo(m, a, .4, 620)
    for i, a in ((1, 1.1), (6, 1.15)): achoo(m, s[i] + a); m.sfx("boom", s[i] + a, 1.0); m.sting(s[i] + a + .15, "chime", .6)
    m.sting(s[1] + 1.8, "sad", .3); coo(m, s[2] + .95, .9); m.sfx("slam", s[2] + 2.15, 1.1); m.sting(s[2] + 2.2, "fanfare", .45)
    for i in range(5): m.sfx("pop", s[3] + .37 + i * .32, .5)
    m.sting(s[3] + 2.1, "ding", .5); m.sting(s[4] + 1.0, "ding", .4); coo(m, s[4] + 2.15, .7); m.sfx("pop", s[4] + 2.1, .7)
    m.sfx("whoosh", s[5] + 1.15, .6); m.sting(s[5] + 1.8, "ding", .5); coo(m, s[5] + 2.0, .5)
    m.sting(s[6] + 1.7, "question", .5); m.sfx("boom", s[6] + 2.2, 1.1); meow(m, s[6] + 2.25, .9); meow(m, s[7] + .1, .5); coo(m, s[7] + 1.6, .7); coo(m, s[7] + 2.4, .7)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep89", scenes, score, check="--check" in sys.argv)
