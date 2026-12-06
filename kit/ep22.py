import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
SET = ((235, 225, 205), (190, 170, 140))
GOLD = (230, 190, 90)


def clapper(d, cx, cy, s=1.0, label="KENJI FILMS"):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.rect((*P(-130, -40), *P(130, 110)), fill=(30, 30, 35), width=7, r=6)
    d.poly([P(-130, -40), P(130, -90), P(138, -50), P(-122, 0)], fill=WH, width=6)
    for i in range(4):
        x = -90 + i * 60
        d.poly([P(x, -40 - (x + 130) * 0.19), P(x + 30, -46 - (x + 160) * 0.19), P(x + 35, -6 - (x + 165) * 0.19),
                P(x + 5, 0 - (x + 135) * 0.19)], fill=INK, width=0)
    d.text(P(0, 40), label, int(34 * s), WH, font=ANTON)


def phone_cam(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.rect((*P(-90, -160), *P(90, 160)), fill=(40, 40, 50), width=7, r=20)
    d.rect((*P(-75, -140), *P(75, 140)), fill=(150, 200, 240), width=4, r=10)
    d.line([P(-70, -120), P(10, -10), P(-30, 60), P(60, 130)], fill=WH, width=5)
    d.line([P(10, -10), P(70, -60)], fill=WH, width=5)


def screen(d, box, fill=(20, 20, 25)):
    x0, y0, x1, y1 = box
    d.rect((x0 - 20, y0 - 20, x1 + 20, y1 + 20), fill=(120, 20, 40), width=6, r=6)
    d.rect(box, fill=fill, width=6)


def p_hook(img):
    d = D(img)
    clapper(d, 700, 1250, 1.1, "TAKE 1")
    d.rect((540, 1400, 880, 1480), fill=WH, width=6, r=10)
    d.text((710, 1440), "BUDGET: $0", 52, R, font=ANTON)


def p_recap(img):
    d = D(img)
    d.rect((500, 900, 880, 1300), fill=(20, 120, 180), width=10, r=14)
    d.text((690, 990), "MOCHI", 80, WH, font=ANTON)
    d.text((690, 1080), "ISLAND", 60, Y, font=ANTON)
    d.text((690, 1200), "waitlist 900,000", 30, WH, font=ARCH)


def p_logo(img):
    d = D(img)
    d.rect((450, 840, 900, 1240), fill=(20, 20, 25), width=8, r=14)
    d.text((675, 950), "KENJI", 90, GOLD, font=ANTON)
    d.text((675, 1060), "STUDIOS", 70, WH, font=ANTON)
    d.text((675, 1170), "movies made: 0", 30, (170, 170, 180), font=ARCH)


def p_camera(img):
    d = D(img)
    phone_cam(d, 690, 1150, 1.2)
    d.rect((540, 1400, 860, 1470), fill=Y, width=5, r=8)
    d.text((700, 1435), "THE CAMERA", 42, INK, font=ANTON)


def p_script(img):
    d = D(img)
    d.rect((480, 840, 880, 1360), fill=(255, 252, 240), width=8, r=6)
    d.text((680, 900), "THE SCRIPT", 50, INK, font=ANTON)
    for i, s in enumerate(["EXPLOSION.", "explosion.", "EXPLOSION??", "the end."]):
        d.text((680, 990 + i * 85), s, 36, R if i < 3 else (120, 120, 130), font=ARCH)


def p_fx(img):
    d = D(img)
    d.rect((470, 860, 890, 1300), fill=WH, width=8, r=10)
    d.text((680, 920), "SPECIAL FX", 50, INK, font=ANTON)
    for i, (a, b) in enumerate([("blood", "ketchup"), ("wind", "hair dryer"), ("fire", "a real fire")]):
        d.text((580, 1010 + i * 85), a, 34, INK, font=ARCH)
        d.text((790, 1010 + i * 85), b, 32, R if i == 2 else (20, 120, 180), font=ANTON)


def p_cast(img):
    d = D(img)
    d.rect((470, 860, 890, 1300), fill=(20, 20, 25), width=8, r=10)
    d.text((680, 920), "CAST", 56, GOLD, font=ANTON)
    for i, (a, b) in enumerate([("hero", "Kenji"), ("villain", "Kenji"), ("stunts", "Kenji"), ("tree", "the pigeon")]):
        d.text((580, 1010 + i * 75), a, 32, WH, font=ARCH)
        d.text((790, 1010 + i * 75), b, 32, Y, font=ANTON)


def p_premiere(img):
    d = D(img)
    d.rect((0, 1400, 1080, 1920), fill=(170, 20, 40), width=0, outline=None)
    d.rect((480, 860, 880, 980), fill=(20, 20, 25), width=8, r=10)
    for x in range(500, 870, 40):
        d.ell((x, 870, x + 16, 886), fill=Y, width=0)
    d.text((680, 935), "PREMIERE", 52, GOLD, font=ANTON)


def p_theater(img):
    d = D(img)
    screen(d, (470, 860, 890, 1120))
    d.text((680, 990), "KENJI: THE MOVIE", 40, WH, font=ANTON)
    for row in range(3):
        for x in range(480, 900, 70):
            d.rect((x, 1250 + row * 90, x + 55, 1320 + row * 90), fill=(170, 20, 40), width=4, r=10)


def p_fail(img):
    d = D(img)
    d.rect((500, 860, 890, 1300), fill=WH, width=8, r=10)
    d.rect((500, 860, 890, 950), fill=R, width=8, r=10)
    d.text((695, 905), "THE MOVIE", 50, WH, font=ANTON)
    for i, s in enumerate(["length: 3 min", "thumb on lens: 2 min", "critics: 0%"]):
        d.text((695, 1010 + i * 80), s, 32, INK, font=ARCH)
    d.text((695, 1250), "SPRINKLERS ON", 44, R, font=ANTON)


def p_twist(img):
    d = D(img)
    screen(d, (180, 820, 760, 1300), fill=(150, 200, 240))
    d.rect((180, 1180, 760, 1300), fill=(200, 180, 140), width=0, outline=None)
    d.ell((240, 1000, 420, 1180), fill=(255, 140, 40), outline=None, width=0)
    d.ell((280, 1040, 380, 1140), fill=Y, outline=None, width=0)
    cat(img, 620, 1190, 0.28, "smug", acc=("glasses",))


def p_viral(img):
    d = D(img)
    d.rect((200, 860, 730, 1320), fill=WH, width=8, r=16)
    d.rect((230, 890, 700, 1180), fill=(150, 200, 240), width=5, r=10)
    cat(img, 465, 1080, 0.32, "smug", acc=("glasses",))
    d.text((465, 1240), "#CATINTHEBACK", 50, R, font=ANTON)


def p_studio(img):
    d = D(img)
    d.rect((150, 880, 780, 1340), fill=(20, 20, 25), width=10, r=16)
    d.text((465, 960), "MOCHI: THE MOVIE", 64, GOLD, font=ANTON)
    d.text((465, 1050), "budget: $200,000,000", 30, WH, font=ARCH)
    cat(img, 465, 1230, 0.3, "smug", acc=("crown", "glasses"))


def p_final(img):
    d = D(img)
    d.rect((540, 1150, 880, 1290), fill=(200, 60, 70), width=7, r=40)
    d.ell((690, 1200, 740, 1250), fill=SKIN, width=5)
    d.arc((684, 1190, 746, 1240), 180, 360, fill=HAIR, width=12)
    cat(img, 690, 1090, 0.35, "smug", acc=("crown",))
    d.rect((520, 1330, 860, 1400), fill=WH, width=5, r=8)
    d.text((690, 1365), "ROLE: THE CUSHION", 38, INK, font=ANTON)


scenes = [
    scene(((30, 30, 40), (120, 20, 40)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=240, cy=1320, s=0.8, expr="intense"),
          items=[TS([("HE MADE A", WH), ("BLOCKBUSTER", Y), ("FOR $0.", Y)], 124, 0.05, 400)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((70, 75, 90), (35, 38, 50)), D45, props=p_recap,
          front=lambda img: kenji(img, 230, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Kenji's island sank.", "Mochi got it named after him."], 0.4, 460, 38)]),
    scene(SET, D45, props=p_logo, kenji_=dict(cx=250, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: Hollywood.", "Movies watched: lots."], 0.4, 450, 42)]),
    scene(SET, D45, props=p_camera,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 2", 0.05), CS(["Camera: his phone.", "Screen: cracked."], 0.3, 450, 42),
                 BS(["Gritty."], 2.0, (300, 760), 46)]),
    scene(SET, D45, props=p_script,
          front=lambda img: kenji(img, 230, 1520, 0.45, "intense"),
          items=[B("DAY 3", 0.05), CS(["Writes the script", "in 4 minutes."], 0.3, 450, 42)]),
    scene(SET, D45, props=p_fx,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 4", 0.05), CS(["Special effects:", "whatever's in the kitchen."], 0.3, 440, 40),
                 BS(["Practical", "effects."], 2.0, (300, 760), 42)]),
    scene(((40, 40, 50), (15, 15, 20)), 4.0, props=p_cast,
          front=lambda img: kenji(img, 230, 1520, 0.45, "joy"),
          items=[B("DAY 5", 0.05), CS(["Casting: he plays", "every role himself."], 0.3, 450, 42)]),
    scene(((40, 30, 30), (15, 10, 10)), D45, props=p_theater,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "shout"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("PREMIERE", 0.05, xy=(245, 260), color=WH), CS(["Rents the cinema: $5,000.", "Lights down..."], 0.3, 450, 40)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, kenji_=dict(cx=270, cy=1530, s=0.75, expr="shock"),
          front=lambda img: (sweat(D(img), 520, 1330, 1.3), sweat(D(img), 80, 1390, 1.0)),
          items=[CS(["The \"real fire\" scene", "sets off every sprinkler."], 0.2, 430, 40),
                 XS("-$30,000", R, 130, 1.6, (465, 640), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(SET, D45, props=p_twist,
          items=[CS(["But in the back of every shot:", "Mochi. Judging him."], 0.2, 440, 38),
                 XS("EVERY. SHOT.", Y, 110, 2.0, (465, 660), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_viral,
          items=[CS(["Fans cut a Mochi-only version."], 0.2, 440, 40),
                 XS("120 MILLION VIEWS", WH, 86, 1.6, (465, 650), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.6, 2.2, 14), speed=SL())),
    scene(((70, 20, 120), (20, 10, 40)), D45, ht=(255, 255, 255, 30), props=p_studio,
          items=[CS(["A real studio calls. Not Kenji."], 0.2, 430, 40),
                 CS(["Mochi: best actor (napping)."], 1.6, 600, 40, bg=Y)]),
    scene(((250, 235, 210), (215, 185, 150)), D45, props=p_final,
          kenji_=dict(cx=250, cy=1440, s=0.6, expr="shock"),
          items=[CS(["Kenji gets cast in the sequel."], 0.2, 430, 40),
                 CS(["He gets sat on. 40 takes."], 2.0, 590, 42, bg=Y)]),
    endcard_safe([("PART 23:", Y), ("KENJI BECOMES", WH), ("A SUPERHERO", G)], 4.2, acc=("crown", "glasses")),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep22", scenes, tension_idx=7, fail_idx=8, twist_idx=9, dings=[(10, 1.6), (11, 1.6)], booms=[(8, 0.3)],
        check="--check" in sys.argv)
