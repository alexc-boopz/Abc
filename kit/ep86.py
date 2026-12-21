import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep72 import coo
from ep85 import beard, tick

# Part 86: THE GRANDPA GAMES. FORMAT: Kenji actually wins. Kenji (29) sneaks into the Christmas Grandpa Games with a
# cotton beard. Getting up without a groan scores 0, but he really can't find the glasses on his own head and he really
# signs his texts. The pigeon steals the beard, he is exposed, and Doctor Mom's x-ray proves he is legally 87.
# He wins the gold candy fair and square, bows, and his back locks.

KNIT = dict(KENJI, top=(70, 170, 100), top_sh=(46, 130, 76), hood=False, pants=(120, 90, 70), shoes=(200, 150, 110), sole=(120, 80, 60))
DOC = dict(MOM, top=(245, 250, 255), top_sh=(205, 220, 235))
SN, SNF = Snow(70, seed=486, wind=-1.2), Snow(22, seed=487, near=True, wind=-1.5)
POSES["walker"] = ((150, -330), (150, -330)); POSES["sitarm"] = ((190, -250), (190, -250)); POSES["search"] = ((230, -330), (200, -640)); POSES["poke"] = ((60, -390), (110, -350))
D = [2.8, 3.7, 3.2, 3.9, 2.9, 3.7, 3.9]


class Gramps(Human):
    """Kenji in a green cardigan with a stick-on beard (falls off at `off`) and glasses on his forehead (`specs`)."""
    off = 99; specs = True; medal = 99
    def _head(self, cv, t, expr):
        super()._head(cv, t, expr)
        if t < self.off: cv.save(); cv.translate(0, 34); beard(cv, .86); cv.restore()
        if self.specs:
            for d in (-1, 1): draw(cv, ell(d * 62, -118, 50, 44), (190, 235, 255), w=0, a=170); cv.drawPath(ell(d * 62, -118, 50, 44), strokep((230, 60, 90), 13))
            cv.drawPath(poly([(-14, -118), (14, -118)], close=False), strokep((230, 60, 90), 12))
    def draw(self, cv, t):
        super().draw(cv, t)
        if t >= self.medal:
            a = 10 * math.sin(t * 7)
            cv.save(); cv.translate(0, -400); cv.rotate(a)
            cv.drawPath(poly([(-70, -20), (0, 120), (70, -20)], close=False), strokep(RED, 22)); cv.translate(0, 150)
            for d in (-1, 1): draw(cv, poly([(d * 60, 0), (d * 130, -44), (d * 130, 44)]), (255, 240, 170), w=7)
            draw(cv, ell(0, 0, 72, 72), (255, 180, 30), w=9); cv.drawPath(ell(-22, -24, 18, 14), fillp(WHITE, 200)); cv.restore()


def walker(cv, hr, hl, t):
    """Walking frame with tennis balls, held in both hands."""
    for d in (-1, 1):
        cv.drawPath(poly([(d * 150, -330), (d * 185, -20)], close=False), strokep(INK, 30)); cv.drawPath(poly([(d * 150, -330), (d * 185, -20)], close=False), strokep((190, 205, 225), 16))
        draw(cv, ell(d * 187, -14, 34, 34), (205, 240, 60), w=8)
    for y in (-330, -190):
        w = 150 if y == -330 else 166
        cv.drawPath(poly([(-w, y), (w, y)], close=False), strokep(INK, 30)); cv.drawPath(poly([(-w, y), (w, y)], close=False), strokep((190, 205, 225), 16))
    draw(cv, ell(0, -190, 34, 34), YELLOW, w=7); 
    for d in (-1, 1): draw(cv, ell(d * 150, -330, 30, 30), (255, 222, 196), w=6)


def stadium(speed=0):
    cols = [(255, 90, 120), (255, 210, 60), (70, 200, 220), (250, 250, 255), (160, 110, 240), (255, 150, 60)]
    def f(cv, t):
        sky(cv, (255, 170, 90), (255, 225, 150), 0, 900)
        draw(cv, poly([(-300, 760), (1400, 760), (1400, 1500), (-300, 1500)]), (92, 60, 160), w=10)
        r = random.Random(4); off = (t * speed) % 130
        for j in range(5):
            y = 850 + j * 122
            cv.drawRect(skia.Rect(-300, y + 34, 1400, y + 60), fillp((66, 40, 125)))
            for i in range(15):
                c = r.choice(cols); ph = r.random() * 6; x = -260 + i * 130 + (j % 2) * 60 - off * .5
                yy = y - 22 * abs(math.sin(t * 7 + ph))
                draw(cv, rrect(x - 40, yy + 26, x + 40, yy + 90, 24), c, w=5); draw(cv, ell(x, yy, 34, 36), (255, 222, 196), w=5)
                draw(cv, ell(x, yy + 24, 26, 18), WHITE, w=0); cv.drawCircle(x - 11, yy - 6, 5, fillp(INK)); cv.drawCircle(x + 11, yy - 6, 5, fillp(INK))
        string_lights(cv, t, [(-80, 740), (270, 800), (640, 740), (1180, 800)], sag=30)
        cv.drawRect(skia.Rect(-300, 1480, 1400, 2500), fillp((232, 84, 60)))
        cv.drawRect(skia.Rect(-300, 1465, 1400, 1500), fillp(WHITE))
        for i, y in enumerate((1600, 1760, 1960)): cv.drawRect(skia.Rect(-300, y, 1400, y + 12), fillp((255, 235, 225)))
        for i in range(9):
            x = (i * 260 - t * speed) % 2340 - 400; cv.drawRect(skia.Rect(x, 1850, x + 110, 1864), fillp((255, 190, 170)))
        SN(cv, t)
    return f


def score_cat(x, y, s, val, t0, flip=False):
    """Judge Mochi with a tie and a score card that pops up at t0."""
    c = Cat(x, y, s, flip=flip, hat="santa", acc=("tie",), seed=1.0); c.z = 6; c.at(-1, expr="stare")
    def card(cv, t):
        if t < t0: return
        k = ease_out_back(min(1, (t - t0) / .22)); cv.save(); cv.scale(k, k); cv.rotate(4 * math.sin(t * 9))
        draw(cv, rrect(-16, 60, 16, 240, 8), (190, 130, 80), w=7); draw(cv, rrect(-140, -120, 140, 100, 24), WHITE, w=11)
        text(cv, val, 0, -8, 190, RED if val == "0" else (30, 160, 80)); cv.restore()
    return [c, Prop(card, x - 175 if x > 500 else x + 175, y - 430 * s, .85, z=7)]


def s0():
    k = Gramps(KNIT, 330, 2030, 1.12, seed=.5); k.z = 5; k.at(-1, pose="walker", expr="shout", talk=9, walk=99); k.prop.set(-1, walker); k.rot.k = [(0, 9), (1.4, 5), (9, 10)]
    k.x.k = [(0, 270), (2.8, 390)]; k.look.k = [(0, (.7, 0))]
    g = Human(GERALD, 800, 1900, .88, seed=.1); g.z = 4; g.at(-1, pose="walker", expr="intense", walk=99).at(1.45, expr="shock"); g.prop.set(-1, walker); g.rot.k = [(0, 9), (9, 5)]; g.look.k = [(0, (.6, 0)), (1.4, (.6, 0)), (1.7, (-.9, 0))]
    g.x.k = [(0, 800), (2.8, 730)]
    return Scene(D[0], bg=[(.9, stadium(700))], actors=[g, k], fg=[SNF], vig=0, cam=Cam((480, 1230, 1.08), (470, 1240, 1.0), shake=(0, D[0], 6)),
                 items=[dict(big("THE GRANDPA GAMES!", 0, 345, 210), pop=False), dict(cap("(he is 29.)", 0, 510, 76), pop=False)])


def chair(col):
    def back(cv, t): draw(cv, rrect(-230, -620, 230, -60, 90), col, w=11)
    def front(cv, t):
        draw(cv, rrect(-200, -270, 200, -30, 40), shade(col, 1.12), w=10)
        for d in (-1, 1): draw(cv, rrect(d * 235 - 60, -380, d * 235 + 60, -10, 50), shade(col, .85), w=10)
    return back, front


def s1():
    """Event 1: get out of the chair. No groan, no points."""
    T = 1.85
    def gym(cv, t):
        sky(cv, (40, 190, 190), (110, 225, 210), 0, 1560)
        for x in range(-100, 1300, 200): cv.drawRect(skia.Rect(x, 0, x + 90, 1560), fillp((70, 205, 200)))
        string_lights(cv, t, [(-40, 720), (520, 790), (1120, 720)], sag=50)
        ground(cv, 1560, (255, 170, 70), (235, 130, 50))
    bk, fr = chair((225, 70, 100))
    b, f = Prop(bk, 440, 2010, 1.08, z=1), Prop(fr, 440, 2010, 1.08, z=4)
    k = Gramps(KNIT, 440, 2090, 1.0, seed=.5); k.z = 3; k.at(-1, pose="sitarm", expr="smug").at(.55, pose="cheer", expr="joy", talk=.6).at(1.15, expr="worried"); k.y.k = [(0, 2110), (.5, 2110), (.62, 1800), (.85, 1960), (9, 1960)]; k.hidden = [(T, 99)]
    g = Human(GERALD, 440, 2110, 1.0, seed=.1); g.z = 3; g.hidden = [(-9, T)]; g.at(T, pose="sitarm", expr="intense", talk=1.3).at(T + 1.35, pose="cheer", expr="joy"); g.y.k = [(T, 2110), (T + 1.2, 2020), (T + 1.4, 1950), (9, 1950)]
    g.x.k = [(0, 440), (T, 440)] + [(T + .06 * i, 440 + (12 if i % 2 else -12)) for i in range(1, 21)] + [(T + 1.3, 440), (9, 440)]
    zero = score_cat(800, 2010, .7, "0", .95); zero[1].hidden = [(T, 99)]
    ten = score_cat(800, 2010, .7, "10", T + 1.25)[1]
    return Scene(D[1], bg=[(.85, gym)], actors=[b, k, g, f] + zero + [ten, pow_(.55, 440, 1450, 1.2)], vig=0, cam=Cam((480, 1230, 1.0), (480, 1260, 1.07), shake=(T, T + 1.3, 12)),
                 items=[big("EVENT 1: STAND UP", 0, 385, 210, until=.95), big("NO GROAN. 0 POINTS.", .95, 385, 200, YELLOW, until=T), big('"HNNNNNGH!"', T, 385, 250), cap("(perfect form.)", T + 1.25, 560, 72, bg=WHITE)])


def s2():
    """Event 2: find your glasses. He is not acting."""
    T = 1.7
    k = Gramps(KNIT, 400, 2050, 1.2, seed=.4); k.z = 3; k.at(-1, pose="search", expr="worried", talk=.9).at(.8, pose="panic", expr="shock", talk=1.0).at(T, pose="beg", expr="sad", talk=.5)
    k.look.k = [(0, (-.9, .5)), (.4, (.9, .5)), (.8, (-.9, .4)), (1.2, (.9, .4)), (1.7, (0, .5))]; tick(k, 20, .18, 3)
    def arrow(cv, t):
        if t < .7: return
        cv.save(); cv.translate(0, 16 * math.sin(t * 14)); cv.rotate(58)
        draw(cv, poly([(-46, -200), (46, -200), (46, -90), (100, -90), (0, 10), (-100, -90), (-46, -90)]), YELLOW, w=11); cv.restore()
    a = Prop(arrow, 610, 1215, 1.0, z=8)
    return Scene(D[2], bg=[(.8, rays((255, 80, 160), (255, 160, 60), 420, 1300))], actors=[k, a] + score_cat(800, 2020, .7, "10", T + .3), vig=0, cam=Cam((470, 1230, 1.0), (450, 1240, 1.1)),
                 items=[big("EVENT 2: FIND YOUR GLASSES", 0, 385, 190, until=.8), big('"WHERE ARE THEY?!"', .8, 385, 215, YELLOW, until=T), big("10 POINTS!", T, 385, 250), cap("(he was NOT acting.)", T + .5, 560, 70, bg=WHITE)])


def s3():
    """Event 3: send one text. He signs it."""
    lines = [(.5, "Dear Cat,"), (1.05, "This is Kenji."), (1.6, "I am in a phone."), (2.15, "Sincerely, Kenji")]
    def bg(cv, t):
        sky(cv, (90, 70, 220), (150, 120, 255), 0, 1920)
        for j in range(12):
            for i in range(8): cv.drawCircle(-60 + i * 170 + (j % 2) * 85, j * 170 + (t * 30) % 170, 22, fillp((120, 98, 240)))
    def phone(cv, t):
        draw(cv, rrect(-300, -480, 300, 480, 60), (30, 30, 50), w=12); draw(cv, rrect(-268, -430, 268, 430, 30), (235, 245, 255), w=0)
        draw(cv, rrect(-268, -430, 268, -340, 24), (60, 190, 120), w=0); text(cv, "MY CAT", 0, -386, 56, WHITE)
        for i, (t0, s) in enumerate(lines):
            if t < t0: continue
            n = int((t - t0) / .42 * len(s)) + 1; y = -260 + i * 128; k = ease_out_back(min(1, (t - t0) / .18))
            cv.save(); cv.translate(0, y); cv.scale(k, k); draw(cv, rrect(-244, -50, 244, 50, 36), (190, 240, 140), w=6); text(cv, s[:n], 0, 0, 52, INK, path=ARCH); cv.restore()
        if t > 2.7: text(cv, "SEEN.", 160, 290, 56, (120, 130, 160))
    p = Prop(phone, 360, 1180, 1.05, z=2); p.rot.k = [(i * .3, -4 if i % 2 else -1) for i in range(20)]
    k = Gramps(KNIT, 830, 2100, .8, seed=.5, flip=True); k.z = 3; k.at(-1, pose="poke", expr="intense"); k.look.k = [(0, (.6, .5))]
    c = Cat(280, 2020, .68, hat="santa", acc=("tie",), seed=1.0); c.z = 6; c.at(-1, expr="stare").at(2.7, expr="smug")
    ten = score_cat(280, 2020, .68, "10", 2.9)[1]
    return Scene(D[3], bg=[(.6, bg)], actors=[p, k, c, ten], vig=0, cam=Cam((470, 1230, 1.0), (460, 1210, 1.05)),
                 items=[big("EVENT 3: SEND 1 TEXT", 0, 345, 210, until=2.6), big("IT TOOK 4 HOURS.", 2.6, 345, 220, YELLOW)])


def s4():
    """The pigeon steals the beard mid-race."""
    T = .75
    k = Gramps(KNIT, 360, 2040, 1.15, seed=.5); k.z = 4; k.off = T; k.at(-1, pose="walker", expr="joy", walk=T, talk=.6).at(T, pose="panic", expr="shock", talk=1.6); k.look.k = [(0, (.4, 0)), (T, (.9, -.8))]
    g = Human(GERALD, 860, 2050, .95, seed=.1, flip=True); g.z = 3; g.at(-1, pose="cheer", expr="joy").at(T + .35, pose="point", expr="angry", talk=1.6)
    p = Pigeon(-200, 1450, .7, seed=.2); p.z = 7; p.flap = [(-1, 9)]; p.x.k = [(0, 1200), (T, 440), (T + .5, 560), (1.9, 640), (2.9, 700)]; p.y.k = [(0, 900), (T, 1430), (T + .5, 1060), (1.9, 1020), (2.9, 960)]; p.flip.set(-1, True)
    b = Prop(lambda cv, t: beard(cv, .8), 360, 1400, z=8); b.hidden = [(-9, T)]; b.x.k = [(T, 360), (T + .5, 560), (1.9, 640), (2.9, 700)]; b.y.k = [(T, 1390), (T + .5, 1060), (1.9, 1020), (2.9, 960)]
    return Scene(D[4], bg=[(.9, stadium(0))], actors=[g, k, p, b, pow_(T, 380, 1420, 1.3)], fg=[SNF], vig=0, cam=Cam((470, 1240, 1.0), (450, 1230, 1.08), shake=(T, T + .5, 18)),
                 items=[big("AND THE WINNER IS...", 0, 385, 210, until=T), big("THE BEARD!!", T, 385, 270, YELLOW, until=1.75), big('"HE IS 29!"', 1.75, 385, 260)])


def s5():
    """Doctor Mom checks his age."""
    res = [(.55, "BACK: 84"), (1.05, "KNEES: 91"), (1.55, "BEDTIME: 8 PM")]
    T = 2.2
    def lab(cv, t):
        sky(cv, (20, 60, 90), (16, 90, 110), 0, 1560); ground(cv, 1560, (70, 200, 190), (40, 150, 150))
        for x in range(-100, 1300, 180): cv.drawPath(poly([(x, 1560), (x - 200, 2400)], close=False), strokep((50, 170, 165), 8))
        draw(cv, rrect(60, 690, 600, 1500, 30), (10, 26, 50), w=14); glow(cv, 330, 1100, 420, (90, 220, 255), 80)
    B = (190, 245, 255)
    def bones(cv, t):
        """X-ray of Kenji: skull with spiky hair, a bent spine and creaky knees."""
        j = 5 * math.sin(t * 22)
        def ln(p, w): cv.drawPath(poly(p, close=False), strokep(B, w))
        cv.drawPath(ell(0, -300, 92, 86), fillp(B)); cv.drawPath(rrect(-46, -236, 46, -180, 16), fillp(B))
        for d in (-1, 1): cv.drawPath(ell(d * 34, -300, 24, 28), fillp((10, 26, 50)))
        for x in (-22, 0, 22): cv.drawPath(poly([(x, -206), (x, -186)], close=False), strokep((10, 26, 50), 6))
        for i, a in enumerate((-80, -45, 0, 45, 80)): cv.drawPath(poly([(a - 20, -365 + abs(a) * .3), (a + a * .4, -440 + abs(a) * .5), (a + 20, -365 + abs(a) * .3)]), fillp(B, 120))
        for i in range(8): cv.drawPath(rrect(-22 + 46 * math.sin(i * .5) - 0, -160 + i * 38, 22 + 46 * math.sin(i * .5), -134 + i * 38, 8), fillp((255, 110, 110) if 3 <= i <= 5 and int(t * 6) % 2 else B))
        for i in range(3):
            for d in (-1, 1): ln([(20, -130 + i * 48), (20 + d * 100, -112 + i * 48)], 14)
        for d in (-1, 1):
            ln([(d * 20, 150), (d * 70 + j, 240)], 24); ln([(d * 70 + j, 240), (d * 50, 340)], 22); cv.drawCircle(d * 70 + j, 240, 26, fillp((255, 110, 110) if int(t * 6) % 2 else B)); ln([(d * 110, -120), (d * 150, 40)], 18)
    bo = Prop(bones, 330, 1165, .9, z=2)
    m = Human(DOC, 830, 2050, 1.05, seed=.3, flip=True); m.z = 5; m.at(-1, pose="point", expr="neutral", talk=1.8).at(T, pose="shrug", expr="smug", talk=1.0)
    k = Gramps(KNIT, 330, 2220, .98, seed=.5); k.off = -1; k.z = 6; k.at(-1, pose="idle", expr="worried").at(T, pose="cheer", expr="joy", talk=1.2); k.specs = True; k.y.k = [(0, 2330), (9, 2330)]
    cards = []
    for i, (t0, s) in enumerate(res):
        def f(cv, t, t0=t0, s=s):
            if t < t0: return
            q = ease_out_back(min(1, (t - t0) / .2)); cv.save(); cv.scale(q, q); draw(cv, rrect(-200, -52, 200, 52, 22), YELLOW, w=9); text(cv, s, 0, 0, 66, INK); cv.restore()
        cards.append(Prop(f, 755, 925 + i * 118, .9, z=8))
    return Scene(D[5], bg=[(.85, lab)], actors=[bo, m, k] + cards + [pow_(T, 330, 1100, 1.4)], vig=0, cam=Cam((480, 1200, 1.0), (470, 1215, 1.05), shake=(T, T + .3, 14)),
                 items=[big("DR. MOM CHECKS HIS AGE", 0, 385, 195, until=T), big("LEGALLY, HE'S 87.", T, 385, 235, YELLOW)])


def s6():
    """Loop: the same stadium. Gold candy. Then he bows."""
    T = 1.35
    def podium(cv, t):
        draw(cv, rrect(-260, -150, 260, 200, 16), (255, 200, 50), w=12); text(cv, "1", 0, 0, 190, INK)
        draw(cv, rrect(270, -70, 640, 200, 16), (200, 210, 230), w=12); text(cv, "2", 440, 30, 130, INK)
    po = Prop(podium, 340, 2030, z=2)
    k = Gramps(KNIT, 330, 1890, 1.0, seed=.5); k.z = 5; k.off = -1; k.medal = -1; k.at(-1, pose="cheer", expr="shout", talk=T).at(T, pose="idle", expr="shock", talk=.3).at(T + .5, pose="beg", expr="sad", talk=1.8)
    k.rot.k = [(0, 0), (T - .3, 0), (T, 52), (T + .15, 46), (9, 46)]
    k.x.k = [(0, 330), (T - .3, 330), (T, 250), (9, 250)]
    g = Human(GERALD, 800, 1960, .85, seed=.1); g.z = 3; g.at(-1, pose="cheer", expr="joy", talk=.8).at(T + .2, pose="facepalm", expr="worried"); g.look.k = [(0, (-.7, 0))]
    c = Cat(820, 2060, .55, flip=True, hat="santa", acc=("tie",), seed=1.0); c.z = 7; c.at(-1, expr="happy").at(T, expr="smug")
    return Scene(D[6], bg=[(.9, stadium(0))], actors=[po, g, k, c, pow_(T, 420, 1650, 1.4)], fg=[SNF], vig=0, cam=Cam((470, 1240, 1.0), (480, 1230, 1.08), shake=(T, T + .35, 20)),
                 items=[big("HE WON. FOR REAL!", 0, 345, 235, YELLOW, until=T), big("*CRACK*", T, 345, 270), CS(["WHAT MAKES YOU", "FEEL 87?"], T + .7, 570, 76)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("joy_to_the_world", 0, s[1], style="triumph", bpm=214)
    m.cue("god_rest_ye", s[1], s[1] + 1.8, style="jolly", bpm=190)
    m.cue("carol_of_the_bells", s[1] + 1.85, s[2], style="tension", bpm=200)
    m.cue("jingle_bells", s[2], s[3], style="sneaky", bpm=204)
    m.cue("silent_night", s[3], s[4], style="musicbox", bpm=112)
    m.cue("deck_the_halls", s[4], s[4] + .75, style="triumph", bpm=220)
    m.cue("carol_of_the_bells", s[4] + .8, s[5], style="tension", bpm=222, minor=True)
    m.cue("we_wish_you", s[5], s[5] + 2.2, style="sneaky", bpm=176)
    m.cue("we_wish_you", s[5] + 2.2, s[6], style="triumph", bpm=216)
    m.cue("joy_to_the_world", s[6], end, style="triumph", bpm=214)
    for a, b in ((0, s[1]), (s[4], s[5]), (s[6], end)): m.bed("crowd", a, b, .8)
    m.sfx("whoosh", .05, .6)
    for t in np.arange(.1, s[1], .35): m.sfx("thud", t, .3)
    m.sfx("pop", s[1] + .55, .8); m.sting(s[1] + .95, "sad", .3); m.sfx("boom", s[1] + 1.85, .5); m.sting(s[1] + 3.1, "ding", .6)
    m.sfx("scratch", s[2] + .8, .4); m.sting(s[2] + 2.0, "ding", .6)
    for t in np.arange(.5, 2.6, .11): m.sfx("pop", s[3] + t, .3)
    m.sting(s[3] + 2.9, "ding", .6); meow(m, s[3] + 3.1, .5)
    m.sfx("whoosh", s[4] + .65, .8); m.sfx("slam", s[4] + .75, .7); coo(m, s[4] + .95, .8); m.sting(s[4] + 1.75, "question", .5)
    for t in (.55, 1.05, 1.55): m.sfx("pop", s[5] + t, .9)
    m.sting(s[5] + 2.2, "fanfare", .6)
    m.sting(s[6] + .05, "fanfare", .5); m.sfx("slam", s[6] + 1.35, 1.2); m.sfx("scratch", s[6] + 1.35, .5); meow(m, s[6] + 2.2, .4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep86", scenes, score, check="--check" in sys.argv)
