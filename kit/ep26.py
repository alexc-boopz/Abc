import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
TENT = ((95, 40, 120), (40, 15, 60))
VEL = (150, 40, 90)
GOLD = (240, 190, 70)
PURP = (190, 120, 255)


def ball(d, cx, cy, r, glow=PURP, fish=True):
    # crystal ball = an upside-down fishbowl on a cereal bowl
    d.ell((cx - r - 30, cy - r - 30, cx + r + 30, cy + r + 30), fill=(120, 70, 170), outline=None, width=0)
    d.ell((cx - r, cy - r, cx + r, cy + r), fill=(210, 200, 255), width=7)
    d.ell((cx - r * 0.6, cy - r * 0.7, cx - r * 0.2, cy - r * 0.35), fill=WH, outline=None, width=0)
    if fish:
        d.ell((cx - 30, cy + 10, cx + 30, cy + 45), fill=(255, 150, 40), width=4)
        d.poly([(cx + 28, cy + 28), (cx + 55, cy + 10), (cx + 55, cy + 46)], fill=(255, 150, 40), width=4)
    d.poly([(cx - r * 0.8, cy + r * 0.8), (cx + r * 0.8, cy + r * 0.8), (cx + r * 0.6, cy + r + 50),
            (cx - r * 0.6, cy + r + 50)], fill=(240, 240, 245), width=6)


def card(d, x, y, w, h, label, col):
    d.rect((x, y, x + w, y + h), fill=(255, 248, 225), width=6, r=10)
    d.rect((x + 12, y + 12, x + w - 12, y + h - 12), fill=col, width=0, outline=None, r=6)
    d.text((x + w / 2, y + h - 40), label, 26, INK, font=ANTON)


def p_hook(img):
    d = D(img)
    ball(d, 700, 1180, 170)
    d.rect((540, 1450, 900, 1530), fill=WH, width=6, r=10)
    d.text((720, 1490), "ACCURACY: 0%", 46, R, font=ANTON)


def p_recap(img):
    d = D(img)
    d.rect((490, 900, 890, 1300), fill=(20, 25, 30), width=10, r=14)
    d.text((690, 970), "MOCHIBOT", 60, (60, 220, 230), font=ANTON)
    d.text((690, 1060), "5,000,000", 50, WH, font=ANTON)
    d.text((690, 1130), "preorders", 32, WH, font=ARCH)
    d.text((690, 1220), "Kenji: dust bag", 30, R, font=ARCH)


def p_sign(img):
    d = D(img)
    d.rect((470, 860, 900, 1320), fill=(60, 20, 80), width=8, r=12)
    d.text((685, 940), "MADAME", 48, GOLD, font=ANTON)
    d.text((685, 1020), "KENJI", 76, GOLD, font=ANTON)
    d.text((685, 1120), "sees all", 34, WH, font=ARCH)
    d.text((685, 1180), "(glasses: lost)", 28, (200, 180, 220), font=ARCH)
    d.text((685, 1260), "$50 / reading", 34, G, font=ANTON)


def p_kit(img):
    d = D(img)
    d.rect((470, 840, 900, 1340), fill=WH, width=8, r=10)
    d.text((685, 900), "THE GEAR", 54, INK, font=ANTON)
    for i, (a, b) in enumerate([("crystal ball", "a fishbowl"), ("robe", "mom's curtain"),
                                ("tarot", "UNO cards"), ("incense", "burnt toast")]):
        d.text((585, 990 + i * 85), a, 28, INK, font=ARCH)
        d.text((790, 990 + i * 85), b, 28, (140, 40, 160), font=ANTON)


def p_first(img):
    d = D(img)
    d.rect((470, 1150, 900, 1230), fill=VEL, width=7, r=6)
    ball(d, 685, 980, 110)
    d.rect((510, 1290, 860, 1370), fill=WH, width=5, r=8)
    d.text((685, 1330), "PREDICTIONS: 12", 36, INK, font=ANTON)


def p_score(img):
    d = D(img)
    d.rect((470, 860, 900, 1310), fill=WH, width=8, r=10)
    d.text((685, 920), "SCORECARD", 52, INK, font=ANTON)
    for i, (a, ok) in enumerate([("\"you will be rich\"", False), ("\"you will be tall\"", False),
                                 ("\"it is Tuesday\"", True)]):
        d.text((640, 1010 + i * 80), a, 28, INK, font=ARCH)
        d.text((860, 1010 + i * 80), "OK" if ok else "X", 36, G if ok else R, font=ANTON)
    d.text((685, 1250), "1 / 12", 44, R, font=ANTON)


def p_lotto(img):
    d = D(img)
    d.rect((460, 870, 910, 1290), fill=(255, 245, 200), width=8, r=10)
    d.text((685, 930), "LUCKY TICKET", 50, INK, font=ANTON)
    for i, n in enumerate([4, 8, 15, 16, 23]):
        x = 530 + i * 78
        d.ell((x - 32, 1010, x + 32, 1074), fill=(255, 230, 90) if i % 2 else (255, 140, 120), width=5)
        d.text((x, 1042), str(n), 30, INK, font=ANTON)
    d.text((685, 1150), "$100 each", 46, (20, 150, 60), font=ANTON)
    d.text((685, 1230), "sold: 380", 32, INK, font=ARCH)


def p_live(img):
    d = D(img)
    d.rect((470, 860, 900, 1260), fill=(20, 20, 30), width=10, r=12)
    d.rect((500, 890, 870, 1230), fill=(30, 60, 120), width=0, outline=None)
    for i, n in enumerate([1, 2, 3, 4, 5]):
        x = 545 + i * 70
        d.ell((x - 28, 1030, x + 28, 1086), fill=WH, width=5)
        d.text((x, 1058), str(n), 28, INK, font=ANTON)
    d.text((685, 940), "LIVE DRAW", 44, R, font=ANTON)
    d.text((685, 1170), "winning numbers", 28, WH, font=ARCH)


def p_fail(img):
    d = D(img)
    d.rect((500, 860, 890, 1300), fill=WH, width=8, r=10)
    d.rect((500, 860, 890, 950), fill=R, width=8, r=10)
    d.text((695, 905), "RESULTS", 54, WH, font=ANTON)
    for i, s in enumerate(["tickets: 380", "winners: 0", "angry people: 380"]):
        d.text((695, 1010 + i * 80), s, 32, INK, font=ARCH)
    d.text((695, 1250), "380 REFUNDS", 42, R, font=ANTON)


def p_twist(img):
    d = D(img)
    d.rect((300, 1330, 900, 1420), fill=VEL, width=7, r=6)
    card(d, 330, 1180, 120, 170, "RAIN", (120, 170, 230))
    card(d, 480, 1210, 120, 170, "PIGEON", (180, 180, 190))
    card(d, 640, 1190, 120, 170, "MOM", (255, 170, 190))
    cat(img, 560, 1080, 0.3, "stare")


def p_viral(img):
    d = D(img)
    d.rect((200, 860, 730, 1320), fill=WH, width=8, r=16)
    d.rect((230, 890, 700, 1180), fill=(70, 30, 100), width=5, r=10)
    ball(d, 560, 1060, 55, fish=False)
    cat(img, 360, 1080, 0.25, "smug")
    d.text((465, 1240), "#PSYCHICMOCHI", 52, R, font=ANTON)


def p_brand(img):
    d = D(img)
    d.rect((150, 880, 780, 1340), fill=(40, 10, 60), width=10, r=16)
    d.text((465, 950), "MOCHI'S HOTLINE", 60, GOLD, font=ANTON)
    d.text((465, 1030), "$5 / minute (he purrs)", 30, WH, font=ARCH)
    cat(img, 465, 1200, 0.22, "smug", acc=("crown",))


def p_final(img):
    d = D(img)
    d.rect((560, 1080, 880, 1240), fill=(230, 230, 240), width=7, r=20)
    for i in range(3):
        d.rect((590 + i * 100, 1110, 650 + i * 100, 1160), fill=(60, 60, 80), width=4, r=6)
    d.text((720, 1205), "ON HOLD", 34, R, font=ANTON)
    d.rect((520, 1340, 900, 1410), fill=WH, width=5, r=8)
    d.text((710, 1375), "ROLE: HOLD MUSIC", 38, INK, font=ANTON)


scenes = [
    scene(((60, 20, 100), (170, 60, 160)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=240, cy=1320, s=0.8, expr="smug"),
          items=[TS([("HE SELLS", WH), ("THE FUTURE.", Y), ("HE CAN'T SEE IT.", Y)], 118, 0.05, 400)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((70, 75, 90), (35, 38, 50)), D45, props=p_recap,
          front=lambda img: kenji(img, 230, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Kenji's robot ate the CEO's", "toupee. Mochi got the deal."], 0.4, 460, 36)]),
    scene(TENT, D45, props=p_sign, kenji_=dict(cx=250, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: tell the future.", "Charge for it."], 0.4, 450, 40)]),
    scene(TENT, D45, props=p_kit,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 2", 0.05), CS(["Builds a mystic tent.", "In the hallway."], 0.3, 450, 42),
                 BS(["Very", "ancient."], 2.0, (300, 760), 42)]),
    scene(TENT, D45, props=p_first,
          front=lambda img: kenji(img, 230, 1520, 0.45, "intense"),
          items=[B("DAY 3", 0.05), CS(["First customers.", "He stares into the fish."], 0.3, 450, 40)]),
    scene(TENT, D45, props=p_score,
          front=lambda img: kenji(img, 230, 1520, 0.45, "joy"),
          items=[B("DAY 4", 0.05), CS(["One prediction came true."], 0.3, 450, 42),
                 BS(["Basically", "a prophet."], 2.0, (300, 760), 40)]),
    scene(((40, 40, 50), (15, 15, 20)), 4.0, props=p_lotto,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 5", 0.05), CS(["Predicts the lottery.", "Sells the numbers."], 0.3, 450, 40)]),
    scene(((20, 30, 60), (5, 10, 25)), D45, props=p_live,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "shout"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("DRAW NIGHT", 0.05, xy=(270, 260), color=WH), CS(["380 people watch live.", "The balls drop..."], 0.3, 450, 40)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, kenji_=dict(cx=270, cy=1530, s=0.75, expr="shock"),
          front=lambda img: (sweat(D(img), 520, 1330, 1.3), sweat(D(img), 80, 1390, 1.0)),
          items=[CS(["1, 2, 3, 4, 5.", "He wrote 4, 8, 15, 16, 23."], 0.2, 430, 38),
                 XS("-$38,000", R, 130, 1.6, (465, 640), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(((60, 25, 80), (30, 10, 45)), D45, props=p_twist,
          items=[CS(["Mochi knocks 3 cards", "off the table. Rain. Pigeon. Mom."], 0.2, 430, 34),
                 XS("ALL TRUE.", Y, 130, 2.0, (465, 680), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_viral,
          items=[CS(["Mom films the next one too."], 0.2, 440, 38),
                 XS("150 MILLION VIEWS", WH, 86, 1.6, (465, 650), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.6, 2.2, 14), speed=SL())),
    scene(((70, 20, 120), (20, 10, 40)), D45, ht=(255, 255, 255, 30), props=p_brand,
          items=[CS(["Mochi opens a psychic line.", "He just purrs at you."], 0.2, 430, 38),
                 CS(["Callers: 3,000,000."], 1.6, 620, 40, bg=Y)]),
    scene(((250, 235, 210), (215, 185, 150)), D45, props=p_final,
          kenji_=dict(cx=250, cy=1440, s=0.6, expr="shock"),
          items=[CS(["Kenji gets a job on the hotline."], 0.2, 430, 38),
                 CS(["He hums. For 9 hours.", ], 2.0, 590, 38, bg=Y)]),
    endcard_safe([("PART 27:", Y), ("KENJI OPENS", WH), ("A ZOO", G)], 4.2, acc=("glasses",)),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep26", scenes, tension_idx=7, fail_idx=8, twist_idx=9, dings=[(10, 1.6), (11, 1.6)], booms=[(8, 0.3)],
        check="--check" in sys.argv)
