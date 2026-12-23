import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle
from ep94 import ShadesPigeon
from ep84 import burst, tag, slap, jig, show

# Part 97: HE OPENED A RIVAL SHOP. FORMAT: Pigeon rivalry. Pays off Part 96's tease (Kenji wants his stuff back, so he
# opens a rival shop across the street from the pigeon). He bought all his stock FROM the pigeon. Price war:
# $5, $2, $1, FREE, then the pigeon PAYS customers $1. Mom picks the pigeon (he pays). Both shops end at $0, a moth
# leaves Kenji's wallet. Meanwhile Mochi sits in a box between the stalls with a PETS $10 sign: a line around the block.
# Loop: same sunset street as frame 1, now Kenji and the pigeon are both waiting in the cat's line. Both lose; the cat wins.

D = [2.9, 2.7, 3.0, 3.0, 2.9, 3.3, 3.9]
SNB, SNF = Snow(70, seed=971), Snow(20, seed=972, near=True)
MINT, PINK, PEACH, PLUM, LILAC = (120, 230, 190), (255, 90, 160), (255, 185, 120), (110, 50, 130), (205, 190, 245)
CR = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
APRON = dict(KENJI, top=(250, 190, 40), top_sh=(215, 150, 20), hood=False)
PX, KX, BASE, SS = 200, 700, 1600, .55   # stall positions and scale


def street(cv, t):
    sky(cv, PEACH, (255, 110, 160), 0, 1450); clouds(cv, t, 360, a=80, speed=10, seed=4)
    cv.drawCircle(540, 1180, 150, fillp((255, 235, 150), 220))
    skyline(cv, t, 1330, 13, PLUM, (255, 220, 140))
    lamp_post(cv, t, 540, 1580, h=640)
    ground(cv, 1520, (248, 244, 255), LILAC); snow_piles(cv, 1520, seed=9)
    SNB(cv, t)


def stall(name1, name2, c1, c2, c3):
    def f(cv, t):
        for x in (-420, 420): draw(cv, rrect(x - 18, -700, x + 18, 0, 6), (120, 70, 40), w=6)
        for i in range(8):
            c = (c1, c2)[i % 2]; x0 = -460 + i * 115
            draw(cv, poly([(x0, -700), (x0 + 115, -700), (x0 + 115, -620), (x0 + 57, -590), (x0, -620)]), c, w=6)
        draw(cv, rrect(-470, -380, 470, 0, 10), c3, w=10)
        draw(cv, rrect(-470, -400, 470, -360, 8), shade(c3, .75), w=8)
        draw(cv, rrect(-310, -330, 310, -60, 14), WHITE, w=8)
        text(cv, name1, 0, -215, 84, INK, path=CR); text(cv, name2, 0, -100, 84, RED, path=CR)
    return f


def pstall(): return Prop(stall("PIGEON'S", "PRE-LOVED", MINT, PINK, (200, 120, 70)), PX, BASE, SS, z=1)
def kstall(): return Prop(stall("KENJI'S", "NEW GIFTS!", YELLOW, RED, (90, 150, 255)), KX, BASE, SS, z=1)


def sign_board(label, col=RED):
    def f(cv, t):
        cv.drawPath(poly([(-80, -190), (0, -260), (80, -190)], close=False), strokep(INK, 6))
        draw(cv, rrect(-150, -190, 150, -60, 14), col, w=8); text(cv, label, 0, -100, 76, WHITE, stroke=4)
    return f


def coin(cv, t):
    draw(cv, ell(0, 0, 44, 44), (255, 200, 40), w=6); text(cv, "$", 0, 18, 54, (180, 120, 20))


def coin_hand(cv, a, b, t):
    cv.save(); cv.translate(a[0], a[1] - 70); coin(cv, t); cv.restore()
    draw(cv, ell(a[0], a[1], 30, 30), (255, 222, 196), w=6)


def bill_hand(cv, a, b, t):
    cv.save(); cv.translate(a[0], a[1] - 70); cv.rotate(-12)
    draw(cv, rrect(-80, -40, 80, 40, 8), (130, 210, 110), w=6); text(cv, "$10", 0, 16, 48, (30, 100, 40))
    cv.restore(); draw(cv, ell(a[0], a[1], 30, 30), (255, 222, 196), w=6)


def moth(cv, t):
    w = 30 * abs(math.sin(t * 20))
    for d in (-1, 1): draw(cv, ell(d * 30, -10, 30, 12 + w * .6), (230, 220, 200), w=4)
    draw(cv, ell(0, 0, 12, 26), (150, 130, 110), w=3)


def pet_box(cv, t):
    draw(cv, rrect(-200, -190, 200, 0, 10), (230, 170, 100), w=9)
    draw(cv, poly([(-200, -190), (-260, -250), (-150, -250)]), (210, 150, 85), w=7)
    draw(cv, poly([(200, -190), (260, -250), (150, -250)]), (210, 150, 85), w=7)
    text(cv, "PETS $10", 0, -70, 70, INK, path=CR)


def soldout(t0):
    def f(cv, t):
        if t < t0: return
        k = min(1, (t - t0) / .15); s = 2.2 - 1.2 * k
        cv.save(); cv.scale(s, s); cv.rotate(-12)
        cv.drawPath(rrect(-250, -70, 250, 70, 14), strokep(RED, 14)); text(cv, "SOLD OUT", 0, 30, 96, RED)
        cv.restore()
    return Prop(f, 540, 1260, 1.0, z=8)


def host(x, y, s, flip=False):
    p = ShadesPigeon(x, y, s, flip=flip, seed=.2); p.z = 2; return p


def s0():
    """Hook: the pigeon flings a price tag across the street, it bonks Kenji mid-shout under his new OPEN sign."""
    T = .7
    p = host(PX + 30, 1430, .85); p.flap = [(-1, 9)]; p.y.k = [(i * .2, 1430 - (40 if i % 2 == 0 else 0)) for i in range(16)]
    k = Human(APRON, KX + 260, 1960, .78, flip=True, seed=.4); k.z = 3
    k.at(-1, pose="point", expr="angry", talk=T).at(T, pose="panic", expr="shock", talk=.8).at(T + 1.0, pose="point", expr="shout", talk=1.2)
    k.look.k = [(0, (-.9, 0))]
    tg = Prop(tag("$9.99", 220, 90, 60), 0, 0, 1.0, z=6); tg.x.k = [(-.5, PX + 80), (T, KX + 250), (T + .6, KX + 160)]
    tg.y.k = [(-.5, 1300), (T * .5, 1180), (T, 1400), (T + .6, 1900)]; tg.rot.k = [(-.5, -10), (T, 30), (T + .6, 400)]
    sg = Prop(sign_board("OPEN!"), KX - 40, 1330, .8, z=2); jig(sg, 6, .25, 14)
    return Scene(D[0], bg=[(.9, street)], actors=[pstall(), kstall(), sg, p, k, tg, pow_(T, KX + 250, 1400, .5)], fg=[SNF], vig=0,
                 cam=Cam((540, 1250, 1.0), (540, 1240, 1.04), shake=(T, T + .3, 14)),
                 items=[dict(big("HE OPENED A", 0, 330, 190), pop=False), dict(big("RIVAL SHOP.", 0, 500, 210, YELLOW), pop=False),
                        cap("(he bought the stock from the pigeon.)", 1.2, 680, 52, bg=WHITE)])


def s1():
    """Price war: split close-ups, price tags slap on faster and faster. $5, $2, $1, FREE!"""
    p = host(270, 1820, 1.25); p.flap = [(.8, 1.1), (1.9, 2.1)]
    k = Human(APRON, 800, 2250, 1.15, flip=True, seed=.4); k.z = 3
    k.at(-1, pose="hips", expr="smug").at(.5, pose="point", expr="intense", talk=.4).at(1.6, pose="cheer", expr="shout", talk=.8)
    k.look.k = [(0, (-.8, -.2))]
    seq = [("$5", 270, 0, .9, RED), ("$2", 800, .5, 1.6, RED), ("$1", 270, .9, 99, RED), ("FREE!", 800, 1.6, 99, (40, 170, 90))]
    tags = []
    for l, x, a, b, c in seq:
        q = slap(Prop(tag(l, 300, 130, 92, c), x, 1100, 1.0, z=6), a); q.hidden.append((b, 999)); tags.append(q)
    div = Prop(lambda cv, t: cv.drawRect(skia.Rect(-14, -1400, 14, 3000), fillp(WHITE)), 535, 0, 1.0, z=0)
    def bg(cv, t):
        cv.drawRect(skia.Rect(-600, -1000, 535, 3200), fillp((40, 200, 180))); cv.drawRect(skia.Rect(535, -1000, 2000, 3200), fillp((255, 140, 40)))
        for i in range(12): cv.drawCircle((i * 197) % 1080, 900 + (i * 331) % 1100, 40, fillp(WHITE, 40))
    return Scene(D[1], bg=[(1.0, bg)], actors=[div, p, k, *tags, pow_(1.6, 800, 1100, .5)], vig=0,
                 cam=Cam((540, 1250, 1.0), (540, 1250, 1.05), shake=(1.6, 1.8, 10)),
                 items=[big("PRICE WAR.", 0, 360, 220)])


def s2():
    """The pigeon's counter-offer: WE PAY YOU $1. Kenji keels over."""
    T = .5
    p = host(480, 1560, 1.35); p.flap = [(T, T + .6)]
    p.y.k = [(T, 1560), (T + .12, 1490), (T + .24, 1560)]
    k = Human(APRON, 900, 2100, .95, flip=True, seed=.4); k.z = 4
    k.at(-1, pose="hips", expr="smug").at(T + .2, pose="panic", expr="shock").at(1.6, pose="panic", expr="sleep")
    k.rot.k = [(0, 0), (1.5, 0), (1.9, -75), (9, -75)]; k.y.k = [(0, 2100), (1.5, 2100), (1.9, 2250), (9, 2250)]
    coins = []
    for i in range(7):
        c = Prop(coin, 0, 0, 1.3, z=5); c.hidden = [(-9, T)]
        c.x.k = [(T, 480), (T + 1.0, 120 + i * 140)]; c.y.k = [(T, 1300), (T + .45, 900 + (i % 3) * 80), (T + 1.4, 1950)]; c.rot.k = [(T, 0), (T + 1.4, 360)]
        coins.append(c)
    return Scene(D[2], bg=[(1.0, rays((150, 220, 50), (220, 255, 120), cy=1300))], actors=[p, *coins, k, pow_(T, 480, 1300, .8)], vig=0,
                 cam=Cam((540, 1260, 1.0), (540, 1240, 1.07), shake=(T, T + .3, 12)),
                 items=[big('"WE PAY YOU', T, 330, 200), big('$1."', T, 500, 240, YELLOW),
                        cap("(that's not how shops work.)", 1.6, 680, 60, bg=WHITE)])


def s3():
    """First customer: Mom walks right past Kenji's stall to the pigeon. 'HE PAYS ME, HONEY.'"""
    T = 1.4
    p = host(PX + 30, 1430, .85); p.at(-1)
    k = Human(APRON, KX + 260, 1960, .78, flip=True, seed=.4); k.z = 3
    k.at(-1, pose="wave", expr="joy", talk=.8).at(T, pose="beg", expr="sad", talk=.6); k.look.k = [(0, (.9, 0)), (.9, (-.9, 0))]
    m = Human(MOM, 1250, 1960, .78, flip=True, seed=.6); m.z = 4
    m.x.k = [(0, 1250), (T, 470), (9, 470)]; m.walks = [(0, T)]
    m.at(-1, pose="idle", expr="smile").at(T, pose="hold", expr="joy", talk=1.2); m.prop.set(T, coin_hand); m.look.k = [(0, (-.9, 0))]
    return Scene(D[3], bg=[(.9, street)], actors=[pstall(), kstall(), p, k, m, sparkle(T, 470, 1500, seed=5)], fg=[SNF], vig=0,
                 cam=Cam((560, 1250, 1.0), (520, 1250, 1.05)),
                 items=[big("FIRST CUSTOMER:", 0, 330, 160, until=T), big("MOM.", 0, 500, 230, YELLOW, until=T),
                        big('"HE PAYS ME,', T, 330, 200), big('HONEY."', T, 500, 220, YELLOW),
                        cap("(she picked the pigeon.)", T + .5, 680, 62, bg=WHITE)])


def s4():
    """Both broke: Kenji's wallet lets out a moth, the pigeon shakes an empty bread bag. BOTH SHOPS: $0."""
    T = 1.0
    k = Human(APRON, 300, 2150, 1.05, seed=.4); k.z = 3
    k.at(-1, pose="shrug", expr="sad").at(T, pose="facepalm", expr="sad"); k.look.k = [(0, (.4, -.6))]
    mt = Prop(moth, 0, 0, 1.4, z=6); mt.x.k = [(0, 330), (2.9, 640)]; mt.y.k = [(0, 1500), (1.0, 1200), (2.9, 900)]
    p = host(800, 1700, 1.0, flip=True); p.y.k = [(i * .25, 1700 - (25 if i % 2 else 0)) for i in range(14)]
    def bag(cv, t):
        cv.save(); cv.rotate(15 * math.sin(t * 9))
        draw(cv, poly([(-70, -130), (70, -130), (90, 60), (-90, 60)]), (240, 220, 180), w=6); text(cv, "BREAD", 0, -10, 40, (170, 110, 50))
        cv.restore()
    bg_ = Prop(bag, 820, 1250, 1.0, z=5)
    def bg(cv, t):
        sky(cv, (80, 70, 130), (40, 30, 80), 0, 1920)
        for i in range(10): cv.drawRect(skia.Rect(-200 + i * 160, 0, -130 + i * 160, 2200), fillp((100, 90, 160), 90))
    return Scene(D[4], bg=[(1.0, bg)], actors=[k, mt, p, bg_], fg=[SNF], vig=60,
                 cam=Cam((540, 1250, 1.05), (540, 1250, 1.0)),
                 items=[big("BOTH SHOPS:", 0, 330, 200), big("$0.", 0, 510, 260, RED),
                        cap("(even the moth left.)", T + .4, 690, 64, bg=WHITE)])


def s5():
    """Meanwhile the cat sat in a box between the stalls. PETS $10. A line: Gerald, Hana, Mom. SOLD OUT."""
    T = 1.7
    c = Cat(540, 1700, .62, hat="santa", seed=.3); c.z = 3; c.at(-1, expr="sleep").at(T, expr="smug")
    bx = Prop(pet_box, 540, 1850, .95, z=4)
    q = []
    for i, (st, x0, x1, sd) in enumerate(((HANA, 1300, 790, .7), (GERALD, 1500, 990, .8), (MOM, 1700, 1190, .6))):
        h = Human(st, x0, 1990, .68, flip=True, seed=sd); h.z = 5 + i
        h.x.k = [(0, x0), (1.3, x1), (9, x1)]; h.walks = [(0, 1.3)]
        h.at(-1, pose="hold", expr="joy", talk=.6 if i == 0 else 0); h.prop.set(-1, bill_hand); h.look.k = [(0, (-.9, 0))]
        q.append(h)
    return Scene(D[5], bg=[(.9, street)], actors=[pstall(), kstall(), c, bx, *q, soldout(T + .2), pow_(T + .2, 540, 1260, .8)], fg=[SNF], vig=0,
                 cam=Cam((620, 1300, 1.02), (640, 1290, 1.08), shake=(T + .2, T + .45, 12)),
                 items=[big("MEANWHILE,", 0, 330, 190, until=T), big("THE CAT OPENED", 0, 490, 170, YELLOW, until=T), big("A SHOP.", 0, 650, 200, YELLOW, until=T),
                        big("A LINE", T, 330, 200), big("AROUND THE BLOCK.", T, 490, 150, YELLOW),
                        cap("(he never even woke up.)", T + .5, 660, 60, bg=WHITE)])


def s6():
    """Loop: frame-1 street. Now Kenji AND the pigeon wait in the cat's line, cash in hand."""
    p = host(PX + 30, 1430, .85); p.flap = [(-1, 9)]; p.y.k = [(i * .2, 1430 - (40 if i % 2 == 0 else 0)) for i in range(22)]
    c = Cat(540, 1700, .62, hat="santa", seed=.3); c.z = 3; c.at(-1, expr="smug")
    bx = Prop(pet_box, 540, 1850, .95, z=4)
    k = Human(APRON, KX + 260, 1960, .78, flip=True, seed=.4); k.z = 5
    k.at(-1, pose="hold", expr="worried", talk=1.0).at(1.8, pose="beg", expr="sad"); k.prop.set(-1, bill_hand); k.look.k = [(0, (-.9, .2))]
    pc = Prop(coin, 0, 0, 1.0, z=6); pc.x.k = [(0, PX + 150)]; pc.y.k = [(i * .2, 1290 - (40 if i % 2 == 0 else 0)) for i in range(22)]
    sg = Prop(sign_board("CLOSED", (120, 120, 140)), KX - 40, 1330, .8, z=2); jig(sg, 6, .25, 18)
    return Scene(D[6], bg=[(.9, street)], actors=[pstall(), kstall(), sg, p, pc, c, bx, k], fg=[SNF], vig=0,
                 cam=Cam((540, 1240, 1.0), (540, 1250, 1.04)),
                 items=[big("NOW THEY'RE", 0, 330, 190), big("IN LINE TOO.", 0, 500, 200, YELLOW),
                        cap("(both lost. the cat won.)", .8, 670, 60, bg=WHITE),
                        CS(["WHO WOULD YOU", "BUY FROM?"], 1.8, 850, 76)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("god_rest_ye", 0, s[1], style="jolly", bpm=214)
    m.cue("jingle_bells", s[1], s[2], style="tension", bpm=250)
    m.cue("joy_to_the_world", s[2], s[2] + 1.6, style="triumph", bpm=210); m.cue("silent_night", s[2] + 1.6, s[3], style="musicbox", bpm=110, minor=True)
    m.cue("we_wish_you", s[3], s[4], style="sneaky", bpm=200)
    m.cue("silent_night", s[4], s[5], style="musicbox", bpm=80, minor=True)
    m.cue("carol_of_the_bells", s[5], s[5] + 1.7, style="sneaky", bpm=220); m.cue("deck_the_halls", s[5] + 1.7, s[6], style="triumph", bpm=224)
    m.cue("god_rest_ye", s[6], end, style="jolly", bpm=214)
    m.sfx("whoosh", 0, .4); m.sfx("boom", .7, .5); coo(m, .3, .5); m.sting(1.2, "ding", .4)
    for i, tt in enumerate((0, .5, .9, 1.6)): m.sfx("pop", s[1] + tt, .5); m.sting(s[1] + tt, "chime", .3 + .05 * i)
    m.sting(s[1] + 1.6, "fanfare", .5)
    m.sfx("boom", s[2] + .5, .6); coo(m, s[2] + .6, .6); m.sting(s[2] + 1.6, "sad", .6); m.sfx("whoosh", s[2] + 1.6, .4)
    m.sting(s[3] + 1.4, "chime", .5); coo(m, s[3] + 1.6, .5); m.sting(s[3] + 1.9, "sad", .4)
    m.sting(s[4] + .2, "sad", .5); m.sfx("whoosh", s[4] + 1.2, .3)
    meow(m, s[5] + 1.7, .5); m.sfx("boom", s[5] + 1.9, .6); m.sting(s[5] + 1.9, "fanfare", .5)
    m.sting(s[6] + .8, "ding", .5); meow(m, s[6] + 1.2, .4); m.sting(s[6] + 1.8, "question", .4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep97", scenes, score, check="--check" in sys.argv)
