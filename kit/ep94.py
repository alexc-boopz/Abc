import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, tree, YELLOW, RED
from ep89 import coo, sparkle
from ep92 import DogPigeon
from ep93 import DogKenji, woof

# Part 94: THE PIGEON TOOK MY ROOM. FORMAT: Kenji actually wins. Pays off Part 93's tease (the pigeon refuses to give
# Kenji's room back). Kenji, now "the dog", sleeps in a doghouse in the snow. The pigeon put up a NO DOGS sign and
# flicks him a biscuit (he catches it. old habits). Plan A, "please?": the door slams. Plan B, a Christmas gift: a
# heated penthouse nest on top of the tree. The pigeon moves in, Mom calls it the best tree star ever, and Kenji gets
# his room back with no catch. Last beat: Mochi, jealous, sulks out in the doghouse: "WHERE'S MY GIFT?"

D = [3.2, 3.4, 2.9, 3.8, 3.0, 2.8, 3.4]
SNB, SNF = Snow(110, seed=941), Snow(24, seed=942, near=True)
POSES["throw"] = ((300, -700), (120, -330))
TEAL, CORAL, LIME, GOLD, ROYAL = (20, 70, 90), (255, 110, 90), (150, 220, 80), (255, 200, 60), (50, 70, 200)
CR = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
WIN = (874, 760)          # centre of the lit upstairs window in the yard


class ShadesPigeon(DogPigeon):
    """The pigeon, still in dog ears, now with landlord sunglasses."""
    def draw(self, cv, t):
        super().draw(cv, t); hx = 70 + 4 * math.sin((t + self.seed) * 1.7); hy = -232 + 2 * math.sin((t + self.seed) * 2.4)
        draw(cv, rrect(hx - 6, hy - 30, hx + 52, hy + 2, 10), INK, w=0); cv.drawPath(poly([(hx - 6, hy - 18), (hx - 50, hy - 26)], close=False), strokep(INK, 6))
        cv.drawPath(poly([(hx + 8, hy - 22), (hx + 22, hy - 22)], close=False), strokep(WHITE, 4))


def yard(cv, t):
    sky(cv, TEAL, (90, 40, 120), 0, 1500); stars(cv, t, 70, 4, 900); moon(cv, 180, 300, 80)
    skyline(cv, t, 1350, 5, (40, 30, 80), (255, 200, 120))
    house(cv, t, x0=380, y0=1520, w=720, h=900, wall=(255, 150, 190), roof=(70, 40, 130), door=(60, 30, 90))
    ground(cv, 1520, (240, 248, 255), (190, 210, 240)); snow_piles(cv, 1520, seed=3)
    SNB(cv, t)


def doghouse(label="KENJI"):
    def f(cv, t):
        draw(cv, rrect(-230, -380, 230, 0, 10), CORAL, w=10)
        draw(cv, poly([(-280, -360), (0, -580), (280, -360)]), (120, 60, 160), w=10)
        draw(cv, blob([(-286, -364), (0, -590), (286, -364), (0, -540)]), (250, 252, 255), w=5)
        draw(cv, rrect(-120, -260, 120, 0, 90), (40, 20, 40), w=8)
        draw(cv, rrect(-140, -340, 140, -275, 10), WHITE, w=6); text(cv, label, 0, -288, 60, INK)
    return f


def pillow(cv, t):
    draw(cv, blob([(-110, -60), (0, -78), (110, -60), (120, 0), (110, 60), (0, 78), (-110, 60), (-120, 0)]), (240, 240, 255), w=8)
    cv.drawPath(poly([(-60, -20), (60, 20)], close=False), strokep((200, 200, 230), 6))


def bedroom(sign_x=False):
    def f(cv, t):
        room(cv, t, wall=LIME, floor=CORAL, y=1420)
        string_lights(cv, t, [(-60, 260), (500, 330), (1120, 250)], sag=30)
        cv.save(); cv.translate(290, 1000); cv.rotate(-4)
        draw(cv, rrect(-200, -110, 200, 110, 14), WHITE, w=10); text(cv, "NO DOGS", 0, 10, 96, RED, path=CR)
        if sign_x:
            cv.drawPath(poly([(-180, -90), (180, 90)], close=False), strokep(INK, 16)); cv.drawPath(poly([(180, -90), (-180, 90)], close=False), strokep(INK, 16))
            text(cv, "KENJI'S", 0, 160, 60, INK, path=CR)
        cv.restore()
        # bed
        draw(cv, rrect(470, 1180, 1200, 1300, 30), (90, 60, 200), w=10)
        draw(cv, rrect(430, 1300, 1240, 1560, 30), (255, 230, 90), w=10); draw(cv, rrect(430, 1300, 1240, 1380, 30), (255, 180, 60), w=8)
        draw(cv, rrect(440, 1540, 480, 1650, 6), (90, 60, 200), w=6); draw(cv, rrect(1180, 1540, 1220, 1650, 6), (90, 60, 200), w=6)
    return f


def biscuit(cv, t):
    draw(cv, blob([(-60, -20), (-40, -40), (-20, -20), (20, -20), (40, -40), (60, -20), (60, 20), (40, 40), (20, 20), (-20, 20), (-40, 40), (-60, 20)]), (220, 160, 90), w=6)


def hallway(cv, t):
    rays(CORAL, (255, 150, 110), 470, 1100)(cv, t)
    ground(cv, 1600, (120, 60, 160), (80, 40, 120))


def door(cv, t):
    draw(cv, rrect(-300, -1200, 300, 0, 10), (120, 70, 50), w=12)
    for y0 in (-1100, -560): draw(cv, rrect(-220, y0, 220, y0 + 440, 12), (140, 85, 60), w=8)
    cv.drawCircle(-230, -600, 22, fillp(GOLD))
    draw(cv, rrect(-120, -1000, 120, -880, 10), WHITE, w=6); text(cv, "NO DOGS", 0, -925, 46, RED, path=CR)


def living(cv, t):
    sky(cv, ROYAL, (90, 110, 240), 0, 1500)
    for i in range(0, 1300, 180): cv.drawRect(skia.Rect(i, 0, i + 70, 1500), fillp((70, 95, 220)))
    string_lights(cv, t, [(-60, 300), (480, 360), (1120, 280)], sag=30)
    ground(cv, 1500, GOLD, (220, 150, 40)); draw(cv, ell(500, 1820, 560, 120), (230, 60, 110), w=10)


def nest(t_on=0):
    def f(cv, t):
        draw(cv, ell(0, 0, 130, 50), (150, 95, 50), w=7)
        for i in range(9):
            a = i * .7; cv.drawPath(poly([(-120 + i * 30, -10), (-100 + i * 30, 30 * math.sin(a))], close=False), strokep((110, 70, 40), 6))
        for i in range(7):
            c = [(255, 70, 70), (255, 215, 60), (90, 220, 255)][i % 3]; x = -110 + i * 37
            glow(cv, x, 34, 16, c, int(120 + 80 * math.sin(t * 5 + i))); cv.drawCircle(x, 34, 8, fillp(c))
        draw(cv, rrect(-90, -210, 90, -130, 10), WHITE, w=6); text(cv, "PENTHOUSE", 0, -158, 34, INK, path=CR)
    return f


def s0():
    """Hook: Kenji (dog ears) shivers by a doghouse in the snow; a pillow flies out of his old window and bonks him."""
    T = .9
    dh = Prop(doghouse(), 760, 1980, 1.0, z=2)
    k = DogKenji(KENJI, 330, 1990, 1.0, seed=.4); k.z = 3
    k.at(-1, pose="cold", expr="worried", talk=.8).at(T, pose="panic", expr="shock", talk=.8).at(T + 1.0, pose="cold", expr="angry", talk=1.0)
    k.look.k = [(0, (.8, -.9)), (T, (0, -.9)), (T + 1.0, (.6, -.8))]; k.rot.k = [(i * .08, 2 if i % 2 else -2) for i in range(40)]
    pl = Prop(pillow, 0, 0, z=6); pl.x.k = [(-.5, WIN[0]), (T, 380)]; pl.y.k = [(-.5, WIN[1]), (.1, 900), (T, 1220), (T + .6, 2300)]; pl.rot.k = [(-.5, 0), (T + .6, 540)]
    p = ShadesPigeon(WIN[0], WIN[1] + 90, .4, flip=True, seed=.2); p.z = 1
    return Scene(D[0], bg=[(.9, yard)], actors=[p, dh, k, pl, pow_(T, 380, 1220, .8)], fg=[SNF], vig=0, cam=Cam((480, 1230, 1.03), (480, 1225, 1.0), shake=(T, T + .35, 14)),
                 items=[dict(big("THE PIGEON", 0, 330, 220), pop=False), dict(big("TOOK MY ROOM.", 0, 500, 220, YELLOW), pop=False),
                        cap("(I'm the dog now.)", T + .4, 690, 74, bg=WHITE)])


def s1():
    """His room: NO DOGS sign, pigeon in shades on his bed. 'I'M NOT A DOG!' The pigeon flicks a biscuit; CHOMP."""
    T = 1.9
    p = ShadesPigeon(800, 1330, .8, flip=True, seed=.2); p.z = 3; p.rot.k = [(T - .3, 0), (T - .15, -12), (T, 0)]
    k = DogKenji(KENJI, 260, 2000, 1.0, seed=.4); k.z = 4
    k.at(-1, pose="point", expr="shout", talk=1.2).at(T + .35, pose="cheer", expr="joy", talk=.3).at(T + 1.0, pose="facepalm", expr="sad")
    k.look.k = [(0, (.9, -.2)), (T, (.8, -.6))]; k.y.k = [(T + .1, 2000), (T + .35, 1860), (T + .6, 2000)]
    b = Prop(biscuit, 0, 0, z=6); b.hidden = [(-9, T - .1), (T + .45, 99)]
    b.x.k = [(T - .1, 720), (T + .4, 330)]; b.y.k = [(T - .1, 1070), (T + .15, 900), (T + .4, 1150)]; b.rot.k = [(T - .1, 0), (T + .4, 400)]
    c = Cat(1040, 1560, .45, flip=True, hat="santa", seed=.3); c.z = 2; c.at(-1, expr="stare"); c.look.k = [(0, (-.9, 0))]
    return Scene(D[1], bg=[(.85, bedroom())], actors=[c, p, k, b], vig=0, cam=Cam((480, 1220, 1.0), (480, 1240, 1.05)),
                 items=[big("HE PUT UP A SIGN.", 0, 330, 200, until=T), big('"I\'M NOT A DOG!"', .7, 500, 170, YELLOW, until=T),
                        big('"...CHOMP."', T + .35, 385, 250, YELLOW), cap("(old habits.)", T + .8, 570, 80, bg=WHITE)])


def s2():
    """PLAN A: ask nicely. The door slams in his face."""
    T = 1.5
    k = DogKenji(KENJI, 330, 2060, 1.15, seed=.4); k.z = 3; k.at(-1, pose="beg", expr="worried", talk=1.0).at(T, pose="panic", expr="shock").at(T + .8, pose="beg", expr="sad")
    k.look.k = [(0, (.9, -.3))]
    p = ShadesPigeon(820, 1600, .8, flip=True, seed=.2); p.z = 2
    d = Prop(door, 0, 1640, 1.0, z=5); d.x.k = [(0, 1500), (T - .25, 1500), (T, 800)]
    return Scene(D[2], bg=[(.8, hallway)], actors=[p, k, d, pow_(T, 560, 1200, 1.0)], vig=0, cam=Cam((480, 1230, 1.05), (480, 1230, 1.0), shake=(T, T + .4, 18)),
                 items=[big("PLAN A:", 0, 330, 200, until=T), big('"PLEASE?"', 0, 500, 240, YELLOW, until=T),
                        big("SLAM.", T, 385, 290, YELLOW), cap("(he has a lock now.)", T + .45, 570, 74, bg=WHITE)])


def s3():
    """PLAN B: a Christmas gift. The pigeon opens it: a heated penthouse on top of the tree. It moves in."""
    T, F = 1.5, 2.1
    t0 = tree(780, 1640, 1.15)
    ns = Prop(nest(), 780, 1640 - 580 * 1.15 - 10, .8, z=1.5); ns.s.k = [(0, 0.0), (T - .05, 0.0), (T + .3, .85), (T + .4, .8)]
    gb = Prop(box_prop("FOR YOU", "(from the dog)", 460, 300), 520, 1900, 1.15, z=4); gb.y.k = [(T, 1900), (T + .1, 1790), (T + .25, 1820)]
    k = DogKenji(KENJI, 170, 2010, .9, seed=.4); k.z = 3; k.at(-1, pose="present", expr="smile", talk=1.0).at(T, pose="point", expr="joy", talk=.6)
    k.look.k = [(0, (.9, -.2)), (T, (.9, -.9))]
    p = ShadesPigeon(1200, 1500, .55, flip=True, seed=.2); p.z = 6; p.flap = [(0, .7), (F, F + .8)]
    p.x.k = [(0, 1200), (.7, 560), (F, 560), (F + .8, 790)]; p.y.k = [(0, 1100), (.7, 1560), (F, 1560), (F + .5, 700), (F + .8, 960)]
    p.hidden = [(-9, 0)]
    return Scene(D[3], bg=[(.85, living)], actors=[t0, ns, gb, k, p, sparkle(T, 780, 900, seed=8)], vig=0, cam=Cam((480, 1230, 1.0), (520, 1180, 1.04)),
                 items=[big("PLAN B:", 0, 330, 200, until=T), big("A GIFT.", 0, 500, 250, YELLOW, until=T),
                        big("A PENTHOUSE.", T, 330, 210, YELLOW), cap("(top of the tree. heated.)", T + .5, 500, 66, bg=WHITE)])


def s4():
    """Mom walks in: the pigeon IS the tree star. Best star ever."""
    T = 1.2
    t0 = tree(560, 1700, 1.3)
    ns = Prop(nest(), 560, 1700 - 580 * 1.3 - 10, .9, z=1.5)
    p = ShadesPigeon(570, 1700 - 580 * 1.3 - 30, .6, flip=True, seed=.2); p.z = 1.6
    m = Human(MOM, 1300, 2020, .95, flip=True, seed=.3); m.z = 4; m.x.k = [(0, 1300), (.8, 860)]; m.walks = [(0, .8)]
    m.at(-1, pose="hips", expr="neutral").at(T, pose="cheer", expr="joy", talk=1.0); m.look.k = [(0, (-.8, -.9))]
    k = DogKenji(KENJI, 160, 2020, .9, seed=.4); k.z = 5; k.at(-1, pose="shrug", expr="smile").at(T + .9, pose="cheer", expr="joy", talk=.5)
    return Scene(D[4], bg=[(.85, living)], actors=[t0, ns, p, m, k, sparkle(T, 560, 900, seed=5)], vig=0, cam=Cam((480, 1180, 1.06), (480, 1220, 1.0)),
                 items=[big('MOM: "BEST TREE', T, 330, 200), big('STAR EVER!"', T, 500, 230, YELLOW), cap("(it bit her.)", T + .9, 690, 70, bg=WHITE)])


def s5():
    """His room again, sign crossed out. He flops on his own bed. He actually won."""
    k = Human(KENJI, 700, 1560, .85, seed=.4); k.z = 4; k.at(-1, pose="cheer", expr="joy", talk=1.0).at(1.4, pose="cheer", expr="smug")
    k.x.k = [(0, 120), (.6, 700)]; k.y.k = [(0, 1990), (.3, 1300), (.6, 1560), (.75, 1500), (.9, 1560)]; k.rot.k = [(0, -20), (.6, 0)]
    c = Cat(1040, 1560, .45, flip=True, hat="santa", seed=.3); c.z = 2; c.at(-1, expr="shock").at(1.4, expr="stare"); c.look.k = [(0, (-.9, 0))]
    return Scene(D[5], bg=[(.85, bedroom(True))], actors=[c, k], vig=0, cam=Cam((480, 1230, 1.0), (480, 1220, 1.05), shake=(.6, .85, 10)),
                 items=[big("MY ROOM!!", .3, 330, 260, YELLOW), cap("(he actually won. no catch.)", 1.0, 520, 64, bg=WHITE)])


def s6():
    """Loop: same yard, same framing. Now Mochi sulks by the doghouse, jealous. A pillow flies out at HIM."""
    T = D[6] - .5
    dh = Prop(doghouse("CAT"), 760, 1980, 1.0, z=2)
    c = Cat(360, 1990, .95, hat="santa", seed=.3); c.z = 3; c.at(-1, expr="stare").at(T + .1, expr="shock"); c.look.k = [(0, (.9, -.8)), (T, (0, -.9))]
    c.rot.k = [(i * .1, 3 if i % 2 else -3) for i in range(40)]
    pl = Prop(pillow, 0, 0, z=6); pl.hidden = [(-9, T - .5)]; pl.x.k = [(T - .5, WIN[0]), (T + .9, 380)]; pl.y.k = [(T - .5, WIN[1]), (T, 860)]; pl.rot.k = [(T - .5, 0), (T + .9, 300)]
    return Scene(D[6], bg=[(.9, yard)], actors=[dh, c, pl], fg=[SNF], vig=0, cam=Cam((480, 1225, 1.0), (480, 1230, 1.03)),
                 items=[big('CAT: "WHERE\'S', 0, 330, 210), big('MY GIFT?"', 0, 500, 230, YELLOW), cap("(he's jealous of a pigeon.)", .6, 690, 64, bg=WHITE),
                        CS(["WHAT SHOULD KENJI", "GIVE THE CAT?"], 1.3, 850, 78)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("silent_night", 0, .9, style="musicbox", bpm=120, minor=True); m.cue("jingle_bells", .9, s[1], style="sneaky", bpm=200)
    m.cue("deck_the_halls", s[1], s[1] + 1.9, style="sneaky", bpm=180); m.cue("we_wish_you", s[1] + 1.9, s[2], style="jolly", bpm=220)
    m.cue("god_rest_ye", s[2], s[2] + 1.5, style="musicbox", bpm=130); m.cue("carol_of_the_bells", s[2] + 1.5, s[3], style="tension", bpm=240)
    m.cue("joy_to_the_world", s[3], s[3] + 1.5, style="jolly", bpm=190); m.cue("joy_to_the_world", s[3] + 1.5, s[4], style="triumph", bpm=200)
    m.cue("silent_night", s[4], s[4] + 1.2, style="musicbox", bpm=140); m.cue("deck_the_halls", s[4] + 1.2, s[5], style="triumph", bpm=220)
    m.cue("jingle_bells", s[5], s[6], style="triumph", bpm=230)
    m.cue("silent_night", s[6], end, style="sneaky", bpm=150, minor=True)
    m.sfx("whoosh", .0, .6); m.sfx("boom", .9, .7); m.sting(1.3, "sad", .4)
    coo(m, s[1] + .5, .5); m.sfx("whoosh", s[1] + 1.8, .5); m.sfx("pop", s[1] + 2.25, .8); m.sting(s[1] + 2.4, "ding", .5)
    m.sting(s[2] + .4, "question", .4); m.sfx("slam", s[2] + 1.5, .9); coo(m, s[2] + 1.9, .5, 300)
    m.sfx("whoosh", s[3] + .1, .5); m.sfx("pop", s[3] + 1.5, .6); m.sting(s[3] + 1.5, "chime", .6); coo(m, s[3] + 2.4, .6, 400)
    m.sting(s[4] + 1.2, "fanfare", .6); coo(m, s[4] + 2.1, .7, 420); m.sfx("pop", s[4] + 2.15, .5)
    m.sfx("boom", s[5] + .6, .6); m.sting(s[5] + 1.0, "fanfare", .5)
    meow(m, s[6] + .3, .6); m.sting(s[6] + 1.3, "question", .4); m.sfx("whoosh", s[6] + D[6] - .5, .5)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep94", scenes, score, check="--check" in sys.argv)
