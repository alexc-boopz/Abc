import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
STUDY = ((250, 235, 210), (215, 185, 150))
SHOP = ((60, 90, 110), (25, 40, 55))
COVER = (40, 90, 200)
MAT = (120, 210, 190)


def book(d, cx, cy, s=1.0, title="WIN AT", sub="EVERYTHING", color=COVER, by="by KENJI"):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.rect((*P(-150, -210), *P(170, 210)), fill=(235, 230, 215), width=6, r=6)
    d.rect((*P(-170, -220), *P(150, 200)), fill=color, width=7, r=8)
    d.line([P(-140, -220), P(-140, 200)], fill=INK, width=4)
    d.text(P(5, -110), title, int(64 * s), Y, font=ANTON, stroke=3)
    d.text(P(5, -30), sub, int(46 * s), WH, font=ANTON, stroke=3)
    d.text(P(5, 140), by, int(30 * s), WH, font=ARCH)


def stack(d, x, y, n=5, w=260):
    for i in range(n):
        yy = y - i * 46
        off = (i % 2) * 14
        d.rect((x + off, yy - 40, x + off + w, yy), fill=COVER, width=5, r=4)
        d.rect((x + off + w - 20, yy - 36, x + off + w - 6, yy - 4), fill=(235, 230, 215), width=0, outline=None)


def box_of_books(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.poly([P(-220, -40), P(220, -40), P(200, 180), P(-200, 180)], fill=(200, 150, 90), width=7)
    d.poly([P(-220, -40), P(-280, -110), P(-160, -110), P(-120, -40)], fill=(220, 170, 110), width=6)
    d.poly([P(220, -40), P(280, -110), P(160, -110), P(120, -40)], fill=(220, 170, 110), width=6)
    d.text(P(0, 100), "50,000", int(52 * s), INK, font=ANTON)


def p_hook(img):
    d = D(img)
    book(d, 680, 1150, 1.05)
    d.rect((560, 1430, 880, 1530), fill=(20, 25, 45), width=6, r=10)
    d.text((720, 1480), "BANK: $3.12", 44, R, font=ANTON)


def p_recap(img):
    d = D(img)
    d.rect((0, 1380, 1080, 1920), fill=(150, 110, 80), width=0, outline=None)
    d.rect((380, 1200, 880, 1290), fill=MAT, width=6, r=20)
    cat(img, 640, 1180, 0.4, "neutral")


def p_plan(img):
    d = D(img)
    book(d, 650, 1050, 1.0)


def p_research(img):
    laptop(img, 640, 1180, 0.75, screen=lambda d, P: (
        d.poly([P(-60, -210), P(-60, -110), P(40, -160)], fill=R, width=0, outline=None),
        d.text(P(0, -60), "MOTIVATION (1 min)", 30, INK, font=ARCH)))


def p_chapters(img):
    d = D(img)
    d.rect((150, 720, 850, 1180), fill=WH, width=8, r=10)
    d.text((500, 780), "CONTENTS", 56, INK, font=ANTON)
    rows = ["1. Buy low", "2. Sell to your cat", "3. Blame the pigeon", "4. See chapter 1"]
    for i, r in enumerate(rows):
        d.text((200, 870 + i * 76), r, 40, INK, font=ARCH, anchor="lm")


def p_printer(img):
    d = D(img)
    d.rect((480, 950, 880, 1260), fill=(210, 212, 220), width=8, r=16)
    d.rect((530, 900, 830, 960), fill=WH, width=6)
    d.rect((520, 1100, 840, 1150), fill=INK, width=0, outline=None)
    d.ell((800, 990, 840, 1030), fill=G, width=4)
    stack(d, 540, 1450, 4, 280)


def p_launch(img):
    d = D(img)
    d.rect((120, 720, 860, 1180), fill=(20, 25, 45), width=10, r=14)
    d.text((490, 800), "COPIES SOLD", 60, Y, font=ANTON)
    d.text((490, 960), "loading...", 70, WH, font=ANTON)
    d.rect((220, 1060, 760, 1110), fill=(60, 70, 90), width=4, r=10)
    d.rect((220, 1060, 300, 1110), fill=G, width=4, r=10)


def p_fail(img):
    d = D(img)
    d.rect((520, 760, 880, 1060), fill=(20, 25, 45), width=10, r=14)
    d.text((700, 830), "SOLD", 50, WH, font=ANTON)
    d.text((700, 960), "2", 150, R, font=ANTON, stroke=5)
    stack(d, 560, 1500, 6, 260)


def p_twist(img):
    d = D(img)
    d.rect((0, 1380, 1080, 1920), fill=(150, 110, 80), width=0, outline=None)
    box_of_books(d, 470, 1230, 1.0)
    cat(img, 470, 1130, 0.42, "neutral")
    d.text((660, 960), "Z", 80, WH, font=ANTON, stroke=4)


def p_soldout(img):
    d = D(img)
    for i, x in enumerate((180, 470, 760)):
        d.rect((x - 120, 1000, x + 120, 1300), fill=(200, 150, 90), width=6)
        cat(img, x, 1080, 0.3, ["happy", "neutral", "smug"][i])
    d.rect((150, 1340, 800, 1440), fill=R, width=7, r=14)
    d.text((475, 1390), "SOLD OUT", 70, WH, font=ANTON, stroke=3)


def p_trophy(img):
    d = D(img)
    d.poly([(560, 820), (820, 820), (790, 1020), (590, 1020)], fill=(255, 200, 40), width=8)
    d.arc((490, 840, 600, 960), 90, 270, fill=INK, width=10)
    d.arc((780, 840, 890, 960), 270, 90, fill=INK, width=10)
    d.rect((660, 1020, 720, 1110), fill=(255, 200, 40), width=6)
    d.rect((600, 1110, 780, 1170), fill=(120, 80, 40), width=6)
    d.text((690, 920), "#1", 90, INK, font=ANTON)
    cat(img, 320, 1330, 0.45, "smug", acc=("crown", "glasses"))


def p_final(img):
    d = D(img)
    book(d, 660, 1080, 0.9, title="NAP AT", sub="EVERYTHING", color=(240, 120, 160), by="by MOCHI")
    d.text((660, 1330), "(and kenji, p. 312)", 34, INK, font=ARCH)


scenes = [
    scene(((40, 90, 200), (10, 20, 70)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=250, cy=1320, s=0.8, expr="smug"),
          items=[TS([("HE WROTE A BOOK", WH), ("ON GETTING RICH.", Y), ("HE HAS $3.", Y)], 120, 0.05, 380),
                 CS(["chapter 1: \"don't.\""], 1.4, 760, 44, wob=2)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((70, 75, 90), (35, 38, 50)), D45, props=p_recap,
          front=lambda img: kenji(img, 250, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Cat yoga went global.", "Kenji became the mat."], 0.4, 460, 46)]),
    scene(STUDY, D45, props=p_plan, kenji_=dict(cx=270, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: write a", "self-help book."], 0.4, 450, 46)]),
    scene(STUDY, D45, props=p_research,
          front=lambda img: kenji(img, 240, 1520, 0.45, "intense"),
          items=[B("DAY 2", 0.05), CS(["Research: one motivational", "video. At 2x speed."], 0.3, 450, 40),
                 BS(["I'm basically", "a genius now."], 2.0, (330, 800), 40)]),
    scene(STUDY, D45, props=p_chapters,
          front=lambda img: kenji(img, 240, 1520, 0.45, "smug"),
          items=[B("DAY 3", 0.05), CS(["The table of contents:"], 0.3, 440, 46)]),
    scene(((220, 225, 235), (170, 180, 200)), D45, props=p_printer,
          front=lambda img: kenji(img, 240, 1520, 0.45, "intense"),
          items=[B("DAY 4", 0.05), CS(["Printer: \"How many copies?\""], 0.3, 440, 42),
                 BS(["50,000.", "Trust me."], 1.6, (300, 800), 44)]),
    scene(((40, 30, 30), (15, 10, 10)), D45, props=p_launch,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "shock"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("LAUNCH WEEK", 0.05, color=WH), CS(["Book store signing. 7 days."], 0.3, 450, 42)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, kenji_=dict(cx=290, cy=1530, s=0.75, expr="shock"),
          front=lambda img: (sweat(D(img), 540, 1330, 1.3), sweat(D(img), 80, 1390, 1.0)),
          items=[CS(["Both bought by his mom."], 0.2, 430, 44),
                 XS("-$30,000", R, 130, 1.6, (465, 620), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(STUDY, D45, props=p_twist,
          items=[CS(["Then Mochi climbs into", "the box of books."], 0.2, 440, 44),
                 XS("IT FITS HIM PERFECTLY", Y, 80, 2.2, (465, 650), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_soldout,
          items=[CS(["Cat owners lose it."], 0.2, 440, 48),
                 XS("50,000 BOOK BOXES", WH, 96, 1.6, (465, 650), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.6, 2.2, 14), speed=SL())),
    scene(((70, 20, 120), (20, 10, 40)), D45, ht=(255, 255, 255, 30), props=p_trophy,
          items=[CS(["#1 BESTSELLER..."], 0.2, 450, 50),
                 CS(["...in the pet bed category."], 1.8, 620, 42, bg=Y)]),
    scene(((120, 180, 240), (200, 230, 255)), D45, props=p_final,
          kenji_=dict(cx=250, cy=1440, s=0.6, expr="shock"),
          items=[CS(["The 2nd printing has", "a new cover."], 0.2, 420, 46),
                 CS(["Kenji's royalty: 1 can of tuna."], 2.0, 610, 38, bg=Y)]),
    endcard_safe([("PART 14:", Y), ("KENJI GOES TO", WH), ("THE OLYMPICS", G)], 4.2, acc=("crown", "glasses")),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep13", scenes, tension_idx=6, fail_idx=7, twist_idx=8, dings=[(9, 1.6), (10, 1.8)], booms=[(7, 0.3)],
        check="--check" in sys.argv)
