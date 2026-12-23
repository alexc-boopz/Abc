import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep89 import sparkle
from ep84 import tag, slap, jig

# Part 99: RULE 1: NO CATS ON DESKS. FORMAT: You decide. Pays off Part 98's tease (Mom runs MOCHI INC.; first rule:
# no cats on desks). Mom slams the rule down, the cat flies off the desk. Mochi obeys every rule with a loophole:
# he sits on the laptop ("technically: a laptop", the email now says gggggg), then on Kenji's head ("technically: a
# hat"). RULE 2: NO CATS ON HEADS. So the cat lies down and Kenji has to work ON him ("the cat is the desk now").
# RULE 3: NO CATS. Mochi slides over the house deed: the house is in HIS name. Mom is speechless. Loop: the frame-1
# kitchen office, Mom slams the desk again, both glare: who runs the house? A: Mom, B: the cat. Comment.

D = [2.8, 3.0, 2.8, 2.2, 2.8, 3.0, 3.4]
SNF = Snow(16, seed=991, near=True)
PLUM, MINT, LIME, CORAL, SKY = (92, 58, 128), (110, 190, 150), (190, 230, 90), (255, 120, 100), (90, 170, 255)
CR = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
SUIT = dict(KENJI, top=(250, 220, 90), top_sh=(215, 180, 60), hood=False)
BOSS = dict(MOM, top=(40, 60, 110), top_sh=(28, 42, 80))


def kitchen(cv, t):
    room(cv, t, wall=PLUM, floor=MINT, y=1400, window=True)
    string_lights(cv, t, [(-40, 720), (360, 770), (720, 720), (1120, 770)], sag=45, seed=3)
    xmas_tree(cv, t, 980, 1440, .7)
    # wall poster: MOM INC.
    draw(cv, rrect(610, 1110, 900, 1290, 12), (255, 245, 225), w=8)
    text(cv, "MOM INC.", 755, 1180, 64, (40, 60, 110))
    text(cv, "est. today", 755, 1250, 40, INK, path=CR)


def desk(label="MOM"):
    def f(cv, t):
        draw(cv, rrect(-300, 0, 300, 40, 10), (230, 130, 90), w=8)
        draw(cv, rrect(-270, 40, 270, 330, 8), (200, 100, 70), w=8)
        draw(cv, poly([(-120, 0), (120, 0), (100, -70), (-100, -70)]), (255, 215, 80), w=6)
        text(cv, label, 0, -18, 58, INK, path=CR)
    return f


def rulesign(l1, l2, col=RED):
    def f(cv, t):
        draw(cv, rrect(-300, -110, 300, 110, 16), WHITE, w=10)
        cv.drawPath(rrect(-280, -92, 280, 92, 12), strokep(col, 8))
        text(cv, l1, 0, -38, 62, col); text(cv, l2, 0, 42, 62, INK)
    return f


def laptop(gg=False):
    def f(cv, t):
        draw(cv, rrect(-170, -250, 170, -10, 12), (60, 64, 80), w=8)
        cv.drawRect(skia.Rect(-148, -228, 148, -32), fillp((210, 240, 255)))
        if gg:
            n = int(min(40, t * 18))
            s = "g" * n
            for i in range(0, len(s), 11):
                text(cv, s[i:i + 11], -135, -190 + (i // 11) * 46, 44, INK, path=CR, align="l")
        else:
            for i in range(4): cv.drawRect(skia.Rect(-120, -200 + i * 40, 60 + 40 * (i % 2), -188 + i * 40), fillp((130, 150, 180)))
        draw(cv, poly([(-200, 0), (200, 0), (180, -14), (-180, -14)]), (150, 155, 170), w=6)
    return f


def deed(cv, t):
    draw(cv, rrect(-130, -170, 130, 170, 8), (255, 250, 225), w=6)
    text(cv, "HOUSE", 0, -120, 46, INK); text(cv, "DEED", 0, -70, 46, INK)
    text(cv, "owner:", 0, -10, 34, INK, path=CR)
    cv.save(); cv.rotate(-12); cv.drawPath(rrect(-110, 30, 110, 110, 10), strokep(RED, 8)); text(cv, "MOCHI", 0, 72, 52, RED); cv.restore()
    cv.drawCircle(70, 135, 18, fillp((240, 140, 160)))


def floorline(cv, t):
    pass


def s0():
    """Hook: Mom slams the RULE sign on the desk; Mochi, sitting on it, is launched into the air."""
    T = .5
    dk = Prop(desk(), 380, 1400, 1.0, z=4)
    c = Cat(380, 1400, .5, hat="santa", acc=("tie",), seed=.3); c.z = 5
    c.at(-1, expr="smug").at(T, expr="shock")
    c.x.k = [(0, 380), (T, 380), (T + .5, 230), (T + 1.0, 110)]; c.y.k = [(0, 1400), (T, 1400), (T + .45, 1050), (T + 1.0, 1700), (99, 1700)]
    c.rot.k = [(0, 0), (T, 0), (T + 1.0, -360), (99, -360)]
    m = Human(BOSS, 820, 2000, .8, flip=True, seed=.6); m.z = 6
    m.at(-1, pose="point", expr="angry", talk=.5).at(T + .6, pose="hips", expr="smug", talk=.8)
    m.look.k = [(0, (-.9, -.1))]
    sg = Prop(rulesign("RULE 1:", "NO CATS ON DESKS"), 380, 1560, .62, z=5)
    sg.y.k = [(0, 1540), (T, 1560), (99, 1560)]; sg.rot.k = [(0, -6)]
    return Scene(D[0], bg=[(.9, kitchen)], actors=[dk, sg, c, m, pow_(T, 380, 1380, .6)], fg=[SNF], vig=0,
                 cam=Cam((540, 1260, 1.0), (560, 1250, 1.05), shake=(T, T + .3, 14)),
                 items=[dict(big("RULE 1:", 0, 320, 190), pop=False), dict(big("NO CATS ON DESKS.", 0, 500, 160, YELLOW), pop=False),
                        cap("(mom runs the company now.)", 1.0, 680, 54, bg=WHITE)])


def s1():
    """Loophole 1: the cat drops onto Kenji's laptop. Not a desk. The email types itself: gggggg."""
    T = .7
    dk = Prop(desk("KENJI"), 470, 1650, 1.0, z=2)
    lp = Prop(laptop(), 470, 1636, 1.0, z=3); lp.hidden = [(T + .05, 99)]
    lg = Prop(laptop(True), 470, 1636, 1.0, z=3); lg.hidden = [(-99, T + .05)]
    c = Cat(0, 0, .42, hat="santa", seed=.3); c.z = 5; c.at(-1, expr="shock").at(T + .1, expr="smug")
    c.x.k = [(0, 300), (T, 470), (99, 470)]; c.y.k = [(0, 700), (T, 1640), (T + .1, 1625), (T + .2, 1640), (99, 1640)]
    k = Human(SUIT, 860, 2010, .8, flip=True, seed=.4); k.z = 6
    k.at(-1, pose="type", expr="intense").at(T + .1, pose="panic", expr="shock").at(T + 1.0, pose="facepalm", expr="sad")
    k.look.k = [(0, (-.9, .4)), (T, (-.9, -.2))]
    return Scene(D[1], bg=[(1.0, rays(SKY, (190, 225, 255), cy=1500))], actors=[dk, lp, lg, c, k, pow_(T, 470, 1500, .6)], fg=[SNF], vig=0,
                 cam=Cam((540, 1260, 1.04), (540, 1260, 1.0), shake=(T, T + .25, 10)),
                 items=[big("TECHNICALLY:", 0, 320, 160), big("A LAPTOP.", T, 490, 220, YELLOW),
                        cap("(the email now says gggggg)", 1.4, 670, 54, bg=WHITE)])


def s2():
    """Mom: 'OFF.' The cat hops onto Kenji's head instead. Technically: a hat."""
    T = 1.0
    k = Human(SUIT, 560, 2010, .8, seed=.4); k.z = 3
    k.at(-1, pose="idle", expr="worried").at(T + .1, pose="shrug", expr="sad", talk=.6)
    k.look.k = [(0, (.6, -.8))]
    c = Cat(0, 0, .36, hat="santa", seed=.3); c.z = 5; c.at(-1, expr="stare").at(T + .2, expr="smug")
    c.x.k = [(0, 160), (T - .4, 160), (T, 570), (99, 570)]; c.y.k = [(0, 2000), (T - .4, 2000), (T - .2, 1250), (T, 1420), (99, 1420)]
    m = Human(BOSS, 1000, 2010, .78, flip=True, seed=.6); m.z = 4
    m.at(-1, pose="point", expr="angry", talk=.6).at(T + .4, pose="facepalm", expr="sad")
    return Scene(D[2], bg=[(.9, kitchen)], actors=[k, m, c], fg=[SNF], vig=30,
                 cam=Cam((560, 1270, 1.0), (560, 1250, 1.05)),
                 items=[big('"OFF."', 0, 330, 220, until=T), big("TECHNICALLY:", T, 320, 160), big("A HAT.", T, 490, 240, YELLOW)])


def s3():
    """Mom slaps up RULE 2: NO CATS ON HEADS. Close-up, red rays."""
    T = .3
    m = Human(BOSS, 560, 2500, 1.25, seed=.6); m.z = 3
    m.at(-1, pose="point", expr="shout", talk=1.0).at(1.3, pose="hips", expr="smug")
    sg = slap(Prop(rulesign("RULE 2:", "NO CATS ON HEADS"), 470, 1120, .8, z=6), T)
    return Scene(D[3], bg=[(1.0, rays(CORAL, (255, 200, 170), cy=1300))], actors=[m, sg], vig=0,
                 cam=Cam((540, 1250, 1.0), (540, 1260, 1.07), shake=(T, T + .25, 12)),
                 items=[big("NEW RULE.", 0, 320, 200), cap("(she's typing a handbook.)", .9, 520, 56, bg=WHITE)])


def s4():
    """Loophole 2: the cat lies flat on the floor; Kenji has to put his laptop on the cat and work kneeling."""
    T = 1.0
    c = Cat(470, 1760, .55, seed=.3); c.z = 3; c.at(-1, expr="smug").at(T + .5, expr="sleep")
    lp = Prop(laptop(), 0, 0, .7, z=5)
    lp.x.k = [(0, 760), (T - .3, 700), (T, 470), (99, 470)]; lp.y.k = [(0, 1880), (T - .3, 1700), (T, 1455), (99, 1455)]
    k = Human(SUIT, 830, 2120, .8, flip=True, seed=.4); k.z = 4
    k.at(-1, pose="hold", expr="worried").at(T, pose="type", expr="sad")
    k.look.k = [(0, (-.9, .5))]
    return Scene(D[4], bg=[(.9, kitchen)], actors=[c, k, lp, sparkle(T, 470, 1450, seed=5)], fg=[SNF], vig=40,
                 cam=Cam((540, 1300, 1.02), (540, 1300, 1.08)),
                 items=[big("THE CAT", 0, 320, 200), big("IS THE DESK NOW.", .5, 490, 150, YELLOW),
                        cap("(rule 1 says DESKS. not ON.)", 1.5, 670, 52, bg=WHITE)])


def s5():
    """RULE 3: NO CATS. Mochi slides over the house deed: owner MOCHI. Mom is speechless."""
    T = 1.2
    m = Human(BOSS, 800, 2010, .8, flip=True, seed=.6); m.z = 4
    m.at(-1, pose="point", expr="shout", talk=.9).at(T + .3, pose="panic", expr="shock").at(T + 1.2, pose="facepalm", expr="sad")
    m.look.k = [(0, (-.9, 0))]
    c = Cat(260, 2000, .5, hat="santa", acc=("glasses",), seed=.3); c.z = 3; c.at(-1, expr="stare").at(T, expr="smug")
    dd = Prop(deed, 0, 0, .9, z=6); dd.hidden = [(-99, T - .1)]
    dd.x.k = [(0, 330), (T, 330), (T + .3, 640), (99, 640)]; dd.y.k = [(0, 1650), (T, 1650), (T + .3, 1500), (99, 1500)]
    dd.rot.k = [(0, -20), (T + .3, 6), (99, 6)]
    return Scene(D[5], bg=[(.9, kitchen)], actors=[c, m, dd, pow_(T + .3, 640, 1400, .6)], fg=[SNF], vig=20,
                 cam=Cam((540, 1260, 1.0), (520, 1270, 1.05), shake=(T + .3, T + .5, 10)),
                 items=[big('"RULE 3:', 0, 320, 190, until=T), big('NO CATS."', 0, 490, 220, YELLOW, until=T),
                        big("HE OWNS", T, 320, 200), big("THE HOUSE.", T, 490, 210, YELLOW),
                        cap("(since 2019. don't ask.)", T + .7, 670, 56, bg=WHITE)])


def s6():
    """Loop: the frame-1 kitchen office. Mochi back on the desk, Mom slams it again, they glare. Vote."""
    T = .5
    dk = Prop(desk(), 380, 1400, 1.0, z=4)
    c = Cat(380, 1400, .5, hat="santa", acc=("tie",), seed=.3); c.z = 5
    c.at(-1, expr="smug").at(T, expr="stare")
    c.rot.k = [(0, 0), (T, 8), (T + .3, 0)]
    m = Human(BOSS, 820, 2000, .8, flip=True, seed=.6); m.z = 6
    m.at(-1, pose="point", expr="angry", talk=.5).at(T + .6, pose="hips", expr="angry")
    m.look.k = [(0, (-.9, -.1))]
    dd = Prop(deed, 150, 1395, .5, z=6); jig(dd, 5, .3)
    return Scene(D[6], bg=[(.9, kitchen)], actors=[dk, dd, c, m, pow_(T, 380, 1380, .6)], fg=[SNF], vig=0,
                 cam=Cam((540, 1260, 1.0), (560, 1250, 1.05), shake=(T, T + .3, 14)),
                 items=[big("WHO RUNS", 0, 320, 200), big("THE HOUSE?", 0, 490, 210, YELLOW),
                        CS(["A: MOM   B: THE CAT"], .8, 680, 72),
                        ])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("god_rest_ye", 0, s[1], style="tension", bpm=200)
    m.cue("jingle_bells", s[1], s[2], style="sneaky", bpm=220)
    m.cue("deck_the_halls", s[2], s[3], style="jolly", bpm=216)
    m.cue("carol_of_the_bells", s[3], s[4], style="tension", bpm=200, minor=True)
    m.cue("silent_night", s[4], s[5], style="musicbox", bpm=92)
    m.cue("god_rest_ye", s[5], s[5] + 1.2, style="sneaky", bpm=190); m.cue("joy_to_the_world", s[5] + 1.2, s[6], style="triumph", bpm=206)
    m.cue("god_rest_ye", s[6], end, style="tension", bpm=200)
    m.sfx("slam", .5, .7); meow(m, .6, .5); m.sfx("whoosh", .6, .4); m.sting(1.3, "ding", .4)
    m.sfx("whoosh", s[1] + .3, .4); m.sfx("boom", s[1] + .7, .5); meow(m, s[1] + .8, .4); m.sting(s[1] + 1.4, "question", .4)
    m.sting(s[2] + .1, "sad", .3); m.sfx("whoosh", s[2] + .6, .4); m.sfx("pop", s[2] + 1.0, .6); m.sting(s[2] + 1.1, "ding", .4)
    m.sfx("slam", s[3] + .3, .7)
    m.sfx("pop", s[4] + 1.0, .5); m.sting(s[4] + 1.1, "chime", .4); meow(m, s[4] + 1.6, .3)
    m.sfx("whoosh", s[5] + 1.2, .5); m.sfx("slam", s[5] + 1.5, .5); m.sting(s[5] + 1.5, "fanfare", .5)
    m.sfx("slam", s[6] + .5, .7); meow(m, s[6] + .7, .4); m.sting(s[6] + .9, "question", .4); m.sting(s[6] + 1.7, "ding", .3)
    for t in s[1:]: m.sfx("whoosh", t - .12, .22)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep99", scenes, score, check="--check" in sys.argv)
