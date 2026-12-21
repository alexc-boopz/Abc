import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep88 import Ghost, wall
from ep89 import CatK, CatBrain, sparkle, coo, achoo, hair

# Part 90: HE'S A CAT NOW. 9 LIVES. FORMAT: You decide. Kenji is stuck in the cat's body and burns 8 of his 9 lives by lunch
# (tree, laser dot, bath, jealousy) while the cat, in Kenji's body, goes on his date. Vote: use the last sneeze, or stay a cat?

SN = Snow(26, seed=19, near=True)
PINK = (255, 95, 150)
D = [2.9, 2.8, 3.5, 3.2, 3.6, 3.3, 3.3, 3.9]
POSES["push"] = ((330, -330), (150, -270)); POSES["dunk"] = ((230, -330), (190, -330))


class CatS(CatK):
    """Kenji the cat with a proper cartoon scream (mouth size follows talk)."""
    falling = False

    def draw(self, cv, t):
        if self.falling:       # no floor shadow, front legs flailing in the air
            keep = anim.shadow; anim.shadow = lambda *a, **k: None; super().draw(cv, t); anim.shadow = keep
            for d in (-1, 1):
                a = math.sin(t * 17 + (0 if d > 0 else 2.2)); h = (d * (232 - 18 * a), -225 - 85 * a)
                tube(cv, (d * 112, -165), (d * 205, -120), h, 50, anim.CAT_C); draw(cv, ell(*h, 42, 38), WHITE, w=7)
        else: super().draw(cv, t)
        if self.expr(t)[0] == "shock" and self.talking(t):
            o = 46 + 14 * abs(math.sin(t * 14)); y = -262
            draw(cv, ell(0, y, 56, o), (130, 25, 50), w=8); cv.drawPath(ell(0, y + o * .5, 32, o * .32), fillp((255, 120, 140)))
            cv.drawPath(rrect(-26, y - o + 4, 26, y - o + 20, 4), fillp(WHITE))


def heart(r):
    p = skia.Path(); p.moveTo(0, r * .95); p.cubicTo(-r * 1.6, -r * .1, -r * .9, -r * 1.25, 0, -r * .45); p.cubicTo(r * .9, -r * 1.25, r * 1.6, -r * .1, 0, r * .95); p.close(); return p


def lives(n, losses=()):
    """Row of 9 hearts at the top; losses = [(time, how many are left after it)]."""
    def f(cv, t):
        for i in range(9):
            x, y = 98 + i * 92, 158; gone = 0 if i >= n else None
            if i < n:
                for lt, left in losses:
                    if i >= left and t >= lt: gone = t - lt; break
            cv.save(); cv.translate(x, y); draw(cv, heart(34), (70, 50, 80) if gone is not None else PINK, w=7)
            if gone is None: cv.drawCircle(-14, -14, 8, fillp(WHITE, 200))
            cv.restore()
            if gone is not None and i < n and gone < .7:
                for d in (-1, 1):
                    cv.save(); cv.translate(x + d * 90 * gone, y - 160 * gone + 900 * gone * gone); cv.rotate(d * 200 * gone); cv.save(); cv.clipRect(skia.Rect(-60 if d < 0 else 0, -60, 0 if d < 0 else 60, 60)); draw(cv, heart(40), PINK, w=7); cv.restore(); cv.restore()
    return f


def shrimp(cv, t):
    p = skia.Path(); p.addArc(skia.Rect(-60, -60, 60, 60), 120, 250); cv.drawPath(p, strokep(INK, 52)); cv.drawPath(p, strokep((255, 140, 110), 38))
    draw(cv, poly([(-34, 46), (-70, 92), (-8, 84)]), (255, 100, 90), w=6); cv.drawCircle(34, 30, 7, fillp(INK))


def fall_bg(cv, t):
    """Falling past candy-coloured towers: everything scrolls up."""
    sky(cv, (90, 60, 200), (255, 140, 170), 0, 1920)
    for k in range(5):
        y = (300 + k * 520 - t * 700) % 2600 - 300; x = (430, 640, 380, 560, 480)[k]
        for j in range(4): cv.drawCircle(x + j * 62 - 90, y + (j % 2) * 18, 58 + (j % 2) * 20, fillp(WHITE, 210))
    off = (t * 2300) % 460
    for x0, x1, c, w2 in ((-400, 165, (255, 190, 60), (110, 50, 140)), (850, 1500, (60, 200, 185), (30, 80, 130))):
        cv.drawRect(skia.Rect(x0, -100, x1, 2100), fillp(c)); cv.drawRect(skia.Rect(x0 - 9, -100, x0, 2100), fillp(INK))
        cv.drawPath(poly([(x1 if x0 < 0 else x0, -100), (x1 if x0 < 0 else x0, 2100)], close=False), strokep(INK, 10))
        for j in range(7):
            y = j * 460 - off - 100; a = (0, 120) if x0 < 0 else (890, 1040)
            draw(cv, rrect(a[0], y, a[1], y + 210, 12), w2, w=8); cv.drawRect(skia.Rect(a[0] + 10, y + 115, a[1] - 10, y + 200), fillp((255, 235, 140))); draw(cv, rrect(a[0] - 20, y + 205, a[1] + 20, y + 238, 8), WHITE, w=7)
    r = random.Random(5)
    for i in range(16):
        x, L = r.uniform(190, 830), r.uniform(120, 330); y = (r.uniform(0, 2400) - t * r.uniform(2600, 3600)) % 2500 - 300
        cv.drawPath(poly([(x, y), (x, y + L)], close=False), strokep(WHITE, 7, 130))


def fall_cat(talk=9):
    c = CatS(470, 1960, 1.75, seed=1.0); c.z = 5; c.falling = True; c.at(-1, expr="shock", talk=talk)
    c.rot.k = [(-.15 + i * .3, 9 if i % 2 else -9) for i in range(20)]; c.y.k = [(i * .4, 1975 if i % 2 else 1935) for i in range(14)]
    return c


def junk():
    out = []
    def bauble(col): return lambda cv, t: (draw(cv, ell(0, 0, 50, 50), col, w=8), draw(cv, rrect(-14, -66, 14, -46, 4), (240, 200, 70), w=6), cv.drawCircle(-16, -16, 11, fillp(WHITE)))
    for i, (f, x, a) in enumerate(((shrimp, 215, 0), (bauble(RED), 800, .25), (shrimp, 790, 1.2), (bauble((60, 120, 240)), 210, 1.5), (shrimp, 230, 2.5), (bauble((90, 210, 90)), 795, 2.4))):
        p = Prop(f, x, 1500, 1.15, z=6); p.y.k = [(a - .4, 2500), (a + 1.4, 500)]; p.rot.k = [(a - .4, 0), (a + 1.4, 500 if i % 2 else -420)]; p.hidden = [(a + 1.3, 99)]; out.append(p)
    return out


def s0():
    return Scene(D[0], bg=[(.7, fall_bg)], actors=[fall_cat()] + junk(), fg=[lives(9, [(1.35 + i * .09, 8 - i) for i in range(8)])], vig=30, cam=Cam((480, 1200, 1.03), (480, 1205, 1.0), shake=(0, 2.8, 12)),
                 items=[dict(big("HE'S A CAT NOW.", 0, 330, 225), pop=False), dict(big("9 LIVES.", 0, 510, 250, YELLOW), pop=False), cap("(he used 8 by lunch.)", 1.35, 695, 78, bg=WHITE)])


def s1():
    T = 1.15
    c = CatS(0, -590, .95, seed=1.0); c.at(-1, expr="happy", talk=1).at(T, expr="shock", talk=5)
    tr = Prop(lambda cv, t: (xmas_tree(cv, t, 0, 0, 1.12), c.render(cv, t)), 350, 1960, 1.0, z=4)
    tr.rot.k = [(0, -4), (.4, 4), (.8, -7), (T, -5), (T + .2, 8), (T + .6, 88), (T + .7, 82), (T + .8, 88)]; tr.x.k = [(T, 350), (T + .6, 20)]; tr.y.k = [(T + .2, 1960), (T + .6, 1890)]
    m = Human(MOM, 770, 2030, .92, flip=True, seed=.3); m.z = 3; m.at(-1, pose="present", expr="joy").at(T, pose="panic", expr="shock", talk=.6); m.x.k = [(T + .2, 770), (T + .45, 820)]
    return Scene(D[1], bg=[(.8, wall((255, 110, 80), (255, 140, 105), (40, 170, 160), "zig"))], actors=[tr, m, pow_(T + .6, 700, 1800, 2.2)], fg=[lives(9, [(T + .6, 8)])], vig=0, cam=Cam((480, 1230, 1.0), (500, 1235, 1.05), shake=(T + .6, T + 1.0, 26)),
                 items=[big("CATS CLIMB TREES!", 0, 385, 215, until=T), big("LIFE 1: TIMBER!", T, 385, 235, YELLOW)])


def s2():
    """The laser dot: too proud, then BONK x4."""
    T, U = 1.05, 1.75
    hit = [U + i * .38 for i in range(4)]
    c = CatS(330, 1990, 1.3, seed=1.0); c.z = 5; c.at(-1, expr="smug", talk=.9).at(T, expr="shock").at(U - .2, talk=9)
    c.look.k = [(0, (0, 0)), (.75, (0, 0)), (.9, (1, .8))]
    ks = [(U - .25, 330), (U - .12, 290)]
    for h in hit: ks += [(h, 655), (h + .22, 380)]
    c.x.k = ks[:-1] + [(hit[-1] + .25, 600)]; c.rot.k = [(U - .2, 0)] + [q for h in hit for q in ((h, 16), (h + .2, -8))] + [(hit[-1] + .4, 14)]
    dot = Prop(lambda cv, t: (glow(cv, 0, 0, 120, (255, 40, 60), 190), cv.drawCircle(0, 0, 30, fillp((255, 30, 50))), cv.drawCircle(0, 0, 12, fillp(WHITE))), 600, 1900, z=4)
    dot.x.k = [(.6, 560), (.8, 640), (1.0, 560), (1.2, 650), (1.4, 600), (U, 860), (9, 860)]; dot.y.k = [(.6, 1940), (1.4, 1930), (U, 1650)] + [(U + i * .12, 1650 + (40 if i % 2 else -40)) for i in range(1, 15)]; dot.hidden = [(-9, .6)]
    wl = Prop(lambda cv, t: draw(cv, rrect(0, -1500, 500, 300, 8), (255, 190, 60), w=12), 885, 1900, z=6)
    pg = Pigeon(735, 1175, .95, flip=True, seed=.3); pg.z = 7; pg.x.k = [(U, 1300), (U + .3, 780)]
    def shelf(cv, t): draw(cv, rrect(0, 0, 420, 34, 8), (120, 70, 150), w=9)
    sh = Prop(shelf, 640, 1173, z=6)
    def ray(cv, t):
        if t > U + .25: cv.drawPath(poly([(690, 1095), (dot.x(t), dot.y(t))], close=False), strokep((255, 40, 60), 9, 170)); cv.save(); cv.translate(690, 1095); cv.rotate(-75); draw(cv, rrect(-60, -16, 40, 16, 8), (60, 60, 80), w=7); cv.restore()
    return Scene(D[2], bg=[(.8, wall((60, 100, 240), (85, 130, 255), (255, 140, 185)))], actors=[dot, c, wl, sh, pg, Prop(ray, 0, 0, z=8)] + [pow_(h, 830, 1700, 1.3) for h in hit], fg=[lives(8, [(h, 7 - i) for i, h in enumerate(hit)])], vig=0,
                 cam=Cam((480, 1230, 1.0), (490, 1235, 1.05), shake=(U, U + 1.5, 16)),
                 items=[big('"I\'M NOT A REAL CAT."', 0, 385, 210, until=T), big("...OOH. DOT.", T, 385, 250, RED, until=U), big("BONK! x4", U, 385, 290, YELLOW), cap("(lives 2, 3, 4 and 5.)", U + .5, 565, 76, bg=WHITE)])


def s3():
    """Mom washes him. He explains. She hears meow."""
    T, U = 1.0, 2.1
    m = Human(MOM, 230, 2030, 1.12, seed=.3); m.z = 3; m.at(-1, pose="dunk", expr="joy", talk=.9); m.look.k = [(0, (.8, 0))]; m.at(T + .35, expr="joy", talk=.5)
    c = CatS(610, 1800, 1.2, seed=1.0); c.z = 4; c.at(-1, expr="shock", talk=9); c.y.k = [(0, 1660), (.2, 1690), (.4, 1650), (.6, 1690), (.8, 1650), (T, 1690), (T + .3, 1650), (T + .6, 1690), (U - .05, 1620), (U + .15, 1990)]; c.rot.k = [(i * .12, 6 if i % 2 else -6) for i in range(18)]
    def tub(cv, t):
        draw(cv, rrect(-330, -40, 330, 260, 90), WHITE, w=11); draw(cv, rrect(-360, -70, 360, -10, 28), (255, 215, 90), w=10)
        for i in range(9): draw(cv, ell(-290 + i * 72, -78 + 10 * math.sin(t * 5 + i), 52, 44), (225, 245, 255), w=6)
    def drops(cv, t):
        u = t - U - .1
        if u < 0: return
        r = random.Random(2)
        for i in range(30):
            vx, vy = r.uniform(-700, 700), r.uniform(-1700, -700); draw(cv, ell(vx * u, vy * u + 2100 * u * u, 26, 32), (120, 215, 255), w=6)
    w = wall((130, 230, 235), (165, 245, 245), (250, 130, 50), "tile")
    return Scene(D[3], bg=[(.8, w)], actors=[m, c, Prop(tub, 590, 1810, .95, z=5), Prop(drops, 610, 1700, z=8), pow_(U + .12, 610, 1640, 1.6)], fg=[lives(4, [(U + .15, 3)])], vig=0, cam=Cam((480, 1230, 1.0), (490, 1240, 1.06), shake=(U + .1, U + .5, 18)),
                 items=[big("MOM: BATH TIME!", 0, 385, 225, until=T), big('"MOM! IT\'S ME!!"', T, 385, 235, YELLOW, until=U), cap("(she heard: meow.)", T + .4, 560, 78, bg=WHITE, until=U), big("LIFE 6: SPLASH.", U, 385, 235)])


def s4():
    """The cat, in Kenji's body, on Kenji's date. Kenji watches through the window and falls off the ledge."""
    T, U = 1.0, 2.35
    h = Human(HANA, 760, 2030, 1.0, flip=True, seed=.7); h.z = 4; h.at(-1, pose="idle", expr="smile", talk=.8).at(T + .45, expr="shock", pose="idle").at(T + .75, pose="beg", expr="joy", talk=.7)
    k = CatBrain(225, 2030, 1.05); k.z = 4; k.at(-1, pose="idle").at(T - .1, pose="push").at(T + .5, pose="idle")
    table = Prop(lambda cv, t: (draw(cv, rrect(-250, 0, 250, 40, 16), (250, 245, 235), w=10), draw(cv, poly([(-215, 40), (215, 40), (250, 330), (-250, 330)]), (70, 200, 150), w=10)), 505, 1760, z=6)
    cup = Prop(lambda cv, t: (draw(cv, rrect(-46, -100, 46, 0, 12), RED, w=8), draw(cv, ell(0, -100, 46, 15), WHITE, w=7)), 520, 1760, 1.05, z=7)
    cup.x.k = [(T, 520), (T + .3, 700), (T + .55, 740)]; cup.y.k = [(T + .3, 1760), (T + .6, 2060)]; cup.rot.k = [(T + .3, 0), (T + .6, 110)]
    c = CatS(480, 1285, .78, seed=1.0); c.z = 1; c.at(-1, expr="stare").at(T, expr="shock").at(U, talk=9); c.y.k = [(U + .45, 1285), (U + .55, 1255), (U + .95, 2000)]
    def scene_bg(cv, t):
        wall((120, 50, 130), (145, 65, 155), (255, 170, 60))(cv, t)
        cv.save(); cv.clipPath(rrect(250, 790, 710, 1280, 20), doAntiAlias=True); sky(cv, (40, 70, 160), (130, 190, 240), 700, 1300); moon(cv, 330, 870, 42); c.render(cv, t); cv.save(); cv.translate(0, 600); SN(cv, t); cv.restore(); cv.restore()
        cv.drawPath(rrect(250, 790, 710, 1280, 20), strokep(INK, 40)); cv.drawPath(rrect(250, 790, 710, 1280, 20), strokep((255, 205, 90), 22)); draw(cv, rrect(215, 1275, 745, 1315, 10), WHITE, w=9)
        string_lights(cv, t, [(-60, 700), (480, 770), (1120, 690)], sag=30)
    hs = []
    for i in range(4):
        p = Prop(lambda cv, t: draw(cv, heart(44), PINK, w=7), 760, 1300, z=9); a = T + .75 + i * .22; p.y.k = [(a, 1330), (a + 1.2, 1000)]; p.x.k = [(a, 740), (a + .6, 800 + 40 * (i % 2)), (a + 1.2, 750)]; p.hidden = [(-9, a), (a + 1.1, 99)]; hs.append(p)
    return Scene(D[4], bg=[(1, scene_bg)], actors=[h, k, table, cup, pow_(T + .6, 750, 1960, .9)] + hs, fg=[lives(3, [(U + .8, 2)])], vig=0, cam=Cam((480, 1230, 1.0), (480, 1225, 1.05)),
                 items=[big("THE CAT TOOK HIS DATE.", 0, 385, 205, until=T), big('"SO MYSTERIOUS!"', T + .7, 385, 230, PINK, until=U), big('"THAT\'S MY DATE!!"', U, 385, 225, YELLOW), cap("(life 7: the window.)", U + .6, 555, 74, bg=WHITE)])


def heaven(cv, t):
    sky(cv, (255, 215, 120), (255, 170, 200), 0, 1700); cv.save(); q = rays((255, 205, 110), (255, 235, 170), 480, 1150); q(cv, t); cv.restore()
    for j, (y, c) in enumerate(((1480, (255, 235, 245)), (1640, WHITE))):
        for i in range(8): cv.drawCircle(-80 + i * 175 + 25 * math.sin(t + i + j), y + 26 * (i % 2), 140, fillp(c))
        cv.drawRect(skia.Rect(-300, y + 60, 1400, 2300), fillp(c))


def halo(cv, x, y, r=70):
    cv.drawPath(ell(x, y, r, r * .28), strokep(INK, 26)); cv.drawPath(ell(x, y, r, r * .28), strokep((255, 210, 50), 14))


def s5():
    T, U = 1.05, 2.05
    pg = Pigeon(735, 1720, 1.55, flip=True, seed=.2); pg.z = 3; pg.at(-1, expr="angry"); pg.flap = [(T - .1, T + .35)]
    hp = Prop(lambda cv, t: halo(cv, 0, 6 * math.sin(t * 4), 80), 625, 1195, z=4)
    desk = Prop(lambda cv, t: (draw(cv, rrect(-300, 0, 330, 420, 20), (110, 90, 220), w=11), draw(cv, rrect(-330, -40, 360, 20, 14), (255, 205, 80), w=10), text(cv, "CHECK-IN", 10, 130, 105, WHITE, stroke=10)), 730, 1740, z=5)
    c = CatS(225, 2010, 1.05, seed=1.0); c.z = 2; c.at(-1, expr="stare").at(U, expr="shock", talk=.8); c.y.k = [(0, 1500), (.3, 2010)]
    hc = Prop(lambda cv, t: halo(cv, 0, 6 * math.sin(t * 4), 90), 225, 1330, z=7); hc.y.k = [(0, 850), (.3, 1300)]
    def card(cv, t):
        draw(cv, rrect(-330, -190, 330, 190, 26), WHITE, w=11); text(cv, "9TH VISIT: YOU STAY", 0, -105, 70, INK)
        for i in range(9):
            x, y = -240 + (i % 5) * 120 + (60 if i > 4 else 0), -5 + 105 * (i // 5); draw(cv, ell(x, y, 42, 42), (225, 215, 240), w=6); a = .15 + i * .1 if i < 7 else (U if i == 7 else 99)
            if t > a: cv.save(); cv.translate(x, y + 3); q = 1.8 - .8 * min(1, (t - a) / .12); cv.scale(q, q); draw(cv, heart(29), RED, w=6); cv.restore()
            elif i == 8: text(cv, "?", x, y + 24, 64, INK)
    cp = Prop(card, 470, 985, .92, z=9); cp.rot.k = [(i * .4, 3 if i % 2 else -3) for i in range(12)]; cp.hidden = [(-9, T)]
    return Scene(D[5], bg=[(.7, heaven)], actors=[pg, hp, desk, c, hc, cp], fg=[lives(2, [(U, 1)])], vig=0, cam=Cam((480, 1230, 1.0), (480, 1225, 1.05), shake=(U, U + .3, 12)),
                 items=[big('"YOU. AGAIN."', 0, 385, 270, until=T), big("8 VISITS. 1 MORNING.", T, 385, 215, until=U), big("LIFE 8: LAUNDRY.", U, 385, 230, YELLOW)])


def s6():
    """The choice: split screen, life as Kenji vs life as a cat, the ghost with one sneeze left between them."""
    T = 1.0
    def bg(cv, t):
        rays((60, 80, 150), (75, 98, 175), 230, 1300)(cv, t); cv.save(); cv.clipPath(poly([(505, -200), (1400, -200), (1400, 2300), (445, 2300)])); rays((255, 150, 40), (255, 185, 80), 720, 1400)(cv, t); cv.restore(); cv.drawPath(poly([(505, -200), (445, 2300)], close=False), strokep(WHITE, 16))
    k = Human(KENJI, 225, 2040, .98, seed=.5); k.z = 3; k.at(-1, pose="facepalm", expr="sad")
    def bills(cv, t):
        for i in range(5):
            y = (i * 190 + t * 420) % 950 - 700; cv.save(); cv.translate((-150, 120, -40, 170, 10)[i], y); cv.rotate(14 * math.sin(t * 4 + i)); draw(cv, rrect(-62, -40, 62, 40, 6), WHITE, w=6); text(cv, "RENT", 0, 18, 50, RED); cv.restore()
    b = Prop(bills, 225, 1840, z=4)
    c = CatS(720, 2030, 1.12, seed=1.0); c.z = 3; c.at(-1, expr="happy")
    def bowl(cv, t):
        for i in range(5): cv.save(); cv.translate(-130 + i * 65, -70 - 22 * (i % 2)); cv.scale(.75, .75); cv.rotate(i * 50); shrimp(cv, t); cv.restore()
        draw(cv, poly([(-210, -60), (210, -60), (150, 60), (-150, 60)]), (60, 130, 240), w=10)
    g = Ghost(480, 1660, .62); g.z = 6; g.at(-1, expr="scared", pose="mouth"); g.y.k = [(0, 1200), (.3, 1560)]; g.rot.k = [(i * .3, 5 if i % 2 else -5) for i in range(13)]
    return Scene(D[6], bg=[(.8, bg)], actors=[k, b, c, Prop(bowl, 720, 2060, z=5), g], fg=[lives(1)], vig=0, cam=Cam((480, 1230, 1.0), (480, 1235, 1.04)),
                 items=[big("ONE SNEEZE LEFT.", 0, 385, 230), cap("A: HUMAN", T, 570, 62, x=240), cap("B: CAT", T + .7, 570, 72, x=700, bg=WHITE)])


def s7():
    g = Ghost(845, 1500, .5); g.z = 4; g.at(-1, expr="scared", pose="mouth"); g.y.k = [(.3, 2700), (.9, 1330), (1.4, 1370), (1.9, 1320), (2.4, 1370), (2.9, 1320), (3.4, 1370)]
    return Scene(D[7], bg=[(.7, fall_bg)], actors=[fall_cat(), g] + junk(), fg=[lambda cv, t: lives(1 if (t * 4) % 1 < .65 else 0)(cv, t)], vig=30, cam=Cam((480, 1205, 1.0), (480, 1200, 1.03), shake=(0, 3.9, 12)),
                 items=[big("LAST LIFE. PICK!", 0, 330, 235, YELLOW), CS(["A: BE HUMAN", "B: STAY A CAT"], .8, 580, 92)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("carol_of_the_bells", 0, s[1], style="triumph", bpm=218)
    m.cue("deck_the_halls", s[1], s[1] + 1.15, style="jolly", bpm=220)
    m.cue("deck_the_halls", s[1] + 1.75, s[2], style="tension", bpm=220, minor=True)
    m.cue("we_wish_you", s[2], s[2] + 1.0, style="sneaky", bpm=170)
    m.cue("jingle_bells", s[2] + 1.75, s[3], style="triumph", bpm=240)
    m.cue("joy_to_the_world", s[3], s[3] + 2.1, style="jolly", bpm=204)
    m.cue("silent_night", s[4], s[4] + 2.35, style="musicbox", bpm=142)
    m.cue("god_rest_ye", s[4] + 2.35, s[5], style="tension", bpm=214)
    m.cue("silent_night", s[5], s[6], style="triumph", bpm=150)
    m.cue("god_rest_ye", s[6], s[7], style="sneaky", bpm=196)
    m.cue("carol_of_the_bells", s[7], end, style="triumph", bpm=218)
    m.sfx("boom", .02, .7); meow(m, .05, .8); meow(m, .75, .6)
    for i in range(8): m.sfx("pop", 1.35 + i * .09, .55)
    m.sfx("whoosh", s[1] + 1.3, .7); m.sfx("boom", s[1] + 1.75, 1.2); m.sfx("slam", s[1] + 1.78, .8); meow(m, s[1] + 1.2, .6)
    m.sting(s[2] + .8, "ding", .5)
    for i in range(4): m.sfx("slam", s[2] + 1.75 + i * .38, 1.0); m.sfx("pop", s[2] + 1.8 + i * .38, .5)
    coo(m, s[2] + 3.0, .6); meow(m, s[3] + 1.0, .9); meow(m, s[3] + 1.55, .7); m.sfx("boom", s[3] + 2.2, .8); m.sfx("whoosh", s[3] + 2.15, 1.0)
    m.sfx("whoosh", s[4] + 1.05, .4); m.sfx("slam", s[4] + 1.6, .9); m.sting(s[4] + 1.75, "chime", .5); meow(m, s[4] + 2.4, .8); m.sfx("whoosh", s[4] + 2.9, .6)
    m.sting(s[5] + .05, "chime", .5); coo(m, s[5] + .2, .9); coo(m, s[5] + 1.1, .6, 300); m.sfx("slam", s[5] + 2.05, .9); m.sting(s[5] + 2.15, "sad", .4)
    m.sting(s[6] + 1.0, "ding", .5); m.sting(s[6] + 1.7, "ding", .5); m.sting(s[7] + .8, "question", .5); meow(m, s[7] + .1, .6); meow(m, s[7] + 2.2, .6)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep90", scenes, score, check="--check" in sys.argv)
