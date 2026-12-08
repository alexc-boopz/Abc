import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
YARD = ((170, 220, 250), (110, 190, 90))
GRASS = (90, 170, 70)
WOOD = (170, 120, 70)
FENCE = (200, 160, 110)


def fence(d, x0, x1, y0, y1):
    for x in range(x0, x1 + 1, 50):
        d.rect((x - 10, y0, x + 10, y1), fill=FENCE, width=4)
    d.rect((x0 - 20, y0 + 30, x1 + 20, y0 + 50), fill=FENCE, width=4)
    d.rect((x0 - 20, y1 - 60, x1 + 20, y1 - 40), fill=FENCE, width=4)


def pigeon(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.ell((*P(-60, -30), *P(60, 50)), fill=(150, 155, 170), width=5)
    d.ell((*P(30, -80), *P(80, -20)), fill=(150, 155, 170), width=5)
    d.ell((*P(55, -62), *P(67, -50)), fill=INK, outline=None, width=0)
    d.poly([P(78, -52), P(100, -45), P(78, -38)], fill=(255, 170, 60), width=3)
    d.line([P(-10, 50), P(-10, 80)], fill=(255, 140, 120), width=5)
    d.line([P(15, 50), P(15, 80)], fill=(255, 140, 120), width=5)


def fishbowl(d, cx, cy, r):
    d.ell((cx - r, cy - r, cx + r, cy + r), fill=(170, 220, 250), width=6)
    d.ell((cx - 25, cy - 5, cx + 25, cy + 25), fill=(255, 150, 40), width=4)
    d.poly([(cx + 22, cy + 10), (cx + 45, cy - 5), (cx + 45, cy + 25)], fill=(255, 150, 40), width=4)


def p_hook(img):
    d = D(img)
    d.rect((520, 1000, 900, 1400), fill=GRASS, width=0, outline=None)
    fence(d, 540, 880, 1000, 1400)
    fishbowl(d, 720, 1260, 80)
    d.rect((520, 1450, 900, 1530), fill=WH, width=6, r=10)
    d.text((710, 1490), "ANIMALS: 1 FISH", 46, R, font=ANTON)


def p_recap(img):
    d = D(img)
    d.rect((490, 900, 890, 1300), fill=(40, 10, 60), width=10, r=14)
    d.text((690, 970), "MOCHI'S", 44, (240, 190, 70), font=ANTON)
    d.text((690, 1040), "HOTLINE", 60, (240, 190, 70), font=ANTON)
    d.text((690, 1140), "3M callers", 34, WH, font=ARCH)
    d.text((690, 1220), "Kenji: hold music", 28, R, font=ARCH)


def p_gate(img):
    d = D(img)
    d.rect((470, 880, 900, 980), fill=WOOD, width=7, r=8)
    d.text((685, 930), "KENJI ZOO", 60, Y, font=ANTON)
    d.rect((490, 980, 520, 1380), fill=WOOD, width=6)
    d.rect((850, 980, 880, 1380), fill=WOOD, width=6)
    d.rect((540, 1060, 830, 1200), fill=WH, width=6, r=10)
    d.text((685, 1105), "TICKETS $60", 42, INK, font=ANTON)
    d.text((685, 1160), "kids: also $60", 28, (140, 60, 40), font=ARCH)


def p_animals(img):
    d = D(img)
    d.rect((470, 840, 900, 1340), fill=WH, width=8, r=10)
    d.text((685, 900), "ANIMALS", 56, INK, font=ANTON)
    for i, (a, b) in enumerate([("goldfish", "\"shark\""), ("the pigeon", "\"eagle\""),
                                ("a snail", "\"dragon\""), ("a dog", "\"tiger\"")]):
        d.text((580, 990 + i * 85), a, 28, INK, font=ARCH)
        d.text((800, 990 + i * 85), b, 32, (200, 90, 20), font=ANTON)


def p_eagle(img):
    d = D(img)
    d.rect((500, 1300, 880, 1340), fill=WOOD, width=5)
    pigeon(d, 690, 1200, 1.3)
    d.rect((520, 900, 860, 990), fill=Y, width=5, r=8)
    d.text((690, 945), "BALD EAGLE", 48, INK, font=ANTON)
    d.text((690, 1030), "(has hair)", 30, INK, font=ARCH)


def p_lion(img):
    d = D(img)
    d.rect((480, 880, 900, 1380), fill=(220, 180, 120), width=7, r=10)
    for x in range(510, 900, 55):
        d.rect((x, 880, x + 14, 1380), fill=(70, 70, 80), width=0, outline=None)
    d.rect((540, 1400, 860, 1470), fill=WH, width=5, r=8)
    d.text((700, 1435), "LION (COMING SOON)", 30, INK, font=ANTON)


def p_crowd(img):
    d = D(img)
    d.rect((470, 870, 900, 1290), fill=WH, width=8, r=10)
    d.rect((470, 870, 900, 970), fill=(20, 140, 70), width=8, r=10)
    d.text((685, 920), "OPENING DAY", 50, WH, font=ANTON)
    d.text((685, 1050), "tickets sold: 300", 36, INK, font=ARCH)
    d.text((685, 1140), "$18,000", 60, (20, 150, 60), font=ANTON)
    d.text((685, 1230), "lions: 0", 32, R, font=ARCH)


def p_mane(img):
    d = D(img)
    d.rect((480, 880, 900, 1380), fill=(220, 180, 120), width=7, r=10)
    for x in range(510, 900, 55):
        d.rect((x, 880, x + 14, 1380), fill=(70, 70, 80), width=0, outline=None)
    d.ell((560, 980, 820, 1240), fill=(240, 170, 60), width=7)
    d.ell((620, 1040, 760, 1180), fill=(255, 224, 199), width=6)
    d.text((690, 1110), "RAWR", 36, INK, font=ANTON)


def p_fail(img):
    d = D(img)
    d.rect((500, 860, 890, 1300), fill=WH, width=8, r=10)
    d.rect((500, 860, 890, 950), fill=R, width=8, r=10)
    d.text((695, 905), "INSPECTOR", 50, WH, font=ANTON)
    for i, s in enumerate(["\"shark\": a goldfish", "\"lion\": a man", "permit: none"]):
        d.text((695, 1010 + i * 80), s, 30, INK, font=ARCH)
    d.text((695, 1250), "SHUT DOWN", 46, R, font=ANTON)


def p_twist(img):
    d = D(img)
    d.rect((0, 1320, 1080, 1920), fill=GRASS, width=0, outline=None)
    for x in range(250, 720, 60):
        d.rect((x, 960, x + 14, 1340), fill=(70, 70, 80), width=0, outline=None)
    d.ell((330, 980, 600, 1250), fill=(240, 170, 60), width=0, outline=None)
    cat(img, 465, 1160, 0.3, "happy")


def p_viral(img):
    d = D(img)
    d.rect((200, 860, 730, 1320), fill=WH, width=8, r=16)
    d.rect((230, 890, 700, 1180), fill=(220, 180, 120), width=5, r=10)
    d.ell((350, 920, 580, 1150), fill=(240, 170, 60), outline=None, width=0)
    cat(img, 465, 1080, 0.25, "happy")
    d.text((465, 1240), "#TINYLION", 60, R, font=ANTON)


def p_brand(img):
    d = D(img)
    d.rect((150, 880, 780, 1340), fill=(20, 90, 50), width=10, r=16)
    d.text((465, 950), "MOCHI ZOO", 76, Y, font=ANTON)
    d.text((465, 1035), "animals: 1 (he naps)", 32, WH, font=ARCH)
    cat(img, 465, 1200, 0.22, "smug", acc=("crown",))


def p_final(img):
    d = D(img)
    d.rect((560, 1000, 880, 1280), fill=(220, 180, 120), width=7, r=10)
    for x in range(580, 880, 50):
        d.rect((x, 1000, x + 12, 1280), fill=(70, 70, 80), width=0, outline=None)
    d.rect((600, 1290, 840, 1330), fill=WH, width=4, r=6)
    d.text((720, 1310), "DO NOT FEED", 24, R, font=ANTON)
    d.rect((520, 1360, 900, 1430), fill=WH, width=5, r=8)
    d.text((710, 1395), "ROLE: THE EXHIBIT", 38, INK, font=ANTON)


scenes = [
    scene(((30, 120, 60), (230, 180, 60)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=240, cy=1320, s=0.8, expr="smug"),
          items=[TS([("HE OPENED", WH), ("A ZOO.", Y), ("WITH 1 FISH.", Y)], 124, 0.05, 400)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((70, 75, 90), (35, 38, 50)), D45, props=p_recap,
          front=lambda img: kenji(img, 230, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Kenji's lottery numbers lost.", "Mochi's psychic line won."], 0.4, 460, 36)]),
    scene(YARD, D45, props=p_gate, kenji_=dict(cx=250, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: a zoo.", "In mom's backyard. Again."], 0.4, 450, 40)]),
    scene(YARD, D45, props=p_animals,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 2", 0.05), CS(["Collects the animals."], 0.3, 450, 42),
                 BS(["Very", "wild."], 2.0, (300, 760), 44)]),
    scene(YARD, D45, props=p_eagle,
          front=lambda img: kenji(img, 230, 1520, 0.45, "intense"),
          items=[B("DAY 3", 0.05), CS(["Signs the star attraction.", "Paid in breadcrumbs."], 0.3, 450, 40)]),
    scene(YARD, D45, props=p_lion,
          front=lambda img: kenji(img, 230, 1520, 0.45, "joy"),
          items=[B("DAY 4", 0.05), CS(["Every zoo needs a lion.", "Builds the cage first."], 0.3, 450, 40),
                 BS(["Lion is a", "detail."], 2.0, (300, 760), 40)]),
    scene(((40, 40, 50), (15, 15, 20)), 4.0, props=p_crowd,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 5", 0.05), CS(["300 people show up.", "They want the lion."], 0.3, 450, 40)]),
    scene(YARD, D45, props=p_mane,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "shout"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("THE LION", 0.05, xy=(260, 260), color=WH), CS(["A mop on his head.", "Kenji gets in the cage."], 0.3, 450, 40)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, kenji_=dict(cx=270, cy=1530, s=0.75, expr="shock"),
          front=lambda img: (sweat(D(img), 520, 1330, 1.3), sweat(D(img), 80, 1390, 1.0)),
          items=[CS(["A kid yells: \"the lion", "is wearing CROCS.\""], 0.2, 430, 38),
                 XS("-$27,000", R, 130, 1.6, (465, 640), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(((250, 220, 160), (230, 190, 120)), D45, props=p_twist,
          items=[CS(["Mochi walks into the empty", "cage. Sits in the mop. Yawns."], 0.2, 430, 36),
                 XS("A LION.", Y, 130, 2.0, (465, 680), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_viral,
          items=[CS(["The last kid films it."], 0.2, 440, 40),
                 XS("160 MILLION VIEWS", WH, 86, 1.6, (465, 650), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.6, 2.2, 14), speed=SL())),
    scene(((70, 20, 120), (20, 10, 40)), D45, ht=(255, 255, 255, 30), props=p_brand,
          items=[CS(["The backyard reopens.", "Under new management."], 0.2, 430, 38),
                 CS(["Visitors: 2,000,000."], 1.6, 620, 40, bg=Y)]),
    scene(((250, 235, 210), (215, 185, 150)), D45, props=p_final,
          kenji_=dict(cx=250, cy=1440, s=0.6, expr="shock"),
          items=[CS(["Kenji works at Mochi Zoo."], 0.2, 430, 40),
                 CS(["Sign: \"Wild Kenji. Broke.\"", ], 2.0, 590, 36, bg=Y)]),
    endcard_safe([("PART 28:", Y), ("KENJI BECOMES", WH), ("A MAGICIAN", G)], 4.2, acc=("glasses",)),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep27", scenes, tension_idx=7, fail_idx=8, twist_idx=9, dings=[(10, 1.6), (11, 1.6)], booms=[(8, 0.3)],
        check="--check" in sys.argv)
