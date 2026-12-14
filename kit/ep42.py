import sys
sys.path.insert(0, "/home/claude/video")
from anim import *
import music

# Part 42: Kenji wraps presents. FORMAT: Against the clock (big LED timer, fast cuts).
# "10 MINUTES to wrap 5 gifts before MOM gets home." GIFT 1 scarf: paper 2 inches short, "close enough."
# GIFT 2 a bike, wrapped bike-shaped, "she'll NEVER guess." GIFT 3 out of paper: Mom's newspaper, with her
# crossword 90% done. GIFT 4: Mochi hops into the open box, lid on, "*meow*". 00:10 GIFT 5: tangled in tape,
# he wraps HIMSELF. 00:00 Mom walks in: tag "TO: MOM, FROM: KENJI (it's me.)" / "Is there a gift RECEIPT?"
# The meowing box: Mochi pops out in a bow, Mom: "THIS one I keep." Back to the frame-1 shot (loops).
# Ending: mom wins (keeps the cat, returns the son; callback to Part 31's "Can I return my son?").
# Sets: dusty-pink sunset living room, close-up wrapping table, the front door. Hook: timer + mid-throw.

FLOOR_Y = 1420
WALL = (196, 118, 136)
FLOOR = (92, 120, 128)
GOLD = (255, 205, 70)
RED = (230, 50, 60)
YELLOW = (255, 225, 40)
PAPERS = [((220, 40, 60), (255, 255, 255)), ((40, 150, 90), (255, 215, 60)), ((60, 110, 220), (255, 255, 255))]
COMIC = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"


# ---------------------------------------------------------------- sets
def sunset_window(cv, t):
    draw(cv, rrect(560, 260, 960, 760, 10), (250, 240, 230), w=8)
    cv.save()
    cv.clipPath(rrect(585, 285, 935, 735, 4), doAntiAlias=True)
    sky(cv, (255, 150, 110), (255, 210, 150), 285, 735)
    cv.drawCircle(760, 640, 70, fillp((255, 240, 180)))
    skyline(cv, t, 740, col=(150, 80, 100), lit=(255, 230, 150))
    for k in range(14):
        x = 600 + ((k * 53 + t * 40) % 330)
        y = 300 + ((k * 97 + t * 90) % 430)
        cv.drawCircle(x, y, 5, fillp(WHITE, 200))
    cv.restore()
    cv.drawPath(poly([(760, 285), (760, 735)], close=False), strokep((250, 240, 230), 10))
    cv.drawPath(poly([(585, 510), (935, 510)], close=False), strokep((250, 240, 230), 10))
    string_lights(cv, t, [(540, 250), (760, 300), (980, 250)], sag=20, n_per=8, seed=3)


def living(cv, t):
    room(cv, t, wall=WALL, floor=FLOOR, y=FLOOR_Y, window=False)
    sunset_window(cv, t)
    xmas_tree(cv, t, 190, FLOOR_Y + 10, 1.05)
    draw(cv, ell(560, FLOOR_Y + 260, 420, 110), (230, 200, 120), w=6)            # rug
    draw(cv, ell(560, FLOOR_Y + 260, 330, 80), (210, 90, 90), w=0, a=180)


LIVING = [(1.0, living)]


def door_wall(cv, t):
    room(cv, t, wall=WALL, floor=FLOOR, y=FLOOR_Y, window=False)
    draw(cv, rrect(520, 560, 900, FLOOR_Y, 8), (120, 70, 55), w=8)               # the door frame
    for yy in (640, 1000):
        draw(cv, rrect(570, yy, 850, yy + 300, 8), (140, 86, 66), w=5)
    cv.drawCircle(860, 1020, 14, fillp(GOLD))
    wreath(cv, 710, 520, 56)
    draw(cv, rrect(120, 900, 380, 1000, 10), (150, 100, 70), w=6)               # coat shelf
    for i in range(3):
        cv.drawPath(poly([(160 + i * 90, 1000), (160 + i * 90, 1050)], close=False), strokep(INK, 8))


DOOR = [(1.0, door_wall)]


def table_wall(cv, t):
    sky(cv, shade(WALL, 1.08), shade(WALL, 0.8), 0, H)
    for i in range(0, W + 200, 90):
        cv.drawRect(skia.Rect(i - 300, 0, i - 260, H), fillp(shade(WALL, 1.05), 120))
    string_lights(cv, t, [(-100, 160), (540, 240), (W + 100, 160)], sag=30, n_per=12, seed=7)
    # scrap paper stuck to the wall


def table_top(cv, t):
    """Table in front of a close-up Kenji (origin at screen 0,0)."""
    draw(cv, rrect(-200, 1300, W + 200, 1420, 10), (170, 112, 70), w=8)
    cv.drawRect(skia.Rect(-200, 1420, W + 200, H + 200), fillp((120, 78, 50)))
    # tape bits and scraps everywhere
    r = random.Random(4)
    for i in range(10):
        x, y = r.uniform(40, 1040), r.uniform(1310, 1400)
        cv.save()
        cv.translate(x, y)
        cv.rotate(r.uniform(-40, 40))
        cv.drawRect(skia.Rect(-28, -8, 28, 8), fillp((230, 240, 250), 200))
        cv.restore()


# ---------------------------------------------------------------- props
def paper_pattern(cv, path, col, dots, seed=0):
    draw(cv, path, col, w=7)
    cv.save()
    cv.clipPath(path, doAntiAlias=True)
    b = path.getBounds()
    for i in range(int(b.left()) - 60, int(b.right()) + 60, 60):
        for j in range(int(b.top()) - 60, int(b.bottom()) + 60, 60):
            o = 30 if ((j - int(b.top())) // 60) % 2 else 0
            cv.drawCircle(i + o, j, 9, fillp(dots))
    cv.restore()
    draw(cv, path, None, w=7)


def bow(cv, x, y, col=GOLD, s=1.0):
    for sd in (-1, 1):
        draw(cv, blob([(x, y), (x + sd * 70 * s, y - 50 * s), (x + sd * 80 * s, y + 20 * s)]), col, w=5)
    draw(cv, ell(x, y, 20 * s, 18 * s), shade(col, 0.85), w=5)


def gift(w=300, h=220, paper=0, gap=0, ribbon=True, b=True):
    col, dots = PAPERS[paper]

    def f(cv, t):
        body = rrect(-w / 2, -h, w / 2, 0, 10)
        draw(cv, body, (200, 160, 110), w=7)        # the cardboard
        if gap:     # paper too short: bare cardboard strip in the middle
            paper_pattern(cv, rrect(-w / 2, -h, -gap / 2, 0, 10), col, dots)
            paper_pattern(cv, rrect(gap / 2, -h, w / 2, 0, 10), col, dots)
            text(cv, "SCARF", 0, -h / 2 + 18, 46, INK, path=COMIC)
        else:
            paper_pattern(cv, body, col, dots)
        if ribbon and not gap:
            cv.drawRect(skia.Rect(-14, -h, 14, 0), fillp(GOLD))
            cv.drawRect(skia.Rect(-w / 2, -h / 2 - 14, w / 2, -h / 2 + 14), fillp(GOLD))
        if b:
            bow(cv, 0, -h, GOLD)
    return f


def roll(cv, t):
    """Wrapping-paper roll (thrown), with a tail of paper unrolling."""
    p = skia.Path()
    p.moveTo(-120, 0)
    p.cubicTo(-260, 60 + 40 * math.sin(t * 9), -330, -80, -420, 20 + 50 * math.sin(t * 7))
    cv.drawPath(p, strokep(PAPERS[0][0], 40))
    paper_pattern(cv, rrect(-130, -40, 130, 40, 30), *PAPERS[0])
    draw(cv, ell(130, 0, 22, 40), (240, 220, 200), w=5)


def bike_gift(cv, t):
    col, dots = PAPERS[2]
    for x in (-170, 170):
        p = skia.Path()
        p.addCircle(x, -150, 130)
        cv.drawPath(p, strokep(INK, 70))
        cv.drawPath(p, strokep(col, 56))
    frame = skia.Path()
    for a, bpt in [((-170, -150), (-20, -330)), ((-20, -330), (170, -150)), ((-170, -150), (40, -150)),
                   ((40, -150), (-20, -330)), ((-20, -330), (130, -330)), ((130, -330), (170, -150)),
                   ((130, -330), (150, -420)), ((-40, -330), (-60, -380))]:
        frame.moveTo(*a)
        frame.lineTo(*bpt)
    cv.drawPath(frame, strokep(INK, 50))
    cv.drawPath(frame, strokep(col, 36))
    cv.drawPath(poly([(100, -420), (210, -440)], close=False), strokep(INK, 40))
    cv.drawPath(poly([(100, -420), (210, -440)], close=False), strokep(col, 28))
    bow(cv, 150, -440, GOLD, 0.9)
    draw(cv, rrect(-230, -470, -30, -400, 10), WHITE, w=5)
    text(cv, "NOT A BIKE", -130, -423, 34, INK, path=COMIC)


def news_gift(cv, t):
    w, h = 300, 220
    body = rrect(-w / 2, -h, w / 2, 0, 8)
    draw(cv, body, (232, 230, 220), w=7)
    cv.save()
    cv.clipPath(body, doAntiAlias=True)
    for y in range(-h + 20, 0, 22):
        cv.drawRect(skia.Rect(-w / 2 + 16, y, -10, y + 8), fillp((120, 120, 120)))
    text(cv, "NEWS", -80, -h + 44, 40, INK)
    # Mom's crossword, nearly done
    for i in range(5):
        for j in range(5):
            x, y = 14 + i * 26, -h + 30 + j * 26
            blk = (i * 3 + j * 7) % 5 == 0
            cv.drawRect(skia.Rect(x, y, x + 24, y + 24), fillp(INK if blk else WHITE))
            if not blk and (i + j) % 6:
                cv.drawRect(skia.Rect(x + 7, y + 6, x + 17, y + 18), fillp((40, 60, 200), 200))
    cv.restore()
    draw(cv, body, None, w=7)
    bow(cv, 0, -h, (230, 60, 60))


def cat_box_back(cv, t):
    draw(cv, rrect(-170, -250, 170, -200, 6), (170, 120, 70), w=6)


def cat_box_front(lid_t=None, shake_t=None, open_t=None):
    def f(cv, t):
        sh = 0.0
        if shake_t is not None and t > shake_t and (open_t is None or t < open_t):
            sh = 7 * math.sin(t * 50)
        cv.save()
        cv.rotate(sh)
        paper_pattern(cv, rrect(-180, -240, 180, 0, 8), *PAPERS[1])
        if lid_t is not None and t > lid_t and (open_t is None or t < open_t):
            k = min(1, (t - lid_t) / 0.2)
            yy = lerp(-560, -240, k)
            paper_pattern(cv, rrect(-200, yy - 60, 200, yy + 10, 8), *PAPERS[1])
            bow(cv, 0, yy - 60, RED)
            for i in range(3):
                cv.drawCircle(-90 + i * 90, -120, 9, fillp(INK))     # air holes (he's not a monster)
        cv.restore()
    return f


def self_wrap(tag=False):
    """Paper wrapped round Kenji from the shoes to the chin, in his own local coords (s like Kenji's)."""
    def f(cv, t):
        body = blob([(-170, 0), (-190, -300), (-160, -470), (0, -500), (160, -470), (190, -300), (170, 0), (0, 20)])
        paper_pattern(cv, body, *PAPERS[0])
        for y in (-120, -260, -400):
            cv.drawPath(poly([(-180, y), (180, y - 30)], close=False), strokep((230, 240, 250), 18, 200))
        bow(cv, 120, -470, GOLD, 1.3)
        if tag:
            cv.save()
            cv.rotate(-6)
            draw(cv, rrect(-160, -330, 150, -110, 14), WHITE, w=6)
            text(cv, "TO: MOM", 0, -265, 52, INK, path=COMIC)
            text(cv, "FROM: KENJI", 0, -200, 44, INK, path=COMIC)
            text(cv, "(it's me.)", 0, -140, 40, RED, path=COMIC)
            cv.restore()
    return f


def tape_in_hand(cv, hr, hl, t):
    x, y = hr
    draw(cv, ell(x, y - 20, 46, 46), (230, 240, 250), w=6)
    draw(cv, ell(x, y - 20, 22, 22), (196, 118, 136), w=5)
    p = skia.Path()
    p.moveTo(x - 40, y - 20)
    p.cubicTo(x - 160, y + 40 * math.sin(t * 10), hl[0] + 40, hl[1] - 60, hl[0], hl[1])
    cv.drawPath(p, strokep((230, 240, 250), 14, 220))


def empty_tape(cv, hr, hl, t):
    x, y = hr
    draw(cv, ell(x, y - 20, 34, 34), (196, 160, 120), w=6)
    draw(cv, ell(x, y - 20, 22, 22), shade(WALL, 1.08), w=4)


# ---------------------------------------------------------------- the timer (screen space)
def timer(sec0, sec1, dur, red_after=None, flash=False):
    def f(cv, t):
        v = max(0, sec0 + (sec1 - sec0) * min(1, t / dur))
        m, s = divmod(int(math.ceil(v)), 60)
        x, y = 465, 120
        draw(cv, rrect(x - 230, y - 80, x + 230, y + 80, 22), (20, 18, 24), w=8)
        col = (255, 70, 60) if v < 120 else (255, 215, 60)
        if flash and int(t * 6) % 2:
            col = (120, 30, 30)
        glow(cv, x, y, 160, col, 70)
        text(cv, f"{m:02d}:{s:02d}", x, y + 46, 128, col)
    return f


# ---------------------------------------------------------------- cast / scenes
CAM0 = (440, 1290, 1.28)


def scene0():
    k = Human(KENJI, x=330, y=1760, s=0.6)
    k.at(0.0, pose="present", expr="shout").at(0.55, pose="panic", expr="shock", talk=1.2)
    m = Cat(x=720, y=1770, s=0.36, hat="santa")
    m.at(0.0, expr="stare", look=(-0.6, -0.2))
    g1 = Prop(gift(220, 160, 2), x=480, y=1700)
    g2 = Prop(gift(180, 240, 1, ribbon=False), x=610, y=1720)
    rl = Prop(roll, x=620, y=1080)
    rl.z = 3
    rl.x.k = [(0.0, 620), (0.6, 700), (2.6, 740)]
    rl.y.k = [(0.0, 1080), (0.6, 780), (2.6, 700)]
    rl.rot.k = [(0.0, -20), (2.6, 380)]
    return Scene(2.6, bg=LIVING, actors=[g1, g2, k, m, rl], cam=Cam(CAM0, (460, 1270, 1.32), shake=(0.0, 0.3, 8)),
                 fg=[timer(600, 588, 2.6)],
                 items=[dict(XS("WRAP 5 GIFTS.", WHITE, 110, 0.0, (465, 340), ang=-3, wob=2, maxw=820), pop=False),
                        CS(["before MOM gets home."], 0.6, 520, 48, bg=YELLOW)])


def scene1():
    k = Human(KENJI, x=400, y=1640, s=1.0, seed=1.0)
    k.at(0.0, pose="hold", expr="intense").at(1.3, pose="shrug", expr="smug", talk=0.8)
    g = Prop(gift(340, 230, 0, gap=110), x=770, y=1330, s=1.0)
    g.z = 6
    g.y.k = [(0.0, 1250), (0.25, 1330)]
    tb = Prop(lambda cv, t: table_top(cv, t), x=0, y=0)
    tb.z = 5
    return Scene(2.5, bg=[(1.0, table_wall)], actors=[k, tb, g], cam=Cam((540, 1000, 1.0), (540, 1020, 1.06)),
                 fg=[timer(512, 490, 2.5)],
                 items=[CS(["GIFT 1: a scarf."], 0.05, 290, 46, bg=WHITE),
                        dict(XS("paper: 2 inches SHORT.", RED, 84, 0.35, (465, 450), ang=-3, wob=2, maxw=820),
                             until=1.3),
                        XS("...close enough.", WHITE, 96, 1.3, (465, 450), ang=3, wob=2)])


def scene2():
    k = Human(KENJI, x=250, y=1760, s=0.6, seed=2.0)
    k.at(0.0, pose="present", expr="smug", talk=1.2).at(1.5, pose="hips", expr="joy")
    m = Cat(x=860, y=1780, s=0.36, hat="santa", flip=True, seed=2.5)
    m.at(0.0, expr="stare", look=(-0.6, 0.0))
    b = Prop(bike_gift, x=610, y=1740, s=0.95)
    b.rot.k = [(0.0, -6), (0.3, 3), (0.5, 0)]
    return Scene(2.5, bg=LIVING, actors=[b, k, m], cam=Cam((560, 1020, 1.04), (600, 1040, 1.1)),
                 fg=[timer(456, 434, 2.5)],
                 items=[CS(["GIFT 2: a BIKE."], 0.05, 290, 46, bg=WHITE),
                        XS("she'll NEVER guess.", GOLD, 92, 0.5, (465, 450), ang=-3, wob=2, maxw=820)])


def scene3():
    k = Human(KENJI, x=400, y=1640, s=1.0, seed=3.0)
    k.at(0.0, pose="phone", expr="shock").at(1.0, pose="think", expr="worried").at(1.6, pose="hold", expr="smug")
    k.prop.set(0.0, empty_tape)
    k.prop.set(1.0, None)
    g = Prop(news_gift, x=760, y=1330, s=1.1)
    g.z = 6
    g.at(0.0, hide=1.55)
    g.y.k = [(1.55, 1200), (1.8, 1330)]
    tb = Prop(lambda cv, t: table_top(cv, t), x=0, y=0)
    tb.z = 5
    return Scene(2.7, bg=[(1.0, table_wall)], actors=[k, tb, g],
                 cam=Cam((540, 1000, 1.06), (540, 1000, 1.0), shake=(0.0, 0.4, 10)), fg=[timer(245, 220, 2.7)],
                 items=[dict(XS("OUT OF PAPER.", RED, 110, 0.0, (465, 330), ang=-4, wob=3), until=1.55),
                        CS(["GIFT 3: wrapped in", "Mom's NEWSPAPER."], 1.55, 330, 46, bg=WHITE),
                        XS("(her crossword: 90% done.)", WHITE, 64, 1.9, (465, 520), ang=3, wob=2, maxw=820)])


def scene4():
    k = Human(KENJI, x=290, y=1760, s=0.6, flip=True, seed=4.0)
    k.at(0.0, pose="type", expr="intense").at(1.1, pose="hold", expr="smug", flip=False)
    m = Cat(x=900, y=1760, s=0.36, hat="santa", seed=4.5)
    m.at(0.0, expr="happy").at(0.15, x=640, y=1560, move=0.45, rot=-12).at(0.6, y=1700, rot=0, move=0.2)
    m.z = 1
    back = Prop(cat_box_back, x=640, y=1760)
    front = Prop(cat_box_front(lid_t=1.1, shake_t=1.6), x=640, y=1760)
    front.z = 2
    return Scene(2.7, bg=LIVING, actors=[back, m, front, k], cam=Cam((560, 1020, 1.02), (620, 1080, 1.12)),
                 fg=[timer(130, 105, 2.7)],
                 items=[CS(["GIFT 4: an empty box."], 0.05, 290, 46, bg=WHITE),
                        dict(XS("*lid*", WHITE, 72, 1.1, (560, 450), ang=-6), until=1.6),
                        XS("*meow*", (150, 255, 120), 96, 1.6, (465, 450), ang=5, wob=4),
                        CS(["gifts don't meow."], 2.0, 640, 44, bg=YELLOW)])


def scene5():
    k = Human(KENJI, x=480, y=1800, s=0.62, seed=5.0)
    k.at(0.0, pose="panic", expr="shock", rot=-10, move=0.2).at(0.4, rot=10, move=0.4).at(0.8, rot=-6, move=0.4)
    k.prop.set(0.0, tape_in_hand)
    wrap = Prop(self_wrap(), x=480, y=1800, s=0.62)
    wrap.z = 2
    wrap.at(0.0, hide=1.2)
    wrap.rot.k = [(1.2, -6), (2.6, 4)]
    wrap.s.k = [(1.2, 0.3), (1.4, 0.62)]
    return Scene(2.6, bg=DOOR, actors=[k, wrap], cam=Cam((480, 1060, 1.08), (480, 1060, 1.0), shake=(1.2, 1.5, 10)),
                 fg=[timer(12, 1, 2.6)],
                 items=[dict(CS(["GIFT 5: ...the tape."], 0.05, 290, 46, bg=WHITE), until=1.2),
                        XS("he wrapped... HIMSELF.", WHITE, 92, 1.2, (465, 330), ang=-3, wob=2, maxw=820)])


def scene6():
    k = Human(KENJI, x=330, y=1800, s=0.62, seed=6.0)
    k.at(0.0, expr="worried")
    wrap = Prop(self_wrap(tag=True), x=330, y=1800, s=0.62)
    wrap.z = 2
    mom = Human(MOM, x=1250, y=1800, s=0.6, flip=True, seed=6.5)
    mom.at(0.0, x=760, walk=0.8, move=0.8, expr="smile").at(0.9, pose="think", expr="neutral") \
       .at(1.3, pose="hold", expr="smug", talk=1.2)
    return Scene(2.9, bg=DOOR, actors=[k, wrap, mom], cam=Cam((540, 1040, 1.04), (560, 1040, 1.08)),
                 fg=[timer(0, 0, 2.9, flash=True)],
                 items=[XS("MOM'S HOME.", WHITE, 100, 0.0, (465, 330), ang=-3, wob=2),
                        BS(["Is there a gift", "RECEIPT?"], 1.3, (560, 640), 48, tail="right")])


def reset_timer(cv, t):
    """00:00 until the loop shot, then back to 10:00 (frame 1)."""
    (timer(0, 0, 1, flash=True) if t < 1.6 else timer(600, 600, 1))(cv, t)


def scene7():
    k = Human(KENJI, x=330, y=1760, s=0.6, seed=7.0)
    k.at(0.0, pose="facepalm", expr="sad").at(1.6, pose="panic", expr="shock")
    wrap = Prop(self_wrap(), x=330, y=1760, s=0.6)
    wrap.z = 2
    wrap.at(1.6, hide=9)
    mom = Human(MOM, x=740, y=1780, s=0.5, flip=True, seed=7.5)
    mom.at(0.0, pose="beg", expr="joy").at(0.6, pose="cheer", expr="joy", talk=0.9)
    m = Cat(x=560, y=1560, s=0.36, hat="santa", acc=("scarf",), seed=7.2)
    m.at(0.0, y=1700, hide=0.25).at(0.25, y=1550, move=0.3, expr="smug")
    m.z = 1
    back = Prop(cat_box_back, x=560, y=1760)
    front = Prop(cat_box_front(), x=560, y=1760)
    front.z = 2
    rl = Prop(roll, x=520, y=1300)        # same throw as frame 1, so the replay feels continuous
    rl.z = 3
    rl.at(0.0, hide=1.6)
    rl.x.k = [(1.6, 480), (3.2, 620)]
    rl.y.k = [(1.6, 1350), (3.2, 1080)]
    rl.rot.k = [(1.6, -20), (2.6, 200)]
    return Scene(3.2, bg=LIVING, actors=[back, m, front, mom, k, wrap, rl],
                 cam=Cam((560, 1010, 1.06), CAM0), fg=[reset_timer],
                 items=[dict(BS(["THIS one", "I keep."], 0.6, (600, 560), 50, tail="right"), until=1.6),
                        XS("RATE HIS WRAPPING:", WHITE, 84, 1.6, (465, 330), ang=-3, wob=2, maxw=820),
                        CS(["1 to 10? comment below."], 1.9, 500, 46, bg=YELLOW)])


scenes = [scene0(), scene1(), scene2(), scene3(), scene4(), scene5(), scene6(), scene7()]


# ---------------------------------------------------------------- score (public-domain carols)
def score(path, starts, end, *_a, **_k):
    st = list(starts)
    m = music.Mix(end)
    m.cue("deck_the_halls", 0.0, st[3], style="jolly", bpm=184)
    m.cue("god_rest_ye", st[3], st[5], style="tension", bpm=170, minor=True)
    m.cue("carol_of_the_bells", st[5], st[6], style="sneaky", bpm=190)
    m.cue("joy_to_the_world", st[6], st[7], style="triumph", bpm=140)
    m.cue("deck_the_halls", st[7], end, style="jolly", bpm=184)
    for i in range(int(end * 2)):            # the clock never stops ticking
        m.sfx("pop", i * 0.5, 0.25)
    m.sfx("whoosh", 0.0, 0.6)
    m.sting(st[0] + 0.6, "question", 0.6)
    m.sfx("thud", st[1] + 0.25, 0.6)
    m.sting(st[1] + 1.3, "sad", 0.6)
    m.sting(st[2] + 0.5, "ding", 0.6)
    m.sfx("scratch", st[3], 0.7)
    m.sfx("thud", st[3] + 1.7, 0.6)
    m.sting(st[3] + 1.9, "chime", 0.5)
    m.sfx("whoosh", st[4] + 0.15, 0.5)
    m.sfx("slam", st[4] + 1.15, 0.6)
    m.sting(st[4] + 1.6, "question", 0.8)
    m.sfx("whoosh", st[5] + 1.1, 0.6)
    m.sting(st[5] + 1.25, "sad", 0.7)
    m.sfx("slam", st[6] + 0.05, 0.8)        # door
    m.sting(st[6] + 1.3, "question", 0.7)
    m.sfx("pop", st[7] + 0.25, 0.8)          # Mochi pops out
    m.sting(st[7] + 0.6, "fanfare", 0.7)
    m.sfx("whoosh", st[7] + 1.6, 0.5)
    for t in st[1:]:
        m.sfx("whoosh", t - 0.12, 0.3)
    m.save(path, fade=0.1)


if __name__ == "__main__":
    run("ep42", scenes, score, check="--check" in sys.argv)
