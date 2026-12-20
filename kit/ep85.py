import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import anim, music
from ep54 import cap, big
from ep59 import rays, pow_, meow, YELLOW, RED
from ep72 import coo

# Part 85: 1 GRANDPA, 6 DINNERS. FORMAT: Against the clock. The $3 grandpa rental went too well: Gerald is booked at
# six Christmas Eve dinners at once and Kenji has 60 minutes to sled him to all of them. Every house goes wrong
# (the story is a nap, the turkey is a pigeon, the wifi fix blacks out the street). The last house is Mom's:
# she booked him first, in 1979, and she pays in pie. Mom wins. Kenji ends up as the replacement grandpa.

NAVY, ICE, PLUM, TEAL, PIE = (24, 30, 92), (200, 236, 255), (120, 40, 110), (30, 170, 160), (226, 150, 60)
SN, SNF = Snow(110, seed=385, wind=-2.5), Snow(30, seed=386, near=True, wind=-3.0)
POSES["push"] = ((300, -420), (260, -400)); POSES["sit"] = ((150, -330), (130, -330)); POSES["story"] = ((260, -560), (90, -300))
POSES["drag"] = ((280, -360), (60, -300))
D = [2.7, 3.1, 3.2, 3.1, 2.6, 3.4, 3.2]
ST = list(np.cumsum([0] + D[:-1]))
ZERO = ST[5] + 2.2                      # the timer hits 00:00 at Mom's door


def timer(st, late=False):
    """Ticking countdown badge. Origin = centre."""
    def f(cv, t):
        g = st + t; left = max(0.0, 3600 * (1 - g / ZERO)); m, s = int(left // 60), int(left % 60)
        hot = left < 600; blink = int(g * 6) % 2
        draw(cv, rrect(-190, -70, 190, 70, 26), (20, 14, 36), w=10)
        draw(cv, ell(-130, 0, 44, 44), YELLOW, w=8); a = g * 9
        cv.drawPath(poly([(-130, 0), (-130 + 32 * math.cos(a), 32 * math.sin(a))], close=False), strokep(INK, 9))
        lab = ("LATE" if blink else "00:00") if late else f"{m:02d}:{s:02d}"
        text(cv, lab, 45, 4, 100, (255, 230, 80) if (hot and blink) or late else (255, 70, 80))
    return f


def tick(p, n=40, f=.5, a=3):
    p.rot.k = [(i * f, a if i % 2 else -a) for i in range(n)]; return p


def beard(cv, s=1.0):
    cv.save(); cv.scale(s, s)
    draw(cv, blob([(-118, 30), (-90, -10), (0, 10), (90, -10), (118, 30), (96, 170), (40, 250), (0, 270), (-40, 250), (-96, 170)]), WHITE, w=7)
    draw(cv, blob([(-96, 70), (-40, 40), (0, 56), (40, 40), (96, 70), (40, 92), (0, 80), (-40, 92)]), (236, 236, 244), w=6); cv.restore()


def santa(cv, y=-185, s=1.0):
    cv.save(); cv.translate(0, y); cv.rotate(-7); cv.scale(s, s)
    draw(cv, blob([(-140, 0), (-90, -130), (40, -210), (190, -120), (150, -90), (140, 0)]), (236, 40, 60), w=9); draw(cv, rrect(-165, -34, 165, 34, 34), WHITE, w=9); draw(cv, ell(186, -96, 40, 40), WHITE, w=8); cv.restore()


class Grandpa(Human):
    """Kenji with a cotton beard and a Santa hat: the replacement grandpa."""
    def _head(self, cv, t, expr):
        super()._head(cv, t, expr); beard(cv); santa(cv)


def sled(cv, t):
    """Red wooden sled, origin = runner centre."""
    for d in (-1, 1): cv.drawPath(poly([(d * 150, -10), (d * 150, -70)], close=False), strokep(INK, 16))
    p = skia.Path(); p.moveTo(-260, 0); p.lineTo(250, 0); p.quadTo(330, 0, 320, -80); cv.drawPath(p, strokep(INK, 26)); cv.drawPath(p, strokep((210, 210, 230), 12))
    draw(cv, rrect(-250, -120, 260, -60, 16), (230, 50, 60), w=10)
    for x in (-160, -40, 80, 200): cv.drawPath(poly([(x, -114), (x, -66)], close=False), strokep((170, 30, 40), 6))


def streaks(cv, t):
    r = random.Random(7)
    for i in range(14):
        y = r.uniform(700, 2000); x = (r.uniform(0, 1400) - t * 2600) % 1500 - 200
        cv.drawPath(poly([(x, y), (x + 220, y)], close=False), strokep(WHITE, 8, 150))


def street(speed=900, dark=0):
    """Snowy night street scrolling left: houses, lamp posts, a moon."""
    walls = [((255, 200, 120), (180, 50, 70)), ((140, 220, 200), (60, 70, 150)), ((255, 160, 190), (110, 40, 120)), ((250, 240, 150), (40, 120, 90))]
    def f(cv, t):
        sky(cv, NAVY, (110, 60, 170), 0, 1500); stars(cv, t, 60, 4, 900); moon(cv, 820, 300, 80)
        skyline(cv, t, 1250, 6, (50, 40, 120), (255, 210, 130))
        off = (t * speed) % 2400
        for i in range(5):
            x = i * 600 - off
            if x < -900: x += 3000
            wl, rf = walls[i % 4]; house(cv, t, x, 1560, 480, 560, wall=wl, roof=rf, window_lit=not dark)
            lamp_post(cv, t, x + 540, 1640, 680)
        ground(cv, 1600, (236, 244, 255), (190, 210, 250)); snow_piles(cv, 1620, seed=int(off / 300))
        if dark: cv.drawRect(skia.Rect(-200, 0, 1300, 2400), fillp((6, 6, 20), int(dark)))
        SN(cv, t)
    return f


def gerald(x, y, s, seed=.3):
    g = Human(GERALD, x, y, s, seed=seed); return g


def s0():
    """Hook: Kenji shoves a sled with Gerald on it down the street, timer ticking."""
    sl = tick(Prop(sled, 470, 2030, 1.25, z=3), 30, .14, 2)
    g = gerald(520, 1900, 1.0); g.z = 4; g.at(-1, pose="panic", expr="shock", talk=.8).at(1.2, pose="cheer", expr="shout", talk=1.2); g.look.k = [(0, (-.6, -.3)), (1.2, (.4, -.4))]
    tick(g, 30, .14, 3)
    k = Human(KENJI, 120, 2080, 1.15, seed=.5); k.z = 5; k.at(-1, pose="push", expr="intense", talk=0).at(1.4, expr="shout", talk=1.0); k.rot.k = [(0, 12), (9, 12)]
    c = Cat(780, 1990, .8, flip=True, hat="santa", seed=1.0); c.z = 6; c.at(-1, expr="happy"); tick(c, 30, .14, 5)
    tm = Prop(timer(ST[0]), 700, 1050, z=8); tm.s.k = [(0, 1.0), (9, 1.0)]
    return Scene(D[0], bg=[(1.0, street(1100)), (1.0, streaks)], actors=[sl, g, k, c, tm], fg=[SNF], vig=0,
                 cam=Cam((480, 1250, 1.08), (470, 1230, 1.0), shake=(0, D[0], 7)),
                 items=[dict(big("1 GRANDPA. 6 DINNERS.", 0, 345, 200), pop=False), dict(cap("(he's 81.)", 0, 500, 70, bg=WHITE), pop=False),
                        big('"60 MINUTES!"', 1.4, 640, 130, YELLOW)])


def s1():
    """House 1: 'tell us a story!' The story is a nap."""
    T = 1.5
    def den(cv, t):
        room(cv, t, wall=(240, 120, 60), floor=(90, 60, 140), y=1500); xmas_tree(cv, t, 880, 1560, 1.0)
        string_lights(cv, t, [(-40, 160), (520, 230), (1120, 150)], sag=60)
    g = gerald(560, 2000, 1.15); g.z = 3; g.at(-1, pose="story", expr="joy", talk=T).at(T, pose="idle", expr="sleep"); g.rot.k = [(0, 0), (T, 0), (T + .4, -14), (9, -14)]
    h = Human(dict(HANA, top=(60, 170, 255)), 130, 2010, .95, seed=.4); h.z = 4; h.flip.set(-1, False); h.at(-1, pose="think", expr="smile").at(T + .3, pose="shrug", expr="worried"); h.look.k = [(0, (.8, -.3))]
    def zz(cv, t):
        if t > T:
            for i in range(3): u = (t * .8 + i / 3) % 1; text(cv, "Z", 700 + 140 * u, 1140 - 230 * u, 80 + 60 * u, WHITE, stroke=12)
    tm = Prop(timer(ST[1]), 700, 1050, z=8)
    return Scene(D[1], bg=[(.85, den)], actors=[g, h, Prop(zz, 0, 0, z=7), tm], vig=0, cam=Cam((470, 1220, 1.0), (500, 1240, 1.08)),
                 items=[big('HOUSE 1: "A STORY!"', 0, 385, 200, until=T), big('"IN 1962, I..."', .45, 560, 150, YELLOW, until=T),
                        big("ZZZ.", T, 385, 260, YELLOW), cap("(that was the whole story.)", T + .5, 560, 62, bg=WHITE)])


def s2():
    """House 2: 'carve the turkey!' The turkey is the pigeon."""
    T = 1.35
    def dining(cv, t):
        sky(cv, (40, 150, 110), (20, 110, 90), 0, 1500)
        for x in range(-60, 1200, 160): cv.drawRect(skia.Rect(x, 0, x + 70, 1500), fillp((60, 175, 130)))
        draw(cv, rrect(380, 300, 760, 700, 10), (255, 220, 120), w=10); glow(cv, 570, 500, 260, (255, 220, 140), 70)
        ground(cv, 1500, (150, 70, 50), (110, 50, 40))
        draw(cv, rrect(-100, 1560, 1200, 1660, 10), WHITE, w=12)
        for x in range(-100, 1200, 90): cv.drawRect(skia.Rect(x, 1660, x + 45, 2300), fillp((230, 60, 70)))
        cv.drawRect(skia.Rect(-100, 1660, 1200, 2300), fillp((180, 30, 50), 90))
    def plate(cv, t): draw(cv, ell(0, 0, 300, 60), WHITE, w=10); draw(cv, ell(0, -6, 230, 40), (230, 236, 245), w=0)
    def cloche(cv, t):
        draw(cv, blob([(-250, 0), (-220, -170), (0, -260), (220, -170), (250, 0)]), (200, 210, 230), w=11); draw(cv, ell(0, -275, 34, 24), (200, 210, 230), w=9)
        cv.drawPath(ell(-110, -150, 40, 70), fillp(WHITE, 170))
    pl = Prop(plate, 560, 1610, z=4)
    p = Pigeon(560, 1600, .95, seed=.6); p.z = 5; p.hidden = [(-9, T)]; p.flap = [(T, T + .9)]
    cl = Prop(cloche, 560, 1610, z=6); cl.y.k = [(0, 1610), (T, 1610), (T + .3, 900), (9, 820)]; cl.x.k = [(T, 560), (T + .4, 1150), (9, 1250)]; cl.rot.k = [(T, 0), (T + .4, 70), (9, 90)]
    g = gerald(210, 2060, 1.1); g.z = 3; g.at(-1, pose="present", expr="smile", talk=.8).at(T, pose="panic", expr="shock"); g.look.k = [(0, (.8, .3))]
    def fork(cv, hr, hl, t): cv.save(); cv.translate(*hr); cv.rotate(20); draw(cv, rrect(-14, -200, 14, 40, 10), (190, 200, 220), w=8); [draw(cv, rrect(-30 + i * 22, -280, -18 + i * 22, -190, 5), (190, 200, 220), w=6) for i in range(3)]; cv.restore()
    g.prop.set(-1, fork); g.prop.set(T, None)
    tm = Prop(timer(ST[2]), 700, 1050, z=8)
    return Scene(D[2], bg=[(.85, dining)], actors=[g, pl, p, cl, pow_(T, 560, 1450, 1.2), tm], vig=0, cam=Cam((470, 1230, 1.0), (480, 1260, 1.08), shake=(T, T + .35, 18)),
                 items=[big('HOUSE 2: "CARVE IT!"', 0, 385, 200, until=T), big('"COO."', T, 385, 280, YELLOW), cap("(that's not a turkey.)", T + .55, 560, 64, bg=WHITE)])


def s3():
    """House 3: 'fix the wifi!' He unplugs it. And the street."""
    T = 1.4
    def lab(cv, t):
        on = t < T
        sky(cv, (255, 150, 200) if on else (40, 20, 50), (255, 190, 220) if on else (30, 16, 40), 0, 1500)
        for y in range(120, 1500, 160): cv.drawPath(poly([(x, y + 30 * math.sin(x * .01)) for x in range(-100, 1300, 50)], close=False), strokep((255, 120, 180) if on else (60, 30, 70), 14))
        ground(cv, 1500, (90, 200, 255) if on else (20, 40, 70), (60, 160, 230) if on else (14, 30, 50))
        draw(cv, rrect(640, 1270, 900, 1500, 18), (250, 250, 255) if on else (70, 70, 90), w=10)
        for i in range(4): cv.drawCircle(690 + i * 56, 1330, 13, fillp((90, 255, 120) if on and int(t * 8 + i) % 2 else (40, 50, 50)))
        for d in (-1, 1): cv.drawPath(poly([(770 + d * 90, 1270), (770 + d * 140, 1060)], close=False), strokep(INK, 14))
        if not on:
            cv.drawPath(ell(560, 600, 260, 200), fillp((255, 255, 255), 0))
    def outside(cv, t):
        if t < T: return
        draw(cv, rrect(-30, 300, 360, 760, 10), (110, 80, 60), w=10); cv.save(); cv.clipPath(rrect(-10, 320, 340, 740, 4), doAntiAlias=True)
        sky(cv, (10, 10, 30), (20, 20, 40), 320, 740); cv.restore()
    g = gerald(380, 2050, 1.1); g.z = 3; g.at(-1, pose="hold", expr="smug", talk=.6).at(T, pose="shrug", expr="smile", talk=.8); g.look.k = [(0, (.9, .2))]
    def plug(cv, hr, hl, t): cv.save(); cv.translate(*hr); draw(cv, rrect(-40, -60, 40, 30, 10), INK, w=0); [cv.drawPath(poly([(d * 18, -60), (d * 18, -110)], close=False), strokep((220, 200, 120), 10)) for d in (-1, 1)]; cv.restore()
    g.prop.set(T, plug)
    cord = Prop(lambda cv, t: cv.drawPath(poly([(770, 1500)] + ([(560, 1800), (400, 1700)] if t >= T else [(800, 1700), (1000, 1760)]), close=False), strokep(INK, 16)), 0, 0, z=2)
    h = Human(dict(MOM, top=(255, 200, 60)), 900, 2080, .9, flip=True, seed=.2); h.z = 2; h.hidden = [(-9, 0), (0, 0)]
    tm = Prop(timer(ST[3]), 700, 1050, z=8)
    return Scene(D[3], bg=[(.85, lab), (.85, outside)], actors=[cord, g, tm, pow_(T, 600, 1400, 1.3)], vig=0, cam=Cam((470, 1240, 1.0), (470, 1220, 1.07), shake=(T, T + .3, 14)),
                 items=[big('HOUSE 3: "FIX THE WIFI!"', 0, 385, 195, until=T), big('"FIXED."', T, 385, 270, YELLOW), cap("(so was the whole street.)", T + .6, 560, 62, bg=WHITE)])


def s4():
    """Dark street, 00:05, one house still lit: Mom's."""
    sl = tick(Prop(sled, 470, 2030, 1.2, z=3), 30, .12, 2)
    g = gerald(520, 1900, .95); g.z = 4; g.at(-1, pose="sit", expr="sleep"); tick(g, 30, .12, 3)
    k = Human(KENJI, 130, 2080, 1.1, seed=.5); k.z = 5; k.at(-1, pose="push", expr="panic", talk=2.4); k.rot.k = [(0, 14), (9, 14)]
    tm = Prop(timer(ST[4]), 700, 1050, z=8); tm.s.k = [(0, 1.0), (.2, 1.25), (.4, 1.0), (1.0, 1.25), (1.2, 1.0), (1.8, 1.25), (2.0, 1.0), (9, 1.0)]
    return Scene(D[4], bg=[(1.0, street(1500, dark=175)), (1.0, streaks)], actors=[sl, g, k, tm], fg=[SNF], vig=40, cam=Cam((480, 1250, 1.0), (470, 1230, 1.1), shake=(0, D[4], 9)),
                 items=[big("LAST HOUSE!", 0, 385, 250, YELLOW), cap("(5 angry dinners behind him.)", .9, 560, 62, bg=WHITE)])


def s5():
    """Mom's door. She booked him first. In 1979."""
    T1, T2 = 1.15, 2.2
    def porch(cv, t):
        sky(cv, (20, 24, 70), (60, 40, 120), 0, 1600); stars(cv, t, 50, 8, 700)
        draw(cv, rrect(-100, 200, 1200, 1620, 0), (250, 190, 150), w=10)
        for x in range(-100, 1200, 70): cv.drawPath(poly([(x, 200), (x, 1620)], close=False), strokep((230, 165, 130), 6))
        draw(cv, rrect(250, 520, 720, 1620, 14), (255, 220, 150), w=12); glow(cv, 485, 1050, 380, (255, 220, 150), 120)
        wreath(cv, 830, 760, 80); string_lights(cv, t, [(-60, 280), (500, 360), (1160, 280)], sag=40)
        ground(cv, 1620, (236, 244, 255), (190, 210, 250))
    def door(cv, t):
        k = smooth((t - (D[5] - .55)) / .2) if t > D[5] - .55 else 0
        w = 470 * k; draw(cv, rrect(250, 520, 250 + max(4, w), 1620, 8), (160, 50, 60), w=11)
    m = Human(MOM, 470, 2030, 1.15, seed=.3); m.z = 3; m.at(-1, pose="hips", expr="smug").at(T1, pose="hold", expr="smug", talk=1.0).at(T2, pose="point", expr="smile", talk=.6); m.look.k = [(0, (.6, 0))]
    m.hidden = [(D[5] - .4, 99)]
    def receipt(cv, hr, hl, t):
        cv.save(); cv.translate(hr[0] + 40, hr[1] - 120); cv.rotate(8); draw(cv, rrect(-110, -150, 110, 150, 6), WHITE, w=8)
        text(cv, "GERALD", 0, -90, 50, INK); text(cv, "1979", 0, -10, 84, RED); text(cv, "PAID: PIE", 0, 80, 40, INK); cv.restore()
    m.prop.set(T1, receipt); m.prop.set(T2, None)
    g = gerald(900, 2060, 1.0, seed=.1); g.z = 4; g.flip.set(-1, True); g.at(-1, pose="idle", expr="sleep").at(T2, pose="cheer", expr="joy", talk=.5)
    g.x.k = [(0, 900), (T2 + .2, 900), (D[5] - .5, 480), (9, 480)]; g.walks = [(T2 + .2, D[5] - .5)]; g.hidden = [(D[5] - .4, 99)]
    def pie(cv, t): draw(cv, ell(0, 0, 150, 46), PIE, w=9); draw(cv, ell(0, -10, 120, 30), (255, 190, 90), w=6); [cv.drawPath(poly([(-90 + i * 45, -24), (-70 + i * 45, 4)], close=False), strokep((200, 110, 40), 6)) for i in range(5)]
    pi = Prop(pie, 470, 1780, z=5); pi.hidden = [(-9, T2), (D[5] - .4, 99)]
    tm = Prop(timer(ST[5]), 700, 1050, z=8)
    return Scene(D[5], bg=[(.85, porch)], actors=[Prop(door, 0, 0, z=6), m, g, pi, tm, pow_(D[5] - .35, 485, 1100, 1.6)], vig=0, cam=Cam((470, 1230, 1.0), (480, 1250, 1.07), shake=(D[5] - .35, D[5], 20)),
                 items=[big('"I BOOKED HIM FIRST."', 0, 385, 205, until=T2), cap("(in 1979.)", T1, 560, 70, bg=WHITE, until=T2), big('"SHE PAYS IN PIE."', T2, 385, 215, YELLOW)])


def s6():
    """Loop: the same street, now Kenji is the grandpa. 5 dinners left."""
    sl = tick(Prop(sled, 470, 2030, 1.25, z=3), 30, .14, 2)
    k = Grandpa(KENJI, 520, 1920, 1.0, seed=.5); k.z = 4; k.at(-1, pose="cheer", expr="shout", talk=1.4).at(1.6, pose="shrug", expr="worried"); tick(k, 30, .14, 3)
    c = Cat(140, 2010, .95, hat="santa", seed=1.0); c.z = 5; c.at(-1, expr="smug"); c.rot.k = [(0, 10), (9, 10)]
    p = Pigeon(820, 1990, .75, flip=True, seed=.2); p.z = 6; p.flap = [(-1, 9)]; tick(p, 30, .14, 5)
    tm = Prop(timer(ST[6], late=True), 700, 1050, z=8)
    return Scene(D[6], bg=[(1.0, street(1100)), (1.0, streaks)], actors=[sl, k, c, p, tm], fg=[SNF], vig=0,
                 cam=Cam((470, 1230, 1.0), (480, 1250, 1.08), shake=(0, D[6], 7)),
                 items=[big("NEW GRANDPA. $3.", 0, 345, 215, YELLOW), CS(["RATE THIS GRANDPA:", "1 TO 10?"], 1.3, 545, 68, bg=WHITE)])


scenes = [s0(), s1(), s2(), s3(), s4(), s5(), s6()]


def score(path, starts, end, *_a, **_k):
    s = list(starts); m = music.Mix(end)
    m.cue("jingle_bells", 0, s[1], style="tension", bpm=232)
    m.cue("god_rest_ye", s[1], s[1] + 1.5, style="musicbox", bpm=150)
    m.cue("silent_night", s[1] + 1.55, s[2], style="musicbox", bpm=70)
    m.cue("we_wish_you", s[2], s[2] + 1.35, style="jolly", bpm=200)
    m.cue("carol_of_the_bells", s[2] + 1.4, s[3], style="sneaky", bpm=180)
    m.cue("deck_the_halls", s[3], s[3] + 1.4, style="jolly", bpm=210)
    m.cue("carol_of_the_bells", s[3] + 1.6, s[4], style="tension", bpm=170, minor=True)
    m.cue("carol_of_the_bells", s[4], s[5], style="tension", bpm=240)
    m.cue("joy_to_the_world", s[5], s[5] + 2.2, style="sneaky", bpm=168)
    m.cue("joy_to_the_world", s[5] + 2.2, s[6], style="triumph", bpm=204)
    m.cue("jingle_bells", s[6], end, style="tension", bpm=232)
    for t in np.arange(0, end, .5): m.sfx("pop", t, .18)
    m.sfx("whoosh", .05, .6); m.sfx("slam", .1, .6); m.bed("wind", 0, s[1], .6)
    m.sting(s[1] + 1.5, "sad", .35)
    m.sfx("whoosh", s[2] + 1.35, .7); m.sfx("boom", s[2] + 1.35, .6); coo(m, s[2] + 1.45, .8)
    m.sfx("pop", s[3] + 1.4, .8); m.sfx("boom", s[3] + 1.45, .9); m.sting(s[3] + 1.9, "ding", .4)
    m.bed("wind", s[4], s[5], .8)
    m.sting(s[5] + 1.15, "question", .5); m.sting(s[5] + 2.2, "chime", .6); m.sfx("slam", s[5] + D[5] - .38, 1.2); m.sting(s[5] + D[5] - .25, "ding", .6)
    m.sting(s[6] + .3, "fanfare", .5); meow(m, s[6] + 1.0, .5); coo(m, s[6] + 1.8, .5)
    for t in s[1:]: m.sfx("whoosh", t - .12, .25)
    m.save(path, fade=.1)


if __name__ == "__main__":
    run("ep85", scenes, score, check="--check" in sys.argv)
