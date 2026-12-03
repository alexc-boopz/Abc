import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
SKY = ((40, 60, 140), (110, 160, 230))
NIGHT = ((10, 10, 40), (40, 30, 90))
CAN = (60, 200, 255)


def stars(d, seed=3):
    import random
    rnd = random.Random(seed)
    for _ in range(28):
        x, y = rnd.randint(30, 900), rnd.randint(640, 1500)
        sparkle(d, x, y, rnd.randint(6, 14))


def scorch(d, cx, cy, s=1.0):
    for (dx, dy, r) in [(-30, -40, 26), (25, 10, 20), (-10, 60, 18), (30, -90, 14)]:
        d.ell((cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s),
              fill=(40, 35, 35), width=0, outline=None)


def tag(d, cx, cy, txt, color=Y, w=230):
    d.poly([(cx - w / 2, cy - 45), (cx + w / 2 - 40, cy - 45), (cx + w / 2, cy), (cx + w / 2 - 40, cy + 45),
            (cx - w / 2, cy + 45)], fill=color, width=6)
    d.ell((cx + w / 2 - 62, cy - 10, cx + w / 2 - 42, cy + 10), fill=WH, width=4)
    d.text((cx - 20, cy), txt, 56, INK, font=ANTON)


def house(d, x, y):
    d.rect((x, y, x + 300, y + 220), fill=(240, 200, 160), width=7)
    d.poly([(x - 30, y), (x + 150, y - 140), (x + 330, y)], fill=(200, 70, 60), width=7)
    d.rect((x + 120, y + 100, x + 180, y + 220), fill=(140, 90, 60), width=5)
    d.rect((x + 30, y + 50, x + 95, y + 110), fill=(150, 210, 255), width=5)


def fence(d, x0, x1, y, broken=False):
    for i, x in enumerate(range(x0, x1, 60)):
        if broken and i % 2:
            d.poly([(x, y + 120), (x + 40, y + 120), (x + 70, y + 90), (x + 30, y + 80)], fill=(220, 190, 140), width=5)
            continue
        d.poly([(x, y + 120), (x, y + 10), (x + 20, y - 10), (x + 40, y + 10), (x + 40, y + 120)],
               fill=(235, 210, 160), width=5)


def helmet_cat(img, cx, cy, s=0.6):
    cat(img, cx, cy, s, "smug")
    d = D(img)
    d.ell((cx - 170 * s, cy - 330 * s, cx + 170 * s, cy + 10 * s), fill=None, outline=WH, width=int(16 * s) + 4)
    d.arc((cx - 120 * s, cy - 290 * s, cx - 20 * s, cy - 190 * s), 180, 260, fill=WH, width=8)


def p_hook(img):
    d = D(img)
    rocket(img, 690, 1130, 1.0)
    scorch(d, 690, 1060, 1.1)
    tag(d, 690, 1520, "$4,000")


def p_recap(img):
    d = D(img)
    rose_x, rose_y = 650, 1050
    d.line([(rose_x, rose_y), (rose_x + 10, rose_y + 240)], fill=(40, 140, 60), width=12)
    d.ell((rose_x - 55, rose_y - 60, rose_x + 55, rose_y + 40), fill=(220, 30, 60), width=6)
    cat(img, 690, 1380, 0.38, "smug", acc=("crown",))


def p_ticket(img):
    d = D(img)
    d.rect((150, 720, 820, 1060), fill=(255, 240, 200), width=8, r=20)
    d.line([(620, 740), (620, 1040)], fill=INK, width=4)
    d.text((385, 800), "KENJI SPACE", 62, (230, 60, 60), font=ANTON)
    d.text((385, 900), "SEAT 1A", 48, INK, font=ARCH)
    d.text((385, 980), "window: yes", 34, INK, font=ARCH)
    rocket(img, 720, 900, 0.45)


def p_backyard(img):
    d = D(img)
    d.rect((0, 1300, 1080, 1920), fill=(110, 190, 90), width=0, outline=None)
    house(d, 90, 1080)
    fence(d, 430, 900, 1210)
    rocket(img, 730, 1050, 0.75)


def p_cans(img):
    d = D(img)
    for row in range(3):
        for col in range(6):
            x, y = 150 + col * 120, 980 + row * 150 - (row % 2) * 10
            d.rect((x, y, x + 90, y + 140), fill=CAN, width=6, r=12)
            d.rect((x + 10, y + 40, x + 80, y + 90), fill=Y, width=0, outline=None)
            d.text((x + 45, y + 65), "Z", 40, INK, font=ANTON)


def p_cockpit(img):
    d = D(img)
    stars(d)
    rocket(img, 690, 1100, 1.1)
    # a cream tail sneaking out of the window
    d.line([(705, 1050), (760, 1010), (800, 1030)], fill=INK, width=30)
    d.line([(705, 1050), (760, 1010), (800, 1030)], fill=CAT, width=20)


def p_countdown(img):
    d = D(img)
    d.rect((0, 1350, 1080, 1920), fill=(110, 190, 90), width=0, outline=None)
    fence(d, 30, 900, 1240)
    rocket(img, 680, 1060, 0.9)


def p_fail(img):
    d = D(img)
    d.rect((0, 1350, 1080, 1920), fill=(110, 190, 90), width=0, outline=None)
    fence(d, 30, 900, 1240, broken=True)
    scorch(d, 640, 1250, 2.0)
    for (x, y, r) in [(520, 1180, 70), (650, 1120, 90), (780, 1190, 60)]:
        d.ell((x - r, y - r, x + r, y + r), fill=(120, 120, 130), width=5)


def p_camera(img):
    d = D(img)
    d.rect((140, 760, 830, 1300), fill=(20, 25, 45), width=10, r=18)
    d.rect((170, 790, 800, 1270), fill=(10, 10, 30), width=0, outline=None)
    stars(d, 7)
    helmet_cat(img, 485, 1220, 0.55)
    d.ell((190, 810, 230, 850), fill=R, width=0, outline=None)
    d.text((290, 830), "REC", 36, WH, font=ANTON)


def p_views(img):
    d = D(img)
    pts = [(120, 1420), (260, 1400), (400, 1380), (540, 1250), (680, 960), (820, 740)]
    d.line(pts, fill=G, width=18)
    d.line([(100, 1450), (880, 1450)], fill=WH, width=6)
    d.line([(100, 1450), (100, 720)], fill=WH, width=6)


def p_contract(img):
    d = D(img)
    stars(d, 11)
    d.rect((180, 800, 640, 1360), fill=WH, width=8, r=10)
    d.text((410, 860), "CONTRACT", 54, INK, font=ANTON)
    for i in range(5):
        d.line([(230, 950 + i * 55), (590, 950 + i * 55)], fill=(180, 180, 190), width=8)
    for (dx, dy, r) in [(0, 0, 40), (-50, -50, 16), (-15, -70, 16), (25, -65, 16), (55, -40, 16)]:
        d.ell((420 + dx - r, 1260 + dy - r, 420 + dx + r, 1260 + dy + r), fill=(240, 120, 150), width=0, outline=None)
    helmet_cat(img, 760, 1430, 0.45)


def p_final(img):
    d = D(img)
    d.rect((470, 760, 880, 1060), fill=(20, 25, 45), width=10, r=14)
    d.text((675, 910), "6...", 150, R, font=ANTON, stroke=5)


scenes = [
    scene(NIGHT, 4.0, ht=(255, 255, 255, 30), props=p_hook,
          kenji_=dict(cx=250, cy=1320, s=0.8, expr="smug"),
          items=[TS([("HE BOUGHT", WH), ("A USED ROCKET", Y), ("ONLINE.", Y)], 130, 0.05, 380),
                 CS(["listing said: \"slightly exploded\""], 1.4, 760, 40, wob=2)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((255, 220, 235), (240, 170, 200)), D45, props=p_recap,
          front=lambda img: kenji(img, 250, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Hana picked Mochi.", "Kenji carried the roses."], 0.4, 460, 46)]),
    scene(NIGHT, D45, props=p_ticket, kenji_=dict(cx=470, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: space tourism.", "Tickets: $10,000 each."], 0.4, 450, 44)]),
    scene(SKY, D45, props=p_backyard,
          front=lambda img: kenji(img, 240, 1520, 0.45, "smug"),
          items=[B("DAY 2", 0.05), CS(["The launch pad:"], 0.3, 450, 50),
                 XS("MOM'S BACKYARD", Y, 90, 1.8, (465, 620), ang=-4)]),
    scene(((250, 240, 225), (225, 205, 180)), D45, props=p_cans,
          front=lambda img: kenji(img, 250, 1520, 0.45, "intense"),
          items=[B("DAY 3", 0.05), CS(["The rocket fuel:"], 0.3, 450, 50),
                 XS("400 ENERGY DRINKS", CAN, 80, 1.8, (465, 640), ang=-3)]),
    scene(NIGHT, D45, props=p_cockpit,
          front=lambda img: kenji(img, 250, 1500, 0.48, "intense"),
          items=[B("DAY 4", 0.05), CS(["Tickets sold: 0."], 0.3, 440, 48),
                 BS(["Fine. I'll go", "myself."], 1.6, (300, 760), 40)]),
    scene(((40, 30, 30), (15, 10, 10)), D45, props=p_countdown,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "shock"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("LAUNCH DAY", 0.05, color=WH), CS(["The whole street is watching."], 0.3, 440, 42),
                 XS("3... 2... 1...", Y, 110, 1.6, (465, 640), ang=-3)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, kenji_=dict(cx=300, cy=1530, s=0.75, expr="shock"),
          front=lambda img: (sweat(D(img), 560, 1330, 1.3), sweat(D(img), 90, 1390, 1.0)),
          items=[CS(["Max altitude: 3 feet.", "Neighbor's fence: gone."], 0.2, 430, 44),
                 XS("-$9,000", R, 140, 1.6, (465, 680), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(NIGHT, D45, props=p_camera,
          items=[CS(["But the onboard camera", "caught something..."], 0.2, 440, 44),
                 XS("MOCHI. IN A HELMET.", Y, 80, 2.2, (465, 650), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_views,
          items=[CS(["\"Cat astronaut\" clip:"], 0.2, 440, 46),
                 XS("90M VIEWS", WH, 130, 1.6, (465, 640), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.6, 2.2, 14), speed=SL())),
    scene(NIGHT, D45, ht=(255, 255, 255, 30), props=p_contract,
          items=[CS(["A real space company calls.", "They want Mochi. Not Kenji."], 0.2, 450, 40),
                 CS(["First cat in orbit."], 2.2, 690, 44, bg=Y)]),
    scene(((120, 180, 240), (200, 230, 255)), D45, props=p_final,
          kenji_=dict(cx=250, cy=1440, s=0.6, expr="shock"),
          items=[CS(["Kenji's new job:", "doing the countdown."], 0.2, 420, 46),
                 CS(["Fired at \"6\". Pay: $0."], 2.0, 640, 40, bg=Y)]),
    endcard_safe([("PART 12:", Y), ("KENJI OPENS", WH), ("A GYM", G)], 4.2, acc=("crown", "glasses")),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep11", scenes, tension_idx=6, fail_idx=7, twist_idx=8, dings=[(9, 1.6), (10, 2.2)], booms=[(7, 0.3)],
        check="--check" in sys.argv)
