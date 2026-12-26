import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle
from ep84 import slap, jig
from ep104 import puppy_draw

# Part 109: HE WORKS FOR A PIGEON NOW. FORMAT: Interview / documentary. Pays off Part 108's tease (Kenji has to work at
# PIGEON'S to earn his room back; the pigeon bought the store in Part 107). Boxing Day mockumentary: talking heads with
# REC + lower thirds. The boss (pigeon, in a tie): DAY 1, HE ATE THE STOCK. COO. (= fired, sort of). Cutaway: Kenji
# "taste-testing" all 400 rolls. Mom's talking head: HE'S HAD 108 JOBS. Cutaway: DAY 2, THE DOG APPLIED, the puppy steals
# a baguette, Kenji slips. The boss holds up EMPLOYEE OF THE MONTH: it's the cat, asleep on the bread (warm bread,
# sales +400%). Loop: frame-1 bakery, a baguette flies at Kenji again, the cat in a crown on the bread pile.
# Ending: Mochi wins (the job). Comment prompt: worst job you ever had?

D = [2.8, 3.0, 2.8, 2.9, 3.1, 3.2, 2.9, 3.3]
SNF = Snow(20, seed=1091, near=True)
LILAC, ROSE, CRUST, CRUMB, NAVY, OLIVE = (190, 160, 235), (240, 120, 150), (205, 130, 55), (250, 215, 150), (34, 40, 80), (120, 140, 60)
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
UNI = dict(KENJI, top=(255, 120, 150), top_sh=(215, 85, 120), hood=False)
FLY = 1760
TOP = FLY - 230


def loaf(cv, x, y, s=1.0):
    draw(cv, ell(x, y, 70 * s, 42 * s), CRUST, w=5)
    for i in (-1, 0, 1):
        cv.drawPath(poly([(x + i * 30 * s - 10 * s, y - 20 * s), (x + i * 30 * s + 12 * s, y + 4 * s)], close=False), strokep(CRUMB, 6 * s))


def baguette(cv, t):
    draw(cv, rrect(-210, -34, 210, 34, 34), CRUST, w=6)
    for i in range(-2, 3):
        cv.drawPath(poly([(i * 70 - 22, -18), (i * 70 + 22, 10)], close=False), strokep(CRUMB, 8))


def bakery(empty=False):
    """Lilac bakery with pink-stripe wainscot, wooden bread shelves, a PIGEON'S banner, lights, snowy window."""
    def f(cv, t):
        room(cv, t, wall=LILAC, floor=(120, 60, 90), y=FLY - 140, window=True, night=False)
        for i in range(12):
            cv.drawRect(skia.Rect(i * 100, FLY - 520, i * 100 + 50, FLY - 140), fillp(ROSE, 120))
        draw(cv, rrect(90, 200, 720, 330, 20), NAVY, w=8)
        text(cv, "PIGEON'S", 405, 268, 100, YELLOW, stroke=6)
        for row in range(2):
            y = 560 + row * 230
            draw(cv, rrect(40, y, 600, y + 24, 6), (150, 95, 55), w=5)
            if not empty:
                for j in range(4): loaf(cv, 110 + j * 140, y - 36, 1.0)
            elif row == 0:
                draw(cv, rrect(150, y - 110, 490, y - 10, 12), WHITE, w=6); text(cv, "SOLD OUT", 320, y - 58, 64, RED)
        string_lights(cv, t, [(-30, 130), (540, 190), (1110, 130)], sag=34, n_per=7, seed=19)
        xmas_tree(cv, t, 990, FLY - 140, .55)
    return f


def counter(cv, t):
    draw(cv, rrect(-420, -230, 420, 0, 10), NAVY, w=8)
    draw(cv, rrect(-450, -260, 450, -220, 10), (250, 245, 235), w=7)
    for i in range(-3, 4): draw(cv, ell(i * 110, -130, 26, 26), YELLOW, w=0, a=200)


def tie(cv, t):
    draw(cv, poly([(-14, 0), (14, 0), (22, 70), (0, 100), (-22, 70)]), RED, w=5)
    draw(cv, rrect(-18, -16, 18, 6, 6), shade(RED, .8), w=5)


def boss(x, y, s, t_flap=()):
    """The pigeon, facing left, with a red tie on his chest."""
    p = Pigeon(x, y, s, flip=True, seed=.2); p.flap = list(t_flap)
    tt = Prop(tie, x - 50 * s, y - 165 * s, s * .9)
    return p, tt


def interview(wall, glow_c):
    """Documentary talking-head set: soft gradient, spotlight glow, a framed bread photo, a potted plant."""
    def f(cv, t):
        sky(cv, wall, shade(wall, .6), 0, 1920)
        glow(cv, 540, 1150, 620, glow_c, 90)
        draw(cv, rrect(720, 820, 960, 1040, 10), (110, 70, 40), w=8)
        cv.drawRect(skia.Rect(744, 844, 936, 1016), fillp((250, 240, 220)))
        loaf(cv, 840, 935, 1.0)
        draw(cv, rrect(90, 1150, 230, 1380, 18), (180, 90, 60), w=6)
        for a in (-40, -15, 15, 40):
            cv.save(); cv.translate(160, 1150); cv.rotate(a)
            draw(cv, ell(0, -110, 34, 100), OLIVE, w=5); cv.restore()
    return f


def rec(cv, t):
    if int(t * 2) % 2 == 0: cv.drawCircle(95, 130, 20, fillp(RED))
    text(cv, "REC", 170, 132, 44, WHITE, stroke=5)


def lower(name, role, c):
    def f(cv, t):
        u = min(1, t / .3)
        x1 = 60 + 640 * smooth(u)
        cv.drawRect(skia.Rect(60, 1420, x1, 1500), fillp(c))
        cv.drawRect(skia.Rect(60, 1500, x1 * .8 + 12, 1548), fillp(WHITE))
        if u >= 1:
            text(cv, name, 80, 1462, 58, WHITE, align="l")
            text(cv, role, 80, 1526, 36, INK, path=CB, align="l")
    return f


def flying(t0, t1, x0, y0, x1, y1, r0=-30, r1=200, z=8):
    b = Prop(baguette, x0, y0, .7, z=z)
    b.x.k = [(t0, x0), (t1, x1)]; b.y.k = [(t0, y0), (t1, y1)]; b.rot.k = [(t0, r0), (t1, r1)]
    return b


def bread_pile(cv, t):
    for i, (x, y) in enumerate(((-150, 0), (0, 0), (150, 0), (-75, -60), (75, -60), (0, -115))):
        loaf(cv, x, y - 30, 1.1)


def s0():
    """Hook: a baguette flies across the bakery and bonks Kenji (in uniform) behind the counter; the boss pigeon yells."""
    T = .45
    k = Human(UNI, 330, FLY - 40, .68, seed=.4); k.z = 3
    k.at(-1, pose="panic", expr="shock").at(T + .1, pose="facepalm", expr="sad").at(1.8, pose="shrug", expr="worried", talk=.6)
    k.look.k = [(0, (.9, -.3))]
    k.rot.k = [(0, 0), (T, 0), (T + .1, -10), (T + .4, 0)]
    cn = Prop(counter, 540, FLY, 1.0, z=5)
    p, tt = boss(800, TOP - 10, .62, [(-1, .3)]); p.z = 7; tt.z = 8; p.expr.k = [(0, "angry")]
    b = flying(-.5, T, 900, TOP - 400, 380, FLY - 560, r0=-40, r1=160)
    b2 = Prop(baguette, 0, 0, .7, z=8); b2.hidden = [(-99, T)]
    b2.x.k = [(T, 380), (T + .7, 240)]; b2.y.k = [(T, FLY - 560), (T + .4, FLY - 720), (T + .9, TOP - 40)]; b2.rot.k = [(T, 160), (T + .9, 380)]
    b.hidden = [(T, 99)]
    return Scene(D[0], bg=[(.9, bakery())], actors=[k, cn, p, tt, b, b2, pow_(T, 380, FLY - 560, .45)], fg=[SNF], vig=40,
                 cam=Cam((540, 1300, 1.18), (550, 1300, 1.23), shake=(T, T + .3, 12)),
                 items=[dict(big("HE WORKS FOR", 0, 320, 170), pop=False), dict(big("A PIGEON NOW.", 0, 490, 180, YELLOW), pop=False),
                        cap("(a documentary.)", 1.2, 660, 58, bg=WHITE)])


def s1():
    """Talking head: the boss. DAY 1: HE ATE THE STOCK. COO. (translation: you're fired. but cuter.)"""
    T = 1.5
    p, tt = boss(600, 1430, 1.75, [(T, T + .5)]); p.expr.k = [(0, "neutral"), (T, "angry")]
    p.s.k = [(0, 1.75), (T, 1.75), (T + .1, 1.85), (T + .25, 1.75)]
    tt.s.k = [(0, 1.58), (T, 1.58), (T + .1, 1.67), (T + .25, 1.58)]
    return Scene(D[1], bg=[(1.0, interview((60, 110, 120), (255, 220, 160)))], actors=[p, tt],
                 fg=[rec, lower("THE BOSS", "owns the bakery. is a bird.", ROSE)], vig=90,
                 cam=Cam((540, 1000, 1.0), (540, 1010, 1.06), shake=(T, T + .25, 8)),
                 items=[big("DAY 1:", 0, 320, 170), big("HE ATE THE STOCK.", .3, 480, 140, YELLOW, until=T),
                        big('"COO."', T, 480, 220, YELLOW), cap("(translation: fired.)", T + .4, 660, 56, bg=WHITE)])


def s2():
    """Cutaway: empty shelves, SOLD OUT. Kenji, cheeks full, holding the last roll: 'I WAS TASTE-TESTING.' (all 400)"""
    k = Human(UNI, 560, FLY + 30, .78, seed=.4); k.z = 3
    k.prop.set(-1, lambda cv, hr, hl, t: loaf(cv, (hr[0] + hl[0]) / 2, (hr[1] + hl[1]) / 2 - 10, 1.0))
    k.at(-1, pose="hold", expr="smile", talk=1.4).at(1.6, pose="shrug", expr="smug", talk=.6)
    k.look.k = [(0, (0, 0))]
    cr = Prop(lambda cv, t: [cv.drawCircle(math.sin(i * 7.1) * 300, -abs(math.cos(i * 3.3)) * 30, 8, fillp(CRUMB)) for i in range(26)],
              560, FLY + 40, 1.0, z=4)
    return Scene(D[2], bg=[(.9, bakery(empty=True))], actors=[cr, k], fg=[SNF], vig=50,
                 cam=Cam((560, 1250, 1.05), (560, 1290, 1.14)),
                 items=[big('"I WAS', 0, 330, 180), big('TASTE-TESTING."', 0, 500, 150, YELLOW),
                        cap("(all 400 rolls.)", 1.2, 670, 60, bg=WHITE)])


def s3():
    """Talking head: Mom. 'HE'S HAD 108 JOBS.' then 'THE CAT HAD ONE.'"""
    T = 1.5
    m = Human(MOM, 520, 1830, 1.15, seed=.7)
    m.at(-1, pose="hold", expr="smile", talk=1.2).at(T, pose="shrug", expr="smug", talk=.8)
    m.look.k = [(0, (.3, 0)), (T, (.9, -.2))]
    return Scene(D[3], bg=[(1.0, interview((150, 70, 110), (255, 200, 210)))], actors=[m],
                 fg=[rec, lower("HIS MOM", "has seen everything.", NAVY)], vig=90,
                 cam=Cam((540, 960, 1.0), (540, 970, 1.05)),
                 items=[big('"HE\'S HAD', 0, 320, 180, until=T), big('108 JOBS."', 0, 490, 200, YELLOW, until=T),
                        big('"THE CAT', T, 320, 180), big('HAD ONE."', T, 490, 200, YELLOW),
                        cap("(foreshadowing.)", T + .5, 660, 56, bg=WHITE)])


def s4():
    """Cutaway, DAY 2: the puppy dashes through and steals a baguette; Kenji chases and slips; bread flies."""
    T = 1.4
    p = Prop(lambda cv, t: puppy_draw(cv, t, 1.8), 0, FLY + 60, .75, z=6); p.flip.set(-1, True)
    p.x.k = [(0, 1350), (.9, 560), (2.2, -500)]
    p.y.k = [(0, FLY + 60), (.3, FLY + 20), (.6, FLY + 60), (.9, FLY + 20), (1.2, FLY + 60), (1.5, FLY + 20), (1.8, FLY + 60)]
    pb = Prop(baguette, 0, 0, .55, z=7); pb.x.k = [(0, 1350 - 120), (.9, 440), (2.2, -620)]; pb.y.k = [(0, FLY - 150)]
    pb.rot.k = [(0, -6), (.5, 6), (1, -6), (1.5, 6), (2, -6)]
    k = Human(UNI, 0, FLY + 60, .7, seed=.4, flip=True); k.z = 5
    k.x.k = [(0, 1250), (.4, 1250), (T, 700), (99, 700)]; k.walks = [(.4, T)]
    k.at(-1, pose="point", expr="shout", talk=1.0).at(T, pose="panic", expr="shock")
    k.rot.k = [(0, 0), (T, 0), (T + .25, -75), (99, -80)]
    k.y.k = [(0, FLY + 60), (T, FLY + 60), (T + .25, FLY + 20), (99, FLY + 40)]
    fl = [flying(T, T + 1.2, 700 + dx, FLY - 400, 700 + dx * 3, FLY - 50, 0, 300 * (1 if dx > 0 else -1), z=9) for dx in (-110, 60, 170)]
    for b in fl: b.y.k = [(T, FLY - 450), (T + .5, FLY - 800), (T + 1.2, FLY - 40)]
    return Scene(D[4], bg=[(.9, bakery())], actors=[p, pb, k] + fl + [pow_(T + .25, 700, FLY - 100, .6)], fg=[SNF], vig=40,
                 cam=Cam((620, 1280, 1.08), (520, 1290, 1.12), shake=(T + .2, T + .5, 12)),
                 items=[big("DAY 2:", 0, 320, 170), big("THE DOG APPLIED.", 0, 480, 150, YELLOW),
                        cap("(he's faster.)", T + .3, 650, 60, bg=WHITE)])


def frame_pic(cv, t):
    draw(cv, rrect(-260, -330, 260, 230, 14), (220, 170, 50), w=10)
    cv.drawRect(skia.Rect(-226, -296, 226, 196), fillp((255, 235, 200)))
    text(cv, "EMPLOYEE OF", 0, -255, 46, NAVY, path=CB); text(cv, "THE MONTH", 0, -205, 46, NAVY, path=CB)
    for x in (-110, 0, 110): loaf(cv, x, 150, .9)


def s5():
    """Talking head: the boss lifts a gold frame: EMPLOYEE OF THE MONTH... it's the cat, asleep on bread."""
    T = 1.1
    p, tt = boss(850, 1480, 1.35); p.expr.k = [(0, "neutral")]
    fp = Prop(frame_pic, 420, 0, 1.0, z=3); fp.y.k = [(0, 2300), (T, 2300), (T + .35, 1240), (T + .5, 1200), (99, 1200)]
    c = Cat(420, 0, .52, hat="santa", seed=.3); c.z = 4; c.at(-1, expr="sleep")
    c.y.k = [(0, 2470), (T, 2470), (T + .35, 1410), (T + .5, 1370), (99, 1370)]
    return Scene(D[5], bg=[(1.0, interview((60, 110, 120), (255, 220, 160)))], actors=[fp, c, p, tt, sparkle(T + .5, 420, 1150, seed=12)],
                 fg=[rec], vig=90, cam=Cam((540, 1000, 1.0), (540, 1010, 1.05)),
                 items=[big("EMPLOYEE OF", 0, 320, 170, until=T + .4), big("THE MONTH:", 0, 480, 170, YELLOW, until=T + .4),
                        big("IT'S THE CAT.", T + .4, 400, 190, YELLOW), cap("(asleep. on the bread.)", T + .8, 580, 56, bg=WHITE)])


def s6():
    """Cutaway: Mochi sleeps on the bread pile in the window; coins rain into a jar: WARM BREAD, SALES +400%."""
    T = .9
    bp = Prop(bread_pile, 540, 1500, 1.4, z=2)
    c = Cat(540, 1330, .62, hat="santa", seed=.3); c.z = 3; c.at(-1, expr="sleep").at(2.2, expr="smug")
    coins = []
    for i, x in enumerate((300, 780, 420, 680, 540)):
        q = Prop(lambda cv, t: (draw(cv, ell(0, 0, 34, 34), YELLOW, w=5), text(cv, "$", 0, 2, 40, INK)), x, 0, 1.0, z=5)
        q.y.k = [(0, -100), (T + i * .2, -100), (T + i * .2 + .5, 1580), (99, 1580)]; coins.append(q)
    return Scene(D[6], bg=[(1.0, rays((255, 170, 90), (255, 225, 150), cy=1400))], actors=[bp, c] + coins + [sparkle(T + .5, 540, 1300, seed=4)],
                 fg=[SNF], vig=40, cam=Cam((540, 1150, 1.0), (540, 1170, 1.08)),
                 items=[big("IT'S WARM NOW.", 0, 320, 170), big("SALES +400%.", 0, 490, 180, YELLOW),
                        cap("(he never moved.)", T, 660, 58, bg=WHITE)])


def s7():
    """Loop: frame-1 bakery. Mochi in a crown on the bread pile on the counter; a baguette flies at Kenji again."""
    T = .5
    k = Human(UNI, 330, FLY - 40, .68, seed=.4); k.z = 3
    k.at(-1, pose="panic", expr="shock").at(T + .1, pose="facepalm", expr="sad")
    k.look.k = [(0, (.9, -.3))]
    k.rot.k = [(0, 0), (T, 0), (T + .1, -10), (T + .4, 0)]
    cn = Prop(counter, 540, FLY, 1.0, z=5)
    bp = Prop(bread_pile, 740, TOP - 10, .7, z=6)
    c = Cat(740, TOP - 95, .4, hat="crown", seed=.3); c.z = 7; c.at(-1, expr="smug")
    p, tt = boss(960, TOP - 10, .5); p.z = 7; tt.z = 8
    b = flying(-.5, T, 900, TOP - 400, 380, FLY - 560, r0=-40, r1=160); b.hidden = [(T, 99)]
    return Scene(D[7], bg=[(.9, bakery())], actors=[k, cn, bp, c, p, tt, b, pow_(T, 380, FLY - 560, .45)], fg=[SNF], vig=40,
                 cam=Cam((540, 1300, 1.18), (550, 1300, 1.23), shake=(T, T + .3, 12)),
                 items=[big("NEW MANAGER:", 0, 320, 170), big("THE CAT.", 0, 490, 200, YELLOW),
                        cap("(kenji: demoted to mop.)", .9, 660, 54, bg=WHITE),
                        CS(["WORST JOB YOU", "EVER HAD?"], 1.6, 840, 72)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6(), s7()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("deck_the_halls", 0, s[1], style="jolly", bpm=216)
    m.cue("god_rest_ye", s[1], s[2], style="musicbox", bpm=150, minor=True)
    m.cue("we_wish_you", s[2], s[3], style="sneaky", bpm=190)
    m.cue("silent_night", s[3], s[4], style="musicbox", bpm=96)
    m.cue("carol_of_the_bells", s[4], s[5], style="tension", bpm=248)
    m.cue("joy_to_the_world", s[5], s[6], style="triumph", bpm=200)
    m.cue("jingle_bells", s[6], s[7], style="musicbox", bpm=210)
    m.cue("deck_the_halls", s[7], end, style="jolly", bpm=216)
    m.sfx("whoosh", 0, .4); m.sfx("boom", .45, .55); coo(m, .7, .5); m.sting(1.2, "ding", .35)
    coo(m, s[1] + 1.5, .7); m.sting(s[1] + 1.9, "sad", .4)
    m.sfx("pop", s[2] + .5, .4); m.sting(s[2] + 1.2, "question", .4)
    m.sting(s[3] + 1.5, "chime", .4)
    coo(m, s[4] + .3, .4, f0=520); m.sfx("whoosh", s[4] + .9, .5); m.sfx("boom", s[4] + 1.65, .6); m.sting(s[4] + 1.8, "sad", .4)
    m.sfx("whoosh", s[5] + 1.1, .5); m.sting(s[5] + 1.5, "fanfare", .5); meow(m, s[5] + 2.0, .35)
    for i in range(5): m.sting(s[6] + 1.4 + i * .2, "ding", .25)
    m.sfx("whoosh", s[7], .4); m.sfx("boom", s[7] + .5, .55); meow(m, s[7] + 1.0, .4); m.sting(s[7] + 1.6, "question", .4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep109", scenes, score, check="--check" in sys.argv)
