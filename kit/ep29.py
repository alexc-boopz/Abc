import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
FIELD = ((150, 210, 255), (120, 190, 90))
ROOM = ((240, 225, 200), (200, 180, 150))
DIRT = (120, 80, 50)
GRASS = (90, 170, 70)
ORANGE = (250, 140, 30)
ROAD = (110, 110, 120)


def pumpkin(d, cx, cy, r):
    for dx in (-0.55, 0.55, 0):
        d.ell((cx + dx * r - r * 0.6, cy - r * 0.8, cx + dx * r + r * 0.6, cy + r * 0.8), fill=ORANGE, width=max(3, int(r / 12)))
    d.rect((cx - r * 0.1, cy - r * 1.05, cx + r * 0.1, cy - r * 0.75), fill=(70, 130, 50), width=max(3, int(r / 15)), r=3)


def roundabout(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.ell((*P(-330, -120), *P(330, 120)), fill=ROAD, width=6)
    d.ell((*P(-220, -75), *P(220, 75)), fill=GRASS, width=6)
    for x in (-150, 0, 150):
        d.line([P(x - 40, -100), P(x + 40, -100)], fill=WH, width=int(8 * s))
        d.line([P(x - 40, 100), P(x + 40, 100)], fill=WH, width=int(8 * s))


def truffle(d, cx, cy, r):
    d.ell((cx - r, cy - r * 0.8, cx + r, cy + r * 0.8), fill=(235, 220, 190), width=max(3, int(r / 10)))
    for dx, dy in ((-0.4, -0.2), (0.3, 0.1), (-0.1, 0.35), (0.45, -0.3)):
        d.ell((cx + dx * r - 5, cy + dy * r - 5, cx + dx * r + 5, cy + dy * r + 5), fill=(190, 170, 130), width=0, outline=None)


def p_hook(img):
    d = D(img)
    roundabout(d, 660, 1360, 0.9)
    pumpkin(d, 640, 1350, 26)
    d.rect((700, 1180, 900, 1250), fill=WH, width=5, r=6)
    d.text((800, 1215), "KENJI FARMS", 30, (60, 120, 40), font=ANTON)
    d.line([(800, 1250), (800, 1330)], fill=INK, width=8)


def p_recap(img):
    d = D(img)
    d.rect((490, 900, 890, 1300), fill=(30, 10, 40), width=10, r=14)
    d.text((690, 980), "MOCHI: NOW", 54, (240, 190, 70), font=ANTON)
    d.text((690, 1045), "YOU SEE HIM", 44, (240, 190, 70), font=ANTON)
    d.text((690, 1140), "sold out: 2 years", 30, WH, font=ARCH)
    d.text((690, 1225), "Kenji: the hat stand", 28, R, font=ARCH)


def p_listing(img):
    d = D(img)
    d.rect((470, 860, 900, 1330), fill=WH, width=8, r=12)
    d.rect((470, 860, 900, 950), fill=(60, 130, 50), width=8, r=12)
    d.text((685, 905), "FOR SALE", 52, WH, font=ANTON)
    d.text((685, 1010), "1 ACRE FARMLAND", 40, INK, font=ANTON)
    d.text((685, 1090), "$2,000", 64, (60, 130, 50), font=ANTON)
    d.text((685, 1170), "view: traffic", 30, INK, font=ARCH)
    d.text((685, 1240), "(it's a roundabout)", 28, R, font=ARCH)


def p_tools(img):
    d = D(img)
    d.rect((470, 840, 900, 1340), fill=WH, width=8, r=10)
    d.text((685, 900), "THE GEAR", 54, INK, font=ANTON)
    for i, (a, b) in enumerate([("tractor", "a lawnmower"), ("hose", "a water gun"),
                                ("overalls", "pajamas"), ("barn", "a tent")]):
        d.text((590, 990 + i * 85), a, 30, INK, font=ARCH)
        d.text((790, 990 + i * 85), b, 28, (60, 130, 50), font=ANTON)


def p_seed(img):
    d = D(img)
    d.ell((520, 1150, 860, 1330), fill=DIRT, width=6)
    d.ell((675, 1200, 705, 1225), fill=(250, 235, 190), width=4)
    d.rect((530, 870, 850, 1090), fill=(40, 90, 200), width=7, r=12)
    d.text((690, 925), "STATE FAIR", 40, WH, font=ANTON)
    d.text((690, 990), "biggest pumpkin", 28, WH, font=ARCH)
    d.text((690, 1050), "PRIZE: $50,000", 40, Y, font=ANTON)


def p_preorder(img):
    d = D(img)
    d.rect((480, 870, 890, 1300), fill=(255, 245, 225), width=8, r=10)
    d.text((685, 930), "KENJI PIES", 54, ORANGE, font=ANTON, stroke=3)
    d.text((685, 1010), "pumpkin pie: $40", 32, INK, font=ARCH)
    d.text((685, 1080), "pre-orders: 500", 34, (60, 130, 50), font=ANTON)
    d.text((685, 1150), "pumpkins: 0", 32, R, font=ANTON)
    d.text((685, 1220), "(it's a seed)", 28, INK, font=ARCH)


def p_growth(img):
    d = D(img)
    d.rect((470, 860, 900, 1320), fill=WH, width=8, r=10)
    d.text((685, 920), "GROWTH LOG", 50, INK, font=ANTON)
    d.text((570, 1030), "day 1", 30, INK, font=ARCH)
    d.ell((770, 1020, 790, 1040), fill=(250, 235, 190), width=3)
    d.text((570, 1130), "day 15", 30, INK, font=ARCH)
    d.ell((768, 1118, 792, 1142), fill=(140, 200, 90), width=3)
    d.text((570, 1230), "day 30", 30, INK, font=ARCH)
    pumpkin(d, 780, 1235, 18)
    d.text((685, 1290), "(a grape)", 26, R, font=ARCH)


def p_fair(img):
    d = D(img)
    pumpkin(d, 640, 1150, 160)
    d.rect((470, 1320, 820, 1400), fill=WH, width=5, r=8)
    d.text((645, 1360), "RIVAL: 1,200 LB", 36, INK, font=ANTON)
    d.rect((800, 1260, 900, 1300), fill=(120, 120, 130), width=5, r=4)
    pumpkin(d, 850, 1240, 14)


def p_fail(img):
    d = D(img)
    d.rect((500, 860, 890, 1300), fill=WH, width=8, r=10)
    d.rect((500, 860, 890, 950), fill=R, width=8, r=10)
    d.text((695, 905), "WEIGH-IN", 52, WH, font=ANTON)
    for i, s in enumerate(["Kenji: 0.02 lb", "500 pie refunds", "farming a road: fined"]):
        d.text((695, 1010 + i * 80), s, 30, INK, font=ARCH)
    d.text((695, 1250), "LAST PLACE", 40, R, font=ANTON)


def p_twist(img):
    d = D(img)
    d.ell((150, 1260, 780, 1400), fill=GRASS, width=6)
    d.ell((520, 1290, 700, 1360), fill=DIRT, width=5)
    truffle(d, 610, 1290, 46)
    cat(img, 330, 1160, 0.27, "smug")
    for (x, y) in ((560, 1200), (700, 1220), (640, 1140)):
        sparkle(d, x, y, 24, fill=Y)


def p_viral(img):
    d = D(img)
    d.rect((200, 860, 730, 1320), fill=WH, width=8, r=16)
    d.rect((230, 890, 700, 1180), fill=(120, 190, 90), width=5, r=10)
    truffle(d, 560, 1130, 34)
    cat(img, 400, 1080, 0.18, "smug")
    d.text((465, 1240), "#TRUFFLECAT", 60, R, font=ANTON)


def p_brand(img):
    d = D(img)
    d.rect((150, 880, 780, 1340), fill=(40, 90, 40), width=10, r=16)
    d.text((465, 950), "MOCHI FARMS", 66, Y, font=ANTON)
    d.text((465, 1030), "white truffles, dug by paw", 28, WH, font=ARCH)
    d.text((465, 1090), "$6,000 / lb", 40, WH, font=ANTON)
    truffle(d, 300, 1260, 36)
    cat(img, 520, 1220, 0.18, "smug", acc=("crown",))


def p_final(img):
    d = D(img)
    d.ell((470, 1300, 920, 1400), fill=GRASS, width=6)
    cat(img, 760, 1220, 0.2, "smug", acc=("crown",))
    truffle(d, 600, 1320, 30)
    d.rect((480, 900, 900, 970), fill=WH, width=5, r=8)
    d.text((690, 935), "ROLE: THE SCARECROW", 34, INK, font=ANTON)


def pigeon(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.ell((*P(-50, -30), *P(50, 35)), fill=(150, 155, 170), width=5)
    d.ell((*P(25, -60), *P(65, -20)), fill=(150, 155, 170), width=5)
    d.poly([P(63, -42), P(85, -36), P(63, -32)], fill=Y, width=3)
    d.ell((*P(42, -48), *P(52, -38)), fill=INK, width=0, outline=None)


scenes = [
    scene(((120, 200, 255), (60, 140, 60)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=240, cy=1320, s=0.8, expr="smug"),
          items=[TS([("HIS FARM", WH), ("IS A", WH), ("ROUNDABOUT.", Y)], 124, 0.05, 400)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((70, 75, 90), (35, 38, 50)), D45, props=p_recap,
          front=lambda img: kenji(img, 230, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Mochi got Vegas.", "Kenji held the hat."], 0.4, 460, 40)]),
    scene(ROOM, D45, props=p_listing, kenji_=dict(cx=250, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: farming.", "People always need food."], 0.4, 450, 40)]),
    scene(FIELD, D45, props=p_tools,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 2", 0.05), CS(["Gears up."], 0.3, 450, 42),
                 BS(["Basically", "a cowboy."], 2.0, (300, 760), 44)]),
    scene(FIELD, D45, props=p_seed,
          front=lambda img: kenji(img, 230, 1520, 0.45, "intense"),
          items=[B("DAY 3", 0.05), CS(["Plants ONE pumpkin seed.", "Target: the State Fair."], 0.3, 450, 38)]),
    scene(ROOM, D45, props=p_preorder,
          front=lambda img: kenji(img, 230, 1520, 0.45, "joy"),
          items=[B("DAY 4", 0.05), CS(["Pre-sells the pies.", "Before the pumpkin."], 0.3, 450, 40),
                 BS(["Easy", "money."], 2.0, (300, 780), 44)]),
    scene(FIELD, 4.0, props=p_growth,
          front=lambda img: (kenji(img, 230, 1520, 0.45, "intense"), pigeon(D(img), 330, 1120, 0.9)),
          items=[B("DAY 30", 0.05), CS(["Talks to it every night.", "\"Grow. GROW.\""], 0.3, 450, 40)]),
    scene(((255, 220, 150), (230, 150, 70)), D45, props=p_fair,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "shout"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("FAIR DAY", 0.05, xy=(250, 260), color=WH), CS(["The weigh-in.", "Kenji's pumpkin is up next."], 0.3, 450, 38)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, kenji_=dict(cx=270, cy=1530, s=0.75, expr="shock"),
          front=lambda img: (sweat(D(img), 520, 1330, 1.3), sweat(D(img), 80, 1390, 1.0)),
          items=[CS(["It's a grape. Painted.", "The judges are not fooled."], 0.2, 430, 38),
                 XS("-$29,000", R, 130, 1.6, (465, 640), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(((140, 200, 255), (90, 160, 70)), D45, props=p_twist,
          items=[CS(["Meanwhile on the roundabout:", "Mochi digs a hole."], 0.2, 430, 36),
                 XS("WHITE TRUFFLE.", Y, 110, 2.0, (465, 680), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_viral,
          items=[CS(["A bus driver films it."], 0.2, 440, 40),
                 XS("180 MILLION VIEWS", WH, 86, 1.6, (465, 650), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.6, 2.2, 14), speed=SL())),
    scene(((40, 110, 60), (15, 45, 25)), D45, ht=(255, 255, 255, 30), props=p_brand,
          items=[CS(["The whole roundabout?", "Full of truffles."], 0.2, 430, 40),
                 CS(["Waitlist: 3,000,000."], 1.6, 620, 40, bg=Y)]),
    scene(FIELD, D45, props=p_final,
          kenji_=dict(cx=250, cy=1440, s=0.6, expr="shock"),
          front=lambda img: pigeon(D(img), 250, 1195, 0.8),
          items=[CS(["Kenji finally works the farm."], 0.2, 430, 38),
                 CS(["The pigeon lives on him now."], 2.0, 590, 36, bg=Y)]),
    endcard_safe([("PART 30:", Y), ("KENJI BUILDS A", WH), ("TIME MACHINE", G)], 4.2, acc=("glasses",)),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep29", scenes, tension_idx=7, fail_idx=8, twist_idx=9, dings=[(10, 1.6), (11, 1.6)], booms=[(8, 0.3)],
        check="--check" in sys.argv)
