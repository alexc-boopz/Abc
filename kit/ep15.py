import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
MARBLE = ((235, 230, 220), (190, 180, 165))
CLOSET = ((150, 110, 80), (90, 60, 40))
PINK = (255, 150, 180)


def piggy(d, cx, cy, s=1.0, cracked=False):
    P = lambda x, y: (cx + x * s, cy + y * s)
    for lx in (-70, 50):
        d.rect((*P(lx, 60), *P(lx + 40, 130)), fill=PINK, width=6, r=8)
    d.ell((*P(-150, -110), *P(150, 100)), fill=PINK, width=7)
    d.poly([P(-90, -95), P(-60, -160), P(-30, -100)], fill=PINK, width=6)
    d.ell((*P(120, -40), *P(190, 30)), fill=(255, 120, 160), width=6)
    d.ell((*P(140, -15), *P(152, 0)), fill=INK, width=0, outline=None)
    d.ell((*P(160, -15), *P(172, 0)), fill=INK, width=0, outline=None)
    d.ell((*P(60, -60), *P(80, -40)), fill=INK, width=0, outline=None)
    d.rect((*P(-40, -112), *P(40, -98)), fill=INK, width=0, outline=None)
    if cracked:
        d.line([P(-40, -100), P(-10, -40), P(-50, 0), P(-10, 60)], fill=INK, width=6)


def coins(d, cx, cy, n=14, seed=3):
    import random
    r = random.Random(seed)
    for _ in range(n):
        x, y = cx + r.randint(-200, 200), cy + r.randint(-40, 60)
        d.ell((x - 32, y - 18, x + 32, y + 18), fill=(255, 200, 40), width=5)


def atm_box(d, cx, cy):
    d.rect((cx - 200, cy - 220, cx + 200, cy + 220), fill=(200, 150, 90), width=8)
    d.rect((cx - 120, cy - 160, cx + 120, cy - 60), fill=(20, 25, 45), width=6, r=8)
    d.text((cx, cy - 110), "ATM", 56, G, font=ANTON)
    d.rect((cx - 90, cy + 10, cx + 90, cy + 30), fill=INK, width=0, outline=None)


def p_hook(img):
    d = D(img)
    piggy(d, 680, 1160, 1.2)
    d.rect((520, 1360, 860, 1440), fill=WH, width=6, r=10)
    d.text((690, 1400), "THE VAULT", 46, INK, font=ANTON)


def p_recap(img):
    d = D(img)
    d.rect((0, 1380, 1080, 1920), fill=(200, 80, 60), width=0, outline=None)
    cat(img, 640, 1180, 0.42, "smug", acc=("glasses",))
    d.ell((520, 1290, 780, 1360), fill=(80, 140, 230), width=6)


def p_plan(img):
    d = D(img)
    d.poly([(470, 1000), (690, 880), (910, 1000)], fill=(230, 225, 215), width=7)
    for x in (500, 590, 680, 770, 860):
        d.rect((x - 22, 1010, x + 22, 1260), fill=WH, width=6)
    d.rect((460, 1260, 920, 1310), fill=(230, 225, 215), width=7)
    d.text((690, 960), "BANK", 44, INK, font=ANTON)


def p_closet(img):
    d = D(img)
    d.rect((480, 800, 900, 1420), fill=(120, 85, 60), width=8)
    d.rect((500, 820, 880, 1400), fill=(60, 40, 30), width=0, outline=None)
    d.rect((500, 760, 880, 830), fill=Y, width=6, r=8)
    d.text((690, 795), "BANK OF KENJI", 44, INK, font=ANTON)
    d.rect((520, 1080, 860, 1100), fill=(160, 120, 80), width=4)
    piggy(d, 690, 1010, 0.45)
    pigeon_guard(d, 640, 1320)


def pigeon_guard(d, cx, cy, s=0.8):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.ell((*P(-90, -40), *P(70, 70)), fill=(150, 155, 175), width=6)
    d.ell((*P(30, -100), *P(110, -20)), fill=(120, 130, 160), width=6)
    d.rect((*P(30, -125), *P(110, -95)), fill=(30, 40, 90), width=4, r=4)
    d.ell((*P(68, -72), *P(84, -56)), fill=(255, 140, 0), width=3)
    d.poly([P(108, -62), P(140, -50), P(106, -42)], fill=(255, 190, 60), width=4)
    d.line([P(-10, 70), P(-20, 110)], fill=(230, 80, 80), width=6)
    d.line([P(20, 70), P(30, 110)], fill=(230, 80, 80), width=6)


def p_rates(img):
    d = D(img)
    d.rect((470, 800, 900, 1130), fill=(20, 25, 45), width=8, r=14)
    d.text((685, 860), "SAVINGS RATE", 46, WH, font=ANTON)
    d.text((685, 990), "0.01%", 110, G, font=ANTON, stroke=4)
    d.text((685, 1090), "(paid yearly-ish)", 30, (180, 180, 200), font=ARCH)
    d.line([(560, 1260), (820, 1230)], fill=(40, 40, 50), width=10)
    d.line([(820, 1230), (870, 1180)], fill=(150, 150, 160), width=4)


def p_atm(img):
    d = D(img)
    d.rect((0, 1400, 1080, 1920), fill=(140, 140, 150), width=0, outline=None)
    atm_box(d, 680, 1160)
    d.ell((640, 1220, 720, 1300), fill=SKIN, width=5)
    d.ell((655, 1245, 670, 1260), fill=INK, width=0, outline=None)
    d.ell((690, 1245, 705, 1260), fill=INK, width=0, outline=None)


def p_opening(img):
    d = D(img)
    d.rect((480, 800, 900, 1100), fill=(20, 25, 45), width=10, r=14)
    d.text((690, 860), "CUSTOMERS", 54, Y, font=ANTON)
    d.text((690, 990), "1", 140, WH, font=ANTON)
    d.rect((560, 1160, 820, 1280), fill=(100, 200, 120), width=6, r=10)
    d.text((690, 1220), "$20", 70, WH, font=ANTON, stroke=3)
    d.text((690, 1320), "(his mom)", 36, WH, font=ARCH)


def p_fail(img):
    d = D(img)
    d.rect((500, 780, 900, 1080), fill=WH, width=8, r=10)
    d.text((700, 840), "AUDIT", 64, R, font=ANTON)
    d.text((700, 930), "balance: $0", 40, INK, font=ARCH)
    d.text((700, 1010), "loan: \"lunch\"", 40, INK, font=ARCH)
    d.rect((560, 1150, 840, 1230), fill=(240, 200, 120), width=6, r=10)
    d.text((700, 1190), "SANDWICH", 40, INK, font=ANTON)


def p_twist(img):
    d = D(img)
    d.rect((0, 1380, 1080, 1920), fill=(150, 110, 80), width=0, outline=None)
    d.rect((140, 1180, 900, 1300), fill=(170, 60, 80), width=8, r=30)
    d.rect((160, 1100, 880, 1190), fill=(190, 80, 100), width=7, r=30)
    for x in (220, 400, 580, 760):
        d.rect((x, 1300, x + 30, 1360), fill=(90, 50, 30), width=5)
    coins(d, 470, 1420, 16)
    cat(img, 700, 1080, 0.36, "smug")


def p_count(img):
    d = D(img)
    d.rect((150, 820, 800, 1100), fill=(20, 25, 45), width=10, r=14)
    d.text((475, 880), "COUCH TOTAL", 56, Y, font=ANTON)
    d.text((475, 1010), "$84,000", 110, G, font=ANTON, stroke=4)
    coins(d, 470, 1330, 22, seed=9)


def p_viral(img):
    d = D(img)
    d.rect((150, 1000, 780, 1260), fill=WH, width=8, r=16)
    d.text((465, 1060), "#COUCHMONEY", 66, (40, 120, 230), font=ANTON)
    d.text((465, 1160), "2,000,000 cats checked", 40, INK, font=ARCH)
    cat(img, 300, 1420, 0.32, "happy")
    cat(img, 640, 1420, 0.32, "neutral")


def p_final(img):
    d = D(img)
    d.rect((0, 1400, 1080, 1920), fill=(140, 140, 150), width=0, outline=None)
    d.rect((500, 670, 900, 740), fill=(255, 200, 40), width=6, r=8)
    d.text((700, 705), "BANK OF MOCHI", 44, INK, font=ANTON)
    atm_box(d, 700, 1160)
    cat(img, 700, 880, 0.3, "smug", acc=("crown",))


scenes = [
    scene(((40, 140, 90), (10, 50, 30)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=240, cy=1320, s=0.8, expr="smug"),
          items=[TS([("HE OPENED A BANK.", WH), ("IN HIS CLOSET.", Y)], 124, 0.05, 380),
                 CS(["security guard: a pigeon"], 1.4, 690, 42, wob=2)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((70, 75, 90), (35, 38, 50)), D45, props=p_recap,
          front=lambda img: kenji(img, 230, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Mochi won Olympic gold.", "Kenji carried the water bowl."], 0.4, 460, 42)]),
    scene(MARBLE, D45, props=p_plan, kenji_=dict(cx=250, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: open a bank.", "Banks just hold money. Easy."], 0.4, 450, 40)]),
    scene(CLOSET, D45, props=p_closet,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 2", 0.05), CS(["Headquarters: his closet."], 0.3, 440, 44),
                 BS(["Very secure.", "Very exclusive."], 2.0, (320, 620), 40)]),
    scene(MARBLE, D45, props=p_rates,
          front=lambda img: kenji(img, 230, 1520, 0.45, "intense"),
          items=[B("DAY 3", 0.05), CS(["Free gift with every account:", "his only pen."], 0.3, 450, 40)]),
    scene(((200, 210, 225), (150, 160, 180)), D45, props=p_atm,
          front=lambda img: kenji(img, 230, 1520, 0.45, "joy"),
          items=[B("DAY 4", 0.05), CS(["The ATM is Kenji.", "In a box."], 0.3, 450, 46),
                 BS(["Please insert", "...your hand."], 2.0, (330, 780), 40)]),
    scene(((40, 30, 30), (15, 10, 10)), D45, props=p_opening,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "intense"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("GRAND OPENING", 0.05, color=WH), CS(["Total deposits:"], 0.3, 440, 46)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, kenji_=dict(cx=280, cy=1530, s=0.75, expr="shock"),
          front=lambda img: (sweat(D(img), 530, 1330, 1.3), sweat(D(img), 80, 1390, 1.0)),
          items=[CS(["He loaned the $20 to himself.", "For a sandwich."], 0.2, 430, 40),
                 XS("FINE: -$25,000", R, 110, 1.6, (465, 640), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(((250, 235, 210), (215, 185, 150)), D45, props=p_twist,
          items=[CS(["Then Mochi knocks the couch", "cushion off. Like always."], 0.2, 440, 40),
                 XS("6 YEARS OF COINS", Y, 96, 2.0, (465, 660), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_count,
          items=[CS(["Every coin Kenji ever dropped."], 0.2, 440, 42),
                 XS("MOCHI SAVED IT", WH, 100, 1.6, (465, 640), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.6, 2.2, 14), speed=SL())),
    scene(((70, 20, 120), (20, 10, 40)), D45, ht=(255, 255, 255, 30), props=p_viral,
          items=[CS(["The video goes viral."], 0.2, 440, 46),
                 CS(["Cat owners check their couches."], 1.6, 600, 38, bg=Y)]),
    scene(((200, 210, 225), (150, 160, 180)), D45, props=p_final,
          kenji_=dict(cx=230, cy=1440, s=0.6, expr="shock"),
          items=[CS(["Bank of Mochi: 2M accounts.", "Interest paid in treats."], 0.2, 430, 40),
                 CS(["Kenji: still the ATM."], 2.0, 610, 42, bg=Y)]),
    endcard_safe([("PART 16:", Y), ("KENJI BECOMES", WH), ("A DETECTIVE", G)], 4.2, acc=("crown", "glasses")),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep15", scenes, tension_idx=6, fail_idx=7, twist_idx=8, dings=[(9, 1.6), (10, 1.6)], booms=[(7, 0.3)],
        check="--check" in sys.argv)
