import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle

# Part 107: I WANT A REFUND. FORMAT: Pigeon rivalry. Pays off Part 106's tease ("the pigeon tries to return the fish
# for store credit"). Christmas afternoon at Kenji's living-room RETURNS desk. The pigeon slams down the half-eaten
# fish. Kenji: "RECEIPT?" The pigeon unrolls a 9-foot receipt. Kenji: "IT'S BEEN EATEN!" The pigeon's lawyer walks in:
# Mochi, in glasses and a tie (paid in fish). Mom: "the customer is always right." Kenji gives store credit, and the
# pigeon uses it to buy the whole desk: the RETURNS sign flips to PIGEON'S. Loop: frame-1 framing, now Kenji is the
# customer slamming down his own half-eaten fish; the pigeon says NO RECEIPT. Prompt: refund him? Pigeon wins.

D = [3.0, 3.3, 3.4, 3.2, 3.6, 3.6]
FLY = 1720
TOP = FLY - 210            # counter top
SNF = Snow(22, seed=1071, near=True)
MUST, MAROON, TEAL, CREAM = (226, 172, 58), (120, 30, 52), (30, 140, 130), (255, 240, 210)
SIGN = {"label": "RETURNS"}


def store(cv, t):
    """Mustard wall with maroon diamonds, checkered floor, RETURNS banner, tree, lights, snowy window."""
    room(cv, t, wall=MUST, floor=(70, 60, 80), y=FLY - 140, window=True, night=False)
    for i in range(9):
        for j in range(6):
            x, y = 40 + i * 130 + (j % 2) * 65, 110 + j * 160
            draw(cv, poly([(x, y - 30), (x + 22, y), (x, y + 30), (x - 22, y)]), MAROON, w=0, a=110)
    for i in range(-4, 14):
        for j in range(4):
            if (i + j) % 2 == 0:
                y0 = FLY - 140 + j * 120
                cv.drawRect(skia.Rect(i * 100, y0, i * 100 + 100, y0 + 120), fillp(CREAM, 200))
    string_lights(cv, t, [(20, 160), (540, 230), (1060, 160)], sag=34, n_per=7, seed=17)
    xmas_tree(cv, t, 980, FLY - 140, .62)


def counter(cv, t):
    """The RETURNS desk: teal counter with a sign on a pole. Origin = floor centre."""
    draw(cv, rrect(-400, -210, 400, 0, 10), TEAL, w=8)
    draw(cv, rrect(-430, -240, 430, -200, 10), shade(TEAL, 1.3), w=7)
    draw(cv, rrect(-300, -170, 300, -50, 16), CREAM, w=6)
    lab = SIGN["label"]
    text(cv, lab, 0, -110, 92 if len(lab) < 8 else 84, MAROON if lab == "RETURNS" else (40, 90, 180))


def counter_prop(flip_at=None):
    def f(cv, t):
        SIGN["label"] = "PIGEON'S" if flip_at is not None and t >= flip_at else "RETURNS"
        counter(cv, t)
    return Prop(f, 540, FLY, 1.0, z=5)


def fish(cv, t, eaten=True):
    """Half-eaten fish: front half body, back half just bones, tail intact."""
    w = 6 * math.sin(t * 9)
    draw(cv, poly([(-100, 0), (-160, -50 + w), (-160, 50 + w)]), (90, 170, 230), w=6)
    cv.drawPath(poly([(-110, 0), (0, 0)], close=False), strokep(WHITE, 14))
    cv.drawPath(poly([(-110, 0), (0, 0)], close=False), strokep(INK, 4))
    for k in range(4):
        x = -90 + k * 24
        cv.drawPath(poly([(x, -40), (x + 6, 0), (x, 40)], close=False), strokep(INK, 11))
        cv.drawPath(poly([(x, -40), (x + 6, 0), (x, 40)], close=False), strokep(WHITE, 6))
    cv.save(); cv.clipRect(skia.Rect(-14, -80, 140, 80))
    draw(cv, ell(0, 0, 120, 60), (120, 200, 250), w=7)
    cv.restore()
    for k in range(3):   # bite edge
        draw(cv, ell(-14, -36 + k * 36, 14, 18), (120, 200, 250), w=5)
    cv.drawPath(ell(60, -8, 12, 12), fillp(INK)); cv.drawCircle(64, -12, 4, fillp(WHITE))


BG_HOLE = MUST


def receipt(t0, x, y):
    """A long receipt unrolling from the counter down to the floor and off to the right."""
    def f(cv, t):
        u = max(0, min(1, (t - t0) / .7))
        if u <= 0:
            return
        L = 1100 * smooth(u)
        cv.save(); cv.translate(x, y); cv.rotate(14)
        draw(cv, rrect(0, -40, L, 40, 4), WHITE, w=5)
        for k in range(int(L // 60)):
            cv.drawPath(poly([(20 + k * 60, -16), (50 + k * 60, -16)], close=False), strokep((150, 150, 160), 5))
            cv.drawPath(poly([(20 + k * 60, 10), (44 + k * 60, 10)], close=False), strokep((150, 150, 160), 5))
        draw(cv, ell(L, 0, 26, 44), (235, 235, 240), w=5)
        cv.restore()
    return Prop(f, 0, 0, z=8)


def card(cv, t):
    draw(cv, rrect(-110, -70, 110, 70, 14), (240, 60, 120), w=6)
    text(cv, "STORE", 0, -16, 44, WHITE); text(cv, "CREDIT", 0, 34, 44, YELLOW)


def card_in_hand(cv, hr, hl, t):
    cv.save(); cv.translate(hr[0] + 60, hr[1] - 30); cv.scale(.8, .8); card(cv, t); cv.restore()


def scales(cv, t):
    """Lawyer's briefcase."""
    draw(cv, rrect(-80, -110, 80, 0, 12), (110, 70, 40), w=6)
    draw(cv, rrect(-30, -140, 30, -108, 10), (110, 70, 40), w=5)
    cv.drawPath(poly([(-80, -60), (80, -60)], close=False), strokep(INK, 5))


def s0():
    """Hook: the pigeon swoops onto the counter and slams down a half-eaten fish; Kenji jumps back."""
    T = .5
    k = Human(KENJI, 360, FLY - 60, .66, seed=.4); k.z = 3
    k.at(-1, pose="panic", expr="shock").at(1.6, pose="shrug", expr="worried", talk=.6)
    k.look.k = [(0, (.4, -.6)), (T, (0, .3)), (1.6, (.8, 0))]
    k.y.k = [(0, FLY - 60), (T, FLY - 60), (T + .15, FLY - 120), (T + .35, FLY - 60)]
    p = Pigeon(0, 0, .62, flip=True, seed=.2); p.z = 7; p.flap = [(-1, T + .1)]; p.expr.k = [(0, "angry")]
    p.x.k = [(0, 1000), (T, 830)]; p.y.k = [(0, TOP - 420), (T, TOP - 30)]
    f = Prop(fish, 0, 0, .8, z=8)
    f.x.k = [(0, 860), (T, 640)]; f.y.k = [(0, TOP - 330), (T, TOP - 70)]; f.rot.k = [(0, -40), (T, 0), (T + .1, 8), (T + .25, 0)]
    return Scene(D[0], bg=[(.9, store)], actors=[k, counter_prop(), p, f, pow_(T, 600, TOP - 80, .5)], fg=[SNF], vig=40,
                 cam=Cam((560, 1330, 1.28), (560, 1340, 1.34), shake=(T, T + .3, 12)),
                 items=[dict(big("I WANT A REFUND.", 0, 330, 175), pop=False),
                        dict(cap("(it's half eaten.)", 0, 520, 66, bg=WHITE), pop=False),
                        cap("- the pigeon, on christmas", 1.4, 640, 54, bg=YELLOW)])


def s1():
    """Close-up: Kenji smugly asks for a receipt. The pigeon unrolls a 9-foot one."""
    T = 1.2
    k = Human(KENJI, 300, FLY + 420, 1.0, seed=.4); k.z = 4
    k.at(-1, pose="point", expr="smug", talk=.8).at(T + .3, pose="panic", expr="shock")
    k.look.k = [(0, (.9, 0)), (T + .3, (.5, .6))]
    p = Pigeon(820, FLY - 80, .75, flip=True, seed=.2); p.z = 5; p.expr.k = [(0, "angry")]; p.flap = [(T, T + .5)]
    return Scene(D[1], bg=[(1.0, rays((150, 210, 40), (220, 250, 120), 540, 1300))],
                 actors=[k, p, receipt(T, 700, FLY - 240), pow_(T + .1, 760, FLY - 280, .45)], vig=30,
                 cam=Cam((540, 1300, 1.0), (560, 1300, 1.06), shake=(T, T + .3, 8)),
                 items=[big("\"RECEIPT?\"", 0, 330, 190, until=T + .2), big("HE HAD ONE.", T + .2, 330, 185, YELLOW),
                        cap("(9 feet long.)", T + .9, 520, 66, bg=WHITE)])


def s2():
    """Kenji: IT'S BEEN EATEN! The pigeon's lawyer walks in: Mochi in glasses and a tie, with a briefcase."""
    T = 1.0
    k = Human(KENJI, 380, FLY - 60, .66, seed=.4); k.z = 3
    k.at(-1, pose="panic", expr="shout", talk=.9).at(T + .6, pose="facepalm", expr="sad")
    k.look.k = [(0, (.6, .2)), (T, (.9, -.1))]
    p = Pigeon(820, TOP - 30, .62, flip=True, seed=.2); p.z = 7; p.expr.k = [(0, "angry")]
    f = Prop(fish, 650, TOP - 70, .8, z=8)
    c = Cat(0, 0, .5, flip=True, hat="santa", acc=("glasses", "tie"), seed=.3); c.z = 8
    c.x.k = [(0, 1250), (T, 1250), (T + .9, 920)]; c.y.k = [(0, TOP - 20), (T + .9, TOP - 20)]
    c.at(T, walk=.9).at(-1, expr="smug"); c.look.k = [(0, (-.9, 0))]
    b = Prop(scales, 0, 0, .7, z=9); b.x.k = [(0, 1340), (T, 1340), (T + .9, 1010)]; b.y.k = [(0, TOP - 10)]
    return Scene(D[2], bg=[(.9, store)], actors=[k, counter_prop(), p, f, c, b], fg=[SNF], vig=40,
                 cam=Cam((560, 1330, 1.28), (620, 1330, 1.3)),
                 items=[big("\"IT'S BEEN EATEN!\"", 0, 330, 165, until=T + .6), big("HIS LAWYER:", T + .6, 330, 180, YELLOW),
                        big("MY CAT.", T + .6, 500, 200, YELLOW), cap("(paid in fish.)", T + 1.4, 670, 64, bg=WHITE)])


def s3():
    """Mom bursts in: 'The customer is always right.' Kenji's jaw drops."""
    T = .9
    m = Human(MOM, 0, 0, .95, seed=.6); m.z = 5
    m.x.k = [(0, 1200), (T, 700)]; m.y.k = [(0, FLY + 300)]
    m.at(-1, pose="idle", expr="smile", walk=T, flip=True).at(T, pose="point", expr="smug", talk=1.2)
    k = Human(KENJI, 250, FLY + 360, .95, seed=.4); k.z = 4
    k.at(-1, pose="shrug", expr="worried").at(T + .6, pose="panic", expr="shock"); k.look.k = [(0, (.9, -.2))]
    return Scene(D[3], bg=[(1.0, rays((130, 70, 200), (200, 150, 255), 540, 1300))], actors=[k, m], vig=30,
                 cam=Cam((540, 1300, 1.0), (540, 1290, 1.05), shake=(T + .6, T + .9, 8)),
                 items=[big("MOM:", 0, 330, 190), big("\"THE CUSTOMER", T, 500, 150, YELLOW),
                        big("IS ALWAYS RIGHT.\"", T, 650, 150, YELLOW)])


def s4():
    """Kenji hands over store credit. The pigeon buys the whole desk: the sign flips to PIGEON'S."""
    T = 1.4
    k = Human(KENJI, 380, FLY - 10, .66, seed=.4); k.z = 3
    k.at(-1, pose="present", expr="sad").at(T - .3, pose="shrug").at(T + .2, pose="facepalm", expr="shock")
    k.look.k = [(0, (.9, 0)), (T, (0, .6))]
    cd = Prop(card, 0, 0, .7, z=9); cd.at(-1, hide=T - .3)
    cd.x.k = [(0, 600), (T - .3, 640), (T, 690)]; cd.y.k = [(0, TOP - 230), (T - .3, TOP - 230), (T, TOP - 60)]
    p = Pigeon(820, TOP - 30, .62, flip=True, seed=.2); p.z = 7; p.flap = [(T, T + .8)]
    p.y.k = [(0, TOP - 30), (T, TOP - 30), (T + .3, TOP - 160), (T + .8, TOP - 30)]
    c = Cat(1090, TOP - 20, .45, flip=True, hat="santa", acc=("glasses", "tie"), seed=.3); c.z = 8
    c.at(-1, expr="smug").at(T + .3, expr="happy"); c.look.k = [(0, (-.9, 0))]
    return Scene(D[4], bg=[(.9, store)], actors=[k, counter_prop(flip_at=T), p, c, cd, sparkle(T, 540, FLY - 170, seed=7), pow_(T, 540, FLY - 170, .6)],
                 fg=[SNF], vig=40, cam=Cam((600, 1330, 1.28), (580, 1340, 1.3), shake=(T, T + .3, 10)),
                 items=[big("STORE CREDIT.", 0, 330, 185, until=T), big("HE BOUGHT", T, 330, 185, YELLOW),
                        big("THE STORE.", T, 500, 190, YELLOW), cap("(and me.)", T + .9, 670, 66, bg=WHITE)])


def s5():
    """Loop: frame-1 framing, roles swapped. Kenji is the customer now, slamming his own half-eaten fish."""
    T = .5
    p = Pigeon(560, TOP - 30, .62, flip=True, seed=.2); p.z = 7; p.expr.k = [(0, "angry")]
    k = Human(KENJI, 0, 0, .62, seed=.4); k.z = 9
    k.x.k = [(0, 1080), (T, 860)]; k.y.k = [(0, FLY + 40)]
    k.at(-1, pose="present", expr="shout", talk=.9, flip=True).at(1.5, pose="beg", expr="sad")
    k.look.k = [(0, (-.9, -.3))]
    f = Prop(fish, 0, 0, .8, z=8)
    f.x.k = [(0, 960), (T, 700)]; f.y.k = [(0, TOP - 260), (T, TOP - 70)]; f.rot.k = [(0, 30), (T, 0)]
    c = Cat(260, TOP - 20, .45, hat="santa", acc=("glasses", "tie"), seed=.3); c.z = 8; c.at(-1, expr="sleep")
    return Scene(D[5], bg=[(.9, store)], actors=[counter_prop(flip_at=0), c, p, f, k, pow_(T, 700, TOP - 80, .5)], fg=[SNF], vig=40,
                 cam=Cam((560, 1330, 1.28), (560, 1340, 1.34), shake=(T, T + .3, 10)),
                 items=[big("I WANT A REFUND.", 0, 330, 175), cap("\"NO RECEIPT.\" - pigeon", .9, 520, 62, bg=WHITE),
                        CS(["REFUND HIM?", "YES OR NO"], 1.8, 700, 70)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("god_rest_ye", 0, s[1], style="sneaky", bpm=208)
    m.cue("carol_of_the_bells", s[1], s[2], style="tension", bpm=232)
    m.cue("deck_the_halls", s[2], s[3], style="sneaky", bpm=196, minor=True)
    m.cue("we_wish_you", s[3], s[4], style="triumph", bpm=190)
    m.cue("jingle_bells", s[4], s[5], style="jolly", bpm=236, minor=True)
    m.cue("god_rest_ye", s[5], end, style="sneaky", bpm=208)
    m.sfx("whoosh", .1, .4); m.sfx("slam", .5, .5); coo(m, .9, .5); m.sting(1.5, "question", .35)
    m.sting(s[1] + .3, "ding", .4); m.sfx("scratch", s[1] + 1.2, .45); coo(m, s[1] + 1.8, .4); m.sting(s[1] + 2.0, "sad", .35)
    m.sfx("thud", s[2] + .3, .3); meow(m, s[2] + 1.6, .4); m.sting(s[2] + 1.7, "fanfare", .35)
    m.sfx("slam", s[3] + .9, .3); m.sting(s[3] + 1.5, "chime", .4); m.sfx("crowd", s[3] + 1.6, .25)
    m.sfx("pop", s[4] + 1.1, .3); m.sfx("boom", s[4] + 1.4, .45); m.sting(s[4] + 1.5, "fanfare", .45); coo(m, s[4] + 2.0, .45)
    m.sfx("slam", s[5] + .5, .5); coo(m, s[5] + 1.0, .5); m.sting(s[5] + 1.9, "question", .35)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep107", scenes, score, check="--check" in sys.argv)
