import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music
from ep54 import face, cap, big

# Part 55: THE LINEUP. FORMAT: You decide (a whodunnit). Everybody in town wears Kenji's face, and one of them robbed
# the bakery. Five identical suspects, a pigeon who can nearly say "cookie", a detective full of crumbs, and a vote.

YELLOW = (255, 225, 40)
RED = (232, 52, 66)
NAVY = (34, 44, 92)


class Masked:
    """Mixin: a sticker of Kenji's face is on during [on, off)."""
    on, off, e, r = -1.0, 99.0, "joy", -5

    def mask(self, t):
        return self.on <= t < self.off


class Mk(Masked, Human):
    hat = False

    def _head(self, cv, t, expr):
        super()._head(cv, t, expr)
        if self.hat:
            draw(cv, ell(0, -150, 235, 42), (150, 108, 62), w=8)
            draw(cv, blob([(-140, -160), (-125, -290), (-40, -300), (0, -275), (40, -300), (125, -290), (140, -160), (0, -140)]), (176, 130, 78), w=8)
            cv.drawPath(poly([(-136, -180), (136, -180)], close=False), strokep((70, 40, 40), 26))
        if self.mask(t):
            face(cv, 0, -55, .95, self.r, self.e)


class C_(Masked, Cat):
    def draw(self, cv, t):
        super().draw(cv, t)
        if self.mask(t):
            face(cv, 0, -375, .8, self.r + 3 * wobble(t, 1), self.e)


class P_(Pigeon):
    on, off, e, r = -1.0, 99.0, "joy", 6
    scale = .46

    def draw(self, cv, t):
        super().draw(cv, t)
        if self.on <= t < self.off:
            face(cv, 80, -262, self.scale, self.r, self.e)


def cookie(cv, x=0, y=0, r=40, bite=False):
    draw(cv, ell(x, y, r, r), (222, 160, 88), w=6)
    for dx, dy in ((-.45, -.3), (.2, -.5), (.45, .15), (-.1, .1), (-.4, .45), (.2, .55)):
        cv.drawCircle(x + dx * r, y + dy * r, r * .14, fillp((96, 52, 34)))


# ---------------------------------------------------------------- sets
def station(cv, t):
    sky(cv, (255, 238, 206), (250, 214, 168), 0, 1600)
    for i in range(9):
        y = 640 + i * 115
        cv.drawRect(skia.Rect(-600, y, 1700, y + (9 if i % 2 == 0 else 4)), fillp(NAVY, 170))
        if i % 2 == 0:
            text(cv, f"{7 - i // 2} ft", 70, y - 34, 46, NAVY); text(cv, f"{7 - i // 2} ft", 1010, y - 34, 46, NAVY)
    for k, (c, sd) in enumerate((((255, 40, 60), 1), ((40, 90, 255), -1))):
        x = 540 + sd * 620 * math.sin(t * 4.2 + k * .4)
        cv.drawCircle(x, 900, 380, fillp(c, 85, blur=120))
    string_lights(cv, t, [(-60, 590), (300, 566), (760, 566), (1140, 590)], sag=50, n_per=6)
    ground(cv, 1600, (96, 110, 170), (50, 58, 110))
    cv.drawRect(skia.Rect(-600, 1590, 1700, 1612), fillp(NAVY))


def bakery(cv, t):
    sky(cv, (36, 40, 110), (120, 90, 180), 0, 1500); stars(cv, t, 60, 4, 700)
    draw(cv, rrect(60, 700, 1020, 1580, 10), (255, 150, 180), w=10)
    draw(cv, rrect(130, 1010, 620, 1420, 10), (255, 226, 140), w=9)
    for j in range(2):
        cv.drawRect(skia.Rect(130, 1200 + j * 190, 620, 1216 + j * 190), fillp((150, 80, 70)))
        for i in range(5):
            if t < .3 + i * .13 + j * .2:
                cookie(cv, 180 + i * 96, 1162 + j * 190, 36)
    draw(cv, rrect(700, 1020, 950, 1580, 8), (60, 26, 60), w=9)
    for i in range(12):
        x = 40 + i * 84
        draw(cv, blob([(x, 880), (x + 84, 880), (x + 84, 985), (x + 42, 1012), (x, 985)]), WHITE if i % 2 else RED, w=5)
    draw(cv, rrect(210, 730, 860, 862, 20), (110, 50, 60), w=8); text(cv, "COOKIES", 535, 790, 104, YELLOW)
    draw(cv, blob([(40, 705), (200, 655), (540, 672), (860, 650), (1040, 705), (540, 722)]), WHITE, w=6)
    ground(cv, 1575, (236, 242, 255), (160, 180, 240)); snow_piles(cv, 1590)


def rays(a, b):
    def f(cv, t):
        sky(cv, a, shade(a, .8), 0, 1920)
        for k in range(14):
            q = k * math.pi / 7 + t * .5
            cv.drawPath(poly([(470, 1150), (470 + 2000 * math.cos(q), 1150 + 2000 * math.sin(q)), (470 + 2000 * math.cos(q + .22), 1150 + 2000 * math.sin(q + .22))]), fillp(b, 130))
    return f


def plate(n=5, gone=99):
    def f(cv, t):
        draw(cv, rrect(-190, 0, 190, 200, 12), (120, 70, 60), w=8)
        draw(cv, ell(0, -4, 170, 30), WHITE, w=7)
        if t < gone:
            for i in range(n):
                cookie(cv, -96 + i * 48, -40 - (28 if i % 2 else 0), 42)
        else:
            for i in range(7):
                cv.drawCircle(-90 + i * 30, -8 + (i % 3) * 5, 6, fillp((180, 116, 60)))
        draw(cv, rrect(-160, 50, 160, 130, 8), YELLOW, w=6); text(cv, "EVIDENCE", 0, 94, 66, INK)
    return f


def crate(cv, t):
    draw(cv, rrect(-115, -200, 115, 0, 8), (206, 150, 92), w=8)
    for y in (-134, -67):
        cv.drawPath(poly([(-110, y), (110, y)], close=False), strokep((150, 100, 60), 7))


def number(n):
    def f(cv, t):
        cv.rotate(4 * math.sin(t * 5 + n))
        draw(cv, rrect(-62, -54, 62, 54, 8), WHITE, w=8); text(cv, str(n), 0, 4, 94, INK)
    return f


def lineup(on=-1, offs=(99,) * 5, numbers=True, es=("joy", "shout", "joy", "smug", "joy")):
    """1 Gerald, 2 Mom, 3 the pigeon (crate), 4 Mochi (crate), 5 Kenji."""
    g = Mk(GERALD, x=165, y=1660, s=.72, seed=1.0); m = Mk(MOM, x=352, y=1640, s=.7, seed=2.2)
    p = P_(x=520, y=1465, s=1.0, seed=1.5); c = C_(x=735, y=1465, s=.58, hat="santa", seed=1.0)
    k = Mk(KENJI, x=915, y=1660, s=.72, seed=.6)
    out = [g, m, p, c, k]
    for i, a in enumerate(out):
        a.on, a.off, a.e, a.r, a.z = on, offs[i], es[i], (-7, 5, 6, -4, 8)[i], 2 + (i % 2 == 0)
    for a in (g, m, k):
        a.at(0, pose="hold")
        y = a.y(0); a.y.k = [(j * .25, y - (16 if (j + int(a.x(0))) % 2 else 0)) for j in range(20)]
    out += [Prop(crate, x=545, y=1660, s=1.0, z=1), Prop(crate, x=742, y=1660, s=1.0, z=1)]
    if numbers:
        for i, (x, y) in enumerate(((165, 1440), (352, 1425), (545, 1565), (742, 1565), (915, 1440))):
            out.append(Prop(number(i + 1), x=x, y=y, s=.95, z=6))
    return out


def flyoff(x, y, t0, sd, e, s=.7):
    q = Prop(lambda cv, t: face(cv, 0, 0, 1, 0, e), x=x, y=y, s=s, z=9)
    q.x.k = [(t0, x), (t0 + .55, x + sd * 520)]; q.y.k = [(t0, y), (t0 + .25, y - 330), (t0 + .6, y + 260)]
    q.rot.k = [(t0, 0), (t0 + .6, sd * 420)]; q.s.k = [(t0, s), (t0 + .6, s * 1.9)]; q.hidden = [(-1, t0), (t0 + .6, 99)]
    return q


# ---------------------------------------------------------------- scenes
def scene0():
    def beam(cv, t):
        x = 540 + 470 * math.sin(t * 3.1 - .6)
        cv.drawCircle(x, 1180, 230, fillp((255, 255, 220), 95, blur=30))
    return Scene(2.3, bg=[(.8, station)], actors=lineup() + [Prop(plate(), x=540, y=1790, s=1.0, z=8)], fg=[beam], vig=50,
                 cam=Cam((540, 1080, 1.05), (540, 1040, 1.0), shake=(0, .35, 14)),
                 items=[dict(big("5 SUSPECTS. 1 FACE.", 0, 350, 150), pop=False), cap("one of them ROBBED A BAKERY.", .8, 505, 62)])


def scene1():
    k = Mk(dict(KENJI, top=(40, 40, 52), top_sh=(26, 26, 36), pants=(30, 30, 40)), x=820, y=1690, s=.95, seed=.3); k.z = 4; k.e = "smug"
    k.at(0, pose="present").at(1.1, pose="cheer", x=-260, move=1.3, walk=1.6)
    def sack(cv, t):
        draw(cv, blob([(-150, 40), (-170, -120), (-60, -230), (60, -230), (170, -120), (150, 40), (0, 70)]), (214, 180, 130), w=9)
        cookie(cv, -10, -90, 62)
        for i in range(4):
            cookie(cv, -70 + i * 46, -240 - 14 * (i % 2), 34)
    s = Prop(sack, x=560, y=1700, s=1.0, z=5); s.x.k = [(0, 560), (1.1, 560), (2.4, -520)]; s.y.k = [(1.1, 1700), (1.35, 1180), (2.4, 1120)]; s.s.k = [(0, .55), (1.0, 1.15)]
    ck = []
    for i in range(16):
        a = .05 + i * .06
        q = Prop(lambda cv, t: cookie(cv, 0, 0, 38), x=0, y=0, z=6); x0, y0 = 180 + (i * 96) % 480, 1165 + 190 * (i % 2)
        q.x.k = [(a, x0), (a + .45, 560)]; q.y.k = [(a, y0), (a + .2, y0 - 230), (a + .45, 1480)]; q.hidden = [(-1, a), (a + .45, 99)]; ck.append(q)
    for i in range(9):
        a = 1.35 + i * .11
        q = Prop(lambda cv, t: cookie(cv, 0, 0, 34), x=0, y=0, z=3); x0 = 560 - (a - 1.1) * 830 + 110
        q.x.k = [(a, x0), (a + .4, x0 + 90)]; q.y.k = [(a, 1150), (a + .4, 1690)]; q.hidden = [(-1, a)]; ck.append(q)
    return Scene(2.15, bg=[(.8, bakery)], actors=[k, s] + ck, fg=[Snow(130, seed=9, near=True)], vig=40,
                 cam=Cam((540, 1080, 1.0), (520, 1130, 1.1)),
                 items=[big("200 COOKIES. GONE.", 0, 345, 140, YELLOW), cap("the camera saw ONE thing: the face.", 1.0, 490, 58, bg=WHITE)])


def detective(s=1.45, x=400, y=2060, cookie_at=99):
    h = Mk(dict(HANA, top=(212, 172, 112), top_sh=(176, 134, 80)), x=x, y=y, s=s, seed=.4); h.hat = True; h.on = 99; h.z = 5
    return h


def scene2():
    h = detective(); h.at(0, pose="point", expr="shout", talk=1.5)
    return Scene(1.7, bg=[(.7, rays((250, 110, 90), (255, 160, 120)))], actors=[h], vig=40, cam=Cam((480, 1060, 1.0), (460, 1090, 1.12)),
                 items=[big("\"EVERYONE SAY: COOKIE!\"", 0, 345, 130)])


def scene3():
    p = P_(x=430, y=1740, s=2.5, seed=1.5); p.z = 4; p.e = "shout"; p.r = 4; p.scale = .46
    p.rot.k = [(0, 0), (.25, 0), (.4, -8), (.6, 0), (1.35, 0), (1.5, -5), (1.7, 3), (9, 0)]
    m = Mk(MOM, x=20, y=1900, s=.95, seed=2.2); m.e = "shock"; c = C_(x=985, y=1780, s=.8, hat="santa", seed=1.0); c.e = "shock"
    cr = Prop(crate, x=470, y=2170, s=2.2, z=3)
    return Scene(2.6, bg=[(.8, station)], actors=[m, c, p, cr], vig=50, cam=Cam((520, 1120, 1.0), (500, 1090, 1.08)),
                 items=[big("\"COO.\"", .3, 350, 190, until=1.35), big("\"...kie?\"", 1.35, 350, 190, YELLOW), cap("(very normal human.)", 1.75, 515, 64, bg=WHITE)])


def scene4():
    T = 1.25
    h = detective(s=1.35, x=640, y=2060); h.flip.set(-1, True)
    h.at(0, pose="point", expr="neutral").at(T, pose="hold", expr="shock", talk=.6)
    mag = Prop(lambda cv, t: (tube(cv, (60, 80), (90, 120), (130, 170), 30, (110, 60, 50)), cv.drawPath(ell(0, 0, 112, 112), fillp((200, 235, 255), 120)),
                              cv.drawPath(ell(0, 0, 112, 112), strokep(INK, 26)), cv.drawPath(ell(0, 0, 112, 112), strokep((250, 200, 70), 14)), cookie(cv, 0, 10, 50)), x=170, y=1400, z=7)
    mag.x.k = [(0, 110), (T, 330), (9, 330)]; mag.y.k = [(0, 1460), (T, 1390), (T + .3, 2300)]
    def crumbs(cv, t):
        for i in range(26):
            if t > i * .045:
                u = i / 25
                cv.drawCircle(60 + 560 * u + 10 * math.sin(i * 5), 1560 - 130 * u + 16 * math.sin(i * 3), 13 + 5 * math.sin(i * 7), fillp((190, 122, 62)))
        if t > T:
            cookie(cv, 640, 1500, 84); cv.drawCircle(640, 1418, 34, fillp(HANA["skin"]))
            for i in range(9):
                cv.drawCircle(570 + i * 18, 1385 + (i % 3) * 13, 8, fillp((150, 90, 44)))
    return Scene(2.5, bg=[(.7, rays((60, 170, 130), (110, 210, 160)))], actors=[h, Prop(crumbs, x=0, y=0, z=6), mag], vig=40,
                 cam=Cam((480, 1060, 1.0), (560, 1120, 1.14), shake=(T, T + .3, 12)),
                 items=[big("CLUE 1: CRUMBS.", 0, 345, 150), cap("they lead to... the DETECTIVE.", T, 500, 62)])


def scene5():
    offs = (.55, .8, 1.05, 1.3, 99)
    pos = ((165, 1215), (352, 1210), (600, 1200), (742, 1245))
    fl = [flyoff(x, y, o, -1 if i < 2 else 1, "joy", .62) for i, ((x, y), o) in enumerate(zip(pos, offs))]
    L = lineup(offs=offs)
    L[0].at(.55, expr="worried", pose="panic"); L[1].at(.8, expr="smile", pose="hips"); L[3].at(1.3, expr="smug")
    L[3].expr.set(-1, "smug")
    return Scene(2.5, bg=[(.8, station)], actors=L + fl, vig=50, cam=Cam((540, 1060, 1.0), (540, 1110, 1.05), shake=(.55, 1.6, 10)),
                 items=[big("STICKERS OFF!", 0, 345, 165, YELLOW), cap("Gerald. Mom. a PIGEON. a CAT.", 1.35, 505, 62, bg=WHITE)])


def scene6():
    k = Mk(KENJI, x=440, y=2110, s=1.5, seed=.6); k.z = 3; k.off = 2.0
    k.at(0, pose="idle", expr="smile").at(2.0, pose="shrug", expr="smile", talk=.6)
    es = ("joy", "shout", "smug", "shock")
    class L(Prop):
        pass
    fl = []
    for i, t0 in enumerate((.35, .75, 1.15, 1.55, 2.0)):
        fl.append(flyoff(440, 1190, t0, 1 if i % 2 else -1, es[i % 4], 1.4))
    k.e = "joy"
    base = k._head
    def hd(cv, t, expr):
        k.e = es[sum(t >= q for q in (.35, .75, 1.15, 1.55)) % 4]; k.r = (-7, 6, -3, 8, -5)[sum(t >= q for q in (.35, .75, 1.15, 1.55))]
        base(cv, t, expr)
    k._head = hd
    h = Prop(lambda cv, t: (tube(cv, (420, 420), (300, 260), (0, 0), 70, (212, 172, 112), ow=8), draw(cv, ell(0, 0, 48, 48), HANA["skin"], w=8)), x=0, y=0, z=8)
    ks = []
    for t0 in (.35, .75, 1.15, 1.55, 2.0):
        ks += [(t0 - .14, 800), (t0, 610), (t0 + .14, 900)]
    h.x.k = [(0, 1000)] + ks; h.y.k = [(0, 1350)] + [(a, 1250 if i % 3 == 1 else 1330) for i, (a, _) in enumerate(ks)]
    return Scene(2.9, bg=[(.7, rays((110, 90, 230), (150, 130, 255)))], actors=[k, h] + fl, vig=40, cam=Cam((480, 1060, 1.0), (460, 1090, 1.08)),
                 items=[big("#5 IS KENJI.", 0, 345, 165, until=2.0), cap("under HIS face... HIS FACE.", .45, 505, 64, until=2.0, bg=WHITE),
                        big("\"I got COLD.\"", 2.0, 345, 170, YELLOW)])


def scene7():
    m = Human(MOM, x=440, y=2080, s=1.5, seed=2.2); m.z = 4
    m.at(0, pose="hold", expr="joy", talk=1.0)
    m.look.k = [(0, (0, 0))]
    tray = Prop(lambda cv, t: (draw(cv, rrect(-250, 0, 250, 40, 14), (150, 156, 176), w=8), [cookie(cv, -190 + i * 76, -34 - 30 * (i % 2), 50) for i in range(6)]), x=440, y=1560, z=6)
    tray.y.k = [(0, 1900), (.3, 1545), (.42, 1565), (9, 1560)]
    return Scene(1.9, bg=[(.7, rays((255, 120, 170), (255, 170, 200)))], actors=[m, tray], vig=40, cam=Cam((480, 1060, 1.0), (460, 1100, 1.12)),
                 items=[big("SUSPECT A: MOM", 0, 345, 150), cap("\"I baked 200. TONIGHT. why?\"", .4, 500, 64, bg=WHITE)])


def scene8():
    c = Cat(x=450, y=1840, s=1.75, hat="santa", seed=1.0); c.z = 3
    c.at(0, expr="sleep").at(1.15, expr="smug")
    ck = []
    for i in range(12):
        a = .15 + i * .13
        q = Prop(lambda cv, t: cookie(cv, 0, 0, 56), x=0, y=0, z=5); sd = 1 if i % 3 else -1
        q.x.k = [(a, 500 + 60 * (i % 3 - 1)), (a + .6, 500 + sd * (260 + 40 * (i % 4)))]; q.y.k = [(a, 960), (a + .16, 850), (a + .6, 1760)]
        q.rot.k = [(a, 0), (a + .6, sd * 300)]; q.hidden = [(-1, a)]; ck.append(q)
    return Scene(1.9, bg=[(.7, rays((255, 180, 40), (255, 214, 100)))], actors=[c] + ck, vig=40, cam=Cam((500, 1130, 1.0), (480, 1170, 1.1)),
                 items=[big("SUSPECT B: THE CAT", 0, 345, 140), cap("he was ASLEEP. (his hat wasn't.)", .5, 495, 60, bg=WHITE)])


def scene9():
    D0, D1 = .55, 1.45
    def dark(cv, t):
        if D0 <= t < D1:
            cv.drawRect(skia.Rect(0, 0, 1080, 1920), fillp((8, 8, 26), 240))
            for x, y in ((352, 1180), (735, 1220)):
                if t > D0 + .15:
                    for sd in (-1, 1):
                        cv.drawCircle(x + sd * 34, y, 22, fillp((255, 240, 120)));cv.drawCircle(x + sd * 34 + 8 * math.sin(t * 9), y, 9, fillp(INK))
    L = lineup(on=-1)
    return Scene(4.1, bg=[(.8, station)], actors=L + [Prop(plate(gone=D0 + .1), x=540, y=1790, s=1.0, z=8)], fg=[dark], vig=50,
                 cam=Cam((540, 1040, 1.0), (540, 1080, 1.05), shake=(D1, D1 + .3, 12)),
                 items=[big("LIGHTS OUT?!", .3, 345, 160, until=D0 + .25), big("*CRUNCH*", D0 + .25, 345, 190, YELLOW, until=D1),
                        big("WHO DID IT?", D1, 345, 165), CS(["A: MOM   or   B: THE CAT", "comment A or B"], D1 + .25, 525, 62, bg=YELLOW)])


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6(), scene7(), scene8(), scene9()]


def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("god_rest_ye", 0, st[1], style="sneaky", bpm=178)
    m.cue("carol_of_the_bells", st[1], st[2], style="tension", bpm=190)
    m.cue("deck_the_halls", st[2], st[3], style="triumph", bpm=180)
    m.cue("silent_night", st[3], st[4], style="sneaky", bpm=150)
    m.cue("god_rest_ye", st[4], st[5], style="sneaky", bpm=178)
    m.cue("jingle_bells", st[5], st[7], style="jolly", bpm=204)
    m.cue("we_wish_you", st[7], st[8], style="musicbox", bpm=180)
    m.cue("silent_night", st[8], st[9], style="musicbox", bpm=130)
    m.cue("carol_of_the_bells", st[9], st[9] + 1.45, style="tension", bpm=180)
    m.cue("god_rest_ye", st[9] + 1.45, end, style="sneaky", bpm=178)
    m.sfx("slam", .02, .9); m.sting(.85, "ding", .6)
    for i in range(8):
        m.sfx("pop", st[1] + .1 + i * .12, .5)
    m.sfx("whoosh", st[1] + 1.1, .9)
    m.sfx("pop", st[3] + .3, 1.0); m.sting(st[3] + 1.4, "question", .7)
    m.sfx("scratch", st[4] + 1.2, .8); m.sting(st[4] + 1.35, "sad", .5)
    for o in (.55, .8, 1.05, 1.3):
        m.sfx("whoosh", st[5] + o - .05, .7); m.sfx("pop", st[5] + o, .9)
    for o in (.35, .75, 1.15, 1.55, 2.0):
        m.sfx("pop", st[6] + o, .9); m.sfx("whoosh", st[6] + o, .5)
    m.sting(st[6] + 2.05, "ding", .7); m.sfx("thud", st[7] + .35, .8)
    m.sfx("slam", st[9] + .55, .9)
    for i in range(4):
        m.sfx("scratch", st[9] + .8 + i * .15, .35); m.sfx("pop", st[9] + .8 + i * .15, .6)
    m.sfx("slam", st[9] + 1.45, .8); m.sting(st[9] + 1.7, "question", .6)
    for t in st[1:]:
        m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep55", scenes, score, check="--check" in sys.argv)
