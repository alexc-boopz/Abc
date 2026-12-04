import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
NOIR = ((60, 55, 80), (20, 18, 30))
OFFICE = ((200, 175, 140), (140, 110, 80))
MUSEUM = ((230, 220, 240), (170, 160, 190))
DIAMOND = (120, 220, 255)


def gem(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.poly([P(-90, -30), P(-50, -80), P(50, -80), P(90, -30), P(0, 90)], fill=DIAMOND, width=6)
    d.line([P(-90, -30), P(90, -30)], fill=INK, width=4)
    d.line([P(-50, -80), P(-20, -30), P(0, 90)], fill=INK, width=3)
    d.line([P(50, -80), P(20, -30), P(0, 90)], fill=INK, width=3)
    sparkle(d, cx + 80 * s, cy - 90 * s, 22 * s)


def pigeon(d, cx, cy, s=1.0, hat=None):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.poly([P(-90, 20), P(-150, -10), P(-100, 50)], fill=(110, 115, 135), width=5)
    d.ell((*P(-90, -40), *P(70, 70)), fill=(150, 155, 175), width=6)
    d.ell((*P(30, -100), *P(110, -20)), fill=(120, 130, 160), width=6)
    if hat == "shades":
        d.rect((*P(55, -78), *P(115, -55)), fill=INK, width=0, outline=None, r=6)
    else:
        d.ell((*P(68, -72), *P(84, -56)), fill=(255, 140, 0), width=3)
    d.poly([P(108, -62), P(140, -50), P(106, -42)], fill=(255, 190, 60), width=4)
    d.line([P(-10, 70), P(-20, 110)], fill=(230, 80, 80), width=6)
    d.line([P(20, 70), P(30, 110)], fill=(230, 80, 80), width=6)


def magnifier(d, cx, cy, s=1.0):
    d.line([(cx + 60 * s, cy + 60 * s), (cx + 150 * s, cy + 150 * s)], fill=(120, 80, 40), width=int(22 * s))
    d.ell((cx - 90 * s, cy - 90 * s, cx + 90 * s, cy + 90 * s), fill=(200, 235, 255), width=int(12 * s))


def p_hook(img):
    d = D(img)
    magnifier(d, 660, 1100, 1.3)
    d.text((660, 1100), "?", 120, INK, font=ANTON)
    d.rect((520, 1330, 860, 1410), fill=WH, width=6, r=10)
    d.text((690, 1370), "KEYS: MISSING", 42, R, font=ANTON)


def p_recap(img):
    d = D(img)
    d.rect((0, 1400, 1080, 1920), fill=(140, 140, 150), width=0, outline=None)
    d.rect((480, 960, 860, 1360), fill=(200, 150, 90), width=8)
    d.rect((560, 1010, 780, 1090), fill=(20, 25, 45), width=6, r=8)
    d.text((670, 1050), "ATM", 46, G, font=ANTON)
    d.ell((630, 1200, 710, 1280), fill=SKIN, width=5)


def p_card(img):
    d = D(img)
    d.rect((440, 860, 900, 1130), fill=WH, width=8, r=12)
    d.text((670, 920), "KENJI INVESTIGATES", 44, INK, font=ANTON)
    d.text((670, 1000), "$200 / hour", 42, (40, 120, 230), font=ARCH)
    d.text((670, 1075), "(keys not found yet)", 30, (120, 120, 130), font=ARCH)


def p_gear(img):
    d = D(img)
    magnifier(d, 560, 1000, 0.7)
    d.poly([(700, 900), (860, 900), (900, 1250), (660, 1250)], fill=(190, 160, 110), width=7)
    d.line([(780, 900), (780, 1250)], fill=INK, width=5)
    d.rect((560, 1250, 860, 1330), fill=WH, width=6, r=10)
    d.text((710, 1290), "COSTUME SHOP $15", 36, INK, font=ANTON)


def p_case(img):
    d = D(img)
    d.rect((520, 900, 860, 1300), fill=(240, 240, 250), width=8)
    d.rect((540, 920, 840, 1280), fill=(200, 230, 255), width=0, outline=None)
    d.rect((600, 1150, 780, 1280), fill=(120, 90, 160), width=6)
    d.text((690, 1050), "EMPTY", 60, R, font=ANTON, stroke=3)
    d.rect((500, 1340, 880, 1420), fill=Y, width=6, r=10)
    d.text((690, 1380), "REWARD $1,000,000", 38, INK, font=ANTON)


def p_board(img):
    d = D(img)
    d.rect((420, 780, 920, 1340), fill=(170, 120, 70), width=8, r=6)
    pins = [(500, 860), (840, 860), (500, 1260), (840, 1260), (580, 1060)]
    for x, y in pins[:4]:
        d.line([(x, y), (700, 1080)], fill=R, width=5)
        d.rect((x - 50, y - 40, x + 50, y + 40), fill=WH, width=4)
    d.text((500, 860), "MUSEUM", 20, INK, font=ANTON)
    d.text((840, 860), "BREAD", 22, INK, font=ANTON)
    d.text((500, 1260), "WIFI", 22, INK, font=ANTON)
    d.text((840, 1260), "MOM?", 22, INK, font=ANTON)
    d.ell((620, 1000, 780, 1160), fill=WH, width=5)
    pigeon(d, 690, 1090, 0.55)


def p_accuse(img):
    d = D(img)
    d.rect((500, 860, 880, 1100), fill=(20, 25, 45), width=10, r=14)
    d.text((690, 920), "LIVE", 44, R, font=ANTON)
    d.text((690, 1020), "CHANNEL 5", 56, WH, font=ANTON)
    d.ell((660, 1180, 720, 1240), fill=(50, 50, 60), width=5)
    d.line([(690, 1240), (690, 1400)], fill=(50, 50, 60), width=10)


def p_fail(img):
    d = D(img)
    pigeon(d, 700, 1020, 1.1, hat="shades")
    d.rect((520, 1180, 880, 1300), fill=WH, width=7, r=12)
    d.text((700, 1220), "ALIBI:", 36, INK, font=ANTON)
    d.text((700, 1270), "on TV all week", 32, INK, font=ARCH)


def p_twist(img):
    d = D(img)
    d.rect((0, 1380, 1080, 1920), fill=(140, 120, 160), width=0, outline=None)
    for i, x in enumerate((180, 300, 420, 540, 660, 780)):
        for j in range(2):
            y = 1300 - j * 90
            d.rect((x - 50, y - 80, x + 50, y), fill=(210, 215, 225), width=6, r=8)
            d.rect((x - 50, y - 60, x + 50, y - 20), fill=(80, 150, 220), width=0, outline=None)
    cat(img, 470, 1120, 0.4, "happy")
    gem(d, 640, 1060, 0.5)


def p_reward(img):
    d = D(img)
    d.rect((140, 820, 790, 1100), fill=WH, width=8, r=12)
    d.text((465, 880), "CAT DETECTIVE", 72, INK, font=ANTON)
    d.text((465, 990), "SOLVES CASE", 72, R, font=ANTON)
    gem(d, 470, 1290, 0.9)


def p_show(img):
    d = D(img)
    d.rect((140, 900, 800, 1320), fill=(20, 25, 45), width=10, r=14)
    d.text((470, 980), "MOCHI, P.I.", 90, Y, font=ANTON, stroke=3)
    d.text((470, 1080), "NOW STREAMING", 40, WH, font=ARCH)
    cat(img, 470, 1230, 0.3, "smug", acc=("glasses",))


def p_final(img):
    d = D(img)
    d.rect((0, 1380, 1080, 1920), fill=(150, 110, 80), width=0, outline=None)
    d.ell((540, 1200, 880, 1320), fill=(230, 120, 140), width=7)
    d.ell((580, 1220, 840, 1300), fill=(255, 200, 210), width=0, outline=None)
    for k, x in enumerate((680, 730)):
        d.ell((x - 18, 1230, x + 18, 1266), fill=(255, 200, 40), width=5)
        d.line([(x, 1266), (x + 6 * (k * 2 - 1), 1300)], fill=(200, 150, 20), width=8)
    d.text((710, 1360), "MOCHI'S BED", 38, INK, font=ANTON)


scenes = [
    scene(((30, 40, 80), (10, 10, 30)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=240, cy=1320, s=0.8, expr="intense"),
          items=[TS([("HE'S A DETECTIVE NOW.", WH), ("HE CAN'T FIND", Y), ("HIS KEYS.", Y)], 112, 0.05, 400)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((70, 75, 90), (35, 38, 50)), D45, props=p_recap,
          front=lambda img: kenji(img, 230, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Mochi's couch coins built a bank.", "Kenji is the ATM."], 0.4, 460, 40)]),
    scene(OFFICE, D45, props=p_card, kenji_=dict(cx=250, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: private detective.", "Business cards: printed."], 0.4, 450, 40)]),
    scene(OFFICE, D45, props=p_gear,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 2", 0.05), CS(["The gear: a trench coat", "and a magnifying glass."], 0.3, 450, 42),
                 BS(["I look", "expensive."], 2.0, (320, 790), 42)]),
    scene(MUSEUM, D45, props=p_case,
          front=lambda img: kenji(img, 230, 1520, 0.45, "intense"),
          items=[B("DAY 3", 0.05), CS(["First case: the city museum's", "giant diamond is GONE."], 0.3, 450, 38)]),
    scene(NOIR, D45, props=p_board,
          front=lambda img: kenji(img, 230, 1520, 0.45, "intense"),
          items=[B("DAY 4", 0.05), CS(["3 days. 40 feet of red string."], 0.3, 440, 40),
                 BS(["It's always", "the pigeon."], 2.0, (260, 690), 40)]),
    scene(((40, 30, 30), (15, 10, 10)), D45, props=p_accuse,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "shout"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("THE ACCUSATION", 0.05, xy=(275, 260), color=WH), CS(["Live TV. \"The thief is...", "THE PIGEON!\""], 0.3, 450, 42)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, kenji_=dict(cx=270, cy=1530, s=0.75, expr="shock"),
          front=lambda img: (sweat(D(img), 520, 1330, 1.3), sweat(D(img), 80, 1390, 1.0)),
          items=[CS(["The pigeon has a lawyer.", "Kenji is sued."], 0.2, 430, 42),
                 XS("-$50,000", R, 130, 1.6, (465, 640), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(MUSEUM, D45, props=p_twist,
          items=[CS(["Mochi smells tuna in the", "museum gift shop."], 0.2, 440, 42),
                 XS("THE DIAMOND WAS IN A CAN", Y, 72, 2.0, (465, 660), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_reward,
          items=[CS(["It was never stolen. It fell in."], 0.2, 440, 40),
                 XS("REWARD: MOCHI", WH, 100, 1.6, (465, 650), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.6, 2.2, 14), speed=SL())),
    scene(((70, 20, 120), (20, 10, 40)), D45, ht=(255, 255, 255, 30), props=p_show,
          items=[CS(["A streaming service calls."], 0.2, 430, 44),
                 CS(["8 seasons. Ordered tonight."], 1.6, 600, 44, bg=Y)]),
    scene(((250, 235, 210), (215, 185, 150)), D45, props=p_final,
          kenji_=dict(cx=250, cy=1440, s=0.6, expr="shock"),
          items=[CS(["Kenji finally finds his keys.", "In Mochi's bed."], 0.2, 430, 42),
                 CS(["His role on the show: Suspect #3."], 2.0, 620, 36, bg=Y)]),
    endcard_safe([("PART 17:", Y), ("KENJI BUILDS", WH), ("A THEME PARK", G)], 4.2, acc=("crown", "glasses")),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep16", scenes, tension_idx=6, fail_idx=7, twist_idx=8, dings=[(9, 1.6), (10, 1.6)], booms=[(7, 0.3)],
        check="--check" in sys.argv)
