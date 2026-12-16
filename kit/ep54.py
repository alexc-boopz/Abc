import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music

# Part 54: STICK-A-KENJI. FORMAT: Infomercial (daytime shopping channel, not the 3 AM studio of ep44).
# Mom cropped him out of the Christmas card, so he sells stickers of his own face that fix any photo, mails one to
# every house in town, the glue is permanent, the whole town now has his face, and Mom cannot find the real one.
# He does get back on the card... as a sticker, on the pigeon.

YELLOW = (255, 225, 40)
RED = (232, 52, 66)
TEAL = (20, 190, 190)
CORAL = (255, 112, 100)
_K = Human(KENJI)
HAIR = [(-160, -20), (-215, -120), (-150, -150), (-205, -250), (-90, -215), (-85, -320), (-10, -235), (40, -330), (75, -230),
        (175, -290), (140, -165), (220, -150), (158, -40)]
FACE = [(-150, -60), (-120, -165), (0, -195), (120, -165), (150, -60), (128, 70), (60, 135), (0, 148), (-60, 135), (-128, 70)]


def face(cv, x=0, y=0, s=1.0, rot=0.0, expr="joy"):
    """Die-cut sticker of Kenji's head, centred on (x, y)."""
    cv.save(); cv.translate(x, y); cv.rotate(rot); cv.scale(s, s); cv.translate(0, 60)
    for w, c in ((74, INK), (56, WHITE)):
        cv.drawPath(poly(HAIR), strokep(c, w)); cv.drawPath(blob(FACE), strokep(c, w))
        for sd in (-1, 1):
            cv.drawPath(ell(sd * 152, 10, 28, 38), strokep(c, w))
    _K._head(cv, .5, expr)
    cv.restore()


class StuckHuman(Human):
    stuck, sexpr, srot = -1.0, "joy", -5

    def _head(self, cv, t, expr):
        super()._head(cv, t, expr)
        if t >= self.stuck:
            k = 2.0 - 1.0 * min(1, (t - self.stuck) / .12) if self.stuck >= 0 else 1
            face(cv, 0, -55, .95 * k, self.srot, self.sexpr)


class StuckCat(Cat):
    stuck = -1.0

    def draw(self, cv, t):
        super().draw(cv, t)
        if t >= self.stuck:
            face(cv, 0, -375, .82, 6 + 3 * wobble(t, 1), "smug")


class StuckPigeon(Pigeon):
    stuck, sc = -1.0, .46

    def draw(self, cv, t):
        super().draw(cv, t)
        if t >= self.stuck:
            face(cv, 78, -258, self.sc, 7, "joy")


# ---------------------------------------------------------------- sets
def shop(cv, t):
    """Daytime shopping channel: turquoise wall, rotating coral rays, round stage."""
    sky(cv, (40, 214, 208), (12, 150, 170), 0, 1500)
    for k in range(16):
        a = k * math.pi / 8 + t * .35
        cv.drawPath(poly([(540, 1000), (540 + 1900 * math.cos(a), 1000 + 1900 * math.sin(a)), (540 + 1900 * math.cos(a + .2), 1000 + 1900 * math.sin(a + .2))]), fillp((255, 250, 190), 120))
    for i in range(12):
        for j in range(4):
            r_ = 10 + 5 * math.sin(t * 5 + i + j)
            cv.drawCircle(-30 + i * 105 + (j % 2) * 52, 640 + j * 60, r_, fillp(WHITE, 110))
    ground(cv, 1500, (255, 130, 110), (206, 62, 84))
    draw(cv, ell(540, 1780, 660, 190), (255, 246, 226), w=10)
    draw(cv, ell(540, 1764, 600, 160), (255, 206, 90), w=6)
    string_lights(cv, t, [(-60, 585), (300, 560), (760, 560), (1140, 585)], sag=60, n_per=6)


def wallroom(a, b, stripe=70):
    def f(cv, t):
        sky(cv, a, shade(a, .86), 0, 1920)
        for k in range(-20, 22):
            x = k * stripe * 2 + (t * 60) % (stripe * 2)
            cv.drawPath(poly([(x, 0), (x + stripe, 0), (x + stripe - 700, 1920), (x - 700, 1920)]), fillp(b, 90))
    return f


def town(dusk):
    top, bot = ((255, 140, 96), (255, 214, 150)) if dusk else ((70, 170, 255), (206, 238, 255))
    sn = Snow(110, seed=7)

    def f(cv, t):
        sky(cv, top, bot, 0, 1400)
        clouds(cv, t, 760, a=150)
        cv.drawPath(ell(160, 1560, 620, 330), fillp((226, 238, 255))); cv.drawPath(ell(920, 1600, 620, 350), fillp((240, 247, 255)))
        ground(cv, 1500, (250, 252, 255), (176, 206, 246))
        snow_piles(cv, 1515); sn(cv, t)
    return f


def little_house(x, y, wall, roof, st=99, s=1.0):
    def f(cv, t):
        cv.save(); cv.translate(x, y); cv.scale(s, s)
        draw(cv, rrect(-130, -230, 130, 0, 6), wall, w=8)
        draw(cv, poly([(-165, -220), (0, -380), (165, -220)]), roof, w=8)
        draw(cv, blob([(-165, -226), (0, -388), (165, -226), (70, -270), (0, -320), (-70, -270)]), WHITE, w=5)
        draw(cv, rrect(-100, -150, -20, 0, 6), (130, 70, 60), w=6)
        draw(cv, rrect(25, -160, 100, -90, 4), (255, 224, 130), w=6)
        if t >= st:
            face(cv, 10, -150, .62 * (2 - min(1, (t - st) / .12)), -8 + x % 17, "joy")
        cv.restore()
    return f


def porch(cv, t):
    sky(cv, (150, 110, 220), (196, 160, 246), 0, 1560)
    for y in range(40, 1560, 90):
        cv.drawPath(poly([(-100, y), (1200, y)], close=False), strokep((128, 88, 200), 6))
    ground(cv, 1560, (246, 250, 255), (190, 206, 246))
    string_lights(cv, t, [(-60, 580), (540, 560), (1140, 580)], sag=70, n_per=9)
    wreath(cv, 540, 800, 74)


# ---------------------------------------------------------------- props
def card(stk=99, crop=True):
    """The family card: Mom, Mochi and the pigeon. At `stk` a sticker lands on the pigeon."""
    cm, cc = Human(MOM, x=-215, y=250, s=.62, seed=2.2), Cat(x=20, y=230, s=.56, hat="santa", seed=1.0)
    cm.at(0, expr="joy", pose="hips"); cc.at(0, expr="smug")
    cp = Pigeon(x=255, y=205, s=1.0, seed=1.5, flip=True)

    def f(cv, t):
        draw(cv, rrect(-430, -370, 430, 400, 14), (255, 252, 240), w=10)
        r = rrect(-390, -330, 390, 215, 8)
        cv.save(); cv.clipPath(r, doAntiAlias=True)
        cv.drawRect(skia.Rect(-400, -340, 400, 220), fillp((255, 180, 100)))
        for i in range(9):
            for j in range(6):
                cv.drawCircle(-380 + i * 100 + (j % 2) * 50, -300 + j * 100, 14, fillp(WHITE, 130))
        for a in (cm, cp, cc):
            a.render(cv, .5)
        if t < stk and crop:
            tube(cv, (395, -60), (350, -110), (322, -190), 42, (255, 112, 60)); draw(cv, ell(318, -206, 34, 34), (255, 222, 196), w=7)
        cv.restore(); cv.drawPath(r, strokep(INK, 7))
        text(cv, "MERRY CHRISTMAS!", 0, 268, 76, RED); text(cv, "love, Mom, Mochi + the pigeon" if t < stk else "love, Mom, Mochi + Kenji", 0, 346, 52, (40, 120, 80))
        if t >= stk:
            face(cv, 182, -58, .62 * (2.4 - 1.4 * min(1, (t - stk) / .13)), 8, "joy")
    return f


def price(cv, t):
    k = 1 + .06 * math.sin(t * 12)
    cv.save(); cv.rotate(-10); cv.scale(k, k)
    draw(cv, poly([((190 if i % 2 == 0 else 150) * math.cos(i * math.pi / 14), (190 if i % 2 == 0 else 150) * math.sin(i * math.pi / 14)) for i in range(28)]), RED, w=9)
    text(cv, "ONLY", 0, -78, 54, WHITE); text(cv, "99¢", 0, 18, 130, YELLOW, stroke=12); text(cv, "99¢", 0, 18, 130, YELLOW)
    cv.restore()


def envelope(cv, t):
    draw(cv, rrect(-70, -46, 70, 46, 6), (255, 252, 240), w=6)
    cv.drawPath(poly([(-68, -42), (0, 14), (68, -42)], close=False), strokep(INK, 5))
    cv.drawCircle(0, 8, 14, fillp(RED))


def frame(c, fn, stk):
    """A framed photo drawn by fn; the sticker *smacks* on at stk."""
    def f(cv, t):
        draw(cv, rrect(-400, -480, 400, 480, 18), (196, 120, 50), w=10)
        draw(cv, rrect(-350, -430, 350, 430, 6), c, w=7)
        cv.save(); cv.clipPath(rrect(-347, -427, 347, 427, 6), doAntiAlias=True); fn(cv, t); cv.restore()
        if t >= stk:
            u = min(1, (t - stk) / .12)
            if t < stk + .3:
                for i in range(14):
                    a = i * math.pi / 7; d = 250 + 700 * (t - stk)
                    cv.drawPath(poly([(d * math.cos(a), -110 + d * math.sin(a)), ((d + 80) * math.cos(a), -110 + (d + 80) * math.sin(a))], close=False), strokep(WHITE, 14))
            face(cv, *f.pos, f.s * (2.6 - 1.6 * u), -7, f.e)
    return f


def wedding(cv, t):
    g = Human(dict(GERALD, sash=False, tie=(30, 30, 40)), x=-150, y=420, s=.78, seed=1.0); g.at(-1, expr="smile", pose="hips")
    g.render(cv, .8)
    b = Human(dict(HANA, top=WHITE, top_sh=(226, 230, 244), pants=WHITE), x=150, y=420, s=.78, seed=.4); b.at(-1, expr="joy", pose="hold")
    b.render(cv, .8)
    for i in range(16):
        cv.drawCircle(-330 + i * 45, -330 + 60 * math.sin(i * 2.1), 12, fillp((255, 150, 180)))
    for i, c in enumerate([(255, 90, 120), (255, 200, 90), (255, 120, 200)]):
        draw(cv, ell(118 + i * 34, 150 - (i % 2) * 20, 26, 26), c, w=5)


def baby(cv, t):
    draw(cv, ell(0, 250, 190, 230), (150, 210, 255), w=8)
    for sd in (-1, 1):
        draw(cv, ell(sd * 190, 190, 44, 44), (255, 222, 196), w=7); draw(cv, ell(sd * 110, 420, 60, 40), (150, 210, 255), w=7)
    draw(cv, ell(0, -70, 190, 180), (255, 222, 196), w=8)
    for sd in (-1, 1):
        cv.drawCircle(sd * 66, -70, 17, fillp(INK))
    cv.drawPath(poly([(-30, 20), (0, 34), (30, 20)], close=False), strokep(INK, 8))


def catpic(cv, t):
    c = Cat(x=0, y=400, s=1.25, seed=1.0, hat="crown"); c.at(-1, expr="unimpressed"); c.render(cv, .8)


# ---------------------------------------------------------------- text helpers
def cap(s, t, y, size=62, bg=YELLOW, until=1e9, x=SX):
    return dict(CS([s], t, y, size, bg=bg), until=until, xy=(x, y))


def big(s, t, y=380, size=116, col=WHITE, until=1e9, **k):
    return dict(XS(s, col, size, t, (465, y), ang=-3, wob=2, maxw=825, **k), until=until)


# ---------------------------------------------------------------- scenes
def studio(dur, items, t_hit):
    k = Human(KENJI, x=330, y=1800, s=1.05, seed=.6); k.z = 3
    k.at(0, pose="present", expr="shout", talk=dur - .3).at(t_hit, pose="cheer", expr="joy")
    k.rot.k = [(i * .24, 5 if i % 2 else -5) for i in range(16)]
    cd = Prop(card(t_hit), x=775, y=1255, s=.56, z=1); cd.rot.k = [(0, 4), (t_hit, 4), (t_hit + .06, 12), (t_hit + .3, 5), (9, 5)]
    c = StuckCat(x=800, y=1830, s=.58, hat="santa", seed=1.0); c.stuck = 99; c.z = 4
    c.at(0, expr="stare").at(t_hit, expr="shock")
    fl = []
    for i in range(7):
        a = -.35 + i * .33
        q = Prop(lambda cv, t, e=("joy", "shout", "smug")[i % 3]: face(cv, 0, 0, .5, 0, e), x=0, y=0, z=2)
        sd = 1 if i % 2 else -1
        q.x.k = [(a, 540 + sd * 120), (a + 1.0, 540 + sd * 780)]; q.y.k = [(a, 1100), (a + .4, 800 + 45 * (i % 3)), (a + 1.0, 1200)]
        q.rot.k = [(a, 0), (a + 1.0, sd * 300)]; q.s.k = [(a, .5), (a + 1.0, 1.1)]; q.hidden = [(a + 1.0, 99)] + ([(0, a)] if a > 0 else [])
        fl.append(q)
    return Scene(dur, bg=[(.8, shop)], actors=[k, cd, c] + fl, items=items, vig=30,
                 cam=Cam((530, 1170, 1.08), (540, 1150, 1.0), shake=(t_hit, t_hit + .3, 14)))


def scene0():
    return studio(2.3, [dict(big("CROPPED OUT?", 0, 350, 150), pop=False), dict(cap("(his own MOM did it.)", 0, 522, 66), pop=False)], 1.35)


def scene1():
    def sheet(cv, t):
        draw(cv, rrect(-330, -450, 330, 450, 24), WHITE, w=10)
        draw(cv, rrect(-330, -450, 330, -330, 24), CORAL, w=8)
        text(cv, "STICK-A-KENJI", 0, -392, 88, WHITE, stroke=10); text(cv, "STICK-A-KENJI", 0, -392, 88, WHITE)
        for i in range(2):
            for j in range(3):
                e = ("joy", "smug", "shock", "shout", "sad", "smile")[i + j * 2]
                face(cv, -155 + i * 310, -195 + j * 255, .5, 6 * math.sin(t * 7 + i * 2 + j), e)
    s = Prop(sheet, x=400, y=1130, s=1.0, z=2); s.y.k = [(0, 2300), (.3, 1090), (.45, 1130), (9, 1130)]; s.rot.k = [(0, 25), (.45, -5), (2.4, 4)]
    p = Prop(price, x=800, y=850, s=1.0, z=4); p.hidden = [(0, .7)]; p.s.k = [(.7, 2.4), (.85, .95), (9, 1.0)]
    k = Human(KENJI, x=820, y=2080, s=1.15, seed=.6, flip=True); k.z = 5
    k.at(0, pose="point", expr="joy", talk=2.2)
    return Scene(2.2, bg=[(.6, wallroom((255, 206, 60), (255, 236, 140)))], actors=[s, p, k], vig=30,
                 cam=Cam((540, 960, 1.0), (540, 970, 1.06), shake=(.7, .95, 12)),
                 items=[big("HIS FACE. ON A STICKER.", 0, 330, 122), cap("fixes ANY photo!", .5, 480, 64, bg=WHITE)])


def scene_pic(dur, word, c, fn, pos, s, e, wall, stk, sub=None):
    f = frame(c, fn, stk); f.pos, f.s, f.e = pos, s, e
    p = Prop(f, x=480, y=1090, s=1.0, z=1); p.rot.k = [(0, 3), (stk, 3), (stk + .07, -7), (stk + .3, -2), (9, -2)]
    p.x.k = [(0, 900), (.18, 480), (9, 480)]
    arm = Prop(lambda cv, t: (tube(cv, (500, 520), (330, 420), (60, 60), 96, KENJI["top"], ow=8), draw(cv, ell(40, 40, 66, 66), KENJI["skin"], w=8)), x=0, y=0, z=3)
    x, y = 480 + pos[0] + 60, 1090 + pos[1] + 170
    arm.x.k = [(0, x + 600), (stk - .18, x + 500), (stk, x), (stk + .16, x), (stk + .5, x + 700)]
    arm.y.k = [(0, y + 400), (stk - .18, y + 300), (stk, y), (stk + .16, y), (stk + .5, y + 500)]
    return Scene(dur, bg=[(.5, wallroom(*wall))], actors=[p, arm], vig=30, cam=Cam((540, 960, 1.0), (540, 960, 1.05), shake=(stk, stk + .25, 22)),
                 items=[big(word, 0, 350, 160)] + ([cap(sub, stk + .1, 512, 62, bg=WHITE)] if sub else []))


def scene5():
    """He mails one to every house; the pigeon is the bomber."""
    H_ = [(150, 1640, (255, 190, 120), (200, 60, 70)), (540, 1600, (150, 220, 230), (90, 80, 190)), (930, 1640, (255, 170, 190), (60, 140, 110))]
    hs = [Prop(little_house(0, 0, w, r, .95 + i * .28), x=x, y=y, s=1.3 if i != 1 else 1.1, z=1 if i == 1 else 2) for i, (x, y, w, r) in enumerate(H_)]
    p = Pigeon(x=0, y=820, s=1.35, seed=1.5); p.z = 5; p.flap = [(0, 9)]
    p.x.k = [(0, -180), (2.6, 1050)]; p.y.k = [(0, 860), (.7, 960), (1.4, 850), (2.6, 930)]
    cp = Prop(lambda cv, t: (draw(cv, rrect(-60, -44, 60, 4, 14), (40, 80, 190), w=6), draw(cv, rrect(10, -8, 96, 10, 6), (24, 50, 130), w=5)), x=0, y=0, s=1.35, z=6)
    cp.x.k = [(a, b + 95) for a, b in p.x.k]; cp.y.k = [(a, b - 362) for a, b in p.y.k]
    env = []
    for i in range(22):
        a = .05 + i * .105
        x0 = -150 + a / 2.6 * 1230
        q = Prop(envelope, x=x0, y=0, s=.9, z=4); q.x.k = [(a, x0), (a + .8, x0 + 80 * math.sin(i * 2))]
        q.y.k = [(a, 890), (a + .8, 1620)]; q.rot.k = [(a, 0), (a + .8, 260 * (1 if i % 2 else -1))]; q.hidden = [(0, a), (a + .8, 99)]
        env.append(q)
    return Scene(2.6, bg=[(.8, town(False))], actors=hs + [p, cp] + env, fg=[Snow(120, seed=9, near=True)], vig=30,
                 cam=Cam((540, 1030, 1.0), (560, 1060, 1.07)),
                 items=[big("BUT WAIT!", 0, 340, 170, YELLOW, until=.95), big("1 FREE for EVERY HOUSE!", .95, 330, 120), cap("airmail: the pigeon.", 1.3, 465, 62, bg=WHITE)])


def scene6():
    g = StuckHuman(GERALD, x=400, y=2000, s=1.3, seed=1.0); g.stuck = .55; g.sexpr = "joy"; g.srot = -6
    g.at(0, pose="idle", expr="smile").at(.55, pose="panic", expr="shock").at(.95, pose="hold").at(1.3, pose="hips", talk=1)
    st = Prop(lambda cv, t: face(cv, 0, 0, 1.2, 0, "joy"), x=0, y=0, z=5)
    st.x.k = [(0, 1250), (.2, 1250), (.55, 420)]; st.y.k = [(0, 900), (.55, 1210)]; st.rot.k = [(0, 400), (.55, 0)]; st.hidden = [(.55, 99)]
    h = Prop(little_house(0, 0, (150, 220, 230), (90, 80, 190), -1), x=890, y=1560, s=1.25, z=0)
    return Scene(2.6, bg=[(.7, town(True))], actors=[h, g, st], fg=[Snow(120, seed=2, near=True)], vig=30,
                 cam=Cam((500, 1090, 1.0), (470, 1110, 1.1), shake=(.55, .85, 20)),
                 items=[big("*THE GLUE IS PERMANENT.", .7, 335, 118, YELLOW), BS(["I look 40 YEARS", "YOUNGER!"], 1.35, (590, 615), 54)])


def crowd():
    out = []
    sty = [dict(HANA), dict(GERALD), dict(KENJI, top=(60, 180, 110), top_sh=(40, 140, 80)), dict(KENJI, top=(80, 130, 240), top_sh=(60, 100, 200)), dict(HANA, top=(250, 200, 60), top_sh=(220, 160, 40))]
    xs = [(130, 1640, .74), (350, 1610, .7), (740, 1610, .7), (960, 1640, .74), (545, 1590, .68)]
    for i, (s, (x, y, k)) in enumerate(zip(sty, xs)):
        h = StuckHuman(s, x=x, y=y, s=k, seed=i * .7); h.sexpr = ("joy", "smug", "joy", "shout", "smile")[i]; h.srot = (-8, 6, -4, 9, 0)[i]
        h.at(0, pose=("wave", "cheer", "wave", "cheer", "cheer")[i]); h.z = 1
        h.y.k = [(j * .22, y - (34 if (i + j) % 2 else 0)) for j in range(16)]
        out.append(h)
    return out


def scene7():
    c = StuckCat(x=820, y=1860, s=.62, seed=1.0); c.z = 4
    p = StuckPigeon(x=190, y=1850, s=1.05, seed=1.5); p.z = 4
    m = Human(MOM, x=500, y=1890, s=.98, seed=2.2); m.z = 5
    m.at(0, pose="panic", expr="shock", talk=2.4)
    m.look.k = [(0, (-1, 0)), (.5, (1, 0)), (1.0, (-1, 0)), (1.5, (1, 0)), (2.0, (-1, 0))]
    return Scene(2.5, bg=[(.8, porch)], actors=crowd() + [c, p, m], vig=30, cam=Cam((540, 1200, 1.12), (540, 1150, 1.0)),
                 items=[big("\"HI, MOM!\" x 4,000", 0, 345, 128, YELLOW), cap("\"WHICH ONE IS MINE?!\"", .75, 485, 66, bg=WHITE)])


def scene8():
    m = Human(MOM, x=440, y=2080, s=1.5, seed=2.2); m.z = 5
    m.at(0, pose="hold", expr="sad", talk=1.0).at(1.15, pose="shrug", expr="angry", talk=1.1)
    hs = crowd()
    for h in hs:
        h.y.k = [(a, b - 60) for a, b in h.y.k]
    return Scene(2.7, bg=[(.7, wallroom((255, 150, 170), (255, 186, 196)))], actors=hs + [m], vig=40, cam=Cam((500, 1080, 1.0), (470, 1110, 1.12)),
                 items=[big("\"I have 4,000 sons.\"", 0, 345, 124), big("\"NONE has a JOB.\"", 1.15, 495, 130, YELLOW)])


def scene9():
    S = 1.0
    cd = Prop(card(S), x=475, y=1010, s=.98, z=2)
    cd.y.k = [(0, 300), (.3, 1015), (.42, 1000), (9, 1000)]; cd.rot.k = [(0, -18), (.42, -2), (S, -2), (S + .06, 5), (S + .3, 1), (9, 1)]
    k = Human(KENJI, x=470, y=2250, s=1.0, seed=.6); k.z = 3; k.look.k = [(0, (0, -1))]
    k.at(0, pose="beg", expr="worried").at(S, expr="joy", pose="cheer").at(1.95, expr="shock", pose="panic")
    return Scene(3.1, bg=[(.7, wallroom((90, 200, 150), (130, 224, 176)))], actors=[cd, k], vig=40,
                 cam=Cam((540, 960, 1.0), (560, 970, 1.06), shake=(S, S + .25, 16)),
                 items=[big("SO MOM FIXED THE CARD.", 0, 335, 112, until=S), big("HE'S BACK ON IT!", S, 335, 150, YELLOW), cap("(that's the PIGEON.)", 1.95, 500, 66, bg=WHITE)])


def scene10():
    return studio(3.2, [big("STILL CROPPED OUT?", 0, 350, 132), CS(["WHO NEEDS HIS FACE?", "tag them in the comments"], .5, 525, 60, bg=YELLOW)], 2.6)


scenes = [scene0(), scene1(),
          scene_pic(.95, "WEDDINGS!", (255, 222, 232), wedding, (150, -140), .74, "joy", ((255, 120, 160), (255, 160, 190)), .42),
          scene_pic(.95, "BABIES!", (255, 246, 200), baby, (0, -100), 1.08, "shout", ((90, 170, 255), (140, 200, 255)), .42),
          scene_pic(1.15, "THE CAT!", (206, 180, 255), catpic, (0, -95), 1.05, "smug", ((150, 90, 220), (176, 124, 240)), .42, "he did NOT agree."),
          scene5(), scene6(), scene7(), scene8(), scene9(), scene10()]


def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("joy_to_the_world", 0, st[2], style="jolly", bpm=186)
    m.cue("we_wish_you", st[2], st[5], style="triumph", bpm=196)
    m.cue("jingle_bells", st[5], st[6], style="jolly", bpm=204)
    m.cue("carol_of_the_bells", st[6], st[7], style="sneaky", bpm=176)
    m.cue("god_rest_ye", st[7], st[8], style="tension", bpm=176)
    m.cue("silent_night", st[8], st[8] + 1.15, style="musicbox", bpm=120, minor=True)
    m.cue("deck_the_halls", st[8] + 1.15, st[9], style="sneaky", bpm=176)
    m.cue("deck_the_halls", st[9], st[9] + 1.95, style="triumph", bpm=184)
    m.cue("deck_the_halls", st[9] + 1.95, st[10], style="musicbox", bpm=130, minor=True)
    m.cue("joy_to_the_world", st[10], end, style="jolly", bpm=186)
    m.sfx("slam", 1.35, .9); m.sfx("pop", .3, .6); m.sfx("pop", .7, .6)
    m.sfx("whoosh", st[1] + .05, .8); m.sfx("pop", st[1] + .7, 1.0); m.sting(st[1] + .75, "ding", .8)
    for i in (2, 3, 4):
        m.sfx("slam", st[i] + .42, 1.0); m.sfx("thud", st[i] + .42, .8)
    m.sting(st[4] + .6, "question", .5)
    for i in range(3):
        m.sfx("thud", st[5] + .95 + i * .28, .9); m.sfx("whoosh", st[5] + .2 + i * .6, .5)
    m.sfx("slam", st[6] + .55, 1.0); m.sting(st[6] + 1.4, "chime", .6)
    m.sfx("boom", st[7], .7)
    m.sting(st[8] + 1.15, "ding", .7)
    m.sfx("slam", st[9] + 1.0, 1.0); m.sting(st[9] + 1.95, "sad", .7)
    m.sting(st[10] + .5, "ding", .6); m.sfx("slam", st[10] + 2.6, .9)
    for t in st[1:]:
        m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep54", scenes, score, check="--check" in sys.argv)
