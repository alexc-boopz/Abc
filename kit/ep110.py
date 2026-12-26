import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import coo, sparkle
from ep84 import burst, jig
from ep109 import loaf, UNI

# Part 110: CAT-WARMED BREAD! FORMAT: Infomercial. Pays off Part 109's tease (the cat's first day as manager of the
# pigeon's bakery). Manager Mochi's late-night TV ad: the cat IS the oven (he sits on the loaf, 4 hours per loaf),
# BUT WAIT: free fur in every bite (fine print: fur not optional). CALL NOW: the first caller is the pigeon. LIVE DEMO:
# the pigeon lands on the next loaf: PIGEON-WARMED BREAD, $4.99. Pigeons run hotter (about 41 C vs a cat's 38.5).
# Loop: frame-1 studio, the counter sign now says PIGEON'S, the pigeon is the oven, the cat sits on Kenji's head.
# Ending: the pigeon wins. Comment prompt: cat bread or pigeon bread?

D = [2.9, 3.1, 3.2, 3.0, 3.2, 3.0, 3.4]
SNF = Snow(24, seed=1101, near=True)
TEAL, AQUA, ORANGE, BURNT, GOLD, PLUM = (20, 170, 180), (120, 230, 225), (255, 140, 40), (200, 90, 20), (250, 195, 50), (70, 30, 90)
CB = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
CT = 1380  # counter top


def studio(sign="MOCHI'S BAKERY"):
    """Teal sunburst TV studio, orange checker floor, gold counter with the bakery name, lights, tree, ON AIR light."""
    r = rays(TEAL, AQUA, cy=1050)
    def f(cv, t):
        r(cv, t)
        string_lights(cv, t, [(-80, 860), (300, 920), (700, 900), (1200, 860)], sag=40, seed=110)
        xmas_tree(cv, t, 920, 1640, .8)
        ground(cv, 1640, ORANGE, BURNT)
        for i in range(10):
            for j in range(3):
                if (i + j) % 2: cv.drawRect(skia.Rect(-100 + i * 140, 1640 + j * 120, 40 + i * 140, 1760 + j * 120), fillp(BURNT))
        draw(cv, rrect(150, CT, 820, 1660, 14), GOLD, w=10)
        draw(cv, rrect(130, CT - 30, 840, CT + 20, 10), (255, 235, 200), w=8)
        text(cv, sign, 485, 1545, 74 if len(sign) > 10 else 90, PLUM)
        draw(cv, rrect(90, 150, 330, 240, 16), INK, w=0)
        text(cv, "ON AIR", 210, 197, 56, RED if int(t * 2) % 2 == 0 else (90, 30, 30))
    return f


def steam(n=3, h=170):
    def f(cv, t):
        for i in range(n):
            x0 = (i - (n - 1) / 2) * 46
            pts = [(x0 + 16 * math.sin(t * 5 + i * 2 + y / 30), -y) for y in range(0, h, 12)]
            cv.drawPath(poly(pts, close=False), strokep((255, 255, 255), 9, a=150))
    return f


def furry_loaf(cv, t):
    loaf(cv, 0, 0, 1.6)
    for i in range(9):
        a = -2.6 + i * .27
        x, y = 100 * math.cos(a), 60 * math.sin(a)
        cv.drawPath(poly([(x, y), (x * 1.25 + 8 * math.sin(t * 6 + i), y * 1.35 - 12)], close=False), strokep((245, 245, 245), 5))
        cv.drawPath(poly([(x * .5, y * .4 + 10), (x * .62, y * .4 - 6)], close=False), strokep((90, 90, 90), 4))


def phone_big(cv, t):
    sh = 8 * math.sin(t * 60) if int(t * 3) % 2 == 0 else 0
    cv.save(); cv.translate(sh, 0); cv.rotate(-12)
    draw(cv, rrect(-120, -220, 120, 220, 30), INK, w=0)
    cv.drawRect(skia.Rect(-100, -185, 100, 175), fillp((150, 230, 255)))
    text(cv, "1-800", 0, -60, 56, PLUM); text(cv, "BREAD", 0, 10, 56, PLUM)
    cv.restore()


def thermo(cv, t, val=41):
    draw(cv, rrect(-28, -260, 28, 60, 28), WHITE, w=7)
    draw(cv, ell(0, 80, 52, 52), RED, w=7)
    u = min(1, t / 1.2)
    top = 40 - 280 * smooth(u) * (val - 30) / 12
    cv.drawRect(skia.Rect(-14, top, 14, 60), fillp(RED))


def kenji_host(x=780, y=1990, s=1.0, flip=True):
    k = Human(UNI, x, y, s, seed=.4, flip=flip); k.z = 4; return k


def s0():
    """Hook: Kenji leaps in cheering, loaves fly, the cat in a tie sits on a steaming loaf on the counter, $9.99 burst."""
    c = Cat(420, CT - 40, .5, hat="santa", acc=("tie",), seed=.3); c.z = 3; c.at(-1, expr="smug")
    lf = Prop(lambda cv, t: loaf(cv, 0, 0, 1.6), 420, CT - 20, 1.0, z=2.5)
    st = Prop(steam(), 420, CT - 230, 1.0, z=3.5)
    k = kenji_host(); k.at(-1, pose="cheer", expr="joy", talk=2.4); jig(k, 5, .2, 16)
    k.y.k = [(0, 1890), (.35, 1990), (99, 1990)]
    k.look.k = [(0, (-.8, -.4))]
    ls = []
    for i, (dx, dy) in enumerate(((-300, -820), (160, -980), (380, -760))):
        q = Prop(lambda cv, t: loaf(cv, 0, 0, 1.0), 0, 0, 1.0, z=5)
        q.x.k = [(-.6, 520), (1.8, 520 + dx)]; q.y.k = [(-.6, 1300), (.4, 1300 + dy * .8), (1.8, 1300 + dy)]
        q.rot.k = [(-.6, 0), (1.8, 320 * (1 if i % 2 else -1))]; ls.append(q)
    b = Prop(burst("$9.99", 95, 130), 165, 1130, 1.0, z=6); jig(b, 8, .25, 14)
    return Scene(D[0], bg=[(.9, studio())], actors=[lf, c, st, k, *ls, b], fg=[SNF], vig=0,
                 cam=Cam((500, 1230, 1.06), (500, 1225, 1.0), shake=(0, .35, 14)),
                 items=[dict(big("CAT-WARMED", 0, 330, 210), pop=False), dict(big("BREAD!", 0, 510, 240, YELLOW), pop=False),
                        cap("(the cat is the oven now.)", .9, 690, 60, bg=WHITE)])


def s1():
    """Close-up: the cat on the loaf, steam rising. HOW? HE SITS ON IT. -> 4 HOURS. PER LOAF. (very slow oven.)"""
    T = 1.4
    lf = Prop(lambda cv, t: loaf(cv, 0, 0, 3.2), 540, 1520, 1.0, z=1)
    c = Cat(540, 1500, 1.0, hat="santa", acc=("tie",), seed=.3); c.z = 2; c.at(-1, expr="stare").at(T, expr="sleep")
    st = Prop(steam(4, 220), 540, 1010, 1.4, z=3)
    clk = Prop(lambda cv, t: (draw(cv, ell(0, 0, 90, 90), WHITE, w=8),
                              cv.drawPath(poly([(0, 0), (60 * math.sin(t * 9), -60 * math.cos(t * 9))], close=False), strokep(INK, 9)),
                              cv.drawPath(poly([(0, 0), (40 * math.sin(t * .8), -40 * math.cos(t * .8))], close=False), strokep(INK, 11))),
               800, 1180, 1.0, z=4); clk.hidden = [(-99, T)]
    return Scene(D[1], bg=[(1.0, rays((255, 120, 60), (255, 200, 120), cy=1300))], actors=[lf, c, st, clk], fg=[SNF], vig=60,
                 cam=Cam((540, 1150, 1.0), (540, 1180, 1.08)),
                 items=[big("HOW?", 0, 320, 200, until=T), big("HE SITS ON IT.", 0, 500, 170, YELLOW, until=T),
                        big("4 HOURS.", T, 320, 210), big("PER LOAF.", T, 500, 200, YELLOW),
                        cap("(very slow oven.)", T + .4, 680, 60, bg=WHITE)])


def s2():
    """BUT WAIT! Kenji presents a loaf bristling with cat hair: FREE FUR IN EVERY BITE! fine print: fur not optional."""
    T = 1.3
    k = Human(UNI, 520, 1930, .95, seed=.4); k.z = 4
    k.at(-1, pose="present", expr="joy", talk=1.1).at(T, pose="present", expr="smile", talk=.9)
    k.prop.set(-1, lambda cv, a, b, t: (cv.save(), cv.translate((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 150), furry_loaf(cv, t), cv.restore()))
    k.look.k = [(0, (0, -.2))]
    c = Cat(250, CT - 30, .45, hat="santa", acc=("tie",), seed=.3); c.z = 3; c.at(-1, expr="smug")
    b = Prop(burst("FREE!", 90, 130, col=(255, 90, 160), tc=WHITE), 830, 1140, 1.0, z=6); jig(b, 8, .25, 14); b.hidden = [(-99, T)]
    return Scene(D[2], bg=[(.9, studio())], actors=[c, k, b, sparkle(T, 520, 1250, seed=7)], fg=[SNF], vig=0,
                 cam=Cam((500, 1240, 1.02), (500, 1260, 1.1), shake=(0, .25, 10)),
                 items=[big("BUT WAIT!", 0, 330, 220, until=T), big("THERE'S MORE!", 0, 510, 180, YELLOW, until=T),
                        big("FREE FUR", T, 320, 220), big("IN EVERY BITE!", T, 500, 170, YELLOW),
                        cap("*fur not optional.", T + .6, 670, 50, bg=WHITE)])


def s3():
    """CALL NOW! A ringing phone, then the first caller: a pigeon, on violet rays. 'COO.' (he wants 400.)"""
    T = 1.2
    ph = Prop(phone_big, 540, 1250, 1.2, z=3); ph.hidden = [(T, 99)]
    p = Pigeon(540, 1640, 1.6, seed=.2); p.z = 3; p.hidden = [(-99, T)]; p.flap = [(T, T + .6)]
    p.s.k = [(0, 1.6), (T, 1.4), (T + .2, 1.7), (T + .35, 1.6)]
    return Scene(D[3], bg=[(1.0, rays((130, 60, 220), (200, 150, 255), cy=1250))], actors=[ph, p], fg=[SNF], vig=70,
                 cam=Cam((540, 1100, 1.0), (540, 1110, 1.06), shake=(0, T, 6)),
                 items=[big("CALL NOW!", 0, 360, 230, until=T),
                        big("FIRST CALLER:", T, 320, 170), big("A PIGEON.", T, 490, 200, YELLOW),
                        cap('"coo." (he wants 400.)', T + .5, 670, 58, bg=WHITE)])


def s4():
    """LIVE DEMO: the cat dozes on the loaf; the pigeon swoops in and sits on the next loaf: PIGEON-WARMED BREAD $4.99."""
    T = 1.0
    lf = Prop(lambda cv, t: loaf(cv, 0, 0, 1.6), 330, CT - 20, 1.0, z=2.5)
    c = Cat(330, CT - 40, .5, hat="santa", acc=("tie",), seed=.3); c.z = 3; c.at(-1, expr="sleep").at(T + .6, expr="shock")
    lf2 = Prop(lambda cv, t: loaf(cv, 0, 0, 1.6), 640, CT - 20, 1.0, z=2.5)
    st = Prop(steam(4, 230), 640, CT - 200, 1.0, z=3.5); st.hidden = [(-99, T + .4)]
    p = Pigeon(0, 0, .75, flip=True, seed=.2); p.z = 3; p.flap = [(-1, T + .1)]
    p.x.k = [(0, 1250), (T, 650), (99, 650)]; p.y.k = [(0, 700), (T, CT - 45), (99, CT - 45)]
    b = Prop(burst("$4.99", 110, 150, col=(150, 240, 60)), 740, 1010, 1.0, z=6); jig(b, 8, .25, 14); b.hidden = [(-99, T + .3)]
    return Scene(D[4], bg=[(.9, studio())], actors=[lf, c, lf2, st, p, b, pow_(T, 640, CT - 80, .45)], fg=[SNF], vig=0,
                 cam=Cam((480, 1230, 1.08), (500, 1240, 1.12), shake=(T, T + .3, 12)),
                 items=[big("LIVE DEMO!", 0, 340, 220, until=T),
                        big("PIGEON-WARMED", T, 320, 160), big("BREAD.", T, 490, 220, YELLOW),
                        cap("(price war. live on air.)", T + .5, 680, 56, bg=WHITE)])


def s5():
    """Kenji, shocked, next to a thermometer shooting up: PIGEONS RUN HOTTER. (41 C. cats: 38.)"""
    T = .3
    k = Human(UNI, 380, 1900, 1.0, seed=.4); k.z = 3
    k.at(-1, pose="panic", expr="shock", talk=.6).at(1.6, pose="point", expr="worried")
    k.look.k = [(0, (.9, -.5))]
    th = Prop(thermo, 760, 1350, 1.4, z=4)
    return Scene(D[5], bg=[(1.0, rays((40, 150, 120), (150, 240, 170), cy=1300))], actors=[k, th, sparkle(1.2, 760, 940, seed=9)], fg=[SNF], vig=60,
                 cam=Cam((540, 1150, 1.0), (540, 1160, 1.06), shake=(1.2, 1.45, 8)),
                 items=[big("PIGEONS", T, 320, 220), big("RUN HOTTER.", T, 500, 200, YELLOW),
                        cap("(41\u00b0C. a cat: 38.)", 1.2, 680, 60, bg=WHITE)])


def s6():
    """Loop: frame-1 studio framing. Sign now PIGEON'S BAKERY; the pigeon (tie-less, smug) is the oven, Mochi on Kenji's head."""
    lf = Prop(lambda cv, t: loaf(cv, 0, 0, 1.6), 420, CT - 20, 1.0, z=2.5)
    p = Pigeon(420, CT - 45, .75, flip=True, seed=.2); p.z = 3; p.flap = [(.2, .7)]
    st = Prop(steam(4, 230), 420, CT - 230, 1.0, z=3.5)
    k = kenji_host(); k.at(-1, pose="facepalm", expr="sad")
    k.look.k = [(0, (-.8, -.4))]
    c = Cat(0, 0, .42, hat="santa", acc=("tie",), seed=.3); c.z = 5; c.at(-1, expr="stare")
    c.x.k = [(0, 1200), (.6, 745), (99, 745)]; c.y.k = [(0, 700), (.6, 1185), (99, 1185)]
    b = Prop(burst("$4.99", 110, 150, col=(150, 240, 60)), 190, 960, 1.0, z=6); jig(b, 8, .25, 14)
    return Scene(D[6], bg=[(.9, studio("PIGEON'S BAKERY"))], actors=[lf, p, st, k, c, b, pow_(.6, 745, 1170, .35)], fg=[SNF], vig=0,
                 cam=Cam((500, 1230, 1.06), (500, 1225, 1.0)),
                 items=[big("NEW OVEN:", 0, 330, 210), big("THE PIGEON.", 0, 510, 200, YELLOW),
                        cap("(the cat got demoted.)", .9, 690, 58, bg=WHITE, until=1.7),
                        CS(["CAT BREAD OR", "PIGEON BREAD?"], 1.7, 720, 72)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("we_wish_you", 0, s[1], style="triumph", bpm=224)
    m.cue("silent_night", s[1], s[2], style="musicbox", bpm=110, minor=True)
    m.cue("jingle_bells", s[2], s[3], style="jolly", bpm=236)
    m.cue("carol_of_the_bells", s[3], s[4], style="sneaky", bpm=230)
    m.cue("god_rest_ye", s[4], s[5], style="tension", bpm=240, minor=True)
    m.cue("deck_the_halls", s[5], s[6], style="triumph", bpm=210)
    m.cue("we_wish_you", s[6], end, style="triumph", bpm=224)
    m.sfx("whoosh", 0, .4); m.sting(.2, "fanfare", .4); meow(m, 1.0, .4); m.sting(1.4, "ding", .35)
    m.sting(s[1] + 1.4, "chime", .35); m.sting(s[1] + 1.8, "sad", .35)
    m.sfx("boom", s[2] + .05, .5); m.sting(s[2] + 1.3, "fanfare", .45); m.sfx("pop", s[2] + 1.9, .3)
    for i in range(4): m.sting(s[3] + .1 + i * .28, "ding", .25)
    coo(m, s[3] + 1.4, .6); m.sting(s[3] + 2.0, "question", .35)
    m.sfx("whoosh", s[4] + .5, .5); m.sfx("boom", s[4] + 1.0, .55); coo(m, s[4] + 1.3, .5); meow(m, s[4] + 1.7, .4)
    m.sting(s[5] + .3, "sad", .4); m.sting(s[5] + 1.2, "fanfare", .45)
    m.sfx("whoosh", s[6] + .2, .4); m.sfx("pop", s[6] + .6, .4); meow(m, s[6] + .8, .35); coo(m, s[6] + 1.2, .5); m.sting(s[6] + 1.6, "question", .4)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep110", scenes, score, check="--check" in sys.argv)
