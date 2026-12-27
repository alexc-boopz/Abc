import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big, face
from ep59 import pow_, meow, rays, YELLOW, RED
from ep89 import coo, sparkle

# Part 118: SOLD! TO THE PIGEON. FORMAT: Classic (scheme: outbid Gerald for his own room; BID badges, fail, twist).
# Pays off Part 117's tease ("Kenji tries to win his room back from Gerald, or Mochi raises the rent"): both, as an
# auction. Mochi (tie + glasses) auctions Kenji's room. Hook: the gavel mid-slam, Kenji leaps with his paddle.
# BID 1: Gerald 1 tuna, Kenji 2 tunas. BID 2: Gerald a laser pointer (Mochi's head follows the dot), Kenji drops
# AN EMPTY BOX (Mochi's eyes go huge). "SOLD!"... no: the pigeon swoops in and drops ONE FRY. SOLD TO THE PIGEON.
# Kenji's bedroom: the pigeon in Kenji's bed; Kenji and Gerald share the box on the floor. Ending: the pigeon wins.
# Loop: frame-1 auction hall. Prompt: what would you bid?

music.CAROLS["turkish"] = dict(meter=2, tonic=9, melody=music.mel(   # Mozart, Rondo alla Turca K.331 (1784)
    "B4:.25 A4:.25 G#4:.25 A4:.25 C5:1 D5:.25 C5:.25 B4:.25 C5:.25 E5:1 "
    "F5:.25 E5:.25 D#5:.25 E5:.25 B5:.25 A5:.25 G#5:.25 A5:.25 B5:.25 A5:.25 G#5:.25 A5:.25 C6:2"),
    chords=music.chords("Am:2 Am:2 Am:2 E:2 Am:2 E:2 Am:2"))
music.CAROLS["can"] = dict(meter=2, tonic=0, melody=music.mel(       # Offenbach, Galop infernal (1858)
    "G4:1 G4:.5 A4:.5 C5:.5 B4:.5 A4:.5 D5:.5 D5:1 D5:.5 E5:.5 B4:.5 C5:.5 A4:.5 E5:.5 G4:.5 F5:.5 E5:.5 D5:.5 C5:1"),
    chords=music.chords("C:2 G7:2 G7:2 C:2 G7:2 C:2"))

D = [3.2, 3.6, 3.8, 2.6, 3.4, 3.4, 3.2]
FLY = 1720
NAVY, GOLD, VELVET, TEAL, TANGER, LILAC = (30, 40, 90), (240, 190, 60), (170, 30, 60), (30, 150, 150), (255, 150, 60), (190, 160, 230)
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"


def hall(cv, t):
    """Navy auction hall: gold wallpaper diamonds, red velvet curtains, a chandelier, an ornate frame, a wood podium."""
    sky(cv, NAVY, shade(NAVY, .7), 0, FLY)
    for j in range(14):
        for i in range(9):
            x, y = i * 135 + (67 if j % 2 else 0), 60 + j * 120
            cv.drawPath(poly([(x, y - 22), (x + 16, y), (x, y + 22), (x - 16, y)]), fillp(GOLD, 70))
    for sx in (-1, 1):                                         # curtains
        x0 = 0 if sx < 0 else 1080
        pts = [(x0, 0), (x0 - sx * 230, 0)] + [(x0 - sx * (200 - 30 * math.sin(k * .9 + t * 1.5)), k * 120) for k in range(1, 16)] + [(x0, FLY)]
        draw(cv, poly(pts), VELVET, w=8)
        for k in range(3):
            cv.drawPath(poly([(x0 - sx * (50 + k * 50), 0), (x0 - sx * (40 + k * 50), FLY)], close=False), strokep(shade(VELVET, .7), 8))
    draw(cv, rrect(-40, -20, 1120, 70, 0), VELVET, w=8)          # valance
    for i in range(12): cv.drawCircle(i * 100, 80, 16, fillp(GOLD))
    cv.drawPath(poly([(540, 70), (540, 230)], close=False), strokep(INK, 6))   # chandelier
    draw(cv, ell(540, 260, 120, 40), GOLD, w=6)
    for i in range(5):
        x = 440 + i * 50
        glow(cv, x, 215, 40, (255, 230, 150), 90); draw(cv, ell(x, 225, 10, 18), (255, 245, 200), w=3)
    ground(cv, FLY, (150, 90, 50), (100, 60, 35))
    for i in range(10): cv.drawPath(poly([(i * 130 - 100, FLY), (i * 160 - 260, 1920)], close=False), strokep((120, 70, 40), 6))


def podium(cv, t):
    draw(cv, poly([(-170, -330), (170, -330), (140, 0), (-140, 0)]), (130, 75, 40), w=8)
    draw(cv, rrect(-200, -370, 200, -320, 8), (160, 95, 50), w=7)
    draw(cv, rrect(-110, -260, 110, -120, 8), GOLD, w=5)
    text(cv, "LOT 1:", 0, -222, 38, INK)
    text(cv, "KENJI'S ROOM", 0, -160, 30, VELVET, path=CB)


def sign_lot(cv, t):
    draw(cv, rrect(-180, -60, 180, 60, 10), WHITE, w=6)
    text(cv, "LOT 1", 0, -8, 56, INK)
    text(cv, "1 bedroom. has kenji.", 0, 36, 26, VELVET, path=CB)


def gavel(cv, t):
    """Pivot at the handle end (0, 0); the head is at (-190, 0)."""
    draw(cv, rrect(-180, -12, 0, 12, 6), (120, 70, 40), w=5)
    draw(cv, rrect(-250, -48, -150, 48, 14), (150, 90, 50), w=6)
    cv.drawRect(skia.Rect(-236, -48, -224, 48), fillp(GOLD))
    cv.drawRect(skia.Rect(-176, -48, -164, 48), fillp(GOLD))


def slammer(x, y, hits, z=7, s=1.0):
    g = Prop(gavel, x, y, s, z=z)
    k = [(0, -55)]
    for h in hits: k += [(h - .25, -55), (h, 8), (h + .12, -4), (h + .3, -40)]
    g.rot.k = k
    return g


def paddle(num, col):
    def f(cv, hr, hl, t):
        x, y = hr
        cv.drawPath(poly([(x, y), (x, y - 150)], close=False), strokep(INK, 18))
        cv.drawPath(poly([(x, y), (x, y - 150)], close=False), strokep((190, 140, 90), 10))
        draw(cv, ell(x, y - 230, 85, 95), col, w=7)
        text(cv, num, x, y - 230, 80, WHITE, stroke=6)
    return f


def tuna(cv, t, s=1.0):
    cv.save(); cv.scale(s, s)
    draw(cv, rrect(-80, -90, 80, 0, 14), (200, 205, 215), w=6)
    cv.drawRect(skia.Rect(-78, -70, 78, -24), fillp((60, 140, 220)))
    text(cv, "TUNA", 0, -46, 34, WHITE)
    draw(cv, ell(0, -90, 80, 18), (230, 232, 238), w=5)
    cv.restore()


def laser(cv, hr, hl, t):
    x, y = hr
    draw(cv, rrect(x - 20, y - 110, x + 20, y + 10, 10), (200, 200, 210), w=5)
    cv.drawCircle(x, y - 110, 10, fillp(RED))


def red_dot(path):
    def f(cv, t):
        n = len(path) - 1
        u = (t * 1.4) % n; i = int(u); k = u - i
        x, y = lerp(path[i], path[i + 1], smooth(k))
        glow(cv, x, y, 50, RED, 160); cv.drawCircle(x, y, 16, fillp((255, 60, 60)))
    return f


def fry(cv, t, s=1.0):
    cv.save(); cv.scale(s, s); cv.rotate(-20)
    draw(cv, rrect(-18, -110, 18, 110, 8), (255, 205, 70), w=6)
    cv.drawPath(poly([(-6, -90), (-6, 90)], close=False), strokep((255, 235, 150), 5))
    cv.restore()


def bedroom(cv, t):
    """New lilac bedroom with tangerine stripes, a teal floor, Kenji's bed (now the pigeon's), a night window."""
    sky(cv, LILAC, shade(LILAC, .85), 0, FLY)
    for i in range(9): cv.drawRect(skia.Rect(i * 140, 0, i * 140 + 50, FLY), fillp(TANGER, 70))
    draw(cv, rrect(90, 640, 430, 1000, 10), WHITE, w=8)
    cv.save(); cv.clipPath(rrect(110, 660, 410, 980, 4), doAntiAlias=True)
    sky(cv, (20, 25, 70), (80, 60, 130), 660, 980); moon(cv, 330, 740, 50); stars(cv, t, n=20, seed=118, y1=980)
    cv.restore()
    cv.drawPath(poly([(260, 660), (260, 980)], close=False), strokep(WHITE, 8))
    draw(cv, rrect(600, 700, 860, 900, 6), (255, 250, 235), w=6)                # poster
    text(cv, "PIGEON'S", 730, 780, 42, NAVY); text(cv, "ROOM", 730, 845, 54, RED)
    cv.drawPath(poly([(600, 870), (860, 720)], close=False), strokep(RED, 6))
    ground(cv, FLY, TEAL, shade(TEAL, .7))


def bed(cv, t):
    draw(cv, rrect(-330, -360, -280, 0, 8), (150, 90, 50), w=6)
    draw(cv, rrect(280, -240, 330, 0, 8), (150, 90, 50), w=6)
    draw(cv, rrect(-320, -170, 320, -60, 14), (255, 255, 255), w=7)
    draw(cv, rrect(-60, -230, 320, -110, 30), (240, 120, 170), w=7)              # blanket
    for i in range(4): cv.drawCircle(-20 + i * 90, -170, 14, fillp(WHITE, 160))
    draw(cv, ell(-200, -195, 95, 45), WHITE, w=6)                                 # pillow


def boxf(cv, t):
    box_prop("ROOM 2", "(gerald + kenji)", 560, 300)(cv, t)


def badge(label, col):
    def f(cv, t):
        k = min(1, t / .18)
        cv.save(); cv.translate(160, 140); cv.rotate(-6); cv.scale(1.4 - .4 * k, 1.4 - .4 * k)
        draw(cv, rrect(-110, -50, 110, 50, 14), col, w=6)
        text(cv, label, 0, 4, 64, WHITE, stroke=5)
        cv.restore()
    return f


# ---------------------------------------------------------------- scenes
def s0(loop=False):
    """Hook: Mochi the auctioneer slams the gavel, Kenji leaps out of his seat with paddle #1, Gerald holds #2."""
    pd = Prop(podium, 720, FLY + 10, 1.0, z=2)
    c = Cat(720, FLY - 360, .42, acc=("tie", "glasses"), seed=.3); c.z = 3
    c.at(-1, expr="smug").at(1.6, expr="stare")
    g = slammer(940, FLY - 420, [.35, 1.6, 2.6] if not loop else [.4, 2.2], z=4, s=.9)
    k = Human(KENJI, 330, FLY + 60, .72, seed=.4); k.z = 5
    k.prop.set(-1, paddle("1", RED))
    k.y.k = [(0, FLY - 60), (.35, FLY - 120), (.75, FLY + 60), (1.4, FLY + 60), (1.7, FLY - 50), (2.0, FLY + 60)]
    k.at(-1, pose="cheer", expr="shout", talk=1.2).at(.8, pose="point", expr="intense", talk=.8).at(1.7, pose="cheer", expr="shout")
    k.look.k = [(0, (.9, -.4))]
    acts = [pd, c, g, k, pow_(.35, 760, FLY - 410, .4)]
    if not loop:
        items = [dict(big("HE'S BIDDING", 0, 300, 170), pop=False), dict(big("ON HIS OWN ROOM.", 0, 470, 140, YELLOW), pop=False),
                 cap("(the cat is the auctioneer.)", 1.4, 640, 54, bg=WHITE)]
    else:
        items = [big("HE'S BIDDING", 0, 300, 170, until=1.2), big("ON HIS OWN ROOM.", 0, 470, 140, YELLOW, until=1.2),
                 CS(["WHAT WOULD", "YOU BID?"], 1.2, 520, 84)]
    return Scene(D[6] if loop else D[0], bg=[(1.0, hall)], actors=acts, vig=60, items=items,
                 cam=Cam((560, 1400, 1.2), (565, 1410, 1.25), shake=(.35, .6, 12)))


def s1():
    """BID 1: Gerald raises 1 TUNA; Kenji slams down 2 TUNAS. Tuna cans pop in over each bidder."""
    T = 1.7
    g = Human(GERALD, 290, FLY + 60, .72, seed=.7); g.z = 3
    g.prop.set(-1, paddle("2", NAVY))
    g.at(-1, pose="hold", expr="smug", talk=1.0).at(T, pose="shrug", expr="shock")
    g.look.k = [(0, (.6, -.3)), (T, (.9, 0))]
    k = Human(KENJI, 790, FLY + 60, .72, flip=True, seed=.4); k.z = 3
    k.prop.set(-1, paddle("1", RED))
    k.at(-1, pose="hips", expr="smug").at(T, pose="cheer", expr="shout", talk=1.0)
    cans = []
    for i, (x, t0) in enumerate(((300, .3), (700, T), (870, T + .15))):
        cn = Prop(lambda cv, t: tuna(cv, t, 1.0), x, 0, 1.0, z=6)
        cn.y.k = [(0, -300), (t0, -300), (t0 + .25, 1330), (t0 + .35, 1310), (99, 1310)]
        cn.rot.k = [(0, 30), (t0 + .25, -8), (t0 + .4, 4)]
        cans.append(cn)
    return Scene(D[1], bg=[(1.0, hall)], actors=[g, k] + cans + [pow_(T + .25, 780, 1290, .5)],
                 fg=[badge("BID 1", VELVET)], vig=60,
                 cam=Cam((540, 1380, 1.1), (540, 1390, 1.15), shake=(T + .2, T + .45, 10)),
                 items=[big('"1 TUNA."', .2, 380, 150), big('"2 TUNAS!"', T, 560, 170, YELLOW)])


def s2():
    """BID 2: Gerald's laser pointer; Mochi's head follows the dot. Kenji drops an EMPTY BOX. Mochi's eyes go huge."""
    T = 2.0
    g = Human(GERALD, 200, FLY + 60, .66, seed=.7); g.z = 3
    g.prop.set(-1, laser)
    g.at(-1, pose="present", expr="smile", talk=.9).at(T + .3, pose="facepalm", expr="sad")
    dot = Prop(red_dot([(560, 1500), (900, 1350), (640, 1620), (420, 1420), (560, 1500)]), 0, 0, 1.0, z=8)
    dot.hidden = [(T, 99)]
    c = Cat(500, FLY - 10, .5, acc=("tie", "glasses"), seed=.3); c.z = 4
    c.at(-1, expr="stare").at(T + .35, expr="shock").at(T + .9, expr="happy")
    c.look.k = [(0, (-.6, .4)), (.5, (.8, -.3)), (1.0, (.3, .8)), (1.5, (-.8, -.2)), (T, (.5, .2)), (T + .4, (.9, .3))]
    bx = Prop(box_prop("EMPTY", "(a box.)", 360, 230), 740, 0, .8, z=6)
    bx.y.k = [(0, -400), (T, -400), (T + .3, FLY + 40), (T + .4, FLY + 20), (99, FLY + 30)]
    k = Human(KENJI, 900, FLY + 60, .66, flip=True, seed=.4); k.z = 2
    k.at(-1, pose="think", expr="smug").at(T, pose="present", expr="smug", talk=.6)
    return Scene(D[2], bg=[(1.0, hall)], actors=[g, k, c, dot, bx, pow_(T + .3, 740, FLY - 100, .5)],
                 fg=[badge("BID 2", TEAL)], vig=60,
                 cam=Cam((550, 1400, 1.1), (560, 1410, 1.15), shake=(T + .28, T + .55, 12)),
                 items=[big('"A LASER."', .2, 360, 160), big('"...A BOX."', T, 570, 180, YELLOW),
                        cap("(it's over, gerald.)", T + .6, 740, 56, bg=WHITE)])


def s3():
    """Ray close-up: Mochi's gavel comes down: SOLD!... Kenji cheers in the corner."""
    c = Cat(520, 1900, 1.0, acc=("tie", "glasses"), seed=.3); c.z = 3
    c.at(-1, expr="happy").at(1.2, expr="smug")
    g = slammer(1000, 1100, [.5], z=5, s=1.3)
    return Scene(D[3], bg=[(1.0, rays(GOLD, (255, 235, 140), 520, 1250))], actors=[c, g, pow_(.5, 760, 1100, .7)],
                 vig=60, cam=Cam((540, 1000, 1.0), (540, 1000, 1.06), shake=(.5, .8, 16)),
                 items=[big("SOLD!", .5, 380, 230, YELLOW), cap("(to kenji?)", 1.1, 600, 60, bg=WHITE)])


def s4():
    """The pigeon swoops in over the podium and drops ONE FRY. Mochi turns. Kenji freezes. Gavel: SOLD TO THE PIGEON."""
    T = 1.2
    pd = Prop(podium, 720, FLY + 10, 1.0, z=2)
    c = Cat(720, FLY - 360, .42, acc=("tie", "glasses"), seed=.3); c.z = 3
    c.at(-1, expr="neutral").at(T + .3, expr="shock").at(T + .9, expr="happy")
    c.look.k = [(0, (-.8, 0)), (T * .6, (0, -.8)), (T + .2, (.2, -.2))]
    p = Pigeon(0, 0, .95, flip=True, seed=.2); p.z = 6; p.flap = [(0, T + .4)]
    p.x.k = [(0, 1300), (T, 880), (T + .3, 880)]; p.y.k = [(0, 500), (T, FLY - 380), (T + .3, FLY - 380)]
    fr = Prop(lambda cv, t: fry(cv, t, 1.0), 0, 0, .9, z=5)
    fr.x.k = [(0, 1250), (T, 860), (T + .3, 790)]; fr.y.k = [(0, 560), (T, FLY - 460), (T + .3, FLY - 400)]
    fr.rot.k = [(0, 0), (T, 30), (T + .3, 80)]
    g = slammer(940, FLY - 440, [T + 1.2], z=4, s=.9)
    k = Human(KENJI, 270, FLY + 60, .72, seed=.4); k.z = 5
    k.prop.set(-1, paddle("1", RED))
    k.at(-1, pose="cheer", expr="joy").at(T + .2, pose="panic", expr="shock").at(T + 1.3, pose="facepalm", expr="sad")
    return Scene(D[4], bg=[(1.0, hall)], actors=[pd, c, g, fr, p, k, pow_(T + 1.2, 770, FLY - 410, .4)], vig=60,
                 cam=Cam((580, 1380, 1.15), (590, 1390, 1.2), shake=(T + 1.15, T + 1.4, 12)),
                 items=[big('"ONE FRY."', T + .1, 340, 190, YELLOW), cap("(cash.)", T + .5, 520, 60, bg=WHITE),
                        big("SOLD. TO THE PIGEON.", T + 1.2, 680, 92)])


def s5():
    """Kenji's bedroom, night: the pigeon sleeps in Kenji's bed; Kenji and Gerald squeeze into the EMPTY box on the floor."""
    b = Prop(bed, 650, FLY - 40, 1.0, z=2)
    p = Pigeon(470, FLY - 250, .55, flip=True, seed=.2); p.z = 3
    p.expr.k = [(0, "neutral")]
    p.rot.k = [(0, -80)]
    g = Human(GERALD, 330, 1800, .55, seed=.7); g.z = 5
    g.at(-1, pose="cold", expr="worried").at(1.6, pose="shrug", expr="sad", talk=.7)
    k = Human(KENJI, 560, 1800, .55, flip=True, seed=.4); k.z = 5
    k.at(-1, pose="cold", expr="sad")
    k.rot.k = [(j * .14, 3 if j % 2 else -3) for j in range(26)]
    bx = Prop(boxf, 450, 1920, 1.0, z=6)
    c = Cat(900, FLY - 240, .36, hat="crown", seed=.3); c.z = 4; c.at(-1, expr="smug").at(1.4, expr="sleep")
    zz = Prop(lambda cv, t: text(cv, "z" * (1 + int(t * 2) % 3), 0, 0, 60, WHITE, stroke=5), 560, FLY - 420, 1.0, z=7)
    zz.y.k = [(0, FLY - 400), (D[5], FLY - 520)]
    return Scene(D[5], bg=[(1.0, bedroom)], actors=[b, p, c, g, k, bx, zz], vig=70,
                 cam=Cam((560, 1380, 1.05), (560, 1400, 1.11)),
                 items=[big("NEW OWNER:", 0, 320, 150), big("THE PIGEON.", 0, 480, 170, YELLOW),
                        cap("(kenji rents the box.)", 1.3, 650, 56, bg=WHITE)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s0(loop=True)]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("can", 0, s[1], style="jolly", bpm=210)
    m.cue("turkish", s[1], s[2], style="sneaky", bpm=200, minor=True)
    m.cue("turkish", s[2], s[3], style="tension", bpm=220, minor=True)
    m.cue("can", s[3], s[4], style="triumph", bpm=200)
    m.cue("turkish", s[4], s[5], style="tension", bpm=230, minor=True)
    m.cue("can", s[5], s[6], style="musicbox", bpm=120, minor=True)
    m.cue("can", s[6], end, style="jolly", bpm=210)
    m.sfx("thud", .35, .6); m.sting(1.4, "ding", .3); m.sfx("thud", 1.6, .4); m.sfx("thud", 2.6, .4)
    m.sfx("pop", s[1] + .55, .4); m.sfx("pop", s[1] + 1.95, .5); m.sfx("pop", s[1] + 2.1, .5); m.sting(s[1] + 2.0, "ding", .3)
    meow(m, s[2] + 1.0, .3); m.sfx("thud", s[2] + 2.3, .6); meow(m, s[2] + 2.5, .5); m.sting(s[2] + 2.6, "chime", .4)
    m.sfx("slam", s[3] + .5, .7); m.sting(s[3] + .55, "fanfare", .45)
    m.sfx("whoosh", s[4] + .2, .5); coo(m, s[4] + 1.2, .7); m.sfx("slam", s[4] + 2.4, .6); m.sting(s[4] + 2.5, "sad", .4)
    coo(m, s[5] + 1.0, .3, f0=300); m.sting(s[5] + 1.4, "sad", .3)
    m.sfx("thud", s[6] + .4, .5); m.sting(s[6] + 1.3, "question", .35)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep118", scenes, score, check="--check" in sys.argv)
