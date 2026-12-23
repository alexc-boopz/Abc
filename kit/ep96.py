import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle
from ep94 import ShadesPigeon
from ep80 import kitchen
from ep84 import burst, tag, slap, jig

# Part 96: USED GIFTS. HALF PRICE. FORMAT: Infomercial. Pays off Part 95's tease (the pigeon opens a real Christmas
# shop, Mom is the first customer). The pigeon's late-night TV ad for PIGEON'S PRE-LOVED GIFTS, Kenji as the paid
# "happy customer": snow in a jar (it's water), Mochi gift wrap (the cat comes with the box), first caller Mom buys
# EVERYTHING, fine print says every gift came from Kenji's room, the self-lighting tree blows the studio fuses on air.
# Loop: same studio, Mom gives Kenji his own socks for Christmas. Mom wins.

D = [2.9, 3.2, 3.2, 3.0, 3.1, 3.2, 4.2]
SNF = Snow(26, seed=962, near=True)
MAG, PURP, LIME, SKY, SOCK = (255, 60, 150), (90, 40, 170), (170, 240, 60), (90, 200, 255), (60, 190, 120)
SWEATER = dict(KENJI, top=(40, 170, 110), top_sh=(25, 130, 85), hood=False)


def studio(dark=False):
    r = rays((255, 70, 150), (255, 150, 200), cy=1050)
    def f(cv, t):
        r(cv, t)
        # TV studio set: neon sign, string lights, a tree, snow machine flakes
        string_lights(cv, t, [(-80, 880), (300, 930), (700, 910), (1200, 870)], sag=40)
        xmas_tree(cv, t, 900, 1640, .85)
        ground(cv, 1640, PURP, (60, 25, 120))
        for i in range(10): cv.drawRect(skia.Rect(-100 + i * 140, 1640, -40 + i * 140, 2100), fillp((110, 55, 200)))
        draw(cv, rrect(150, 1380, 820, 1660, 14), LIME, w=10)  # counter
        draw(cv, rrect(130, 1350, 840, 1400, 10), (120, 200, 40), w=8)
        text(cv, "PRE-LOVED GIFTS", 485, 1545, 82, PURP)
    return f


def gift(c, rib=WHITE, w=150):
    def f(cv, t):
        draw(cv, rrect(-w / 2, -w / 2, w / 2, w / 2, 8), c, w=7)
        cv.drawRect(skia.Rect(-12, -w / 2, 12, w / 2), fillp(rib)); cv.drawRect(skia.Rect(-w / 2, -12, w / 2, 12), fillp(rib))
        for d in (-1, 1): draw(cv, ell(d * 30, -w / 2 - 16, 30, 18), rib, w=5)
    return f


def jar_hand(water=False):
    def f(cv, a, b, t):
        cv.save(); cv.translate(a[0], a[1] - 120)
        draw(cv, rrect(-95, -150, 95, 120, 30), (220, 245, 255), w=8)
        if water:
            lv = -10 + 14 * math.sin(t * 9)
            cv.drawPath(blob([(-85, lv), (0, lv - 18 * math.sin(t * 7)), (85, lv), (85, 110), (-85, 110)]), fillp((70, 160, 255), 200))
        else:
            cv.drawPath(blob([(-85, 40), (-40, -20), (40, -30), (85, 30), (85, 110), (-85, 110)]), fillp(WHITE))
            for i in range(9):
                x = -70 + (i * 37) % 140; y = -130 + ((i * 53 + t * 60) % 160); cv.drawCircle(x, y, 9, fillp(WHITE))
        draw(cv, rrect(-105, -185, 105, -140, 10), RED, w=6)
        cv.restore(); draw(cv, ell(a[0], a[1], 30, 30), (255, 222, 196), w=6)
    return f


def box_front(cv, t):
    draw(cv, rrect(-260, -300, 260, 0, 10), (255, 80, 80), w=10)
    cv.drawRect(skia.Rect(-24, -300, 24, 0), fillp(YELLOW)); cv.drawRect(skia.Rect(-260, -170, 260, -126), fillp(YELLOW))
    text(cv, "MOCHI WRAP", 0, -40, 64, WHITE, stroke=5)


def lid(cv, t):
    draw(cv, rrect(-290, -70, 290, 0, 10), (230, 60, 60), w=10); cv.drawRect(skia.Rect(-24, -70, 24, 0), fillp(YELLOW))
    for d in (-1, 1): draw(cv, ell(d * 60, -100, 64, 38), YELLOW, w=7)


def sock(c=SOCK):
    def f(cv, t):
        draw(cv, blob([(-40, -170), (40, -170), (44, 10), (110, 40), (120, 100), (40, 110), (-40, 60)]), c, w=8)
        draw(cv, rrect(-48, -190, 48, -140, 10), WHITE, w=6)
        for y in (-100, -40): cv.drawRect(skia.Rect(-38, y, 40, y + 18), fillp(RED))
        cv.drawCircle(60, 70, 14, fillp((255, 222, 196)))  # a hole
    return f


def phone_hand(cv, a, b, t):
    cv.save(); cv.translate(a[0] - 10, a[1] - 60); cv.rotate(-15)
    draw(cv, rrect(-40, -80, 40, 80, 14), INK, w=0); cv.drawRect(skia.Rect(-30, -66, 30, 60), fillp((140, 220, 255)))
    cv.restore(); draw(cv, ell(a[0], a[1], 30, 30), (255, 222, 196), w=6)


def bars(t0):
    def f(cv, t):
        if t < t0: return
        cs = [WHITE, YELLOW, SKY, LIME, MAG, RED, (40, 40, 200)]
        for i, c in enumerate(cs): cv.drawRect(skia.Rect(-600 + i * 330, -1400, -270 + i * 330, 2600), fillp(c))
    return Prop(f, 0, 0, 1.0, z=20)


def black(t0, t1):
    def f(cv, t):
        if t0 <= t < t1: cv.drawRect(skia.Rect(-800, -1400, 2400, 3000), fillp(INK))
    return Prop(f, 0, 0, 1.0, z=19)


def host(x=640, y=1370, s=1.0, flip=True):
    p = ShadesPigeon(x, y, s, flip=flip, seed=.2); p.z = 2.5; return p


def s0():
    """Hook: the pigeon slams the counter, gifts burst into the air, Kenji (paid customer) screams with joy."""
    p = host(); p.y.k = [(i * .18, 1360 - (70 if i % 2 == 0 else 0)) for i in range(18)]; p.flap = [(-1, 9)]
    k = Human(SWEATER, 250, 1990, 1.0, seed=.4); k.z = 4; k.at(-1, pose="cheer", expr="joy", talk=2.5); jig(k, 4, .2, 16)
    k.look.k = [(0, (.8, -.4))]
    gs = []
    for i, (c, dx, dy) in enumerate(((SKY, -330, -760), (YELLOW, 40, -940), (LIME, 300, -700), (RED, 420, -1000))):
        g = Prop(gift(c), 0, 0, 1.0, z=5); g.x.k = [(-.5, 560), (1.6, 560 + dx)]; g.y.k = [(-.5, 1400), (.3, 1400 + dy * .75), (1.6, 1400 + dy)]
        g.rot.k = [(-.5, 0), (1.6, 300 * (1 if i % 2 else -1))]; gs.append(g)
    b = Prop(burst("$9.99", 120, 165), 830, 1180, 1.0, z=6); jig(b, 8, .25, 14)
    return Scene(D[0], bg=[(.9, studio())], actors=[p, k, *gs, b], fg=[SNF], vig=0, cam=Cam((480, 1230, 1.06), (480, 1225, 1.0), shake=(0, .35, 14)),
                 items=[dict(big("USED GIFTS!", 0, 330, 220), pop=False), dict(big("HALF PRICE!", 0, 500, 220, YELLOW), pop=False),
                        cap("(the pigeon is on TV now.)", .9, 680, 62, bg=WHITE)])


def s1():
    """Product 1: snow in a jar. It's water."""
    T = 1.5
    k = Human(SWEATER, 420, 1990, 1.05, seed=.4); k.z = 4
    k.at(-1, pose="present", expr="joy", talk=1.2).at(T, pose="present", expr="shock", talk=.5)
    k.prop.set(-1, jar_hand(False)); k.prop.set(T, jar_hand(True)); k.look.k = [(0, (0, -.3)), (T, (.6, -.8))]
    p = host(880, 1370, .85); p.z = 2.5
    b = Prop(burst("$19.99", 96, 160), 820, 1060, 1.0, z=6); jig(b, 8, .25, 14)
    return Scene(D[1], bg=[(.9, studio())], actors=[p, k, b, pow_(T, 600, 1300, .6)], fg=[SNF], vig=0, cam=Cam((480, 1230, 1.0), (470, 1250, 1.07)),
                 items=[big("SNOW IN A JAR!", 0, 380, 200, until=T), big("IT'S WATER.", T, 330, 220, YELLOW), cap("(it melted.)", T + .4, 510, 80, bg=WHITE)])


def s2():
    """BUT WAIT, THERE'S MORE: Mochi gift wrap. The cat comes with the box."""
    T = 1.5
    c = Cat(480, 1540, .85, hat="santa", seed=.3); c.z = 3; c.at(-1, expr="stare").at(T, expr="smug")
    c.y.k = [(0, 1700), (.4, 1700), (.6, 1520), (9, 1520)]
    bf = Prop(box_front, 480, 1660, 1.0, z=4)
    ld = Prop(lid, 0, 0, 1.0, z=5); ld.x.k = [(0, 480), (.45, 480), (.9, 760), (9, 760)]
    ld.y.k = [(0, 1380), (.45, 1380), (.7, 1120), (.95, 1650), (9, 1650)]; ld.rot.k = [(0, 0), (.45, 0), (.95, 70), (9, 70)]
    k = Human(SWEATER, 140, 2010, .9, seed=.4); k.z = 6; k.at(-1, pose="present", expr="smile", talk=1.0).at(T, pose="facepalm", expr="sad")
    k.look.k = [(0, (.9, -.3))]
    return Scene(D[2], bg=[(.9, studio())], actors=[c, bf, ld, k, pow_(.45, 480, 1380, .6)], fg=[SNF], vig=0, cam=Cam((480, 1250, 1.05), (480, 1240, 1.0), shake=(.45, .7, 12)),
                 items=[big("BUT WAIT!", 0, 330, 220, until=T), big("MOCHI GIFT WRAP!", 0, 500, 160, YELLOW, until=T),
                        big("THE CAT COMES", T, 330, 190), big("WITH THE BOX.", T, 500, 200, YELLOW), cap("(no returns.)", T + .5, 660, 70, bg=WHITE)])


def s3():
    """First caller: Mom, in her kitchen, buys everything."""
    T = 1.2
    m = Human(MOM, 430, 1990, 1.05, seed=.6); m.z = 3
    m.at(-1, pose="phone", expr="smile", talk=1.0).at(T, pose="phone", expr="shout", talk=1.5)
    m.prop.set(-1, phone_hand); m.look.k = [(0, (.4, -.3))]; m.y.k = [(T, 1990), (T + .15, 1930), (T + .3, 1990)]
    rings = Prop(lambda cv, t: [cv.drawPath(ell(0, 0, 50 + 40 * ((t * 2 + i / 3) % 1) * 3, 50 + 40 * ((t * 2 + i / 3) % 1) * 3), strokep(YELLOW, 8)) for i in range(3)] if t < T else None, 640, 1180, 1.0, z=2)
    return Scene(D[3], bg=[(.9, kitchen)], actors=[rings, m, sparkle(T, 700, 1250, seed=3)], vig=0, cam=Cam((480, 1230, 1.0), (480, 1220, 1.06)),
                 items=[big("FIRST CALLER:", 0, 330, 190), big("MOM.", 0, 500, 230, YELLOW),
                        big('"I\'LL TAKE IT ALL!"', T, 690, 150, WHITE)])


def s4():
    """Fine print: every gift came from Kenji's room. 'THOSE ARE MY SOCKS!'"""
    T = 1.4
    k = Human(SWEATER, 450, 2150, 1.35, seed=.4); k.z = 3
    k.at(-1, pose="think", expr="worried").at(T, pose="panic", expr="shout", talk=1.4); k.look.k = [(0, (.2, .9)), (T, (0, 0))]
    socks = []
    for i, (dx, c) in enumerate(((-340, SOCK), (320, RED), (-120, SKY))):
        s = Prop(sock(c), 0, 0, 1.0, z=5); s.hidden = [(-9, T)]
        s.x.k = [(T, 480), (T + 1.2, 480 + dx)]; s.y.k = [(T, 1500), (T + .5, 950 + i * 70), (T + 1.6, 1250)]; s.rot.k = [(T, 0), (T + 1.6, 200 * (1 if i % 2 else -1))]
        socks.append(s)
    fine = Prop(lambda cv, t: (draw(cv, rrect(-380, -38, 380, 38, 10), WHITE, w=5), text(cv, "*ALL GIFTS FROM KENJI'S ROOM", 0, 14, 46, INK)) if t < T + .2 else None, 470, 1460, 1.0, z=6)
    return Scene(D[4], bg=[(.9, rays((60, 140, 255), (130, 200, 255)))], actors=[k, fine, *socks, pow_(T, 470, 1300, .8)], vig=0,
                 cam=Cam((480, 1240, 1.0), (480, 1240, 1.05), shake=(T, T + .35, 16)),
                 items=[big("READ THE", 0, 330, 210, until=T), big("FINE PRINT.", 0, 500, 210, YELLOW, until=T),
                        big('"THOSE ARE', T, 330, 210), big('MY SOCKS!"', T, 500, 230, YELLOW)])


def s5():
    """Live demo: the self-lighting tree. It blows every fuse on air."""
    T = 1.6
    def tr(cv, t):
        xmas_tree(cv, t, 0, 0, 1.6)
        if t > T - .3:
            for i in range(10):
                a = i * .63 + t * 4; r = 160 + 90 * ((t * 3 + i * .3) % 1)
                cv.drawCircle(r * math.cos(a), -500 + r * math.sin(a), 12, fillp(YELLOW))
    tp = Prop(tr, 560, 1650, 1.0, z=2); jig(tp, 3, .06, 50, 0); tp.rot.k = [(0, 0), (T - .5, 0)] + [(T - .5 + i * .05, 3 if i % 2 else -3) for i in range(10)]
    p = host(250, 1640, .85, flip=False); p.z = 4; p.at(-1)
    p.y.k = [(T, 1640), (T + .1, 1560), (T + .25, 1640)]
    btn = Prop(lambda cv, t: (draw(cv, rrect(-90, -40, 90, 40, 10), INK, w=0), draw(cv, ell(0, -40, 60, 30), RED, w=6)), 120, 1560, 1.0, z=5)
    return Scene(D[5], bg=[(.9, studio())], actors=[tp, p, btn, pow_(T - .1, 560, 1150, 1.4), black(T, T + .35), bars(T + .35)], fg=[SNF], vig=0,
                 cam=Cam((480, 1230, 1.0), (480, 1210, 1.08), shake=(T - .5, T, 10)),
                 items=[big("LIVE DEMO:", 0, 330, 200, until=T), big("SELF-LIGHTING TREE!", 0, 500, 140, YELLOW, until=T),
                        dict(big("TECHNICAL", T + .35, 380, 200, WHITE), pop=False), dict(big("DIFFICULTIES.", T + .35, 550, 190, RED), pop=False)])


def s6():
    """Loop: back in the studio, same framing as frame 1. Mom gives Kenji his own socks for Christmas."""
    p = host(); p.y.k = [(i * .18, 1360 - (70 if i % 2 == 0 else 0)) for i in range(26)]; p.flap = [(-1, 9)]
    k = Human(SWEATER, 250, 1990, 1.0, seed=.4); k.z = 4; k.at(-1, pose="hold", expr="joy", talk=1.5).at(1.6, pose="cheer", expr="joy", talk=1.5)
    k.look.k = [(0, (.8, -.4))]
    s = Prop(sock(), 420, 1720, .9, z=5); s.y.k = [(0, 1760), (.4, 1720), (1.6, 1720), (1.9, 1150), (9, 1150)]; s.x.k = [(0, 420), (1.6, 420), (1.9, 560), (9, 560)]; s.rot.k = [(0, -10), (1.6, -10), (2.2, 350)]
    m = Human(MOM, 1250, 1990, .9, flip=True, seed=.6); m.z = 3; m.x.k = [(0, 1250), (.8, 760), (9, 760)]; m.walks = [(0, .8)]
    m.at(-1, pose="present", expr="smug", talk=1.0); m.look.k = [(0, (-.9, 0))]
    c = Cat(900, 1640, .5, flip=True, hat="santa", seed=.3); c.z = 2; c.at(-1, expr="stare")
    b = Prop(burst("$9.99", 120, 165), 830, 1180, 1.0, z=1); jig(b, 8, .25, 18); b.hidden = [(1.5, 99)]
    return Scene(D[6], bg=[(.9, studio())], actors=[b, p, c, m, k, s], fg=[SNF], vig=0, cam=Cam((480, 1225, 1.0), (480, 1230, 1.06)),
                 items=[big("MOM'S GIFT TO KENJI:", 0, 330, 150), big("HIS OWN SOCKS.", 0, 480, 190, YELLOW),
                        cap("(mom wins. she always wins.)", .7, 640, 60, bg=WHITE),
                        CS(["BEST RE-GIFT", "YOU EVER GOT?"], 1.6, 830, 78)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("we_wish_you", 0, s[1], style="jolly", bpm=232)
    m.cue("jingle_bells", s[1], s[1] + 1.5, style="triumph", bpm=200); m.cue("silent_night", s[1] + 1.5, s[2], style="musicbox", bpm=120, minor=True)
    m.cue("deck_the_halls", s[2], s[2] + 1.5, style="triumph", bpm=220); m.cue("carol_of_the_bells", s[2] + 1.5, s[3], style="sneaky", bpm=210)
    m.cue("joy_to_the_world", s[3], s[4], style="jolly", bpm=204)
    m.cue("god_rest_ye", s[4], s[4] + 1.4, style="sneaky", bpm=170, minor=True); m.cue("carol_of_the_bells", s[4] + 1.4, s[5], style="tension", bpm=260)
    m.cue("deck_the_halls", s[5], s[5] + 1.6, style="tension", bpm=240); m.cue("silent_night", s[5] + 1.95, s[6], style="musicbox", bpm=100, minor=True)
    m.cue("we_wish_you", s[6], end, style="jolly", bpm=232)
    m.sfx("boom", 0, .5); m.sting(.2, "fanfare", .5); coo(m, .9, .6); m.sfx("pop", 1.2, .4)
    m.sting(s[1] + 1.5, "sad", .5); m.sfx("pop", s[1] + 1.5, .5)
    m.sting(s[2] + .1, "fanfare", .5); m.sfx("boom", s[2] + .45, .5); meow(m, s[2] + 1.6, .5)
    m.sting(s[3] + .2, "chime", .5); m.sting(s[3] + .6, "chime", .4); m.sting(s[3] + 1.2, "ding", .6)
    m.sting(s[4] + .5, "question", .4); m.sfx("boom", s[4] + 1.4, .6); m.sfx("whoosh", s[4] + 1.5, .5)
    m.sfx("pop", s[5] + .6, .4); coo(m, s[5] + .9, .6); m.sfx("boom", s[5] + 1.6, .8); m.sting(s[5] + 1.95, "sad", .6)
    m.sfx("whoosh", s[6], .5); m.sting(s[6] + .6, "chime", .5); meow(m, s[6] + 1.4, .5); m.sting(s[6] + 1.6, "question", .4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep96", scenes, score, check="--check" in sys.argv)
