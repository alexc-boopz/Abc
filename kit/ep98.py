import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import sparkle
from ep84 import tag, slap, jig, show

# Part 98: MY CAT HIRED ME. FORMAT: Tier list / ranking. Pays off Part 97's tease (Mochi's pet shop goes global and
# Kenji has to work for the cat). Day 1 at MOCHI INC.: Kenji ranks his new jobs on a tier board. Job 1 HUMAN BED
# (Kenji: F, the cat's paw swipes it to S). Job 2 WAKE UP AT 3 AM (Kenji puts it in S himself: he's learning).
# Job 3 BOX TESTER (finally a good one, but the cat dives in and takes it). Then Mom walks into the office:
# "MOCHI. BATH TIME." The cat runs. New CEO: Mom. Loop: the frame-1 office, Mom at the desk flings a HIRED paper at
# Kenji again, and a soaked Mochi now works next to him. Mom wins.

D = [2.8, 2.6, 3.0, 2.6, 2.4, 3.0, 2.9, 3.4]
SNF = Snow(18, seed=982, near=True)
TEAL, MUST, MAG, NAVY, CYAN = (40, 120, 125), (215, 165, 70), (230, 60, 150), (30, 34, 80), (60, 200, 235)
CR = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
SUIT = dict(KENJI, top=(245, 245, 250), top_sh=(205, 210, 225), hood=False, tie=(220, 40, 60))
TIERS = [("S", (255, 90, 90)), ("A", (255, 170, 70)), ("B", (255, 225, 90)), ("C", (140, 220, 110)), ("F", (110, 160, 255))]
BX, BY, BS = 470, 1470, .80          # tier board placement


def office(cv, t):
    room(cv, t, wall=TEAL, floor=MUST, y=1380, window=False)
    string_lights(cv, t, [(-40, 760), (300, 800), (640, 760), (1120, 800)], sag=50)
    xmas_tree(cv, t, 960, 1420, .8)
    draw(cv, rrect(60, 840, 300, 1080, 10), (250, 245, 230), w=8)          # framed paw portrait
    for dx, dy, r in ((0, 30, 50), (-55, -35, 20), (-18, -60, 20), (22, -60, 20), (58, -35, 20)):
        cv.drawCircle(180 + dx, 960 + dy, r, fillp((240, 140, 160)))


def desk(label="CEO"):
    def f(cv, t):
        draw(cv, rrect(-300, 0, 300, 40, 10), (150, 90, 50), w=8)
        draw(cv, rrect(-270, 40, 270, 330, 8), (125, 72, 40), w=8)
        draw(cv, poly([(-120, 0), (120, 0), (100, -70), (-100, -70)]), (255, 215, 80), w=6)
        text(cv, label, 0, -18, 58, INK, path=CR)
    return f


def paper(label="HIRED"):
    def f(cv, t):
        draw(cv, rrect(-120, -150, 120, 150, 6), WHITE, w=6)
        for i in range(4): cv.drawRect(skia.Rect(-80, -100 + i * 40, 80, -92 + i * 40), fillp((190, 190, 200)))
        cv.save(); cv.rotate(-14); cv.drawPath(rrect(-105, 30, 105, 110, 10), strokep(RED, 8)); text(cv, label, 0, 92, 56, RED); cv.restore()
    return f


def board(cv, t):
    draw(cv, rrect(-450, -510, 450, 510, 18), (40, 40, 55), w=10)
    for i, (l, c) in enumerate(TIERS):
        y = -400 + i * 200
        draw(cv, rrect(-430, y - 90, -280, y + 90, 10), c, w=6); text(cv, l, -355, y + 2, 120, INK)
        cv.drawRect(skia.Rect(-270, y - 90, 430, y + 90), fillp((70, 70, 90)))


def slot(row, col=0):
    return BX + (-100 + col * 340) * BS, BY + (-400 + row * 200) * BS


def card(l, c=WHITE):
    def f(cv, t):
        draw(cv, rrect(-160, -66, 160, 66, 12), c, w=7)
        for i, line in enumerate(l.split("|")):
            n = len(l.split("|")); text(cv, line, 0, (i - (n - 1) / 2) * 54, 48, INK, path=CR)
    return f


def paw(cv, t):
    draw(cv, rrect(-500, -70, 20, 70, 70), (248, 248, 250), w=8)
    draw(cv, ell(40, 0, 110, 95), (248, 248, 250), w=8)
    cv.drawCircle(60, 10, 38, fillp((245, 150, 170)))
    for dx, dy in ((100, -55), (125, 0), (100, 55)): cv.drawCircle(dx, dy, 18, fillp((245, 150, 170)))


def zzz(cv, t):
    for i in range(3):
        u = (t * .8 + i / 3) % 1
        text(cv, "z", 60 * u + i * 10, -160 * u, 50 + 40 * u, WHITE, stroke=4)


def clock(cv, t):
    draw(cv, ell(0, 0, 130, 130), (250, 245, 230), w=10)
    text(cv, "3:00", 0, 0, 74, RED); text(cv, "AM", 0, 70, 40, INK)


def glass(cv, t):
    draw(cv, poly([(-40, -110), (40, -110), (30, 0), (-30, 0)]), (200, 235, 255), w=6)
    cv.drawRect(skia.Rect(-34, -60, 34, -4), fillp((120, 190, 255), 160))


def shelf(cv, t):
    draw(cv, rrect(-200, 0, 200, 30, 6), (140, 90, 60), w=6)


def drips(cv, t):
    for i in range(6):
        u = (t * 1.3 + i / 6) % 1
        x = -150 + i * 60
        draw(cv, ell(x, -380 + 420 * u, 12, 18), (120, 190, 255), w=3)


def hired_toss(x0, y0, x1, y1, T, seed=0):
    p = Prop(paper(), 0, 0, 1.0, z=7)
    p.x.k = [(-.5, x0), (T, x1), (99, x1)]; p.y.k = [(-.5, y0), (T * .5, y0 - 260), (T, y1), (99, y1)]
    p.rot.k = [(-.5, -40), (T, 380), (T + .3, 368), (T + .6, 372), (99, 370)]
    return p


def s0():
    """Hook: the cat CEO flings a HIRED paper off his desk; it splats on Kenji's face."""
    T = .6
    c = Cat(380, 1380, .52, hat="santa", acc=("tie",), seed=.3); c.z = 5; c.at(-1, expr="smug").at(T + .2, expr="happy")
    c.rot.k = [(-1, -8), (T, 6), (T + .3, 0)]
    dk = Prop(desk(), 380, 1380, 1.0, z=4)
    k = Human(SUIT, 830, 1990, .78, flip=True, seed=.4); k.z = 6
    k.at(-1, pose="present", expr="joy", talk=T).at(T, pose="panic", expr="shock").at(T + 1.0, pose="shrug", expr="worried", talk=.9)
    k.look.k = [(0, (-.9, -.2))]
    pp = hired_toss(450, 1250, 830, 1290, T)
    return Scene(D[0], bg=[(.9, office)], actors=[dk, c, k, pp, pow_(T, 830, 1290, .6)], fg=[SNF], vig=0,
                 cam=Cam((540, 1250, 1.0), (560, 1240, 1.05), shake=(T, T + .3, 14)),
                 items=[dict(big("MY CAT", 0, 320, 200), pop=False), dict(big("HIRED ME.", 0, 500, 220, YELLOW), pop=False),
                        cap("(day 1 at MOCHI INC.)", 1.0, 680, 56, bg=WHITE)])


def s1():
    """Job 1: HUMAN BED. Kenji lies flat, the cat sleeps on his chest; he tries to move, the cat opens one eye."""
    T = 1.3
    k = Human(SUIT, 120, 1560, .9, seed=.4); k.z = 2
    k.rot.k = [(0, 90), (T, 90), (T + .25, 78), (T + .7, 78), (T + .9, 90), (9, 90)]
    k.at(-1, pose="idle", expr="worried").at(T, expr="intense").at(T + .7, expr="sad"); k.look.k = [(0, (0, -.9))]
    c = Cat(450, 1450, .62, hat="santa", seed=.3); c.z = 4; c.at(-1, expr="sleep").at(T + .3, expr="stare").at(T + 1.2, expr="sleep")
    z = Prop(zzz, 610, 1180, 1.0, z=5); z.hidden = [(T + .3, T + 1.2)]
    return Scene(D[1], bg=[(1.0, rays(MAG, (255, 140, 200), cy=1450))], actors=[k, c, z], fg=[SNF], vig=0,
                 cam=Cam((540, 1260, 1.0), (540, 1270, 1.08), shake=(T, T + .2, 6)),
                 items=[big("JOB 1:", 0, 320, 170), big("HUMAN BED.", 0, 490, 210, YELLOW),
                        cap("(8-hour shifts. no moving.)", .9, 670, 56, bg=WHITE)])


def s2():
    """Tier board: Kenji slaps HUMAN BED into F. A giant paw swipes it up to S."""
    T, P = .25, 1.4
    bd = Prop(board, BX, BY, BS, z=1)
    (fx, fy), (sx, sy) = slot(4), slot(0)
    cd = slap(Prop(card("HUMAN|BED"), fx, fy, BS, z=5), T)
    cd.x.k = [(0, fx), (P + .2, fx), (P + .5, sx), (99, sx)]; cd.y.k = [(0, fy), (P + .2, fy), (P + .5, sy), (99, sy)]
    pw = Prop(paw, 0, 0, .9, z=6); pw.x.k = [(0, -700), (P, -700), (P + .2, fx - 120), (P + .5, sx - 120), (P + .9, -700)]
    pw.y.k = [(0, fy), (P + .2, fy), (P + .5, sy), (99, sy)]
    k = Human(SUIT, 940, 2080, .72, flip=True, seed=.4); k.z = 4
    k.at(-1, pose="point", expr="smug", talk=.8).at(P + .4, pose="panic", expr="shock").at(P + 1.0, pose="facepalm", expr="sad")
    k.look.k = [(0, (-.9, .3)), (P + .3, (-.9, -.6))]
    return Scene(D[2], bg=[(.9, office)], actors=[bd, cd, pw, k, pow_(P + .5, sx, sy, .5)], vig=40,
                 cam=Cam((540, 1250, 1.0), (520, 1240, 1.04), shake=(P + .45, P + .7, 10)),
                 items=[big('"F TIER."', 0, 330, 220, until=P + .4),
                        big("THE CAT:", P + .4, 320, 180), big("S TIER.", P + .4, 490, 220, YELLOW)])


def s3():
    """Job 2: WAKE UP AT 3 AM. Night room, Kenji dozes standing; the cat pushes a glass off the shelf. Crash."""
    T = 1.0
    sh = Prop(shelf, 760, 1220, 1.0, z=2)
    c = Cat(820, 1220, .42, hat="santa", seed=.3); c.z = 3; c.at(-1, expr="stare").at(T - .4, expr="smug")
    g = Prop(glass, 0, 0, 1.0, z=4); g.x.k = [(0, 640), (T - .3, 640), (T, 600), (T + .3, 560)]
    g.y.k = [(0, 1220), (T - .3, 1220), (T + .3, 1760)]; g.rot.k = [(0, 0), (T - .3, 0), (T + .3, -140)]; g.hidden = [(T + .35, 99)]
    k = Human(SUIT, 330, 2000, .8, seed=.4); k.z = 5
    k.at(-1, pose="idle", expr="sleep").at(T + .3, pose="panic", expr="shock").at(T + 1.1, pose="cold", expr="sad")
    k.look.k = [(0, (.8, -.2))]
    ck = Prop(clock, 200, 1170, 1.0, z=1); jig(ck, 5, .5, 8)
    def night(cv, t): room(cv, t, wall=NAVY, floor=(70, 60, 110), y=1420, window=False)
    return Scene(D[3], bg=[(.9, night)], actors=[ck, sh, c, g, k, pow_(T + .3, 560, 1760, .7)], vig=90,
                 cam=Cam((540, 1260, 1.03), (540, 1250, 1.0), shake=(T + .3, T + .55, 14)),
                 items=[big("JOB 2:", 0, 320, 170), big("WAKE UP AT 3 AM.", 0, 480, 150, YELLOW),
                        cap("(for no reason.)", T + .4, 640, 60, bg=WHITE)])


def s4():
    """Kenji, tired, slaps the 3 AM card straight into S himself. The paw pats his head."""
    T = .4
    bd = Prop(board, BX, BY, BS, z=1)
    a = Prop(card("HUMAN|BED"), *slot(0), BS, z=5)
    b = slap(Prop(card("3 AM|WAKE-UP"), *slot(0, 1), BS, z=5), T)
    k = Human(SUIT, 940, 2080, .72, flip=True, seed=.4); k.z = 4
    k.at(-1, pose="present", expr="sad", talk=.5).at(T + .8, pose="shrug", expr="smile")
    k.look.k = [(0, (-.9, -.6))]
    pw = Prop(paw, 0, 0, .7, z=6); pw.rot.k = [(0, -30)]
    pw.x.k = [(0, 1500), (T + .8, 1500), (T + 1.0, 1080), (99, 1080)]
    pw.y.k = [(0, 1180), (T + .8, 1180)] + [(T + 1.0 + i * .2, 1180 + (30 if i % 2 else 0)) for i in range(6)]
    return Scene(D[4], bg=[(.9, office)], actors=[bd, a, b, k, pw, sparkle(T + .1, *slot(0, 1), seed=8)], vig=40,
                 cam=Cam((540, 1240, 1.04), (540, 1250, 1.0)),
                 items=[big('"S TIER."', 0, 330, 230), cap("(he's learning.)", T + .6, 520, 66, bg=WHITE)])


def s5():
    """Job 3: BOX TESTER. Finally a good one. The cat dives into the box first and bonks Kenji out of frame."""
    T = 1.3
    bx = Prop(box_prop("BOX", None, 480, 280), 430, 1800, 1.0, z=5)
    k = Human(SUIT, 860, 1980, .78, flip=True, seed=.4); k.z = 6
    k.at(-1, pose="cheer", expr="joy", talk=1.0).at(T, pose="panic", expr="shock")
    k.x.k = [(0, 860), (T, 860), (T + .6, 1400)]; k.y.k = [(0, 1980), (T, 1980), (T + .3, 1700), (T + .6, 1900)]
    k.rot.k = [(0, 0), (T, 0), (T + .6, 70)]
    c = Cat(0, 0, .55, hat="santa", seed=.3); c.z = 4; c.at(-1, expr="shock").at(T + .2, expr="happy")
    c.x.k = [(0, -300), (T - .5, -300), (T, 430), (99, 430)]; c.y.k = [(0, 1400), (T - .5, 1400), (T - .25, 1150), (T, 1700), (99, 1700)]
    c.rot.k = [(0, 0), (T - .5, -30), (T, 0)]
    return Scene(D[5], bg=[(1.0, rays(CYAN, (180, 245, 255), cy=1500))], actors=[k, c, bx, pow_(T, 700, 1500, .8)], fg=[SNF], vig=0,
                 cam=Cam((540, 1260, 1.0), (540, 1250, 1.06), shake=(T, T + .3, 14)),
                 items=[big("JOB 3:", 0, 320, 170, until=T), big("BOX TESTER.", 0, 490, 200, YELLOW, until=T),
                        cap('"FINALLY. A GOOD ONE."', .4, 670, 58, bg=WHITE, until=T),
                        big("THE CAT", T, 320, 200), big("TOOK IT.", T, 490, 220, YELLOW),
                        cap("(CEOs get the boxes.)", T + .5, 670, 58, bg=WHITE)])


def s6():
    """Mom walks into the office: 'MOCHI. BATH TIME.' The cat bolts. New CEO: Mom."""
    T = 1.5
    dk = Prop(desk(), 380, 1380, 1.0, z=4)
    c = Cat(380, 1380, .52, hat="santa", acc=("tie",), seed=.3); c.z = 5
    c.at(-1, expr="smug").at(.9, expr="shock")
    c.x.k = [(0, 380), (T, 380), (T + .5, -400)]; c.y.k = [(0, 1380), (T, 1380), (T + .2, 1250), (T + .5, 1600)]; c.walks = [(T, T + .6)]
    m = Human(MOM, 1250, 1990, .78, flip=True, seed=.6); m.z = 6
    m.x.k = [(0, 1250), (.8, 820), (9, 820)]; m.walks = [(0, .8)]
    m.at(-1, pose="idle", expr="smile").at(.8, pose="point", expr="angry", talk=.8).at(T + .3, pose="hips", expr="smug", talk=.6)
    m.look.k = [(0, (-.9, 0))]
    return Scene(D[6], bg=[(.9, office)], actors=[dk, c, m, sparkle(T + .4, 380, 1300, seed=4)], fg=[SNF], vig=0,
                 cam=Cam((560, 1250, 1.0), (520, 1250, 1.05)),
                 items=[big('"MOCHI.', .8, 320, 200, until=T), big('BATH TIME."', .8, 490, 200, YELLOW, until=T),
                        big("NEW CEO:", T, 320, 190), big("MOM.", T, 500, 260, YELLOW),
                        cap("(the cat ran.)", T + .5, 690, 62, bg=WHITE)])


def s7():
    """Loop: the frame-1 office. Mom at the CEO desk flings HIRED papers; a soaked Mochi now works next to Kenji."""
    T = .6
    m = Human(MOM, 380, 1610, .7, seed=.6); m.z = 3
    m.at(-1, pose="present", expr="smug", talk=1.0).at(T + .8, pose="hips", expr="smile")
    dk = Prop(desk("CEO"), 380, 1380, 1.0, z=4)
    k = Human(SUIT, 830, 1990, .78, flip=True, seed=.4); k.z = 6
    k.at(-1, pose="present", expr="joy").at(T, pose="panic", expr="shock").at(T + 1.0, pose="shrug", expr="worried")
    k.look.k = [(0, (-.9, -.2))]
    c = Cat(640, 1990, .5, seed=.3); c.z = 7; c.at(-1, expr="stare").at(T + 1.2, expr="shock")
    dr = Prop(drips, 640, 1990, .9, z=8)
    pp = hired_toss(450, 1250, 830, 1290, T)
    return Scene(D[7], bg=[(.9, office)], actors=[m, dk, k, c, dr, pp, pow_(T, 830, 1290, .6)], fg=[SNF], vig=0,
                 cam=Cam((540, 1250, 1.0), (560, 1240, 1.05), shake=(T, T + .3, 14)),
                 items=[big("NOW WE BOTH", 0, 320, 180), big("WORK FOR MOM.", 0, 490, 180, YELLOW),
                        cap("(the cat is F tier now.)", .9, 660, 58, bg=WHITE),
                        CS(["WHAT TIER IS", "YOUR BOSS?"], 1.8, 850, 76)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("we_wish_you", 0, s[1], style="jolly", bpm=196)
    m.cue("silent_night", s[1], s[2], style="musicbox", bpm=96)
    m.cue("jingle_bells", s[2], s[3], style="tension", bpm=236)
    m.cue("carol_of_the_bells", s[3], s[4], style="tension", bpm=190, minor=True)
    m.cue("silent_night", s[4], s[5], style="musicbox", bpm=84, minor=True)
    m.cue("deck_the_halls", s[5], s[6], style="jolly", bpm=228)
    m.cue("god_rest_ye", s[6], s[6] + 1.5, style="sneaky", bpm=200); m.cue("joy_to_the_world", s[6] + 1.5, s[7], style="triumph", bpm=210)
    m.cue("we_wish_you", s[7], end, style="jolly", bpm=196)
    m.sfx("whoosh", 0, .4); m.sfx("slam", .6, .6); meow(m, .8, .4); m.sting(1.0, "ding", .4)
    m.sting(s[1] + .9, "chime", .3); meow(m, s[1] + 1.6, .35); m.sting(s[1] + 1.7, "question", .4)
    m.sfx("pop", s[2] + .25, .6); m.sfx("whoosh", s[2] + 1.4, .5); m.sfx("slam", s[2] + 1.9, .5); m.sting(s[2] + 1.9, "fanfare", .5)
    m.sfx("whoosh", s[3] + .7, .3); m.sfx("boom", s[3] + 1.3, .6); m.sting(s[3] + 1.4, "sad", .4)
    m.sfx("pop", s[4] + .4, .6); m.sting(s[4] + .5, "chime", .5)
    meow(m, s[5] + .9, .5); m.sfx("boom", s[5] + 1.3, .6); m.sting(s[5] + 1.5, "sad", .4)
    m.sting(s[6] + .8, "question", .4); meow(m, s[6] + 1.5, .6); m.sfx("whoosh", s[6] + 1.5, .5); m.sting(s[6] + 1.6, "fanfare", .5)
    m.sfx("whoosh", s[7], .4); m.sfx("slam", s[7] + .6, .6); m.sting(s[7] + 1.0, "ding", .4); m.sting(s[7] + 1.8, "question", .4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep98", scenes, score, check="--check" in sys.argv)
