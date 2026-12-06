import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
STUDIO = ((250, 215, 230), (220, 160, 190))
RUNWAY = ((40, 30, 60), (10, 8, 20))
BAG = (35, 35, 42)


def bag_outfit(img, cx, cy, s):
    """Trash-bag couture drawn over Kenji's body."""
    d = D(img)
    S = lambda x, y: (cx + x * s, cy + y * s)
    lw = max(4, int(7 * s))
    d.poly([S(-370, 520), S(-300, 290), S(-110, 240), S(110, 240), S(300, 290), S(370, 520),
            S(460, 1200), S(-460, 1200)], fill=BAG, width=lw)
    for x in (-200, 0, 200):
        d.line([S(x - 40, 420), S(x + 10, 1100)], fill=(90, 90, 105), width=max(3, int(10 * s)))
    d.rect((*S(-330, 640), *S(330, 700)), fill=Y, width=lw, r=int(12 * s))
    d.poly([S(-30, 620), S(30, 620), S(70, 760), S(-70, 760)], fill=Y, width=lw)


def trash_roll(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.rect((*P(-90, -70), *P(90, 70)), fill=BAG, width=7, r=10)
    d.ell((*P(60, -70), *P(120, 70)), fill=(60, 60, 70), width=7)
    d.ell((*P(78, -20), *P(102, 20)), fill=(200, 190, 170), width=4)


def sock(d, cx, cy, s=1.0, c=(255, 90, 140)):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.poly([P(-40, -120), P(40, -120), P(40, 40), P(110, 60), P(110, 120), P(-40, 120)], fill=c, width=7)
    d.rect((*P(-40, -120), *P(40, -80)), fill=WH, width=6)
    for y in (-40, 10):
        d.line([P(-40, y), P(40, y)], fill=WH, width=8)


def pigeon(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.ell((*P(-70, -40), *P(70, 60)), fill=(150, 155, 175), width=6)
    d.ell((*P(30, -100), *P(100, -20)), fill=(120, 125, 150), width=6)
    d.ell((*P(65, -75), *P(80, -60)), fill=INK, width=0)
    d.poly([P(98, -65), P(130, -55), P(98, -45)], fill=(255, 170, 60), width=4)
    d.line([P(-10, 60), P(-15, 100)], fill=(255, 140, 120), width=8)
    d.line([P(25, 60), P(30, 100)], fill=(255, 140, 120), width=8)


def p_hook(img):
    d = D(img)
    d.rect((540, 1380, 880, 1480), fill=WH, width=6, r=10)
    d.text((710, 1430), "PRICE: $900", 52, R, font=ANTON)
    trash_roll(d, 720, 1240, 0.9)


def hook_front(img):
    kenji(img, 270, 1180, 0.7, "smug")
    bag_outfit(img, 270, 1180, 0.7)


def p_recap(img):
    d = D(img)
    d.rect((500, 900, 880, 1300), fill=(60, 140, 230), width=10, r=14)
    d.text((690, 990), "MOCHI", 80, WH, font=ANTON)
    d.text((690, 1080), "AIRWAYS", 60, Y, font=ANTON)
    d.text((690, 1200), "3,000,000 booked", 32, WH, font=ARCH)


def p_logo(img):
    d = D(img)
    d.rect((450, 840, 900, 1240), fill=WH, width=8, r=14)
    d.text((675, 950), "KENJI", 90, INK, font=ANTON)
    d.text((675, 1060), "COUTURE", 70, (220, 60, 140), font=ANTON)
    d.text((675, 1170), "sewing skill: 0", 30, (120, 120, 130), font=ARCH)


def p_collection(img):
    d = D(img)
    d.rect((470, 1100, 880, 1130), fill=(150, 150, 160), width=5)
    for i, x in enumerate((540, 675, 810)):
        d.line([(x, 1130), (x, 1170)], fill=INK, width=5)
        d.poly([(x - 55, 1170), (x + 55, 1170), (x + 70, 1420), (x - 70, 1420)], fill=BAG, width=6)
        d.rect((x - 60, 1260, x + 60, 1285), fill=Y, width=4)
    d.rect((500, 1450, 860, 1520), fill=Y, width=5, r=8)
    d.text((680, 1485), "FALL COLLECTION", 40, INK, font=ANTON)


def p_model(img):
    d = D(img)
    d.rect((470, 1250, 900, 1560), fill=(200, 160, 120), width=0, outline=None)
    d.poly([(560, 1250), (810, 1250), (900, 1560), (470, 1560)], fill=(230, 60, 90), width=6)
    pigeon(d, 690, 1150, 1.3)
    d.poly([(620, 1100), (760, 1100), (790, 1230), (590, 1230)], fill=BAG, width=6)
    d.rect((520, 870, 860, 950), fill=WH, width=5, r=8)
    d.text((690, 910), "TOP MODEL", 48, INK, font=ANTON)


def p_fabric(img):
    d = D(img)
    d.rect((470, 860, 890, 1300), fill=WH, width=8, r=10)
    d.text((680, 920), "MATERIALS", 50, INK, font=ANTON)
    for i, (a, b) in enumerate([("trash bags", "$8"), ("duct tape", "$4"), ("\"vision\"", "$40k")]):
        d.text((580, 1010 + i * 85), a, 34, INK, font=ARCH)
        d.text((810, 1010 + i * 85), b, 38, R if i == 2 else G, font=ANTON)
    d.text((680, 1255), "(a loan)", 28, (120, 120, 130), font=ARCH)


def p_invite(img):
    d = D(img)
    d.rect((480, 880, 880, 1200), fill=(20, 20, 25), width=8, r=10)
    d.rect((500, 900, 860, 1180), fill=None, outline=(230, 190, 90), width=4, r=6)
    d.text((680, 970), "FASHION WEEK", 50, (230, 190, 90), font=ANTON)
    d.text((680, 1060), "GUEST LIST", 36, WH, font=ARCH)
    d.text((680, 1130), "Kenji (crayon)", 30, R, font=ARCH)


def p_runway(img):
    d = D(img)
    d.poly([(380, 1000), (560, 1000), (900, 1920), (60, 1920)], fill=(235, 235, 245), width=6)
    for x in (120, 260, 680, 820):
        d.ell((x - 60, 1550, x + 60, 1640), fill=(30, 30, 40), width=4)
    for x, c in ((300, Y), (640, WH)):
        d.poly([(x, 760), (x - 40, 1000), (x + 40, 1000)], fill=c, outline=None, width=0)


def runway_front(img):
    kenji(img, 470, 1200, 0.42, "smug")
    bag_outfit(img, 470, 1200, 0.42)
    sweat(D(img), 560, 1110, 0.9)


def p_fail(img):
    d = D(img)
    d.rect((500, 860, 890, 1280), fill=WH, width=8, r=10)
    d.rect((500, 860, 890, 950), fill=R, width=8, r=10)
    d.text((695, 905), "REVIEWS", 50, WH, font=ANTON)
    for i, s in enumerate(["\"Garbage.\"", "\"Literally.\"", "\"it's leaking\""]):
        d.text((695, 1010 + i * 80), s, 36, INK, font=ARCH)


def fail_front(img):
    kenji(img, 270, 1530, 0.75, "shock")
    bag_outfit(img, 270, 1530, 0.75)
    d = D(img)
    d.poly([(170, 1880), (210, 1760), (240, 1840), (280, 1740), (300, 1900)], fill=(250, 235, 210), width=6)
    sweat(d, 520, 1330, 1.3)
    sweat(d, 80, 1390, 1.0)


def p_twist(img):
    d = D(img)
    d.poly([(380, 1000), (560, 1000), (900, 1920), (60, 1920)], fill=(235, 235, 245), width=6)
    cat(img, 470, 1250, 0.5, "smug", acc=("glasses",))
    sock(d, 400, 1330, 0.45)


def p_viral(img):
    d = D(img)
    d.rect((200, 860, 730, 1320), fill=WH, width=8, r=16)
    d.rect((230, 890, 700, 1180), fill=(250, 215, 230), width=5, r=10)
    sock(d, 465, 1035, 0.9)
    d.text((465, 1240), "#SOCKLOOK", 56, (220, 60, 140), font=ANTON)


def p_maison(img):
    d = D(img)
    d.rect((150, 880, 780, 1340), fill=(20, 20, 25), width=10, r=16)
    d.text((465, 960), "MAISON MOCHI", 72, (230, 190, 90), font=ANTON)
    d.text((465, 1050), "one sock: $3,000", 32, WH, font=ARCH)
    cat(img, 465, 1230, 0.3, "smug", acc=("crown", "glasses"))


def p_final(img):
    d = D(img)
    d.rect((460, 860, 900, 1420), fill=(255, 245, 235), width=8, r=10)
    d.rect((480, 880, 880, 940), fill=(20, 20, 25), width=0, outline=None)
    d.text((680, 910), "MAISON MOCHI", 40, (230, 190, 90), font=ANTON)
    d.rect((520, 1340, 840, 1400), fill=WH, width=5, r=8)
    d.text((680, 1370), "MANNEQUIN #4", 38, INK, font=ANTON)


scenes = [
    scene(((220, 60, 140), (60, 10, 50)), 4.0, ht=(255, 255, 255, 40), props=p_hook, front=hook_front,
          items=[TS([("HIS $900", WH), ("DESIGNER JACKET", Y), ("IS A TRASH BAG.", Y)], 112, 0.05, 400)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((70, 75, 90), (35, 38, 50)), D45, props=p_recap,
          front=lambda img: kenji(img, 230, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Mochi launched an airline.", "Kenji flew in the overhead bin."], 0.4, 460, 38)]),
    scene(STUDIO, D45, props=p_logo, kenji_=dict(cx=250, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: fashion icon.", "Clothes sewn, ever: 0."], 0.4, 450, 42)]),
    scene(STUDIO, D45, props=p_collection,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 2", 0.05), CS(["First collection: trash bags", "with a belt."], 0.3, 450, 40),
                 BS(["It's called", "vision."], 2.0, (300, 760), 42)]),
    scene(((180, 200, 220), (120, 135, 160)), D45, props=p_model,
          front=lambda img: kenji(img, 230, 1520, 0.45, "intense"),
          items=[B("DAY 3", 0.05), CS(["Top model: the pigeon.", "Fee: 3 breadcrumbs."], 0.3, 450, 42)]),
    scene(STUDIO, D45, props=p_fabric,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 4", 0.05), CS(["Borrows $40,000 for", "\"materials\"."], 0.3, 440, 42)]),
    scene(((40, 40, 50), (15, 15, 20)), 4.0, props=p_invite,
          front=lambda img: kenji(img, 230, 1520, 0.45, "joy"),
          items=[B("DAY 5", 0.05), CS(["Gets into Fashion Week.", "Wrote himself on the list."], 0.3, 450, 40)]),
    scene(RUNWAY, D45, props=p_runway, front=runway_front,
          items=[B("THE RUNWAY", 0.05, xy=(255, 260), color=WH), CS(["Cameras flash.", "He walks out. Live."], 0.3, 450, 42)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, front=fail_front,
          items=[CS(["The bag rips. Mid-runway.", "Trash everywhere."], 0.2, 430, 40),
                 XS("-$40,000", R, 130, 1.6, (465, 640), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(RUNWAY, D45, props=p_twist,
          items=[CS(["Mochi walks out after him.", "Wearing one sock."], 0.2, 440, 40),
                 XS("THE CROWD GASPS", Y, 92, 2.0, (465, 660), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_viral,
          items=[CS(["Every magazine wants the sock."], 0.2, 440, 40),
                 XS("SOLD OUT IN 4 MIN", WH, 88, 1.6, (465, 650), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.6, 2.2, 14), speed=SL())),
    scene(((70, 20, 120), (20, 10, 40)), D45, ht=(255, 255, 255, 30), props=p_maison,
          items=[CS(["Mochi launches a fashion house."], 0.2, 430, 40),
                 CS(["Waitlist: 2,000,000."], 1.6, 600, 42, bg=Y)]),
    scene(((250, 235, 210), (215, 185, 150)), D45, props=p_final,
          front=lambda img: kenji(img, 680, 1200, 0.42, "shock", outfit="suit"),
          kenji_=None,
          items=[CS(["Kenji finally works in fashion."], 0.2, 430, 40),
                 CS(["Job: standing very still."], 2.0, 590, 42, bg=Y)]),
    endcard_safe([("PART 21:", Y), ("KENJI BUYS", WH), ("AN ISLAND", G)], 4.2, acc=("crown", "glasses")),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep20", scenes, tension_idx=7, fail_idx=8, twist_idx=9, dings=[(10, 1.6), (11, 1.6)], booms=[(8, 0.3)],
        check="--check" in sys.argv)
