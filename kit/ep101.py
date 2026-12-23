import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle
from ep100 import crown_shape, bread, GOLD

# Part 101: BREAD IS ILLEGAL AT MIDNIGHT. FORMAT: Against the clock. Pays off Part 100's tease: King Pigeon's first
# law, all bread belongs to the crown, from midnight. Kenji has 60 minutes to save the Christmas bread: Mom's toast
# is seized mid-pop, the snowman-head hiding spot is very obvious, PLAN B (eat 40 loaves) stops at 2. Then Kenji
# reads the fine print: "*not GINGERBREAD." He builds a giant gingerbread house and wins at 00:00. Loop: the
# frame-1 midnight kitchen, the pigeon slaps LAW 2: COOKIES TOO. Ending: Kenji wins, one small last-second twist.

D = [2.8, 3.0, 3.0, 3.0, 3.0, 3.2, 3.4]
ST = list(np.cumsum([0] + D[:-1]))
SNB, SNF = Snow(80, seed=1011), Snow(18, seed=1012, near=True)
TEAL, TEAL2, CORAL, CREAM = (20, 90, 110), (30, 115, 135), (255, 110, 90), (255, 240, 210)
GB, GB2 = (190, 110, 50), (150, 80, 35)
POSES["throw"] = ((300, -700), (120, -330))


def left_at(si, t):
    return max(0.0, 3600 - (ST[si] + t) * (3600 / (ST[5] + 2.0)))


def timer(si, late=None, x=700, y=1150):
    def f(cv, t):
        left = left_at(si, t); m, s = int(left // 60), int(left % 60); blink = int(t * 6) % 2
        draw(cv, rrect(-190, -70, 190, 70, 26), (20, 14, 36), w=10)
        draw(cv, ell(-130, 0, 44, 44), GOLD, w=8); a = t * 9
        cv.drawPath(poly([(-130, 0), (-130 + 32 * math.cos(a), 32 * math.sin(a))], close=False), strokep(INK, 9))
        lab = (late if blink else "00:00") if late else f"{m:02d}:{s:02d}"
        text(cv, lab, 45, 4, 100, (255, 230, 80) if late or (left < 300 and blink) else (255, 70, 80))
    return Prop(f, x, y, z=9)


class KingPigeon(Pigeon):
    """The pigeon, now king: a gold crown on his head."""
    def draw(self, cv, t):
        super().draw(cv, t)
        hx = 70 + 4 * math.sin((t + self.seed) * 1.7)
        if self.walking(t): hx = 84
        crown_shape(cv, hx - 5, -272 + 2 * math.sin((t + self.seed) * 2.4), .55)


def kitchen(cv, t):
    """Midnight kitchen: teal tiles, a moon window, coral cabinets, a wall clock near midnight."""
    sky(cv, TEAL, TEAL, 0, 1560)
    for j in range(10):
        for i in range(8):
            cv.drawPath(rrect(-40 + i * 150, 40 + j * 150, 90 + i * 150, 170 + j * 150, 12), fillp(TEAL2))
    draw(cv, rrect(80, 640, 420, 1000, 20), CREAM, w=11); cv.save(); cv.clipPath(rrect(104, 664, 396, 976, 8), doAntiAlias=True)
    sky(cv, (20, 20, 70), (70, 60, 150), 660, 980); moon(cv, 320, 740, 46); r = random.Random(5)
    for i in range(14): cv.drawCircle(r.uniform(110, 390) + 8 * math.sin(t * 2 + i), 660 + (r.uniform(0, 320) + t * r.uniform(50, 110)) % 320, r.uniform(4, 9), fillp(WHITE))
    cv.restore(); cv.drawPath(poly([(250, 664), (250, 976)], close=False), strokep(CREAM, 12))
    string_lights(cv, t, [(-60, 560), (500, 620), (1120, 560)], sag=34, seed=3)
    draw(cv, ell(880, 820, 90, 90), WHITE, w=9)
    cv.drawPath(poly([(880, 820), (880, 750)], close=False), strokep(INK, 10)); cv.drawPath(poly([(880, 820), (870, 760)], close=False), strokep(RED, 7))
    ground(cv, 1560, (250, 225, 190), (220, 190, 150))
    draw(cv, rrect(-100, 1380, 1200, 1450, 10), (250, 250, 255), w=10)
    draw(cv, rrect(-100, 1450, 1200, 2300, 6), CORAL, w=10)
    for x in (100, 500, 900):
        draw(cv, rrect(x - 160, 1500, x + 160, 1900, 14), (255, 140, 120), w=8); cv.drawCircle(x + 120, 1700, 14, fillp(INK))


def street(cv, t):
    """Snowy night street: violet sky, a lit bakery with BREAD crossed out, lamp post."""
    sky(cv, (40, 20, 90), (150, 70, 160), 0, 1500); stars(cv, t, 60, seed=11, y1=900)
    skyline(cv, t, 1250, 12, (70, 40, 120), (255, 210, 120))
    draw(cv, rrect(560, 860, 1100, 1500, 10), (255, 200, 120), w=10)
    draw(cv, rrect(600, 900, 1060, 1010, 12), (120, 40, 60), w=8); text(cv, "BAKERY", 830, 985, 76, GOLD)
    draw(cv, rrect(640, 1080, 1020, 1380, 10), (255, 240, 170), w=8)
    draw(cv, rrect(640, 1190, 1020, 1280, 6), RED, w=6); text(cv, "CLOSED BY ORDER", 830, 1255, 44, WHITE)
    text(cv, "OF THE KING", 830, 1340, 36, INK)
    lamp_post(cv, t, 120, 1520, 700)
    ground(cv, 1500, (245, 250, 255), (205, 215, 245)); snow_piles(cv, 1500, seed=12)
    SNB(cv, t)


def toaster(cv, t):
    draw(cv, rrect(-150, -180, 150, 0, 40), (200, 210, 225), w=8)
    for x in (-60, 60): draw(cv, rrect(x - 40, -190, x + 40, -170, 8), INK, w=0)
    draw(cv, rrect(150, -120, 190, -80, 8), INK, w=4)


def toast(cv, t):
    draw(cv, blob([(-60, 60), (-70, -30), (-50, -70), (0, -80), (50, -70), (70, -30), (60, 60)]), (230, 170, 90), w=7)
    draw(cv, blob([(-42, 44), (-50, -24), (-34, -54), (0, -60), (34, -54), (50, -24), (42, 44)]), (255, 225, 160), w=0)


def snowman(cv, t):
    for (y, r) in ((-120, 150), (-360, 115)):
        draw(cv, ell(0, y, r, r * .95), WHITE, w=9)
    for y in (-150, -90): cv.drawCircle(0, y, 12, fillp(INK))
    cv.drawPath(poly([(-100, -330), (-230, -430)], close=False), strokep((120, 70, 40), 12))
    cv.drawPath(poly([(100, -330), (230, -420)], close=False), strokep((120, 70, 40), 12))


def scroll(lines, col=INK):
    def f(cv, t):
        draw(cv, rrect(-230, -300, 230, 300, 20), (255, 240, 200), w=9)
        for y in (-300, 300): draw(cv, rrect(-260, y - 30, 260, y + 30, 30), (210, 160, 90), w=8)
        for i, (s, sz, c) in enumerate(lines): text(cv, s, 0, -180 + i * 95, sz, c)
    return f


def held_scroll(cv, hr, hl, t):
    cv.save(); cv.translate((hr[0] + hl[0]) / 2, (hr[1] + hl[1]) / 2 - 120); cv.scale(.55, .55)
    scroll([("LAW 1", 70, RED), ("ALL BREAD", 56, INK), ("BELONGS TO", 50, INK), ("THE CROWN.", 56, INK), ("*not ginger-", 42, (60, 110, 220)), ("bread.", 42, (60, 110, 220))])(cv, t)
    cv.restore()


def loaves_in_arms(cv, hr, hl, t):
    for i, (dx, dy, a) in enumerate(((-40, -40, -20), (40, -70, 15), (0, -120, -5))):
        cv.save(); cv.translate((hr[0] + hl[0]) / 2 + dx, (hr[1] + hl[1]) / 2 + dy + 70); cv.rotate(a + 6 * math.sin(t * 9 + i)); cv.scale(.8, .8); bread(cv, t); cv.restore()


def ginger_held(cv, hr, hl, t):
    cv.save(); cv.translate((hr[0] + hl[0]) / 2, (hr[1] + hl[1]) / 2 + 150); cv.scale(.4, .4); ginger_house(cv, t); cv.restore()


def ginger_house(cv, t):
    draw(cv, rrect(-260, -300, 260, 0, 10), GB, w=10)
    draw(cv, poly([(-320, -280), (0, -560), (320, -280)]), GB2, w=10)
    q = skia.Path(); q.moveTo(-300, -300)
    for i in range(8): q.quadTo(-300 + i * 75 + 37, -250, -300 + (i + 1) * 75, -300)
    cv.drawPath(q, strokep(WHITE, 16))
    draw(cv, rrect(-60, -180, 60, 0, 50), (120, 60, 30), w=8)
    for x in (-180, 180): draw(cv, rrect(x - 50, -230, x + 50, -130, 10), (255, 220, 120), w=7)
    for i, c in enumerate(((255, 60, 80), (60, 200, 120), (255, 220, 60), (80, 150, 255))):
        cv.drawCircle(-200 + i * 130, -40, 18, fillp(c)); cv.drawCircle(-120 + i * 90, -380 - (i % 2) * 50, 16, fillp(c))


def s0():
    """Hook: Kenji sprints with an armful of bread, King Pigeon swoops after him, timer ticking."""
    k = Human(KENJI, 300, 1980, 1.0, seed=.4); k.z = 4
    k.at(-1, pose="hold", expr="shout", talk=1.2, prop=loaves_in_arms, walk=9).at(1.6, expr="shock", talk=.8)
    k.x.k = [(0, 260), (D[0], 380)]; k.look.k = [(0, (.9, -.7))]
    p = KingPigeon(760, 1000, .9, flip=True, seed=.2); p.z = 6; p.flap = [(-1, 9)]
    p.x.k = [(0, 860), (D[0], 700)]; p.y.k = [(0, 1300), (.7, 1250), (1.4, 1330), (2.1, 1260), (D[0], 1300)]
    p.rot.k = [(i * .15, 8 if i % 2 else -8) for i in range(24)]
    c = Cat(990, 1440, .5, flip=True, hat="santa", seed=.3); c.z = 3; c.at(-1, expr="stare"); c.look.k = [(0, (-.9, -.4))]
    return Scene(D[0], bg=[(.9, kitchen)], actors=[c, k, p, timer(0, x=330)], fg=[], vig=0,
                 cam=Cam((480, 1230, 1.05), (480, 1225, 1.0), shake=(0, .3, 10)),
                 items=[dict(big("BREAD IS ILLEGAL", 0, 330, 190), pop=False), dict(big("AT MIDNIGHT.", 0, 500, 220, YELLOW), pop=False),
                        cap("(new law. King Pigeon.)", 1.0, 690, 66, bg=WHITE)])


def s1():
    """LAW 1: Mom's toast pops and is seized mid-air."""
    T = 1.1
    m = Human(MOM, 300, 2000, 1.0, seed=.6); m.z = 3; m.at(-1, pose="present", expr="smile").at(T + .3, pose="panic", expr="shock", talk=.8)
    m.look.k = [(0, (.9, -.2)), (T, (.9, -.9))]
    tst = Prop(toaster, 840, 1390, 1.0, z=2)
    tt = Prop(toast, 0, 0, .9, z=3); tt.x.k = [(0, 780), (T, 780), (T + .6, 900), (99, 1250)]; tt.y.k = [(0, 1250), (T - .2, 1250), (T, 1040), (T + .6, 1120), (99, 950)]
    tt.rot.k = [(T, 0), (T + 1, 200)]
    p = KingPigeon(0, 0, .8, flip=True, seed=.2); p.z = 6; p.flap = [(-1, 9)]
    p.x.k = [(0, 1300), (T, 1050), (T + .6, 820), (99, 1250)]; p.y.k = [(0, 1150), (T + .6, 1300), (99, 1100)]
    return Scene(D[1], bg=[(.9, kitchen)], actors=[tst, tt, m, p, timer(1, x=460), pow_(T + .6, 860, 1120, .6)], vig=0,
                 cam=Cam((500, 1230, 1.0), (500, 1240, 1.05), shake=(T + .6, T + .9, 10)),
                 items=[big("LAW 1: ALL BREAD", 0, 330, 190), big("IS THE CROWN'S.", 0, 500, 190, YELLOW),
                        cap("(even toast.)", T + .6, 690, 76, bg=WHITE)])


def s2():
    """HIDING SPOT 1: the snowman. The loaf is his head. Very obvious."""
    T = 1.2
    sm = Prop(snowman, 620, 1720, 1.0, z=2)
    hd = Prop(lambda cv, t: (cv.scale(1.3, 1.3), bread(cv, t)), 620, 1310, 1.0, z=3); hd.rot.k = [(0, -4), (1, 4), (2, -4), (3, 4)]
    k = Human(KENJI, 240, 2000, .95, seed=.4); k.z = 4
    k.at(-1, pose="present", expr="smug", talk=.8).at(T + .4, pose="panic", expr="shock", talk=.6)
    k.look.k = [(0, (.9, -.5))]
    p = KingPigeon(0, 0, .7, flip=True, seed=.2); p.z = 5; p.flap = [(0, T + .4)]
    p.x.k = [(0, 1300), (T + .4, 690), (99, 690)]; p.y.k = [(0, 700), (T + .4, 1250), (99, 1250)]
    p.at(T + .6, talk=.5)
    return Scene(D[2], bg=[(.8, street)], actors=[sm, hd, k, p, timer(2, x=330)], fg=[SNF], vig=0,
                 cam=Cam((480, 1230, 1.0), (480, 1250, 1.06)),
                 items=[big("HIDING SPOT:", 0, 330, 200), big("A SNOWMAN.", 0, 500, 220, YELLOW, until=T + .4),
                        cap("(the loaf is his head.)", .6, 690, 66, bg=WHITE, until=T + .4),
                        big('"coo."', T + .6, 500, 220, YELLOW), cap("(very obvious.)", T + .9, 690, 70, bg=WHITE)])


def s3():
    """PLAN B: eat 40 loaves. He ate 2."""
    T = 1.4
    rn = random.Random(101); stack = [(rn.uniform(-120, 120), -i * 70, rn.uniform(-12, 12)) for i in range(8)]
    def pile(cv, t):
        n = 8 if t < T else 7
        for x, y, a in stack[:n]:
            cv.save(); cv.translate(x, y); cv.rotate(a); bread(cv, t); cv.restore()
    pl = Prop(pile, 800, 1600, .9, z=2)
    k = Human(KENJI, 300, 2420, 1.35, seed=.4); k.z = 4
    k.at(-1, pose="hold", expr="intense", talk=1.3).at(T + .2, pose="facepalm", expr="sad")
    c = Cat(940, 2000, .6, flip=True, hat="santa", seed=.3); c.z = 5; c.at(-1, expr="stare").at(T + .3, expr="smug")
    return Scene(D[3], bg=[(1.0, rays((255, 170, 60), (255, 210, 110), 480, 1250))], actors=[pl, k, c, timer(3, x=330)], vig=20,
                 cam=Cam((480, 1250, 1.04), (480, 1240, 1.0), shake=(0, 1.2, 4)),
                 items=[big("PLAN B:", 0, 330, 200), big("EAT 40 LOAVES.", 0, 500, 190, YELLOW, until=T),
                        big("HE ATE 2.", T, 500, 240, YELLOW), cap("(the cat is not impressed.)", T + .4, 690, 58, bg=WHITE)])


def s4():
    """Kenji reads the fine print on the law: *not gingerbread."""
    T = 1.3
    k = Human(KENJI, 440, 2400, 1.3, seed=.4); k.z = 3
    k.at(-1, pose="hold", expr="sad", prop=held_scroll).at(T, pose="hold", expr="shock").at(T + .6, pose="cheer", expr="joy", talk=.8)
    k.look.k = [(0, (0, .3)), (T, (0, -.4))]
    return Scene(D[4], bg=[(1.0, rays((50, 60, 150), (90, 110, 220), 480, 1250))], actors=[k, timer(4, x=770), sparkle(T + .5, 700, 1100, seed=4)], vig=20,
                 cam=Cam((480, 1250, 1.0), (480, 1260, 1.08), shake=(T, T + .25, 10)),
                 items=[big("WAIT.", 0, 330, 240, until=T), big("THE FINE PRINT:", T, 330, 190),
                        big('"*NOT GINGERBREAD."', T, 500, 150, YELLOW)])


def s5():
    """00:00. Kenji wins: a giant gingerbread house, Mom and Gerald cheer, the king sulks."""
    T = 1.2
    gh = Prop(ginger_house, 480, 1640, 1.0, z=2); gh.s.k = [(0, .2), (T - .5, .2), (T, .95), (T + .2, .85)]
    k = Human(KENJI, 200, 2000, .9, seed=.4); k.z = 4; k.at(-1, pose="present", expr="smug", talk=.6).at(T, pose="cheer", expr="joy", talk=1.0)
    m = Human(MOM, 900, 2020, .8, flip=True, seed=.6); m.z = 4; m.at(-1, pose="hips", expr="neutral").at(T + .3, pose="cheer", expr="joy")
    p = KingPigeon(620, 1640, .65, seed=.2); p.z = 3; p.at(-1, expr="angry")
    p.x.k = [(0, 620), (T, 620), (T + .3, 1000)]; p.y.k = [(0, 1640), (T, 1640), (T + .3, 1700)]; p.at(T + .4, flip=True)
    return Scene(D[5], bg=[(.9, kitchen)], actors=[gh, p, k, m, timer(5, late="12:00", x=820), sparkle(T, 560, 1200, seed=8), pow_(T, 560, 1300, .6)], vig=0,
                 cam=Cam((480, 1240, 1.0), (480, 1250, 1.05), shake=(T, T + .3, 12)),
                 items=[big("00:00.", 0, 330, 220, until=T), big("GINGERBREAD", T, 330, 200), big("IS LEGAL!", T, 500, 230, YELLOW),
                        cap("(Kenji wins. for once.)", T + .7, 690, 64, bg=WHITE)])


def s6():
    """Loop: the frame-1 kitchen. The king slaps up LAW 2: COOKIES TOO. Kenji runs again, now with the house."""
    T = 1.0
    k = Human(KENJI, 300, 1980, 1.0, seed=.4); k.z = 4
    k.at(-1, pose="hold", expr="joy", prop=ginger_held).at(T + .2, expr="shout", talk=1.4, walk=9)
    k.x.k = [(0, 380), (T + .2, 380), (D[6], 260)]; k.look.k = [(0, (.9, -.7))]
    sc = Prop(scroll([("LAW 2", 80, RED), ("COOKIES", 70, INK), ("TOO.", 80, INK)]), 0, 0, .55, z=3)
    sc.x.k = [(0, 650)]; sc.y.k = [(0, -300), (T, -300), (T + .25, 1140), (T + .35, 1120)]
    p = KingPigeon(760, 990, .9, flip=True, seed=.2); p.z = 6; 
    p.x.k = [(0, 1300), (T, 850), (D[6], 830)]; p.y.k = [(0, 1100), (T, 1380), (D[6], 1380)]; p.flap = [(-1, T)]
    c = Cat(990, 1440, .5, flip=True, hat="santa", seed=.3); c.z = 2; c.at(-1, expr="stare"); c.look.k = [(0, (-.9, -.4))]
    return Scene(D[6], bg=[(.9, kitchen)], actors=[c, sc, k, p, timer(6, late="LAW 2", x=330), pow_(T + .25, 650, 1120, .6)], vig=0,
                 cam=Cam((480, 1225, 1.0), (480, 1230, 1.05), shake=(T + .25, T + .5, 10)),
                 items=[big("NEW LAW.", T, 330, 220), CS(["WHAT FOOD WOULD", "YOU HIDE FROM HIM?"], 1.8, 560, 70)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("carol_of_the_bells", 0, s[1], style="tension", bpm=238)
    m.cue("god_rest_ye", s[1], s[2], style="sneaky", bpm=196, minor=True)
    m.cue("jingle_bells", s[2], s[2] + 1.6, style="sneaky", bpm=180); m.cue("jingle_bells", s[2] + 1.6, s[3], style="musicbox", bpm=140, minor=True)
    m.cue("deck_the_halls", s[3], s[3] + 1.4, style="jolly", bpm=226); m.cue("deck_the_halls", s[3] + 1.4, s[4], style="musicbox", bpm=120, minor=True)
    m.cue("silent_night", s[4], s[4] + 1.3, style="tension", bpm=150); m.cue("joy_to_the_world", s[4] + 1.3, s[5], style="triumph", bpm=212)
    m.cue("we_wish_you", s[5], s[6], style="triumph", bpm=214)
    m.cue("carol_of_the_bells", s[6], end, style="tension", bpm=238)
    for t in np.arange(0, s[5] + 1.2, .5): m.sfx("pop", t, .14)
    m.sfx("whoosh", .02, .7); coo(m, .6, .6); m.sting(1.0, "question", .4)
    m.sfx("pop", s[1] + 1.0, .8); m.sfx("whoosh", s[1] + 1.4, .6); coo(m, s[1] + 1.7, .7); m.sting(s[1] + 1.9, "sad", .4)
    m.sfx("whoosh", s[2] + 1.0, .6); coo(m, s[2] + 1.8, .9, 330); m.sting(s[2] + 2.1, "ding", .5)
    for i in range(6): m.sfx("pop", s[3] + .2 + i * .2, .35)
    m.sting(s[3] + 1.4, "sad", .5); meow(m, s[3] + 1.8, .4)
    m.sting(s[4] + 1.3, "question", .4); m.sting(s[4] + 1.9, "fanfare", .6)
    m.sfx("boom", s[5] + 1.2, .7); m.sting(s[5] + 1.3, "fanfare", .6); coo(m, s[5] + 1.7, .5, 280)
    m.sfx("whoosh", s[6] + .8, .6); m.sfx("slam", s[6] + 1.25, .8); coo(m, s[6] + 1.5, .6)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep101", scenes, score, check="--check" in sys.argv)
