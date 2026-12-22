import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, tree, YELLOW, RED
from ep80 import purr
from ep88 import wall
from ep89 import coo, sparkle

# Part 92: HE ASKED SANTA FOR A DOG. FORMAT: Flashback. How little Kenji met Mochi: Santa brought a kitten instead. It would not fetch,
# it knocked the tree over, and 7-year-old Kenji took the blame ("IT WAS ME."). Today the boss asks who sent the ggggggg email
# (Part 91's tease): Kenji takes the blame again. Christmas morning, the cat gives him a box back: a dog. It's the pigeon.

D = [2.8, 3.0, 3.2, 3.2, 3.2, 3.0, 3.9]
YOUNG = dict(KENJI, top=(255, 90, 70), top_sh=(215, 60, 50), pants=(60, 80, 150))
MOMY = dict(MOM, hair=(150, 90, 60), hair_hi=(190, 130, 90), top=(60, 170, 120), top_sh=(40, 130, 90))
BOSS = dict(GERALD, top=(60, 60, 80), top_sh=(40, 40, 60), sash=False, tie=(255, 70, 90))
POSES["throw"] = ((300, -700), (120, -330))
POSES["me"] = ((60, -420), (230, -330))
POSES["paper"] = ((250, -560), (110, -330))
SNB, SNF = Snow(80, seed=92), Snow(20, seed=93, near=True)


def den(cv, t):
    sky(cv, (150, 110, 230), (170, 130, 245), 0, 1600)
    r = random.Random(9)
    for j in range(9):
        for i in range(8): cv.drawCircle(-30 + i * 160 + (j % 2) * 80, 70 + j * 175, 30, fillp((190, 160, 255)))
    draw(cv, rrect(90, 820, 400, 1220, 18), WHITE, w=11); cv.save(); cv.clipPath(rrect(116, 846, 374, 1194, 6), doAntiAlias=True); sky(cv, (40, 60, 150), (120, 150, 230), 820, 1220)
    for i in range(20): cv.drawCircle(r.uniform(110, 380) + 10 * math.sin(t * 2 + i), 840 + (r.uniform(0, 360) + t * r.uniform(60, 120)) % 360, r.uniform(5, 10), fillp(WHITE))
    cv.restore(); cv.drawPath(poly([(245, 846), (245, 1194)], close=False), strokep(WHITE, 14))
    ground(cv, 1600, (240, 175, 40), (200, 135, 30)); cv.drawRect(skia.Rect(-400, 1578, 1500, 1606), fillp(WHITE))
    draw(cv, ell(500, 1890, 560, 120), (40, 170, 170), w=10)
    string_lights(cv, t, [(-60, 760), (480, 820), (1120, 750)], sag=30)


def yard(cv, t):
    sky(cv, (120, 200, 255), (200, 235, 255), 0, 1500); clouds(cv, t, 300, a=120, speed=20)
    house(cv, t, x0=760, y0=1450, w=520, h=700, wall=(255, 150, 170), roof=(90, 70, 160))
    ground(cv, 1500, (245, 250, 255), (210, 225, 245)); snow_piles(cv, 1500); SNB(cv, t)


def office(cv, t):
    wall((255, 120, 90), (255, 150, 120), (40, 50, 110))(cv, t)
    draw(cv, rrect(640, 800, 940, 1020, 14), WHITE, w=10); text(cv, "#1 BOSS", 790, 910, 76, INK)


def gift(label, sub, open_at, pop_at=None):
    """A wrapped box; the lid flies off at open_at."""
    def body(cv, t):
        w, h = 520, 330; sh = 6 * math.sin(t * 40) if (pop_at is not None and t < open_at) else 0
        cv.save(); cv.translate(sh, 0)
        draw(cv, rrect(-w / 2, -h, w / 2, 0, 16), (60, 150, 255), w=10); cv.drawRect(skia.Rect(-35, -h, 35, 0), fillp((255, 70, 90))); cv.drawRect(skia.Rect(-w / 2, -h * .55 - 30, w / 2, -h * .55 + 30), fillp((255, 70, 90)))
        draw(cv, rrect(-w / 2, -h, w / 2, 0, 16), None, w=10)
        draw(cv, rrect(-210, -h * .55 - 70, 210, -h * .55 + 70, 20), WHITE, w=7); text(cv, label, 0, -h * .55 - 18, 62, INK); text(cv, sub, 0, -h * .55 + 38, 44, INK)
        cv.restore()
    def lid(cv, t):
        draw(cv, rrect(-290, -70, 290, 0, 16), (60, 150, 255), w=10); cv.drawRect(skia.Rect(-35, -70, 35, 0), fillp((255, 70, 90)))
        for d in (-1, 1): draw(cv, poly([(0, -60), (d * 90, -130), (d * 90, -10)]), (255, 70, 90), w=7)
    return body, lid


def box_scene(kid):
    """Shared set and framing of the first and last shot (the loop)."""
    T = 0.0 if kid else 1.15
    body, lidf = gift("TO: KENJI", "(from Santa)" if kid else "(from Mochi)", T, None if kid else 0)
    b = Prop(body, 640, 1930, 1.0, z=2)
    lid = Prop(lidf, 640, 1600, 1.0, z=6)
    if kid:
        lid.x.k = [(-.3, 640), (.8, 1250)]; lid.y.k = [(-.3, 1500), (.35, 900), (.8, 700)]; lid.rot.k = [(-.3, 10), (.8, 140)]
    else:
        lid.x.k = [(T, 640), (T + .8, 1250)]; lid.y.k = [(T, 1600), (T + .35, 900), (T + .8, 700)]; lid.rot.k = [(T, 0), (T + .8, 140)]
    return b, lid, T


def s0():
    b, lid, T = box_scene(True)
    k = Human(YOUNG, 300, 1930, .95, seed=.4); k.z = 3; k.at(-1, pose="panic", expr="shock", talk=9); k.look.k = [(0, (.9, -.3)), (.5, (.3, -.8))]
    k.rot.k = [(i * .18, 6 if i % 2 else -6) for i in range(18)]; k.x.k = [(0, 300), (.6, 260), (1.4, 290), (2.8, 270)]
    c = Cat(560, 1450, .62, seed=.3); c.z = 7; c.at(-1, expr="happy"); c.x.k = [(0, 560), (.45, 330)]; c.y.k = [(0, 1450), (.25, 1290), (.45, 1360)] + [(.5 + i * .12, 1360 + (14 if i % 2 else 0)) for i in range(20)]
    c.rot.k = [(0, -20), (.45, 10)] + [(.5 + i * .2, 14 if i % 2 else -6) for i in range(12)]
    t0 = tree(900, 1640, .9)
    return Scene(D[0], bg=[(.9, den)], actors=[t0, b, k, c, lid], fg=[], vig=0, cam=Cam((480, 1230, 1.05), (480, 1225, 1.0), shake=(0, .5, 14)),
                 items=[dict(big("HE ASKED SANTA", 0, 330, 215), pop=False), dict(big("FOR A DOG.", 0, 500, 265, YELLOW), pop=False), cap("(Santa misread it.)", 1.2, 680, 74, bg=WHITE)])


def s1():
    T = 1.35
    k = Human(YOUNG, 260, 1960, .95, seed=.4); k.z = 3; k.at(-1, pose="throw", expr="joy", talk=.8).at(.45, pose="point", expr="smile").at(T, pose="panic", expr="worried", walk=2)
    k.x.k = [(T, 260), (T + 1.4, 1350)]; k.look.k = [(0, (.9, -.6)), (.6, (.6, .2))]
    ball = Prop(lambda cv, t: (draw(cv, ell(0, 0, 40, 40), (255, 70, 90), w=7), cv.drawPath(poly([(-38, -8), (38, 8)], close=False), strokep(WHITE, 8))), 0, 0, z=5)
    ball.x.k = [(0, 400), (.9, 1250)]; ball.y.k = [(0, 1220), (.4, 850), (.9, 1700)]; ball.rot.k = [(0, 0), (.9, 500)]
    c = Cat(640, 1990, .62, hat="santa", seed=.3); c.z = 4; c.at(-1, expr="stare"); c.look.k = [(0, (.9, -.5)), (.6, (.9, .4)), (T, (-.6, 0)), (T + .8, (.9, 0))]
    return Scene(D[1], bg=[(.7, yard)], actors=[ball, k, c], fg=[SNF], vig=0, cam=Cam((480, 1230, 1.0), (500, 1235, 1.05)),
                 items=[big('HE TAUGHT IT "FETCH."', 0, 385, 205, until=T), big("KENJI FETCHED.", T, 385, 240, YELLOW), cap("(in socks.)", T + .7, 575, 82, bg=WHITE)])


def s2():
    T = 1.4
    m = Human(MOMY, 230, 1960, 1.05, seed=.3); m.z = 3; m.at(-1, pose="point", expr="smile", talk=1.2).at(T + .15, pose="panic", expr="shock")
    t0 = tree(720, 1700, .95, falls=T, d=84)
    c = Cat(720, 1100, .55, hat="santa", seed=.3); c.z = 4; c.at(-1, expr="smug").at(T + .5, expr="happy")
    c.x.k = [(T, 720), (T + .5, 960)]; c.y.k = [(T - .3, 1240), (T, 1150), (T + .5, 1640)]; c.rot.k = [(T, 0), (T + .5, 60)]
    return Scene(D[2], bg=[(.9, den)], actors=[t0, m, c, pow_(T + .5, 900, 1650, 1.3)], vig=0, cam=Cam((480, 1230, 1.0), (490, 1240, 1.05), shake=(T + .45, T + .8, 16)),
                 items=[big('MOM: "IT STAYS', 0, 385, 200, until=T), big('IF IT\'S GOOD."', 0, 560, 200, until=T), big("IT WAS NOT GOOD.", T, 385, 225, YELLOW)])


def s3():
    T, U = .9, 2.1
    k = Human(YOUNG, 380, 2000, 1.35, seed=.4); k.z = 3; k.at(-1, pose="idle", expr="worried").at(T, pose="me", expr="intense", talk=.9).at(U, pose="idle", expr="sad")
    k.x.k = [(0, 150), (.5, 380)]; k.walks = [(0, .5)]; k.look.k = [(0, (-.6, 0)), (U, (.8, .4))]
    c = Cat(820, 2010, .9, hat="santa", seed=.3); c.z = 4; c.at(-1, expr="shock").at(U, expr="happy"); c.look.k = [(0, (-.9, -.4))]
    return Scene(D[3], bg=[(.7, rays((60, 200, 140), (90, 220, 160), 480, 1250))], actors=[k, c, sparkle(U, 820, 1600)], vig=0, cam=Cam((480, 1230, 1.0), (480, 1240, 1.06)),
                 items=[big('"IT WAS ME."', T, 385, 270, YELLOW), cap("(he was 7.)", T + .6, 580, 82, bg=WHITE), cap("NO COOKIES FOR A YEAR.", U, 700, 70)])


def s4():
    T = 1.5
    g = Human(BOSS, 760, 1960, 1.05, flip=True, seed=.7); g.z = 3; g.at(-1, pose="paper", expr="angry", talk=1.3)
    g.prop.set(-9, lambda cv, a, b, t: (cv.save(), cv.translate(a[0], a[1] - 60), cv.rotate(-6 + 4 * math.sin(t * 10)), draw(cv, rrect(-140, -190, 140, 40, 8), WHITE, w=8), text(cv, "gggggg", 0, -120, 66, INK), text(cv, "ggggg", 0, -50, 66, INK), cv.restore()))
    k = Human(KENJI, 200, 1980, 1.05, seed=.4); k.z = 3; k.at(-1, pose="idle", expr="worried"); k.look.k = [(0, (.9, 0)), (T, (.9, .6))]
    desk = Prop(lambda cv, t: (draw(cv, rrect(-330, 0, 330, 44, 10), (255, 210, 80), w=10), draw(cv, rrect(-280, 44, 280, 400, 6), (210, 140, 50), w=10), draw(cv, rrect(-180, -26, 180, 4, 10), (190, 200, 220), w=8)), 480, 1800, z=5)
    c = Cat(480, 1780, .55, hat="santa", seed=.3); c.z = 4.5; c.at(-1, expr="smug"); c.look.k = [(0, (-.9, -.6)), (T, (.9, -.7))]; c.tailspeed.k = [(0, 2.2)]
    return Scene(D[4], bg=[(.8, office)], actors=[g, k, c, desk], vig=0, cam=Cam((480, 1230, 1.0), (485, 1230, 1.05)),
                 items=[big("TODAY.", 0, 330, 200), big('BOSS: "WHO SENT THIS?"', .4, 520, 175, YELLOW), cap("(it was the cat.)", T, 690, 74, bg=WHITE)])


def s5():
    T = 1.4
    k = Human(KENJI, 380, 2000, 1.35, seed=.4); k.z = 3; k.at(-1, pose="me", expr="intense", talk=.9).at(T, pose="hips", expr="smug"); k.look.k = [(0, (-.3, 0)), (T, (.8, .4))]
    c = Cat(820, 2010, .9, hat="santa", seed=.3); c.z = 4; c.at(-1, expr="shock").at(T, expr="happy"); c.look.k = [(0, (-.9, -.4))]
    return Scene(D[5], bg=[(.7, rays((255, 110, 150), (255, 140, 175), 480, 1250))], actors=[k, c, sparkle(T, 820, 1600, seed=5)], vig=0, cam=Cam((480, 1240, 1.06), (480, 1230, 1.0)),
                 items=[big('"IT WAS ME."', 0, 385, 270, YELLOW), cap("(again.)", .7, 580, 82, bg=WHITE), cap("(he's 27.)", T, 700, 74)])


class DogPigeon(Pigeon):
    """The pigeon in floppy dog ears."""
    def draw(self, cv, t):
        super().draw(cv, t); hx = 70 + 4 * math.sin((t + self.seed) * 1.7); hy = -232 + 2 * math.sin((t + self.seed) * 2.4)
        for d in (-1, 1):
            sw = 10 * math.sin(t * 12 + d)
            draw(cv, blob([(hx + d * 30, hy - 60), (hx + d * 80, hy - 50), (hx + d * 95 + sw, hy + 40), (hx + d * 60 + sw, hy + 70), (hx + d * 40, hy - 20)]), (140, 90, 50), w=6)


def s6():
    b, lid, T = box_scene(False)
    k = Human(KENJI, 300, 1930, 1.05, seed=.4); k.z = 3; k.at(-1, pose="present", expr="joy", talk=.9).at(T, pose="panic", expr="shock", talk=1.0).at(T + 1.4, pose="shrug", expr="smile")
    k.look.k = [(0, (.9, .4)), (T, (.6, -.8))]
    p = DogPigeon(640, 1700, 1.1, flip=True, seed=.2); p.z = 7; p.at(-1, expr="neutral"); p.flap = [(T, T + 1.3)]
    p.hidden = [(-9, T)]; p.x.k = [(T, 640), (T + .45, 420)]; p.y.k = [(T, 1750), (T + .25, 1250), (T + .45, 1330)]
    c = Cat(880, 1960, .62, hat="santa", seed=1.0); c.z = 4; c.at(-1, expr="smug"); c.look.k = [(0, (-.9, -.3))]
    t0 = tree(900, 1640, .9)
    return Scene(D[6], bg=[(.9, den)], actors=[t0, b, k, c, p, lid, pow_(T, 640, 1600, 1.3)], vig=0, cam=Cam((480, 1225, 1.0), (480, 1230, 1.05), shake=(T, T + .4, 14)),
                 items=[big("MOCHI GOT HIM A DOG.", 0, 330, 200, until=T + .9), big("(it's the pigeon.)", T + .9, 330, 175, YELLOW), CS(["WHAT DID YOU", "ASK SANTA FOR?"], T + 1.6, 540, 92)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("deck_the_halls", 0, s[1], style="tension", bpm=220)
    m.cue("jingle_bells", s[1], s[1] + 1.3, style="jolly", bpm=200); m.cue("jingle_bells", s[1] + 1.35, s[2], style="sneaky", bpm=170, minor=True)
    m.cue("we_wish_you", s[2], s[2] + 1.4, style="musicbox", bpm=130); m.cue("carol_of_the_bells", s[2] + 1.4, s[3], style="tension", bpm=230)
    m.cue("silent_night", s[3], s[4], style="triumph", bpm=120)
    m.cue("god_rest_ye", s[4], s[5], style="sneaky", bpm=160)
    m.cue("silent_night", s[5], s[5] + 1.4, style="triumph", bpm=130); m.cue("joy_to_the_world", s[5] + 1.4, s[6], style="jolly", bpm=200)
    m.cue("deck_the_halls", s[6], end, style="jolly", bpm=220)
    m.sfx("boom", .02, .7); m.sfx("pop", .02, .6); meow(m, .3, .5); m.sfx("pop", 1.2, .5)
    m.sfx("whoosh", s[1] + .05, .7); m.sting(s[1] + .9, "question", .5); m.sfx("whoosh", s[1] + 1.35, .5); m.sting(s[1] + 2.0, "sad", .4)
    m.sfx("whoosh", s[2] + 1.4, .6); m.sfx("slam", s[2] + 1.9, 1.1); meow(m, s[2] + 2.1, .4)
    m.sting(s[3] + .9, "chime", .6); purr(m, s[3] + 2.1, .9, .5); m.sting(s[3] + 2.1, "sad", .35)
    m.sfx("slam", s[4] + .4, .7); m.sting(s[4] + 1.5, "question", .5)
    m.sting(s[5] + .1, "chime", .6); m.sting(s[5] + 1.4, "fanfare", .5); purr(m, s[5] + 1.5, .9, .5)
    m.sfx("pop", s[6] + 1.15, .9); m.sfx("boom", s[6] + 1.15, .6); coo(m, s[6] + 1.3, .7); m.sting(s[6] + 1.9, "ding", .5); coo(m, s[6] + 2.6, .6, 300)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep92", scenes, score, check="--check" in sys.argv)
