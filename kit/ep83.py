import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep72 import coo, lower, rec, studio
from ep80 import carl, purr
from ep82 import Chick, pizza, shades, loaf, peep

# Part 83: HIS KIDS FIRED HIM. FORMAT: Interview / documentary. Nobody voted on who keeps the chicks, so the chicks run
# job interviews for a new dad: Gerald, Carl, the pigeon's CV. At night both old dads turn up in the snow anyway.

TOMATO, CREAM, TEAL = (255, 104, 78), (255, 240, 214), (0, 150, 150)
NAVY, PAPER = (24, 34, 92), (255, 252, 240)
SN1, SN2, SNF = Snow(70, seed=183), Snow(110, seed=184, wind=-60), Snow(30, seed=185, near=True)
POSES["guard"] = ((215, -640), (235, -560)); POSES["knock"] = ((150, -560), (110, -400)); POSES["tray2"] = ((250, -520), (250, -520))
OFFICE = dict(KENJI, top=(250, 250, 255), top_sh=(214, 220, 240), hood=False, tie=(40, 120, 255))


def stamp(s, w=420, c=RED, size=120):
    def f(cv, t): draw(cv, rrect(-w / 2, -84, w / 2, 84, 18), PAPER, outline=None, w=0, a=225); cv.drawPath(rrect(-w / 2, -84, w / 2, 84, 18), strokep(c, 18)); text(cv, s, 0, 0, size, c)
    return f


def sheet(label="FIRED", c=RED, w=210, h=250):
    def f(cv, t):
        draw(cv, rrect(-w / 2, -h / 2, w / 2, h / 2, 8), PAPER, w=8); text(cv, label, 0, -h * .2, 76, c)
        for i in range(3): cv.drawPath(poly([(-w * .34, 18 + i * 32), (w * (.34 - .1 * i), 18 + i * 32)], close=False), strokep((170, 180, 200), 9))
    return f


def rain(n, seed, dur, z0=2):
    r = random.Random(seed); out = []
    for i in range(n):
        p = Prop(sheet(), x=r.uniform(20, 940), s=r.uniform(.6, 1.0), z=z0 if i % 3 else 7); y0 = r.uniform(-900, 1000); v = r.uniform(650, 950); x0 = p.x(0)
        p.y.k = [(0, y0), (dur, y0 + v * dur)]; p.x.k = [(j * .4, x0 + (70 if j % 2 else -70)) for j in range(int(dur / .4) + 2)]; p.rot.k = [(j * .4, r.uniform(-45, 45)) for j in range(int(dur / .4) + 2)]; out.append(p)
    return out


def office(cv, t):
    """Tomato boardroom, a tall window on a snowy navy city: frame 1 and the last shot."""
    sky(cv, TOMATO, (255, 150, 110), 0, 1700)
    for x in range(-60, 1200, 150): cv.drawRect(skia.Rect(x, 0, x + 70, 1700), fillp((255, 120, 92), 160))
    for x0 in (-40, 660):
        draw(cv, rrect(x0, 640, x0 + 380, 1480, 10), CREAM, w=11); cv.save(); cv.clipPath(rrect(x0 + 30, 670, x0 + 350, 1450, 4), doAntiAlias=True)
        sky(cv, NAVY, (110, 90, 200), 670, 1450); skyline(cv, t, base=1450, seed=3 + x0, col=(50, 50, 120)); SN1(cv, t); cv.restore()
        cv.drawRect(skia.Rect(x0 + 180, 670, x0 + 198, 1450), fillp(CREAM))
    string_lights(cv, t, [(-60, 600), (260, 625), (560, 605), (900, 625), (1150, 600)], sag=46, n_per=5)
    ground(cv, 1640, (120, 40, 90), (90, 30, 80))


def desk(y=1770, label="DAD DEPT."):
    def f(cv, t):
        draw(cv, rrect(-250, y, 1300, y + 64, 10), (60, 210, 200), w=12); cv.drawRect(skia.Rect(-250, y + 70, 1300, 2600), fillp(TEAL))
        draw(cv, rrect(270, y + 110, 690, y + 220, 12), YELLOW, w=10); text(cv, label, 480, y + 165, 84, INK)
    return Prop(f, x=0, y=0, z=4)


def jig(q, a, f=.2, n=24, p=0): q.rot.k = [(i * f, a if (i + p) % 2 else -a) for i in range(n)]; return q
def show(p, a=-9, b=99): p.hidden = [(-99, a), (b, 999)]; return p


D = [2.6, 3.0, 2.9, 3.0, 3.2, 3.0, 2.6, 4.2]


def s0():
    """Fired by toddlers, mid paper storm."""
    k = Human(OFFICE, 478, 2080, 1.3, seed=.4); k.z = 3; k.at(-1, pose="panic", expr="shock", talk=9); k.look.k = [(0, (-.7, .5)), (1.2, (.8, .4)), (9, (.8, .4))]; jig(k, 4)
    sl = Prop(sheet("FIRED", w=250, h=270), x=690, y=1270, s=1.0, z=5); sl.rot.k = [(0, 16), (.5, 4), (1.0, 18), (9, 10)]; sl.y.k = [(0, 1270), (1.3, 1330), (9, 1360)]
    ch = [Chick(130, 1775, 1.0, 0, z=6), Chick(825, 1775, 1.0, 1, z=6), Chick(478, 1775, .8, 2, z=6)]
    for i, q in enumerate(ch): q.expr.set(-9, "angry"); jig(q, 9, .22, p=i)
    return Scene(D[0], bg=[(.9, office)], actors=[k, desk(), sl] + rain(13, 5, D[0]) + ch, vig=0, cam=Cam((480, 1240, 1.12), (480, 1200, 1.0), shake=(0, .5, 14)),
                 items=[dict(big("HIS KIDS FIRED HIM.", 0, 345, 205), pop=False), dict(cap("(they are 3 weeks old.)", 0, 490, 66, bg=WHITE), pop=False)])


def s1():
    """Two talking heads: the ex-dad, and the boss."""
    T = 1.45
    k = Human(KENJI, 560, 2150, 1.45, seed=.4); k.z = 3; show(k, -9, T); k.at(-1, pose="present", expr="sad", talk=1.2); k.look.k = [(0, (-.5, 0)), (9, (-.5, 0))]
    p = Prop(pizza, x=880, y=1180, s=.6, z=4); show(p, -9, T); jig(p, 8)
    def pine(cv, t):
        for x, y in ((-70, -20), (60, 0), (0, 110)): draw(cv, poly([(x - 44, y - 26), (x + 44, y - 26), (x + 20, y + 34), (x - 20, y + 34)]), (255, 244, 90), w=8)
    pi = Prop(pine, x=880, y=1180, s=.6, z=4.1); show(pi, -9, T); jig(pi, 8)
    c = Chick(470, 1810, 3.1, 1, z=3); show(c, T); c.expr.set(-9, "angry"); c.talks = [(T + .1, T + 1.1)]; jig(c, 2, .2)
    a, b = studio((90, 190, 40), (200, 240, 90), False), studio((250, 40, 130), (255, 140, 180), False)
    l1, l2 = Prop(lower("KENJI", "ex-dad", .1), 0, 195, z=8), Prop(lower("THE BOSS", "age: 3 weeks", T), 0, 225, z=8); show(l1, -9, T); show(l2, T)
    return Scene(D[1], bg=[(.6, lambda cv, t: (a if t < T else b)(cv, t))], actors=[k, p, pi, c, l1, l2, Prop(rec, 0, 0, z=7)], vig=0, cam=Cam((475, 1210, 1.0), (475, 1210, 1.05), shake=(T, T + .3, 14)),
                 items=[big('"I MADE THEM PIZZA!"', 0, 400, 205, until=T), big('"WITH PINEAPPLE."', T, 400, 215, YELLOW)])


def s2():
    """Candidate 1: Gerald."""
    T = 1.4
    g = Human(GERALD, 480, 2060, 1.25, seed=.4); g.z = 3; g.at(-1, pose="idle", expr="smile").at(T - .1, pose="shrug", expr="worried", talk=.8); g.look.k = [(0, (0, .5)), (T, (0, .5)), (T + .2, (.8, -.4)), (9, (.8, -.4))]
    def plaster(cv, t):
        cv.save(); cv.translate(g.x(t), g.y(t)); cv.rotate(g.rot(t)); cv.scale(1.25, 1.25)
        for x, y, a in ((86, -735, 32), (-70, -765, -24)):
            cv.save(); cv.translate(x, y); cv.rotate(a); draw(cv, rrect(-66, -22, 66, 22, 20), (255, 196, 140), w=7); cv.drawPath(rrect(-20, -16, 20, 16, 5), fillp((255, 226, 190))); cv.restore()
        cv.restore()
    q = [Chick(150, 1770, .95, 0, z=6, loud=False), Chick(810, 1770, .95, 2, z=6, loud=False)]
    for i, c in enumerate(q): c.talks = [(0, .9)]; jig(c, 7, .3, p=i)
    def flash(cv, t):
        if t < T + .75: return
        u = (t - T - .75) % .9 / .9; cv.save(); cv.translate(165, 1070); cv.scale(.95, .95); draw(cv, rrect(-165, -160, 165, 170, 20), WHITE, w=12); cv.clipPath(rrect(-155, -150, 155, 160, 14), doAntiAlias=True); sky(cv, (90, 190, 255), (200, 240, 255), -150, 160)
        for d in (-60, 20): cv.drawPath(poly([(d, 160), (d + 30, -130)], close=False), strokep((150, 90, 50), 14))
        for i in range(5): cv.drawPath(poly([(-52 + i * 6, 120 - i * 56), (28 + i * 6, 120 - i * 56)], close=False), strokep((150, 90, 50), 12))
        cv.save(); cv.translate(80, -190 + 420 * u); cv.rotate(400 * u); cv.scale(.24, .24); fl.draw(cv, t); cv.restore(); cv.restore()
    fl = Human(GERALD, 0, 0, 1, seed=1); fl.at(-1, pose="panic", expr="shock")
    return Scene(D[2], bg=[(.6, rays((110, 60, 220), (146, 96, 250)))], actors=[g, Prop(plaster, 0, 0, z=3.1), desk(1770, "NEXT!"), Prop(flash, 0, 0, z=5)] + q, vig=0, cam=Cam((475, 1210, 1.0), (475, 1200, 1.06)),
                 items=[big('"CAN YOU FLY?"', 0, 385, 220, until=T), big('"...ONCE."', T, 385, 250, YELLOW), cap("(it was a ladder.)", T + .75, 560, 64, bg=WHITE)])


def s3():
    """Candidate 2: Carl the cactus."""
    T = 1.5
    q = Prop(carl(False, True), x=600, y=1960, s=1.12, z=3)
    c = Chick(170, 1960, 1.15, 0, z=4, loud=False); c.x.k = [(0, 110), (.7, 110), (T, 345), (T + .25, 345), (T + .6, 190), (9, 190)]; c.walks = [(.7, T)]; c.talks = [(T, 9)]; c.y.k = [(0, 1960), (T + .25, 1960), (T + .42, 1760), (T + .6, 1960), (9, 1960)]; jig(c, 7, .16)
    r = random.Random(4); N = [(r.uniform(0, 6.28), r.uniform(40, 100)) for _ in range(34)]
    def prick(cv, t):
        if t < T + .2: return
        cv.save(); cv.translate(c.x(t), c.y(t)); cv.rotate(c.rot(t)); cv.scale(1.15, 1.15)
        for a, d in N:
            if -2.6 < a - 6.28 < -.5 and d < 80: continue
            x, y = d * math.cos(a), -110 + d * math.sin(a); X, Y = x + 50 * math.cos(a), y + 50 * math.sin(a); cv.drawPath(poly([(x, y), (X, Y)], close=False), strokep(INK, 11)); cv.drawPath(poly([(x, y), (X, Y)], close=False), strokep((180, 255, 120), 5))
        cv.restore()
    a, b = rays((255, 190, 20), (255, 216, 90)), rays((240, 50, 60), (255, 96, 90))
    return Scene(D[3], bg=[(.6, lambda cv, t: (a if t < T + .2 else b)(cv, t))], actors=[q, c, Prop(prick, 0, 0, z=4.1), pow_(T + .2, 345, 1800, 1.3), Prop(lower("CARL", "cactus. good listener.", .1), 0, 0, z=8)], vig=0, cam=Cam((475, 1230, 1.0), (475, 1240, 1.07), shake=(T + .2, T + .6, 22)),
                 items=[big("CARL NEVER YELLS.", 0, 385, 215, until=T + .2), big("BAD HUGS.", T + .2, 385, 250, YELLOW), cap('"next."', T + .9, 555, 68, bg=WHITE)])


def s4():
    """Candidate 3: the pigeon's CV."""
    T = 2.1
    def cv_(cv, t):
        draw(cv, rrect(-340, -440, 340, 440, 14), PAPER, w=13); draw(cv, rrect(-300, -400, -90, -170, 10), (120, 210, 255), w=9); cv.save(); cv.clipPath(rrect(-300, -400, -90, -170, 10), doAntiAlias=True); pg.render(cv, t); cv.restore()
        text(cv, "PIGEON", -60, -350, 104, INK, align="l"); text(cv, "dad since: lunch", -60, -260, 48, (110, 110, 130), align="l")
        for i, (l, v) in enumerate((("SKILLS:", "coo"), ("HOBBY:", "bread"), ("LAST JOB:", "bread"), ("GAP:", "3 weeks (bread)"))):
            if t > .25 + i * .33: text(cv, l, -300, -112 + i * 95, 70, RED, align="l"); text(cv, v, -300 + (208, 200, 272, 146)[i], -112 + i * 95, 70, INK, align="l")
    pg = Pigeon(-215, -165, .62, seed=.4)
    sh = Prop(cv_, x=450, y=1195, s=.98, z=3); sh.y.k = [(0, 1700), (.22, 1195), (9, 1195)]; sh.rot.k = [(0, -14), (.22, -3), (T, -3), (T + .08, 3), (9, 1)]
    st = show(Prop(stamp("NO.", 420, RED, 170), x=400, y=1545, s=1.15, z=5), T); st.s.k = [(T, 3.4), (T + .12, 1.2), (9, 1.2)]; st.rot.k = [(0, -9)]
    p = Pigeon(850, 1990, 1.2, flip=True, seed=.4); p.z = 6; p.expr.set(T + .1, "angry"); p.flap = [(T + .1, T + .9)]; p.rot.k = [(0, 0), (T, 0), (T + .2, 12), (T + .5, 0), (9, 0)]
    q = Chick(130, 1960, .95, 1, z=6, loud=False); q.talks = [(T, 9)]; q.expr.set(-9, "angry")
    return Scene(D[4], bg=[(.6, rays((20, 80, 230), (60, 124, 255)))], actors=[sh, st, p, shades(p), q], vig=0, cam=Cam((475, 1210, 1.0), (475, 1200, 1.05), shake=(T + .1, T + .5, 30)),
                 items=[big("REAL DAD'S CV:", 0, 385, 220)])


def night(cv, t):
    """Blue snowy night behind a giant window frame, seen from inside the dark nursery."""
    sky(cv, (10, 60, 110), (40, 150, 170), 500, 1700); moon(cv, 800, 780, 80); SN2(cv, t)


def sill(cv, t):
    p = skia.Path(); p.addRect(skia.Rect(-400, -400, 1500, 2500)); p.addRRect(skia.RRect.MakeRectXY(skia.Rect(40, 640, 920, 1590), 40, 40)); p.setFillType(skia.PathFillType.kEvenOdd)
    cv.drawPath(p, fillp((74, 34, 96))); cv.drawPath(rrect(40, 640, 920, 1590, 40), strokep(INK, 46)); cv.drawPath(rrect(40, 640, 920, 1590, 40), strokep((255, 190, 120), 26))
    draw(cv, rrect(-20, 1580, 980, 1650, 14), (255, 190, 120), w=11); cv.drawPath(blob([(60, 1584), (300, 1548), (600, 1560), (900, 1584)]), fillp(WHITE))
    string_lights(cv, t, [(40, 640), (480, 660), (920, 640)], sag=60, n_per=8)


def s5():
    """That night: both fired dads are out in the snow anyway."""
    T = 1.4
    k = Human(KENJI, 290, 1960, 1.05, seed=.4); k.z = 1; k.x.k = [(0, -260), (.2, -260), (.75, 290), (9, 290)]; k.walks = [(.2, .75)]; k.at(-1, pose="tray2", expr="worried").at(T, expr="joy"); k.look.k = [(0, (.4, .6)), (9, (.4, .6))]; jig(k, 1.6, .07, 50)
    pz = Prop(pizza, x=560, y=1310, s=.62, z=1.2); pz.x.k = [(0, -10), (.2, -10), (.75, 540), (9, 540)]
    p = Pigeon(760, 1600, 1.3, flip=True, seed=.4); p.z = 1.1; p.x.k = [(0, 1250), (.7, 1250), (1.2, 770), (9, 770)]; p.walks = [(.7, 1.2)]
    lf = Prop(loaf, x=690, y=1130, s=.72, z=1.3); lf.hidden = [(-9, 1.2)]; jig(lf, 4)
    caps = Prop(lambda cv, t: [draw(cv, blob([(x - w, y), (x - w * .6, y - 46), (x + w * .5, y - 50), (x + w, y), (x, y + 16)]), WHITE, w=8) for x, y, w in ((k.x(t), 1110, 130), (p.x(t) - 88, 1185, 62))], 0, 0, z=1.4)
    ch = [Chick(180 + 290 * i, 2020, 1.0, i, z=6, loud=False) for i in range(3)]
    for i, q in enumerate(ch): q.y.k = [(0, 2400), (T, 2400), (T + .25 + i * .08, 1790), (9, 1790)]; q.talks = [(T + .8, 9)]; jig(q, 6, .3, p=i)
    return Scene(D[5], bg=[(.6, night)], actors=[k, pz, p, lf, caps, Prop(sill, 0, 0, z=3)] + ch, vig=0, cam=Cam((475, 1180, 1.0), (475, 1160, 1.09)),
                 items=[big("THAT NIGHT...", 0, 385, 210, until=T), big("THEY CAME ANYWAY.", T, 385, 220, YELLOW), cap("(-12 degrees. no pineapple.)", T + .6, 540, 60, bg=WHITE)])


def s6():
    """Hired! Read the fine print."""
    T = 1.35
    k = Human(KENJI, 235, 2030, 1.1, seed=.4); k.z = 3; k.at(-1, pose="cheer", expr="joy", talk=1.2).at(T, pose="think", expr="worried"); k.y.k = [(i * .16, 2030 - (60 if i % 2 else 0)) for i in range(9)] + [(9, 2030)]
    p = Pigeon(760, 1960, 1.6, flip=True, seed=.4); p.z = 3; p.flap = [(0, T)]; p.y.k = [(i * .16, 1960 - (0 if i % 2 else 70)) for i in range(9)] + [(9, 1960)]
    ch = [Chick(330 + 150 * i, 2060, .7, i, z=6) for i in range(3)]
    def con(cv, t):
        draw(cv, rrect(-300, -190, 300, 190, 14), PAPER, w=13); text(cv, "CONTRACT", 0, -120, 92, INK); text(cv, "PAY: 1 WORM", 0, -6, 112, RED); text(cv, "(you share it)", 0, 112, 66, INK)
    c = show(Prop(con, x=480, y=1010, s=1.1, z=7), T); c.s.k = [(T, .3), (T + .2, 1.15), (9, 1.15)]; jig(c, 2, .3)
    r = random.Random(9); F = [(r.uniform(-20, 980), r.uniform(-900, 1500), r.uniform(0, 6), r.choice((RED, YELLOW, (60, 220, 160), WHITE))) for _ in range(60)]
    def conf(cv, t):
        for x, y, a, col in F: cv.save(); cv.translate(x + 30 * math.sin(t * 4 + a), y + 700 * t); cv.rotate(a * 60 + t * 300); cv.drawRect(skia.Rect(-20, -11, 20, 11), fillp(col)); cv.restore()
    return Scene(D[6], bg=[(.6, rays((255, 130, 20), (255, 164, 60)))], actors=[Prop(conf, 0, 0, z=2), k, p, c, pow_(T, 480, 1010, 2.2)] + ch, vig=0, cam=Cam((475, 1230, 1.07), (475, 1210, 1.0), shake=(T, T + .3, 12)),
                 items=[big("BOTH HIRED!", 0, 385, 250, YELLOW)])


def s7():
    """Loop: first day, late, fired."""
    T = 1.25
    k = Human(OFFICE, 285, 2060, 1.12, seed=.4); k.z = 3; k.at(-1, pose="wave", expr="joy").at(T, pose="panic", expr="shock", talk=4); k.x.k = [(0, -200), (.4, 215), (9, 215)]; k.walks = [(0, .4)]
    p = Pigeon(745, 1800, 1.5, flip=True, seed=.4); p.z = 3; p.x.k = [(0, 1250), (.45, 800), (9, 800)]; p.walks = [(0, .45)]; p.flap = [(T, 9)]; p.expr.set(T, "angry")
    ch = [Chick(130, 1775, 1.0, 0, z=6, loud=False), Chick(825, 1775, 1.0, 1, z=6, loud=False), Chick(478, 1775, .8, 2, z=6, loud=False)]
    for i, q in enumerate(ch): q.expr.set(-9, "angry"); q.talks = [(T, 9)]; jig(q, 8, .25, p=i)
    rr = rain(15, 6, D[7] - T); 
    for q in rr: q.hidden = [(-9, T)]; q.y.k = [(T + a, b - 900) for a, b in q.y.k] + []; q.y.k[-1] = (D[7], q.y.k[-1][1] + 900)
    m = Cat(530, 1330, .5, acc=("tie", "glasses"), seed=1.0); m.z = 1; m.at(-1, expr="smug")
    sh = Prop(lambda cv, t: draw(cv, rrect(300, 1325, 660, 1362, 8), CREAM, w=10), 0, 0, z=.9)
    return Scene(D[7], bg=[(.9, office)], actors=[k, p, desk(), sh, m] + rr + ch, vig=0, cam=Cam((480, 1200, 1.0), (480, 1240, 1.1), shake=(T, T + .4, 14)),
                 items=[big("DAY 1: 2 MINUTES LATE.", 0, 345, 190, until=T), big("FIRED. AGAIN.", T, 345, 230, YELLOW), CS(["WHAT WOULD GET", "YOUR DAD FIRED?"], T + .6, 560, 70, bg=YELLOW)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("jingle_bells", 0, s[1], style="triumph", bpm=222)
    m.cue("silent_night", s[1], s[1] + 1.4, style="musicbox", bpm=150, minor=True)
    m.cue("deck_the_halls", s[1] + 1.45, s[2], style="sneaky", bpm=190, minor=True)
    m.cue("we_wish_you", s[2], s[3], style="sneaky", bpm=196)
    m.cue("joy_to_the_world", s[3], s[3] + 1.65, style="musicbox", bpm=170)
    m.cue("carol_of_the_bells", s[3] + 1.7, s[4], style="tension", bpm=224)
    m.cue("god_rest_ye", s[4], s[5], style="sneaky", bpm=186)
    m.cue("silent_night", s[5], s[6], style="musicbox", bpm=112)
    m.cue("joy_to_the_world", s[6], s[6] + 1.35, style="triumph", bpm=212)
    m.cue("we_wish_you", s[6] + 1.35, s[7], style="sneaky", bpm=180, minor=True)
    m.cue("jingle_bells", s[7], end, style="triumph", bpm=222)
    m.sfx("slam", .02, .7); peep(m, 0, 13)
    m.sting(s[1] + .5, "sad", .35); m.sfx("slam", s[1] + 1.45, .7); peep(m, s[1] + 1.55, 6, .35)
    peep(m, s[2] + .05, 4); m.sting(s[2] + 1.4, "question", .5); m.sfx("whoosh", s[2] + 2.2, .5); m.sfx("thud", s[2] + 2.75, .8)
    peep(m, s[3] + .8, 4, .2); m.sfx("pop", s[3] + 1.7, 1.0); peep(m, s[3] + 1.72, 8, .4)
    for i in range(4): m.sfx("pop", s[4] + .25 + i * .33, .5)
    m.sfx("boom", s[4] + 2.18, 1.1); coo(m, s[4] + 2.4, .6, 380); peep(m, s[4] + 2.3, 4, .2)
    m.sfx("wind", s[5], .7); m.sfx("wind", s[5] + 1.0, .5); coo(m, s[5] + 1.0, .3); peep(m, s[5] + 2.1, 5, .25); m.sting(s[5] + 1.45, "chime", .5)
    m.sting(s[6], "fanfare", .5); peep(m, s[6] + .1, 6); coo(m, s[6] + .5, .4); m.sfx("slam", s[6] + 1.4, .7); m.sting(s[6] + 1.7, "sad", .5)
    m.sfx("slam", s[7] + 1.25, .9); peep(m, s[7] + 1.3, 14, .3); coo(m, s[7] + 1.6, .5); m.sting(s[7] + 1.85, "ding", .5)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep83", scenes, score, check="--check" in sys.argv)
