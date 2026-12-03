import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
GYM = ((70, 75, 90), (35, 38, 50))
MAT = (120, 210, 190)
NIGHT = ((10, 10, 40), (40, 30, 90))


def floor(d, color=(150, 110, 80)):
    d.rect((0, 1380, 1080, 1920), fill=color, width=0, outline=None)
    for x in range(0, 1080, 180):
        d.line([(x, 1380), (x - 60, 1920)], fill=(120, 85, 60), width=5)


def dumbbell(d, cx, cy, s=1.0, label=None):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.rect((*P(-150, -14), *P(150, 14)), fill=(170, 170, 185), width=5)
    for sx in (-1, 1):
        d.rect((*P(sx * 150 - 30, -70), *P(sx * 150 + 30, 70)), fill=(50, 52, 60), width=6, r=8)
        d.rect((*P(sx * 100 - 22, -52), *P(sx * 100 + 22, 52)), fill=(60, 62, 72), width=6, r=6)
    if label:
        d.text(P(0, -110), label, int(64 * s), Y, font=ANTON, stroke=4)


def treadmill(d, x, y):
    d.poly([(x, y + 150), (x + 360, y + 150), (x + 380, y + 110), (x + 20, y + 110)], fill=(60, 60, 70), width=6)
    d.rect((x + 30, y + 100, x + 360, y + 125), fill=(30, 30, 35), width=4)
    d.line([(x + 330, y + 110), (x + 360, y - 120)], fill=INK, width=12)
    d.rect((x + 300, y - 160, x + 420, y - 100), fill=(90, 95, 110), width=6, r=8)
    d.text((x + 360, y - 130), "ERR", 30, R, font=ANTON)


def yoga_mat(d, x0, y0, x1, y1, color=MAT):
    d.rect((x0, y0, x1, y1), fill=color, width=6, r=20)
    d.line([(x0 + 30, (y0 + y1) / 2), (x1 - 30, (y0 + y1) / 2)], fill=(90, 170, 150), width=4)


def sign(d, txt, sub=None, color=(230, 60, 60)):
    d.rect((140, 720, 830, 900), fill=color, width=8, r=16)
    d.text((485, 790), txt, 96, WH, font=ANTON, stroke=4)
    if sub:
        d.text((485, 870), sub, 34, WH, font=ARCH)


def p_hook(img):
    d = D(img)
    dumbbell(d, 680, 1180, 1.1, "5 LB")
    sparkle(d, 860, 1060, 20)
    sparkle(d, 520, 1040, 14)


def p_recap(img):
    d = D(img)
    sparkle(d, 200, 760, 14)
    sparkle(d, 820, 900, 18)
    rocket(img, 700, 1000, 0.6)
    d.rect((480, 1180, 880, 1360), fill=(20, 25, 45), width=8, r=12)
    d.text((680, 1270), "6...", 110, R, font=ANTON, stroke=4)


def p_open(img):
    d = D(img)
    floor(d)
    sign(d, "KENJI FIT", "est. this morning")
    dumbbell(d, 690, 1300, 0.6)


def p_equipment(img):
    d = D(img)
    floor(d)
    dumbbell(d, 300, 1000, 0.75)
    treadmill(d, 470, 1150)


def p_ad(img):
    d = D(img)
    floor(d)
    # camera on tripod
    d.line([(760, 1150), (700, 1440)], fill=INK, width=10)
    d.line([(760, 1150), (820, 1440)], fill=INK, width=10)
    d.line([(760, 1150), (760, 1440)], fill=INK, width=10)
    d.rect((680, 1040, 840, 1160), fill=(40, 42, 50), width=7, r=12)
    d.ell((620, 1060, 700, 1140), fill=(90, 120, 170), width=7)
    d.ell((800, 1010, 830, 1040), fill=R, width=0, outline=None)


def p_members(img):
    d = D(img)
    floor(d)
    # mom (simple) and the pigeon
    d.ell((600, 1000, 720, 1120), fill=SKIN, width=6)
    d.ell((590, 975, 730, 1060), fill=(150, 150, 160), width=6)
    d.poly([(560, 1130), (760, 1130), (790, 1380), (530, 1380)], fill=(170, 110, 200), width=6)
    d.ell((780, 1260, 880, 1360), fill=(150, 155, 170), width=6)
    d.ell((820, 1210, 880, 1270), fill=(150, 155, 170), width=6)
    d.poly([(878, 1236), (905, 1244), (878, 1252)], fill=(240, 170, 40), width=3)
    d.ell((850, 1228, 862, 1240), fill=INK, width=0)


def p_influencer(img):
    d = D(img)
    floor(d)
    d.rect((560, 900, 820, 1340), fill=(30, 32, 40), width=8, r=30)
    d.rect((580, 940, 800, 1300), fill=(245, 120, 170), width=0, outline=None, r=10)
    d.text((690, 1060), "LIVE", 60, WH, font=ANTON, stroke=3)
    d.text((690, 1160), "2.1M", 56, WH, font=ANTON, stroke=3)
    d.text((690, 1220), "watching", 30, WH, font=ARCH)


def p_fail(img):
    d = D(img)
    floor(d, (110, 60, 60))
    dumbbell(d, 690, 1300, 0.7)
    for (x, y) in [(560, 1100), (820, 1080), (690, 1000)]:
        sparkle(d, x, y, 22, fill=Y)


def p_nap(img):
    d = D(img)
    floor(d)
    yoga_mat(d, 160, 1180, 820, 1300)
    cat(img, 470, 1220, 0.45, "neutral")
    d.text((640, 1030), "z", 70, WH, font=ANTON, stroke=4)
    d.text((710, 960), "Z", 90, WH, font=ANTON, stroke=4)


def p_signups(img):
    d = D(img)
    pts = [(120, 1420), (260, 1410), (400, 1350), (540, 1200), (680, 980), (820, 760)]
    d.line(pts, fill=G, width=18)
    d.line([(100, 1450), (880, 1450)], fill=WH, width=6)
    d.line([(100, 1450), (100, 720)], fill=WH, width=6)


def p_chain(img):
    d = D(img)
    floor(d)
    sign(d, "MOCHI FIT", "40 locations", color=(90, 60, 200))
    for i, (x, e) in enumerate([(230, "neutral"), (480, "happy"), (730, "smug")]):
        yoga_mat(d, x - 120, 1300, x + 120, 1360, color=[MAT, (250, 170, 200), (250, 220, 120)][i])
        cat(img, x, 1250, 0.3, e)


def p_final(img):
    d = D(img)
    floor(d)
    yoga_mat(d, 60, 1400, 900, 1520)


scenes = [
    scene(((255, 90, 60), (150, 20, 40)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=250, cy=1320, s=0.8, expr="smug"),
          items=[TS([("HE OPENED", WH), ("A GYM.", Y), ("0 PUSH-UPS.", Y)], 130, 0.05, 380),
                 CS(["not one. ever."], 1.4, 760, 44, wob=2)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(NIGHT, D45, props=p_recap,
          front=lambda img: kenji(img, 250, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Mochi went to space.", "Kenji counted to 6."], 0.4, 460, 46)]),
    scene(GYM, D45, props=p_open, kenji_=dict(cx=300, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: fitness empire.", "Membership: $99/month."], 0.4, 450, 42)]),
    scene(GYM, D45, props=p_equipment,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 2", 0.05), CS(["The equipment:"], 0.3, 450, 50),
                 XS("1 DUMBBELL + 1 BROKEN TREADMILL", Y, 64, 1.8, (465, 640), ang=-3)]),
    scene(GYM, D45, props=p_ad,
          front=lambda img: kenji(img, 270, 1480, 0.48, "intense"),
          items=[B("DAY 3", 0.05), CS(["Filming the gym ad:"], 0.3, 440, 46),
                 BS(["No pain,", "no... OW."], 1.6, (330, 760), 42)]),
    scene(GYM, D45, props=p_members,
          front=lambda img: kenji(img, 230, 1520, 0.45, "joy"),
          items=[B("DAY 4", 0.05), CS(["Members so far:"], 0.3, 440, 48),
                 XS("2", G, 150, 1.4, (465, 650)),
                 CS(["(his mom. and the pigeon.)"], 2.4, 820, 38, bg=Y)]),
    scene(((40, 30, 30), (15, 10, 10)), D45, props=p_influencer,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "intense"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("BIG DAY", 0.05, color=WH), CS(["A huge fitness influencer", "comes to review it. LIVE."], 0.3, 450, 40),
                 BS(["Watch me", "deadlift."], 2.0, (300, 820), 40)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, kenji_=dict(cx=300, cy=1530, s=0.75, expr="shock"),
          front=lambda img: (sweat(D(img), 560, 1330, 1.3), sweat(D(img), 90, 1390, 1.0)),
          items=[CS(["*CRUNCH*  Back: pulled.", "Ambulance: called."], 0.2, 430, 44),
                 XS("-$7,000", R, 140, 1.6, (465, 680), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(GYM, D45, props=p_nap,
          items=[CS(["Still live. Mochi lies on", "the yoga mat. For 6 hours."], 0.2, 450, 40),
                 XS("\"ADVANCED STRETCH\"", Y, 84, 2.2, (465, 660), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_signups,
          items=[CS(["The influencer calls it", "\"cat yoga\"."], 0.2, 440, 44),
                 XS("50,000 SIGNUPS", WH, 110, 1.8, (465, 660), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.8, 2.4, 14), speed=SL())),
    scene(GYM, D45, ht=(255, 255, 255, 30), props=p_chain,
          items=[CS(["Classes: Loaf Pose.", "Nap Pose. Knock-Cup Pose."], 0.2, 450, 40)]),
    scene(((120, 180, 240), (200, 230, 255)), D45, props=p_final,
          front=lambda img: (kenji(img, 330, 1440, 0.6, "shock"), cat(img, 650, 1330, 0.42, "smug", acc=("glasses",))),
          items=[CS(["Kenji's new job:", "the yoga mat."], 0.2, 420, 46),
                 CS(["Mochi stands on him. 6 hrs/day."], 2.0, 640, 38, bg=Y)]),
    endcard_safe([("PART 13:", Y), ("KENJI WRITES", WH), ("A BESTSELLER", G)], 4.2, acc=("crown", "glasses")),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep12", scenes, tension_idx=6, fail_idx=7, twist_idx=8, dings=[(9, 1.8), (5, 1.4)], booms=[(7, 0.3)],
        check="--check" in sys.argv)
