import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
STAGE = ((120, 20, 40), (40, 5, 15))
ROOM = ((240, 225, 200), (200, 180, 150))
GOLD = (240, 190, 70)


def hat(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.ell((*P(-130, -10), *P(130, 40)), fill=(25, 20, 30), width=6)
    d.rect((*P(-85, -200), *P(85, 15)), fill=(25, 20, 30), width=6)
    d.rect((*P(-85, -60), *P(85, -20)), fill=(200, 30, 50), width=0, outline=None)


def p_hook(img):
    d = D(img)
    hat(d, 720, 1320, 1.2)
    d.rect((540, 1450, 900, 1530), fill=WH, width=6, r=10)
    d.text((720, 1490), "RABBITS: 0", 50, R, font=ANTON)


def p_recap(img):
    d = D(img)
    d.rect((490, 900, 890, 1300), fill=(20, 90, 50), width=10, r=14)
    d.text((690, 980), "MOCHI ZOO", 62, Y, font=ANTON)
    d.text((690, 1080), "2,000,000", 50, WH, font=ANTON)
    d.text((690, 1145), "visitors", 30, WH, font=ARCH)
    d.text((690, 1225), "Kenji: the exhibit", 28, R, font=ARCH)


def p_poster(img):
    d = D(img)
    d.rect((470, 860, 900, 1320), fill=(30, 10, 40), width=8, r=12)
    d.text((685, 930), "THE GREAT", 46, GOLD, font=ANTON)
    d.text((685, 1010), "KENJIO", 82, GOLD, font=ANTON)
    d.text((685, 1110), "master of illusion", 30, WH, font=ARCH)
    d.text((685, 1170), "(and of debt)", 28, (200, 180, 220), font=ARCH)
    d.text((685, 1250), "parties: $300", 36, G, font=ANTON)


def p_kit(img):
    d = D(img)
    d.rect((470, 840, 900, 1340), fill=WH, width=8, r=10)
    d.text((685, 900), "THE PROPS", 54, INK, font=ANTON)
    for i, (a, b) in enumerate([("wand", "a chopstick"), ("cape", "a tablecloth"),
                                ("top hat", "a paint can"), ("smoke", "a fire alarm")]):
        d.text((590, 990 + i * 85), a, 30, INK, font=ARCH)
        d.text((790, 990 + i * 85), b, 28, (180, 30, 60), font=ANTON)


def p_cards(img):
    d = D(img)
    for i in range(5):
        x = 520 + i * 70
        d.rect((x, 920 + abs(i - 2) * 20, x + 120, 1100 + abs(i - 2) * 20), fill=WH, width=5, r=10)
        d.text((x + 60, 1010 + abs(i - 2) * 20), "A", 54, INK, font=ANTON)
    d.rect((510, 1200, 870, 1280), fill=Y, width=5, r=8)
    d.text((690, 1240), "52 ACES OF SPADES", 34, INK, font=ANTON)


def p_party(img):
    d = D(img)
    d.rect((480, 900, 890, 1240), fill=(255, 240, 245), width=8, r=10)
    d.text((685, 960), "BIRTHDAY SHOW", 44, (200, 40, 90), font=ANTON)
    d.text((685, 1040), "\"pick a card\"", 34, INK, font=ARCH)
    d.text((685, 1100), "kid: \"ace of spades\"", 30, INK, font=ARCH)
    d.text((685, 1170), "kid: \"they ALL are\"", 30, R, font=ARCH)
    for i, c in enumerate([(255, 90, 90), (90, 170, 255), (255, 210, 60)]):
        d.ell((520 + i * 140, 1270, 600 + i * 140, 1370), fill=c, width=5)


def p_ticket(img):
    d = D(img)
    d.rect((470, 870, 900, 1290), fill=WH, width=8, r=10)
    d.rect((470, 870, 900, 970), fill=(130, 30, 160), width=8, r=10)
    d.text((685, 920), "THEATER SHOW", 48, WH, font=ANTON)
    d.text((685, 1050), "big finale:", 34, INK, font=ARCH)
    d.text((685, 1130), "THE ESCAPE", 54, (130, 30, 160), font=ANTON)
    d.text((685, 1220), "theater rent: $10,000", 28, R, font=ARCH)


def p_box(img):
    d = D(img)
    d.rect((520, 900, 860, 1340), fill=(150, 100, 60), width=8, r=8)
    for y in (1000, 1240):
        d.rect((500, y, 880, y + 30), fill=(90, 90, 100), width=5)
    d.rect((660, 1100, 720, 1170), fill=GOLD, width=5, r=6)
    d.text((690, 1310), "LOCKED", 34, WH, font=ANTON)


def p_fail(img):
    d = D(img)
    d.rect((500, 860, 890, 1300), fill=WH, width=8, r=10)
    d.rect((500, 860, 890, 950), fill=R, width=8, r=10)
    d.text((695, 905), "THE ESCAPE", 52, WH, font=ANTON)
    for i, s in enumerate(["time inside: 6 hours", "key: also inside", "audience: left"]):
        d.text((695, 1010 + i * 80), s, 30, INK, font=ARCH)
    d.text((695, 1250), "FIRE DEPT CALLED", 36, R, font=ANTON)


def p_twist(img):
    d = D(img)
    d.rect((150, 1300, 800, 1380), fill=(90, 60, 40), width=7, r=6)
    hat(d, 465, 1290, 0.9)
    cat(img, 465, 1110, 0.27, "smug")
    for (x, y) in ((280, 980), (650, 960), (620, 1160)):
        sparkle(d, x, y, 26, fill=Y)


def p_viral(img):
    d = D(img)
    d.rect((200, 860, 730, 1320), fill=WH, width=8, r=16)
    d.rect((230, 890, 700, 1180), fill=(120, 20, 40), width=5, r=10)
    hat(d, 465, 1170, 0.55)
    cat(img, 465, 1060, 0.2, "smug")
    d.text((465, 1240), "#HATCAT", 64, R, font=ANTON)


def p_brand(img):
    d = D(img)
    d.rect((150, 880, 780, 1340), fill=(30, 10, 40), width=10, r=16)
    d.text((465, 950), "MOCHI: NOW", 62, GOLD, font=ANTON)
    d.text((465, 1025), "YOU SEE HIM", 50, GOLD, font=ANTON)
    d.text((465, 1090), "nightly in Las Vegas", 28, WH, font=ARCH)
    hat(d, 465, 1300, 0.55)
    cat(img, 465, 1200, 0.18, "smug", acc=("crown",))


def p_final(img):
    d = D(img)
    hat(d, 720, 1240, 1.0)
    cat(img, 720, 1040, 0.22, "smug", acc=("crown",))
    d.rect((520, 1340, 900, 1410), fill=WH, width=5, r=8)
    d.text((710, 1375), "ROLE: THE HAT STAND", 34, INK, font=ANTON)


scenes = [
    scene(((80, 10, 30), (200, 40, 80)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=240, cy=1320, s=0.8, expr="smug"),
          items=[TS([("HE MADE", WH), ("$10,000", Y), ("DISAPPEAR.", Y)], 124, 0.05, 400)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((70, 75, 90), (35, 38, 50)), D45, props=p_recap,
          front=lambda img: kenji(img, 230, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Kenji was a fake lion.", "Mochi was the real one."], 0.4, 460, 38)]),
    scene(ROOM, D45, props=p_poster, kenji_=dict(cx=250, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: magic.", "Money from thin air."], 0.4, 450, 40)]),
    scene(ROOM, D45, props=p_kit,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 2", 0.05), CS(["Gathers the props."], 0.3, 450, 42),
                 BS(["Pure", "mystery."], 2.0, (300, 760), 44)]),
    scene(ROOM, D45, props=p_cards,
          front=lambda img: kenji(img, 230, 1520, 0.45, "intense"),
          items=[B("DAY 3", 0.05), CS(["Buys a trick deck online.", "$4. A steal."], 0.3, 450, 40)]),
    scene(((255, 200, 220), (240, 150, 190)), D45, props=p_party,
          front=lambda img: kenji(img, 230, 1520, 0.45, "joy"),
          items=[B("DAY 4", 0.05), CS(["First gig: a 7th birthday."], 0.3, 450, 40),
                 BS(["Nailed", "it."], 2.0, (300, 760), 44)]),
    scene(((40, 40, 50), (15, 15, 20)), 4.0, props=p_ticket,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 5", 0.05), CS(["Rents a real theater.", "Sells 400 seats."], 0.3, 450, 40)]),
    scene(STAGE, D45, props=p_box,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "shout"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("SHOW NIGHT", 0.05, xy=(270, 260), color=WH), CS(["Locks himself in a box.", "\"Count to ten!\""], 0.3, 450, 40)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, kenji_=dict(cx=270, cy=1530, s=0.75, expr="shock"),
          front=lambda img: (sweat(D(img), 520, 1330, 1.3), sweat(D(img), 80, 1390, 1.0)),
          items=[CS(["400 refunds + rescue bill.", "The money DID disappear."], 0.2, 430, 38),
                 XS("-$33,000", R, 130, 1.6, (465, 640), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(STAGE, D45, props=p_twist,
          items=[CS(["Meanwhile on stage: Mochi", "pops out of the empty hat."], 0.2, 430, 36),
                 XS("TA-DA.", Y, 130, 2.0, (465, 680), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_viral,
          items=[CS(["The fire crew films it."], 0.2, 440, 40),
                 XS("170 MILLION VIEWS", WH, 86, 1.6, (465, 650), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.6, 2.2, 14), speed=SL())),
    scene(((70, 20, 120), (20, 10, 40)), D45, ht=(255, 255, 255, 30), props=p_brand,
          items=[CS(["Vegas calls. For Mochi.", "He naps in a hat. Nightly."], 0.2, 430, 38),
                 CS(["Sold out: 2 years."], 1.6, 620, 40, bg=Y)]),
    scene(((250, 235, 210), (215, 185, 150)), D45, props=p_final,
          kenji_=dict(cx=250, cy=1440, s=0.6, expr="shock"),
          items=[CS(["Kenji finally makes the show."], 0.2, 430, 40),
                 CS(["He holds the hat. Still.", ], 2.0, 590, 38, bg=Y)]),
    endcard_safe([("PART 29:", Y), ("KENJI BECOMES", WH), ("A FARMER", G)], 4.2, acc=("glasses",)),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep28", scenes, tension_idx=7, fail_idx=8, twist_idx=9, dings=[(10, 1.6), (11, 1.6)], booms=[(8, 0.3)],
        check="--check" in sys.argv)
