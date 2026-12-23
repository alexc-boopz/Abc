import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle

# Part 100: THE CAT RUNS THE HOUSE. FORMAT: Interview / documentary. Pays off Part 99's vote (who runs the house?
# A: Mom, B: the cat). No votes came in, so Mochi picked: B. A mockumentary of day 1 under King Mochi, with
# talking heads: Mom (he banned vacuums, and Mondays), Kenji (dinner is at 4 AM, the paw bonks him awake), the
# pigeon (Minister of Bread), Gerald (12 years as mayor; the cat did more in 1 nap). LAW 3: everybody naps. On
# Christmas Eve. Loop: the frame-1 throne room, now the whole court is asleep, the king too, and the pigeon
# quietly takes the crown. Ending: the pigeon wins. Comment prompt: what law would your pet make?

D = [2.8, 3.0, 3.0, 2.7, 3.0, 3.2, 3.8]
SNF = Snow(16, seed=1001, near=True)
EMER, EMER2, CARPET, GOLD = (24, 110, 96), (34, 140, 120), (200, 40, 70), (255, 205, 60)
CR = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
PJ = dict(KENJI, top=(150, 190, 255), top_sh=(110, 150, 225), pants=(150, 190, 255), hood=False)


def crown_shape(cv, x=0, y=0, s=1.0):
    cv.save(); cv.translate(x, y); cv.scale(s, s)
    draw(cv, poly([(-80, 0), (-80, -77), (-40, -32), (0, -97), (40, -32), (80, -77), (80, 0)]), GOLD, w=6)
    for gx, gc in ((-40, RED), (0, (60, 140, 255)), (40, RED)): cv.drawCircle(gx, -18, 11, fillp(gc))
    cv.restore()


def throne_room(cv, t):
    sky(cv, EMER, EMER, 0, 1560)
    for j in range(8):
        for i in range(8):
            x, y = -40 + i * 170 + (j % 2) * 85, 120 + j * 190
            cv.drawPath(poly([(x - 34, y + 20), (x - 34, y - 14), (x - 17, y + 4), (x, y - 24), (x + 17, y + 4), (x + 34, y - 14), (x + 34, y + 20)]), fillp(EMER2))
    # banner: KING MOCHI
    draw(cv, poly([(660, 840), (920, 840), (920, 1250), (790, 1180), (660, 1250)]), CARPET, w=8)
    text(cv, "KING", 790, 960, 66, GOLD); text(cv, "MOCHI", 790, 1045, 66, GOLD)
    cv.drawCircle(790, 1110, 20, fillp((255, 170, 190)))
    string_lights(cv, t, [(-40, 700), (380, 750), (760, 700), (1120, 750)], sag=40, seed=6)
    xmas_tree(cv, t, 140, 1440, .62)
    ground(cv, 1560, (240, 170, 80), (200, 130, 60)); cv.drawRect(skia.Rect(-400, 1538, 1500, 1566), fillp(WHITE))
    cv.drawPath(poly([(330, 1560), (590, 1560), (760, 2400), (160, 2400)]), fillp(CARPET))


def throne(cv, t):
    draw(cv, rrect(-170, -560, 170, 0, 40), CARPET, w=9)
    draw(cv, rrect(-130, -500, 130, -170, 30), (240, 80, 110), w=7)
    for d in (-1, 1): draw(cv, ell(d * 170, -560, 30, 30), GOLD, w=6)
    draw(cv, rrect(-200, -190, 200, -110, 20), GOLD, w=8)


def gavel(cv, t):
    draw(cv, rrect(-10, -10, 10, 170, 8), (150, 90, 50), w=6)
    draw(cv, rrect(-70, -45, 70, 15, 14), (190, 120, 70), w=7)


def crown_prop(cv, t): crown_shape(cv, 0, 0, 1.0)


def backdrop(a, b, kind):
    def f(cv, t):
        sky(cv, a, shade(a, .8), 0, 1920)
        r = random.Random(len(kind))
        for i in range(16):
            x, y = r.uniform(-50, 1130), r.uniform(80, 1500)
            cv.drawCircle(x + 20 * math.sin(t * .6 + i), y, r.uniform(50, 120), fillp(b, 90))
        if kind == "lamp":
            draw(cv, poly([(820, 1180), (1000, 1180), (960, 1040), (860, 1040)]), (255, 230, 150), w=7)
            cv.drawPath(poly([(910, 1180), (910, 1900)], close=False), strokep(INK, 14))
        elif kind == "flag":
            cv.drawPath(poly([(1000, 1060), (1000, 1900)], close=False), strokep(INK, 14))
            wv = 14 * math.sin(t * 3)
            draw(cv, blob([(1000, 1080), (900, 1065 + wv), (800, 1085), (800, 1250), (900, 1235 - wv), (1000, 1250)]), (255, 210, 60), w=7)
            cv.drawCircle(900, 1165, 34, fillp((240, 140, 160)))
        elif kind == "clock":
            draw(cv, ell(930, 1150, 95, 95), WHITE, w=9)
            text(cv, "4:00", 930, 1165, 58, INK)
            text(cv, "AM", 930, 1215, 34, RED)
    return f


def lower_third(name, role, col):
    def f(cv, t):
        u = min(1, max(0, (t - .15) / .3)); x0 = -700 + 760 * smooth(u)
        draw(cv, rrect(x0, -70, x0 + 760, 30, 10), col, w=7)
        draw(cv, rrect(x0, 30, x0 + 620, 125, 10), WHITE, w=7)
        text(cv, name, x0 + 30, 0, 66, WHITE, stroke=8, align="l")
        text(cv, role, x0 + 30, 92, 46, INK, path=CR, align="l")
    return f


def bread(cv, t):
    draw(cv, blob([(-110, 0), (-120, -60), (-70, -100), (0, -110), (70, -100), (120, -60), (110, 0)]), (225, 160, 80), w=7)
    for i in (-50, 0, 50): cv.drawPath(poly([(i - 20, -80), (i + 20, -40)], close=False), strokep((170, 110, 50), 8))


def medal(cv, t):
    cv.drawPath(poly([(-30, -80), (0, 0), (30, -80)], close=False), strokep((60, 120, 230), 14))
    draw(cv, ell(0, 20, 34, 34), GOLD, w=6)


def zzz(x, y, t0=0, s=1.0):
    def f(cv, t):
        if t < t0: return
        for i in range(3):
            u = ((t - t0) * .7 + i / 3) % 1
            text(cv, "Z", x + 60 * u + 20 * i, y - 160 * u, (40 + 30 * i) * s, WHITE, stroke=8)
    return Prop(f, 0, 0, 1.0, z=9)


def court(T=.5, end=False):
    """Frame-1 set: King Mochi on the throne slamming the gavel, Kenji bowing at the foot of the carpet."""
    th = Prop(throne, 470, 1580, 1.0, z=2)
    c = Cat(470, 1400, .5, hat=None if end else "crown", acc=("scarf",), seed=.3); c.z = 4
    g = Prop(gavel, 640, 1310, 1.1, z=5)
    k = Human(PJ, 780, 2020, .62, flip=True, seed=.4); k.z = 6
    if not end:
        c.at(-1, expr="smug")
        g.rot.k = [(0, -60), (.25, 20), (.45, -60), (T, 20), (T + .3, -40), (T + .5, 20), (99, 20)]
        k.at(-1, pose="beg", expr="shock", talk=.6).at(T + .8, pose="beg", expr="worried")
        k.y.k = [(0, 1990), (T, 2030), (T + .2, 2020), (99, 2020)]; k.rot.k = [(0, -12), (T, 10), (T + .4, 0)]
        k.look.k = [(0, (-.9, -.6))]
        return [th, c, g, k, pow_(T, 640, 1330, .5)]
    return th, c, g, k


def s0():
    """Hook: King Mochi slams the gavel, Kenji (pajamas) bows and flinches."""
    return Scene(D[0], bg=[(.9, throne_room)], actors=court(), fg=[SNF], vig=0,
                 cam=Cam((540, 1250, 1.0), (540, 1250, 1.05), shake=(.5, .8, 14)),
                 items=[dict(big("THE CAT RUNS", 0, 320, 170), pop=False), dict(big("THE HOUSE.", 0, 490, 210, YELLOW), pop=False),
                        cap("(you didn't vote. so Mochi picked.)", 1.0, 680, 50, bg=WHITE)])


def s1():
    """Talking head: Mom. 'He banned vacuums.' (and Mondays.)"""
    m = Human(MOM, 470, 2460, 1.3, seed=.6); m.z = 3
    m.at(-1, pose="shrug", expr="angry", talk=1.6).at(1.7, pose="facepalm", expr="sad")
    lt = Prop(lower_third("MOM", "ex-boss of the house", (170, 70, 190)), 0, 1220, 1.0, z=8)
    return Scene(D[1], bg=[(1.0, backdrop((255, 140, 120), (255, 200, 170), "lamp"))], actors=[m, lt], vig=30,
                 cam=Cam((540, 1260, 1.0), (540, 1270, 1.05)),
                 items=[big('"HE BANNED', 0, 320, 190), big('VACUUMS."', 0, 490, 210, YELLOW),
                        cap("(and Mondays.)", 1.6, 680, 60, bg=WHITE)])


def s2():
    """Talking head: Kenji, half asleep. Dinner is at 4 AM. A paw bonks him from off-screen."""
    T = 1.5
    k = Human(PJ, 470, 2460, 1.3, seed=.4); k.z = 3
    k.at(-1, pose="idle", expr="sleep", talk=1.2).at(T, pose="panic", expr="shock").at(T + .9, pose="shrug", expr="sad", talk=.5)
    c = Cat(0, 0, .9, seed=.3); c.z = 5; c.at(-1, expr="stare")
    c.x.k = [(0, -300), (T - .3, -300), (T, 150), (T + .6, 120), (99, 120)]; c.y.k = [(0, 1500), (99, 1500)]
    c.rot.k = [(0, 0), (T, 25), (T + .3, 0)]
    lt = Prop(lower_third("KENJI", "human. staff.", (60, 110, 220)), 0, 1220, 1.0, z=8)
    return Scene(D[2], bg=[(1.0, backdrop((150, 120, 230), (200, 180, 255), "clock"))], actors=[k, c, lt, pow_(T, 330, 1150, .5)], vig=30,
                 cam=Cam((540, 1260, 1.02), (540, 1260, 1.0), shake=(T, T + .25, 12)),
                 items=[big('"DINNER IS', 0, 320, 190), big('AT 4 AM."', 0, 490, 220, YELLOW),
                        cap("(every 4 AM.)", T + .3, 680, 60, bg=WHITE)])


def s3():
    """Talking head: the pigeon, Minister of Bread, with a medal and a loaf."""
    p = Pigeon(470, 1820, 1.8, seed=.7); p.z = 3
    p.at(-1, talk=.5).at(1.2, talk=.5)
    p.y.k = [(0, 1900), (.3, 1860), (.6, 1900), (1.5, 1900), (1.8, 1850), (2.1, 1900)]
    md = Prop(medal, 0, 0, 1.3, z=5); md.y.k = [(tt, v - 290) for tt, v in p.y.k]; md.x.k = [(0, 560)]
    br = Prop(bread, 850, 1680, 1.2, z=4); br.rot.k = [(0, -8), (.6, 8), (1.2, -8), (1.8, 8), (2.4, -8)]
    lt = Prop(lower_third("THE PIGEON", "minister of bread", (40, 150, 110)), 0, 1220, 1.0, z=8)
    return Scene(D[3], bg=[(1.0, backdrop((120, 215, 170), (200, 245, 220), "bread"))], actors=[br, p, md, lt], vig=30,
                 cam=Cam((540, 1260, 1.0), (540, 1250, 1.06)),
                 items=[big('"coo."', 0, 330, 240), cap("(he got a job before Kenji did.)", 1.0, 560, 54, bg=WHITE)])


def s4():
    """Talking head: Gerald. 12 years as mayor; the cat did more in 1 nap."""
    T = 1.4
    g = Human(GERALD, 470, 2460, 1.3, seed=.5); g.z = 3
    g.at(-1, pose="point", expr="smug", talk=1.2).at(T, pose="cheer", expr="joy", talk=1.2)
    lt = Prop(lower_third("GERALD", "ex-mayor (12 years)", (40, 60, 120)), 0, 1220, 1.0, z=8)
    return Scene(D[4], bg=[(1.0, backdrop((50, 70, 150), (100, 130, 220), "flag"))], actors=[g, lt, sparkle(T, 700, 1000, seed=3)], vig=30,
                 cam=Cam((540, 1260, 1.0), (540, 1270, 1.05)),
                 items=[big('"12 YEARS', 0, 320, 190, until=T), big('AS MAYOR..."', 0, 490, 190, YELLOW, until=T),
                        big('"HE DID MORE', T, 320, 190), big('IN 1 NAP."', T, 490, 210, YELLOW)])


def s5():
    """LAW 3: EVERYBODY NAPS. The whole court asleep on the throne-room carpet. On Christmas Eve."""
    k = Human(PJ, 250, 2000, .55, seed=.4); k.z = 4; k.at(-1, pose="cold", expr="sleep"); k.rot.k = [(0, -8)]
    m = Human(MOM, 560, 2040, .55, seed=.6); m.z = 5; m.at(-1, pose="hold", expr="sleep"); m.rot.k = [(0, 6)]
    g = Human(GERALD, 840, 2000, .55, flip=True, seed=.5); g.z = 4; g.at(-1, pose="cold", expr="sleep"); g.rot.k = [(0, 10)]
    th = Prop(throne, 470, 1580, .8, z=2)
    c = Cat(470, 1430, .42, hat="crown", seed=.3); c.z = 3; c.at(-1, expr="smug").at(1.6, expr="sleep")
    zs = [zzz(300, 1450, .2), zzz(600, 1480, .5), zzz(880, 1450, .8)]
    return Scene(D[5], bg=[(.9, throne_room)], actors=[th, c, k, m, g] + zs, fg=[SNF], vig=50,
                 cam=Cam((560, 1280, 1.08), (520, 1260, 1.0)),
                 items=[big("LAW 3:", 0, 320, 200), big("EVERYBODY NAPS.", .4, 490, 170, YELLOW),
                        cap("(it's christmas eve.)", 1.5, 680, 58, bg=WHITE)])


def s6():
    """Loop: the frame-1 throne room. The court sleeps, the king sleeps, and the pigeon quietly takes the crown."""
    T = 1.0
    th, c, g, k = court(end=True)
    c.at(-1, expr="sleep")
    k.at(-1, pose="beg", expr="sleep"); k.y.k = [(0, 2020)]; k.rot.k = [(0, 0)]; k.look.k = [(0, (-.9, -.6))]
    g.rot.k = [(0, 20)]
    cr = Prop(crown_prop, 0, 0, 1.0, z=8)
    cr.x.k = [(0, 470), (T, 470), (T + .5, 280), (99, 280)]; cr.y.k = [(0, 1210), (T, 1210), (T + .3, 1080), (T + .5, 1255), (99, 1255)]
    p = Pigeon(0, 0, .75, seed=.7); p.z = 7
    p.x.k = [(0, -150), (T - .5, 180), (99, 180)]; p.y.k = [(0, 1500), (T - .5, 1500), (99, 1500)]
    p.at(T + .7, talk=.4)
    for q in (c, ): q.z = 4
    return Scene(D[6], bg=[(.9, throne_room)], actors=[th, c, g, k, p, cr, zzz(560, 1250, 0, .8), sparkle(T + .5, 280, 1220, seed=7)], fg=[SNF], vig=0,
                 cam=Cam((540, 1250, 1.0), (540, 1250, 1.05)),
                 items=[big("NOW THE PIGEON", T, 320, 160), big("RUNS THE HOUSE.", T, 490, 170, YELLOW),
                        CS(["WHAT LAW WOULD", "YOUR PET MAKE?"], 2.0, 660, 66)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("joy_to_the_world", 0, s[1], style="triumph", bpm=212)
    m.cue("god_rest_ye", s[1], s[2], style="sneaky", bpm=196, minor=True)
    m.cue("silent_night", s[2], s[2] + 1.5, style="musicbox", bpm=84); m.cue("jingle_bells", s[2] + 1.5, s[3], style="tension", bpm=240)
    m.cue("we_wish_you", s[3], s[4], style="jolly", bpm=204)
    m.cue("deck_the_halls", s[4], s[5], style="triumph", bpm=210)
    m.cue("silent_night", s[5], s[6], style="musicbox", bpm=70)
    m.cue("carol_of_the_bells", s[6], s[6] + 1.0, style="sneaky", bpm=200); m.cue("joy_to_the_world", s[6] + 1.0, end, style="triumph", bpm=212)
    m.sfx("slam", .25, .4); m.sfx("slam", .5, .7); meow(m, .9, .4); m.sting(1.1, "fanfare", .4)
    m.sting(s[1] + 1.7, "sad", .35)
    m.sfx("whoosh", s[2] + 1.2, .4); m.sfx("slam", s[2] + 1.5, .6); meow(m, s[2] + 1.6, .4); m.sting(s[2] + 1.9, "ding", .4)
    coo(m, s[3] + .1, .6); coo(m, s[3] + 1.2, .5, 420); m.sting(s[3] + 1.0, "chime", .4)
    m.sting(s[4] + 1.4, "fanfare", .45)
    m.sting(s[5] + .4, "ding", .3)
    m.sfx("whoosh", s[6] + .5, .3); m.sfx("pop", s[6] + 1.5, .5); coo(m, s[6] + 1.7, .5); m.sting(s[6] + 1.6, "fanfare", .5); m.sting(s[6] + 2.2, "question", .4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep100", scenes, score, check="--check" in sys.argv)
