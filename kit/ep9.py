import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
WOOD = (150, 95, 55)
NOREN = (35, 45, 110)


def bowl(d, cx, cy, s=1.0, steam=True, fill=(250, 245, 235)):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.ell((*P(-150, -40), *P(150, 40)), fill=(240, 190, 110), width=5)
    d.poly([P(-160, 0), P(160, 0), P(110, 120), P(-110, 120)], fill=fill, width=6)
    d.rect((*P(-70, 110), *P(70, 140)), fill=fill, width=5)
    d.line([P(-120, 30), P(120, 30)], fill=(200, 40, 50), width=max(3, int(8 * s)))
    if steam:
        for x in (-60, 0, 60):
            d.line([P(x, -60), P(x + 20, -110), P(x - 10, -160), P(x + 10, -210)], fill=(255, 255, 255), width=max(3, int(8 * s)))


def stall(img, sign="KENJI RAMEN"):
    d = D(img)
    d.rect((80, 640, 880, 740), fill=(190, 40, 50), width=8)
    d.text((480, 690), sign, 70, WH, font=ANTON, stroke=3)
    for i in range(5):
        x = 100 + i * 156
        d.rect((x, 740, x + 146, 940), fill=NOREN, width=4)
    d.text((480, 840), "ラーメン", 70, WH, font=CJK)
    d.rect((80, 1180, 880, 1260), fill=WOOD, width=8)
    d.rect((110, 1260, 850, 1700), fill=(120, 75, 45), width=8)


def stool(d, x, y):
    d.ell((x - 60, y - 20, x + 60, y + 20), fill=(200, 60, 50), width=5)
    d.line([(x, y + 20), (x, y + 200)], width=12)


def p_hook(img):
    d = D(img)
    bowl(d, 640, 1250, 1.3)
    d.rect((520, 1470, 840, 1560), fill=Y, width=6, r=14)
    d.text((680, 1515), "$400", 70, INK, font=ANTON)


def p_recap(img):
    d = D(img)
    d.rect((470, 760, 880, 1080), fill=(250, 240, 210), width=7, r=10)
    d.text((675, 830), "LAW #1", 56, INK, font=ANTON)
    d.text((675, 920), "Naps: mandatory.", 34, INK, font=ARCH)
    d.text((675, 990), "Kenji: unemployed.", 34, R, font=ARCH)
    cat(img, 660, 1330, 0.5, "smug", acc=("crown", "tie"))


def p_stall(img):
    stall(img)


def p_permit(img):
    d = D(img)
    d.rect((150, 720, 820, 1300), fill=(255, 250, 235), width=8, r=8)
    d.text((485, 800), "FOOD PERMIT", 70, INK, font=ANTON)
    d.text((485, 920), "Fee: $5,000", 50, INK, font=ARCH)
    d.text((485, 1000), "+ 1 can of tuna", 44, INK, font=ARCH)
    d.text((485, 1080), "Approved by:", 36, (120, 120, 130), font=ARCH)
    d.ell((390, 1120, 580, 1250), outline=R, width=8)
    d.text((485, 1185), "PAW", 54, R, font=ANTON)


def p_recipe(img):
    d = D(img)
    for i, x in enumerate((150, 330, 510)):
        d.rect((x, 760, x + 160, 980), fill=(255, 200, 40), width=6, r=8)
        d.text((x + 80, 830), "INSTANT", 30, R, font=ANTON)
        d.text((x + 80, 900), "10¢", 52, INK, font=ANTON)
    d.text((780, 870), "x3", 80, INK, font=ANTON)
    bowl(d, 600, 1200, 0.9)
    d.rect((660, 1350, 880, 1440), fill=Y, width=5, r=12)
    d.text((770, 1395), "$40", 60, INK, font=ANTON)


def p_empty(img):
    stall(img)
    d = D(img)
    for x in (220, 480, 740):
        stool(d, x, 1320)
    d.ell((600, 1560, 700, 1640), fill=(170, 140, 90), width=5)


def critic(img, cx, cy, s=1.0):
    d = D(img)
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.rect((*P(-120, 0), *P(120, 330)), fill=(20, 20, 25), width=6, r=50)
    d.ell((*P(-80, -180), *P(80, 10)), fill=SKIN, width=6)
    d.rect((*P(-70, -110), *P(-10, -70)), fill=INK, width=0)
    d.rect((*P(10, -110), *P(70, -70)), fill=INK, width=0)
    d.line([P(-10, -90), P(10, -90)], width=6)
    d.line([P(-30, -25), P(30, -35)], width=6)
    d.rect((*P(40, 120), *P(150, 260)), fill=WH, width=5)
    d.line([P(60, 160), P(130, 160)], width=4)
    d.line([P(60, 200), P(130, 200)], width=4)


def p_critic(img):
    stall(img)
    critic(img, 640, 1000, 0.9)


def p_napbowl(img):
    d = D(img)
    d.rect((60, 1180, 900, 1260), fill=WOOD, width=8)
    bowl(d, 600, 1110, 1.3, steam=False)
    cat(img, 600, 1000, 0.5, "neutral")
    d.text((700, 820), "z", 60, INK, font=ANTON)
    d.text((760, 760), "Z", 80, INK, font=ANTON)


def p_line(img):
    d = D(img)
    stall(img, "KENJI RAMEN")
    for i in range(9):
        x = 80 + i * 95
        y = 1300 + (i % 2) * 30
        d.ell((x - 32, y - 60, x + 32, y + 4), fill=SKIN, width=4)
        d.rect((x - 40, y, x + 40, y + 160), fill=[(60, 90, 200), (200, 60, 80), (60, 160, 90)][i % 3], width=4, r=16)


def p_vip(img):
    d = D(img)
    d.rect((60, 1180, 900, 1260), fill=WOOD, width=8)
    bowl(d, 560, 1110, 1.3, steam=False, fill=(255, 210, 60))
    cat(img, 560, 1000, 0.5, "smug", acc=("glasses",))
    d.rect((200, 1300, 760, 1400), fill=INK, width=5, r=14)
    d.text((480, 1350), "VIP NAP BOWL: $400", 46, Y, font=ANTON)


def p_star(img):
    stall(img, "MOCHI RAMEN")
    d = D(img)
    cat(img, 620, 1100, 0.5, "smug", acc=("crown",))
    d.ell((180, 960, 380, 1160), fill=(255, 210, 40), width=7)
    d.text((280, 1060), "★", 120, INK, font=CJK)


scenes = [
    scene(((255, 90, 60), (140, 10, 30)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=260, cy=1280, s=0.8, expr="smug"),
          items=[TS([("HE CHARGED $400", WH), ("FOR INSTANT", Y), ("RAMEN.", Y)], 130, 0.05, 380),
                 CS(["and there was a 4-hour line."], 1.4, 760, 44, wob=2)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((230, 235, 245), (170, 180, 200)), D45, props=p_recap,
          items=[B("LAST TIME", 0.05), CS(["His cat became mayor.", "Kenji lost to him by 91%."], 0.4, 460, 46)]),
    scene(((255, 200, 140), (240, 130, 70)), D45, props=p_stall, kenji_=dict(cx=480, cy=1330, s=0.55, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: a ramen shop.", "How hard can soup be?"], 0.4, 420, 46)]),
    scene(((220, 225, 240), (160, 170, 200)), D45, props=p_permit,
          items=[B("DAY 2", 0.05), CS(["The city permit office:"], 0.3, 450, 48),
                 XS("-$5,000", R, 120, 2.2, (465, 1440), ang=-4)]),
    scene(((250, 240, 225), (225, 205, 180)), D45, props=p_recipe, kenji_=dict(cx=230, cy=1500, s=0.45, expr="intense"),
          items=[B("DAY 3", 0.05), CS(["The secret recipe:", "3 instant packets. $40."], 0.4, 440, 46)]),
    scene(((180, 190, 210), (110, 120, 150)), D45, props=p_empty,
          items=[B("DAY 5", 0.05), CS(["Customers so far:"], 0.3, 420, 48),
                 XS("0", R, 170, 1.4, (465, 1065), ang=-4)]),
    scene(((40, 30, 30), (15, 10, 10)), D45, props=p_critic,
          front=lambda img: (kenji(img, 220, 1480, 0.42, "shock"), sweat(D(img), 330, 1230, 1.0)),
          items=[B("DAY 6", 0.05, color=WH), CS(["Then the city's most feared", "food critic sits down."], 0.4, 450, 42)],
          fx=dict(zoom=(1.0, 1.06), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, kenji_=dict(cx=465, cy=1300, s=0.95, expr="shock"),
          front=lambda img: (sweat(D(img), 760, 1080, 1.4), sweat(D(img), 190, 1140, 1.0)),
          items=[CS(["Review: \"there was a cat in it.\""], 0.2, 380, 40),
                 XS("0 STARS", R, 150, 1.2, (465, 560), ang=-3),
                 XS("-$12,000 FINE", R, 100, 2.2, (465, 760), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(1.2, 2.0, 22))),
    scene(((250, 230, 200), (230, 190, 150)), D45, props=p_napbowl,
          items=[CS(["The review had one photo.", "Mochi. Asleep in the bowl."], 0.2, 430, 44)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_line,
          items=[XS("12M VIEWS", WH, 130, 0.3, (465, 420), ang=-4),
                 CS(["Next morning: a 4-hour line."], 1.5, 1060, 42, bg=Y)],
          fx=dict(zoom=(1.0, 1.08), shake=(0.3, 0.9, 14), speed=SL())),
    scene(((20, 0, 10), (90, 10, 60)), D45, ht=(200, 60, 255, 60), props=p_vip,
          front=lambda img: kenji(img, 190, 1500, 0.42, "smug"),
          items=[CS(["Nobody wants the ramen.", "They want to see the cat nap."], 0.2, 440, 42),
                 XS("SOLD OUT", G, 110, 2.4, (465, 680), ang=-5)]),
    scene(((120, 180, 240), (200, 230, 255)), D45, props=p_star,
          front=lambda img: kenji(img, 200, 1520, 0.4, "shock"),
          items=[CS(["The critic comes back.", "Gives it 1 star."], 0.2, 420, 46),
                 CS(["The star goes to Mochi.", "Kenji now washes dishes."], 2.0, 1440, 40, bg=Y)]),
    endcard_safe([("PART 10:", Y), ("KENJI GOES ON", WH), ("A DATING SHOW", G)], 4.2, acc=("glasses",)),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep9", scenes, tension_idx=6, fail_idx=7, twist_idx=8, dings=[(9, 0.3), (10, 2.4)], booms=[(7, 1.2)],
        check="--check" in sys.argv)
