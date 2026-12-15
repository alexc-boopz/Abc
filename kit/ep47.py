import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music
from ep46 import chad, desk, office, ICE, NEAR_ICE, frost

# Part 47: the mall Santa. FORMAT: Kenji actually wins.
# Hook: Mom tells a mall Santa her wish; the Santa is Kenji: "SANTA IS HER SON."
# Pays off Part 46's vote (no votes, so Mochi picked: Kenji is fired by the snowman).
# Customers: Gerald, the pigeon, Mom ("my son needs a JOB"). The beard falls off. He HAS a job. He wins.
# Sets: candy-pink mall grotto (arches, shops, gold throne), the iced-over office. Loops on Mom back in line.

YELLOW = (255, 225, 40)
RED = (214, 40, 52)
GOLD = (255, 205, 70)
MINT = (120, 215, 190)


# ---------------------------------------------------------------- sets
def mall_far(cv, t):
    sky(cv, (255, 214, 208), (255, 236, 214), 0, 1400)
    for i, (x, c, s) in enumerate([(-190, (110, 170, 220), "SOCKS"), (290, (150, 120, 200), "MORE SOCKS"), (770, (90, 180, 150), "BREAD")]):
        draw(cv, rrect(x, 760, x + 420, 1420, 10), (255, 246, 226), w=7)
        draw(cv, rrect(x + 30, 900, x + 390, 1420, 6), shade(c, 1.45), w=6)
        draw(cv, rrect(x, 770, x + 420, 880, 10), c, w=7)
        text(cv, s, x + 210, 825, 62, WHITE)
        r = random.Random(i)
        for k in range(3):                                      # shoppers drifting past
            px = x + 60 + (r.uniform(0, 300) + t * (40 + 30 * k)) % 290
            cv.drawCircle(px, 1130, 34, fillp(shade(c, 0.75)))
            cv.drawPath(rrect(px - 46, 1165, px + 46, 1420, 36), fillp(shade(c, 0.75)))
    for x in (40, 540, 1040):                                  # big baubles on ribbons
        dx = 10 * math.sin(t * 1.4 + x)
        cv.drawPath(poly([(x, -100), (x + dx, 590)], close=False), strokep(GOLD, 6))
        draw(cv, ell(x + dx, 640, 52, 52), [RED, MINT, (90, 140, 230)][(x // 500) % 3], w=6)
        cv.drawCircle(x + dx - 16, 622, 12, fillp(WHITE, 190))


def grotto(cv, t):
    ground(cv, 1400, (250, 250, 255), (205, 200, 225))
    for k in range(-5, 14):
        cv.drawPath(poly([(k * 150 - 60, 1400), (k * 260 - 450, H + 200)], close=False), strokep((225, 215, 235), 5))
    string_lights(cv, t, [(-80, 150), (500, 220), (W + 80, 150)], sag=50, n_per=10, seed=1)
    # red carpet
    draw(cv, poly([(60, 1480), (1020, 1480), (1240, H + 200), (-160, H + 200)]), (205, 50, 66), w=8)
    # throne
    draw(cv, blob([(90, 1500), (80, 1050), (130, 880), (300, 800), (470, 880), (520, 1050), (510, 1500)]), GOLD, w=9)
    draw(cv, blob([(140, 1480), (130, 1070), (170, 930), (300, 870), (430, 930), (470, 1070), (460, 1480)]), (170, 30, 60), w=7)
    for x, y in ((90, 890), (510, 890)):
        draw(cv, ell(x, y, 40, 40), GOLD, w=7)
    # candy canes
    for x, sd in ((-30, 1), (1080, -1)):
        p = skia.Path(); p.moveTo(x, 1600); p.lineTo(x, 900); p.cubicTo(x, 760, x + sd * 150, 760, x + sd * 150, 890)
        cv.drawPath(p, strokep(INK, 66)); cv.drawPath(p, strokep(WHITE, 52))
        q = strokep(RED, 52, cap=False); q.setPathEffect(skia.DashPathEffect.Make([42, 42], 0))
        cv.drawPath(p, q)


BG = [(0.6, mall_far), (1.0, grotto)]


# ---------------------------------------------------------------- characters
class Santa(Human):
    """Kenji in a Santa suit. beard(t) = (dy, rot) offset of the fake beard; None hides it."""
    def __init__(self, *a, beard=lambda t: (0, 0), **k):
        st = dict(KENJI, top=RED, top_sh=(165, 25, 40), pants=(190, 35, 48), shoes=(40, 36, 44), sole=(20, 20, 24), hood=False)
        super().__init__(st, *a, **k)
        self.beard = beard

    def _head(self, cv, t, expr):
        super()._head(cv, t, expr)
        sw = 14 * math.sin(t * 3.4)
        draw(cv, blob([(-165, -130), (-90, -260), (40, -330), (190 + sw, -250), (235 + sw, -120), (170, -190), (165, -130)]), RED, w=7)
        draw(cv, ell(235 + sw, -110, 36, 36), WHITE, w=6)
        draw(cv, rrect(-180, -175, 180, -110, 32), WHITE, w=7)
        b = self.beard(t)
        if b is None:
            return
        dy, rot = b
        cv.save(); cv.translate(0, dy); cv.rotate(rot)
        draw_beard(cv, t, self.talking(t), mouth=dy < 12)
        cv.restore()


def draw_beard(cv, t, talk=False, mouth=True):
    j = 8 * abs(math.sin(t * 17)) if talk else 0
    draw(cv, blob([(-158, 10), (-95, 62), (0, 52), (95, 62), (158, 10), (150, 130), (90, 215 + j), (0, 260 + j), (-90, 215 + j), (-150, 130)]),
         (250, 250, 255), w=7)
    if mouth:
        draw(cv, ell(0, 98, 30, 12 + j * 1.6), (120, 30, 40), w=5)
    draw(cv, blob([(-92, 84), (-40, 48), (0, 62), (40, 48), (92, 84), (36, 92), (0, 78), (-36, 92)]), WHITE, w=6)
    for x in (-70, 70, 0):
        cv.drawPath(Human._arc(x, 175, 24, 9, up=False), strokep((205, 208, 225), 6))


class Elf(Cat):
    """Mochi with a green elf hat."""
    def draw(self, cv, t):
        super().draw(cv, t)
        bob = -8 * abs(math.sin((t + self.seed) * 10)) if self.walking(t) else 0
        cv.save()
        cv.translate(0, bob - 330 + 3 * math.sin((t + self.seed) * 2.2))
        cv.rotate(4 * wobble(t, self.seed) + (10 if self.expr(t)[0] == "smug" else 0))
        s = 10 * math.sin(t * 4)
        draw(cv, poly([(-118, -110), (118, -110), (70 + s, -330)]), (50, 160, 90), w=7)
        draw(cv, ell(70 + s, -335, 24, 24), GOLD, w=6)
        draw(cv, poly([(-140, -120), (-95, -78), (-50, -118), (0, -76), (50, -118), (95, -78), (140, -120), (110, -145), (-110, -145)]), RED, w=6)
        cv.restore()


# ---------------------------------------------------------------- props
def mop_box(cv, hr, hl, t):
    x, y = (hr[0] + hl[0]) / 2, min(hr[1], hl[1]) + 20
    cv.save(); cv.translate(x, y)
    draw(cv, rrect(60, -190, 78, -40, 6), (90, 190, 110), w=5)
    draw(cv, ell(69, -200, 46, 32), (80, 180, 100), w=6)
    draw(cv, rrect(-140, -60, 140, 100, 8), (206, 150, 92), w=8)
    cv.scale(-1, 1)                                       # he is flipped; keep the label readable
    text(cv, "MY STUFF", 0, 22, 56, INK)
    cv.restore()


def paycheck(cv, hr, hl, t):
    cv.save(); cv.translate(hr[0] + 5, hr[1] - 55); cv.rotate(8 * math.sin(t * 7))
    draw(cv, rrect(-135, -72, 135, 72, 8), (205, 245, 205), w=7)
    text(cv, "PAY: $200", 0, 0, 62, (30, 120, 60))
    cv.restore()


def confetti(cv, t, n=80):
    r = random.Random(5)
    for i in range(n):
        x = r.uniform(0, W) + 30 * math.sin(t * 3 + i)
        y = (r.uniform(-900, 900) + t * r.uniform(500, 800))
        cv.save(); cv.translate(x, y); cv.rotate(t * 300 + i * 40)
        cv.drawRect(skia.Rect(-11, -7, 11, 7), fillp([RED, GOLD, MINT, (90, 140, 230), WHITE][i % 5]))
        cv.restore()


def flashes(*ts):
    def f(cv, t):
        for t0 in ts:
            if t0 <= t < t0 + 0.22:
                cv.drawRect(skia.Rect(0, 0, W, H), fillp(WHITE, int(190 * (1 - (t - t0) / 0.22))))
    return f


def slipping(t0, t1, dy, rot):
    def f(t):
        k = smooth((t - t0) / (t1 - t0))
        return dy * k + 4 * math.sin(t * 20) * k, rot * k
    return f


# ---------------------------------------------------------------- scenes
CAM0 = (520, 1170, 1.10)


def santa_mom(slip):
    s = Santa(x=300, y=1730, s=0.82, seed=0.6, beard=slip)
    s.at(0.0, pose="panic", expr="shock")
    s.look.k = [(0.0, (0.9, 0.0))]
    m = Human(MOM, x=780, y=1760, s=0.76, seed=2.2, flip=True)
    s.pose, m.pose = Steps("panic"), Steps("cheer")      # frame 1 is already mid-pose
    return s, m


def scene0():
    s, m = santa_mom(lambda t: (22 + 8 * math.sin(t * 9), 9 * math.sin(t * 6 + 1)))
    m.at(0.0, pose="cheer", expr="smile", talk=2.4).at(1.1, pose="beg")
    return Scene(2.5, bg=BG, actors=[s, m], vig=60, cam=Cam(CAM0, (520, 1180, 1.2), shake=(0, .7, 6)),
                 items=[dict(XS("SANTA IS HER SON.", WHITE, 118, 0.0, (465, 430), ang=-3, wob=2, maxw=840), pop=False),
                        CS(["she has NO idea."], 0.9, 610, 60, bg=YELLOW)])


def scene1():
    c = Prop(chad(lambda t: 0.0, phone=True, mood="happy"), x=650, y=1640, s=0.95)
    d = Prop(desk, x=640, y=1790, s=0.95, z=2)
    k = Human(KENJI, x=330, y=1830, s=0.66, seed=1.0, flip=True)
    k.z = 3
    k.prop = Steps(mop_box)
    k.at(0.0, pose="hold", expr="sad").at(1.5, x=-160, move=1.1, walk=1.1)
    return Scene(2.5, bg=office, actors=[c, d, k], fg=[NEAR_ICE, frost], grade=ICE, vig=80,
                 cam=Cam((540, 1180, 1.04), (560, 1160, 1.12)),
                 items=[CS(["1 hour ago:"], 0.0, 300, 50, bg=WHITE),
                        XS("FIRED BY A SNOWMAN.", WHITE, 100, 0.15, (465, 440), ang=-3, wob=2, maxw=820)])


def scene2():
    s = Santa(x=300, y=1730, s=0.82, seed=1.4)
    s.at(0.0, pose="hips", expr="smug").at(1.25, pose="shrug", expr="neutral", talk=1.1)
    s.look.k = [(0.0, (0.9, 0.0))]
    g = Human(GERALD, x=1150, y=1760, s=0.78, seed=3.0, flip=True)
    g.at(0.0, x=780, move=0.3, walk=0.3, pose="cheer", expr="joy", talk=1.1).at(1.6, pose="idle", expr="sad")
    return Scene(2.7, bg=BG, actors=[s, g], fg=[flashes(2.45)], vig=60, cam=Cam((540, 1170, 1.06), (520, 1150, 1.14)),
                 items=[dict(BS(["Make me MAYOR", "again!"], 0.1, (580, 480), 62, tail="right"), until=1.25),
                        BS(["You got", "3 votes."], 1.25, (340, 480), 72, tail="left")])


def scene3():
    s = Santa(x=300, y=1730, s=0.82, seed=2.0)
    s.at(0.0, pose="think", expr="neutral").at(1.2, pose="facepalm", expr="worried")
    s.look.k = [(0.0, (0.9, 0.3))]
    st = Prop(lambda cv, t: (draw(cv, rrect(-150, -330, 150, 0, 10), (90, 180, 150), w=8),
                             draw(cv, rrect(-28, -330, 28, 0, 2), GOLD, w=6),
                             draw(cv, rrect(-160, -360, 160, -300, 8), (110, 205, 172), w=8)), x=770, y=1760)
    p = Pigeon(x=1200, y=900, s=1.25, flip=True, seed=1.5)
    p.flap = [(0.0, 0.45)]
    p.at(0.0, x=780, y=1405, move=0.45)
    return Scene(2.5, bg=BG, actors=[s, st, p], fg=[flashes(2.25)], vig=60, cam=Cam((540, 1170, 1.06), (560, 1180, 1.16)),
                 items=[BS(["coo."], 0.3, (590, 400), 84, tail="right"),
                        CS(["[wish: ALL the bread]"], 0.85, 640, 58, bg=YELLOW)])


def scene4():
    s = Santa(x=470, y=2180, s=1.5, seed=2.9, beard=slipping(0.35, 0.6, 40, -10))
    s.at(0.0, expr="smug").at(0.35, expr="shock", pose="panic")
    s.look.k = [(0.0, (0.0, 0.0)), (0.35, (0.9, 0.0))]
    return Scene(1.5, bg=BG, actors=[s], vig=90, cam=Cam((500, 1150, 1.0), (480, 1200, 1.16), shake=(0.35, 0.8, 14)),
                 items=[dict(CS(["next in line..."], 0.0, 400, 60, bg=WHITE), until=0.4),
                        XS("...MOM?!", YELLOW, 170, 0.4, (465, 430), ang=-4, wob=3, maxw=820)])


def scene5():
    m = Human(MOM, x=520, y=2130, s=1.35, seed=2.2)
    m.at(0.0, pose="beg", expr="sad", talk=3.0)
    m.look.k = [(0.0, (-0.6, -0.2))]
    return Scene(3.3, bg=BG, actors=[m], vig=110, grade=(255, 170, 110, 30), cam=Cam((520, 1130, 1.0), (520, 1180, 1.14)),
                 items=[dict(BS(["My son is 29."], 0.1, (440, 420), 66, tail="right"), until=1.4),
                        BS(["I just want him", "to have a JOB."], 1.4, (440, 440), 64, tail="right")])


def scene6():
    def beard(t):
        return None if t >= 0.75 else (30 + 12 * math.sin(t * 22), 10 * math.sin(t * 15))
    s = Santa(x=300, y=1730, s=0.82, seed=0.6, beard=beard)
    s.at(0.0, pose="hold", expr="sad").at(0.75, expr="shock", pose="panic").at(1.5, pose="present", expr="joy", talk=0.9)
    s.look.k = [(0.0, (0.9, 0.0))]
    b = Prop(lambda cv, t: draw_beard(cv, t, mouth=False) if t >= 0.75 else None, x=300, y=1275, s=0.82, z=2)
    b.y.k = [(0.0, 1275), (0.75, 1275), (1.15, 1640)]
    b.rot.k = [(0.0, 0), (0.75, 0), (1.15, 50)]
    b.x.k = [(0.0, 300), (0.75, 300), (1.15, 490)]
    m = Human(MOM, x=780, y=1760, s=0.76, seed=2.2, flip=True)
    m.at(0.0, pose="beg", expr="sad").at(0.85, pose="panic", expr="shock", talk=0.6)
    return Scene(2.7, bg=BG, actors=[s, m, b], vig=70, cam=Cam((520, 1170, 1.08), (500, 1180, 1.2), shake=(0.75, 1.2, 12)),
                 items=[dict(XS("*beard falls off*", WHITE, 84, 0.75, (465, 390), ang=-3, wob=2), until=1.5),
                        BS(["Mom. I HAVE", "a job!"], 1.5, (350, 460), 72, tail="left")])


def scene7():
    s = Santa(x=290, y=1730, s=0.82, seed=1.0, beard=lambda t: None)
    s.at(0.0, pose="cheer", expr="joy")
    s.prop = Steps(paycheck)
    m = Human(MOM, x=640, y=1765, s=0.74, seed=2.6, flip=True)
    m.at(0.0, pose="cheer", expr="joy", talk=2.0)
    for a in (s, m):
        a.y.k = [(i * 0.25, a.y.k[0][1] - (55 if i % 2 else 0)) for i in range(11)]
    e = Elf(x=910, y=1800, s=0.5, seed=4.0)
    e.z = 3
    e.at(0.0, expr="stare")
    return Scene(2.7, bg=BG, actors=[s, m, e], fg=[confetti, flashes(0.0)], vig=50,
                 cam=Cam((540, 1150, 1.04), (560, 1190, 1.14)),
                 items=[XS("KENJI WINS!", GOLD, 150, 0.0, (465, 370), ang=-3, wob=3, maxw=820),
                        CS(["the elf: still unpaid."], 1.1, 570, 56, bg=WHITE)])


def scene8():
    s, m = santa_mom(lambda t: (22 + 8 * math.sin(t * 9), 9 * math.sin(t * 6 + 1)))
    m.at(0.0, pose="point", expr="smile").at(1.7, pose="cheer", expr="smile", talk=2.8)
    return Scene(3.4, bg=BG, actors=[s, m], vig=60, cam=Cam((520, 1180, 1.2), CAM0),
                 items=[dict(BS(["Wish #2: he", "MOVES OUT."], 0.0, (520, 440), 66, tail="right"), until=1.6),
                        XS("YOUR WISH?", WHITE, 130, 1.6, (465, 380), ang=-3, wob=2, maxw=820),
                        CS(["comment it below.", "Santa reads them all."], 1.75, 575, 54, bg=YELLOW)])


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6(), scene7(), scene8()]


def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("we_wish_you", 0.0, st[1], style="jolly", bpm=176)
    m.cue("jingle_bells", st[1], st[2], style="musicbox", bpm=120, minor=True)
    m.cue("we_wish_you", st[2], st[4], style="jolly", bpm=176)
    m.cue("god_rest_ye", st[4], st[5], style="tension", bpm=180)
    m.cue("silent_night", st[5], st[6] + 0.75, style="musicbox", bpm=84)
    m.cue("joy_to_the_world", st[6] + 1.5, st[8], style="triumph", bpm=150)
    m.cue("we_wish_you", st[8], end, style="jolly", bpm=176)
    m.sfx("whoosh", 0.02, 0.4)
    m.sting(st[1] + 0.15, "ding", 0.6)
    m.sfx("thud", st[1] + 0.2, 0.8)
    m.sfx("pop", st[2] + 1.25, 0.9)
    m.sfx("pop", st[2] + 2.45, 0.7)
    m.sfx("whoosh", st[3], 0.8)
    m.sfx("pop", st[3] + 0.85, 0.8)
    m.sfx("slam", st[4] + 0.4, 0.9)
    m.sfx("scratch", st[6] + 0.75, 0.7)
    m.sfx("thud", st[6] + 1.15, 0.6)
    m.sting(st[7], "fanfare", 0.8)
    m.sfx("pop", st[7] + 1.1, 0.8)
    m.sting(st[8] + 1.6, "ding", 0.6)
    m.bed("crowd", 0.0, end, 0.15)
    for t in st[1:]:
        m.sfx("whoosh", t - 0.12, 0.3)
    m.save(path, fade=0.1)


if __name__ == "__main__":
    run("ep47", scenes, score, check="--check" in sys.argv)
