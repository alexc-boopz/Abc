import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
SKY = ((90, 170, 250), (190, 230, 255))
TERM = ((215, 220, 230), (160, 170, 185))
ROAD = (90, 90, 100)
BUS = (255, 190, 30)


def plane_bus(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.poly([P(-60, -10), P(40, -10), P(-40, -170), P(-90, -170)], fill=(205, 160, 105), width=6)
    d.rect((*P(-220, -90), *P(220, 60)), fill=BUS, width=7, r=18)
    for x in (-170, -100, -30, 40, 110):
        d.rect((*P(x, -70), *P(x + 50, -20)), fill=(180, 220, 250), width=5, r=4)
    d.rect((*P(170, -70), *P(212, 10)), fill=(180, 220, 250), width=5, r=4)
    d.text(P(-20, 20), "KENJI AIR", int(36 * s), INK, font=ANTON)
    d.poly([P(-60, 10), P(40, 10), P(-40, 150), P(-90, 150)], fill=(225, 180, 125), width=6)
    for x in (-140, 130):
        d.ell((*P(x - 34, 40), *P(x + 34, 108)), fill=(50, 50, 60), width=6)


def suitcase(d, cx, cy, s=1.0, c=(80, 130, 220)):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.rect((*P(-40, -110), *P(40, -80)), fill=None, width=8, r=8)
    d.rect((*P(-110, -85), *P(110, 85)), fill=c, width=7, r=14)
    d.line([P(-50, -85), P(-50, 85)], fill=INK, width=4)
    d.line([P(50, -85), P(50, 85)], fill=INK, width=4)


def p_hook(img):
    d = D(img)
    d.rect((0, 1420, 1080, 1920), fill=ROAD, width=0, outline=None)
    plane_bus(d, 680, 1250, 1.0)
    d.rect((540, 1440, 860, 1510), fill=WH, width=6, r=10)
    d.text((700, 1475), "ALTITUDE: 0 FT", 42, R, font=ANTON)


def p_recap(img):
    d = D(img)
    d.rect((520, 900, 860, 1300), fill=(20, 25, 45), width=10, r=14)
    d.text((690, 980), "#1", 110, Y, font=ANTON)
    d.text((690, 1100), "Meow (Please)", 38, WH, font=ARCH)
    d.text((690, 1200), "feat. no Kenji", 30, (190, 190, 200), font=ARCH)


def p_logo(img):
    d = D(img)
    d.rect((440, 840, 900, 1240), fill=WH, width=8, r=14)
    d.poly([(520, 1000), (820, 960), (840, 990), (540, 1040)], fill=(60, 140, 230), width=6)
    d.poly([(640, 990), (700, 900), (730, 905), (700, 990)], fill=(60, 140, 230), width=5)
    d.text((670, 1120), "KENJI AIR", 70, (60, 140, 230), font=ANTON)
    d.text((670, 1195), "\"probably fine\"", 30, (120, 120, 130), font=ARCH)


def p_fleet(img):
    d = D(img)
    d.rect((0, 1420, 1080, 1920), fill=ROAD, width=0, outline=None)
    plane_bus(d, 680, 1260, 0.85)
    d.rect((520, 1440, 860, 1500), fill=Y, width=5, r=8)
    d.text((690, 1470), "THE FLEET (ALL OF IT)", 32, INK, font=ANTON)


def p_license(img):
    d = D(img)
    d.rect((460, 860, 890, 1180), fill=(255, 250, 230), width=8, r=8)
    d.text((675, 920), "PILOT LICENSE", 48, INK, font=ANTON)
    d.text((675, 1000), "HIGH SCORE: 4,200", 36, (60, 140, 230), font=ARCH)
    d.text((675, 1060), "level 1 complete", 30, (120, 120, 130), font=ARCH)
    d.ell((780, 1090, 850, 1160), fill=R, width=5)
    d.rect((520, 1260, 830, 1360), fill=(60, 60, 75), width=7, r=40)
    d.ell((560, 1290, 600, 1330), fill=(150, 150, 165), width=4)
    d.ell((760, 1280, 790, 1310), fill=R, width=3)
    d.ell((740, 1310, 770, 1340), fill=G, width=3)


def p_fees(img):
    d = D(img)
    d.rect((450, 820, 900, 1360), fill=(20, 25, 45), width=10, r=12)
    d.text((675, 880), "FARES", 54, Y, font=ANTON)
    rows = [("seat", "$49"), ("window", "$200"), ("armrest", "$35"), ("breathing", "$15")]
    for i, (a, b) in enumerate(rows):
        d.text((580, 970 + i * 90), a, 36, WH, font=ARCH)
        d.text((800, 970 + i * 90), b, 40, G, font=ANTON)


def p_meal(img):
    d = D(img)
    d.rect((470, 1040, 880, 1300), fill=(200, 205, 215), width=8, r=14)
    d.ell((620, 1110, 730, 1230), fill=WH, width=6)
    d.ell((660, 1150, 690, 1190), fill=(200, 150, 90), width=4)
    d.rect((520, 1340, 840, 1410), fill=WH, width=5, r=8)
    d.text((680, 1375), "SERVES 40", 40, INK, font=ANTON)


def p_board(img):
    d = D(img)
    d.rect((0, 1420, 1080, 1920), fill=ROAD, width=0, outline=None)
    for x in (480, 640, 800):
        d.rect((x - 30, 1440, x + 30, 1460), fill=WH, width=0, outline=None)
    plane_bus(d, 680, 1260, 0.8)
    d.rect((480, 860, 880, 960), fill=(20, 25, 45), width=8, r=10)
    d.text((680, 910), "FLIGHT K1: BOARDING", 38, Y, font=ANTON)


def p_fail(img):
    d = D(img)
    d.rect((500, 860, 880, 1300), fill=WH, width=8, r=10)
    d.rect((500, 860, 880, 950), fill=R, width=8, r=10)
    d.text((690, 905), "FLIGHT REPORT", 46, WH, font=ANTON)
    for i, s in enumerate(["max height: 0 ft", "distance: 1 block", "wings: fell off"]):
        d.text((690, 1010 + i * 80), s, 34, INK, font=ARCH)
    d.text((690, 1250), "GROUNDED", 54, R, font=ANTON)


def p_twist(img):
    d = D(img)
    d.rect((470, 860, 880, 1340), fill=(40, 60, 90), width=10, r=12)
    d.rect((490, 880, 860, 1320), fill=(90, 200, 220), width=0, outline=None)
    d.rect((540, 960, 810, 1240), fill=(60, 150, 170), width=5, r=12)
    d.rect((585, 1060, 765, 1180), fill=(220, 255, 255), width=4, r=40)
    d.poly([(600, 1070), (615, 1025), (640, 1065)], fill=(220, 255, 255), width=4)
    d.poly([(710, 1065), (735, 1025), (750, 1070)], fill=(220, 255, 255), width=4)
    d.text((675, 920), "X-RAY", 44, WH, font=ANTON)


def p_viral(img):
    d = D(img)
    d.rect((200, 860, 730, 1320), fill=WH, width=8, r=16)
    d.rect((230, 890, 700, 1180), fill=(90, 200, 220), width=5, r=10)
    d.rect((350, 990, 580, 1120), fill=(220, 255, 255), width=4, r=50)
    d.poly([(370, 1000), (390, 950), (420, 995)], fill=(220, 255, 255), width=4)
    d.poly([(510, 995), (540, 950), (560, 1000)], fill=(220, 255, 255), width=4)
    d.text((465, 1240), "#LOAFGATE", 56, R, font=ANTON)


def p_air(img):
    d = D(img)
    d.rect((150, 880, 780, 1340), fill=(60, 140, 230), width=10, r=16)
    d.text((465, 960), "MOCHI AIRWAYS", 72, WH, font=ANTON, stroke=3)
    d.text((465, 1050), "every seat is a window seat", 30, Y, font=ARCH)
    cat(img, 465, 1230, 0.3, "smug", acc=("glasses", "tie"))


def p_final(img):
    d = D(img)
    d.rect((480, 900, 900, 1140), fill=(210, 215, 225), width=8, r=10)
    d.line([(480, 1020), (900, 1020)], fill=INK, width=5)
    d.ell((660, 1050, 720, 1110), fill=SKIN, width=5)
    d.arc((650, 1040, 730, 1100), 180, 360, fill=HAIR, width=14)
    suitcase(d, 580, 1080, 0.35, (230, 80, 90))
    d.rect((520, 1200, 860, 1270), fill=WH, width=5, r=8)
    d.text((690, 1235), "OVERHEAD BIN 14C", 38, INK, font=ANTON)


scenes = [
    scene(((60, 140, 230), (20, 40, 110)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=240, cy=1320, s=0.8, expr="joy"),
          items=[TS([("HIS AIRLINE'S", WH), ("ONLY PLANE", Y), ("IS A BUS.", Y)], 118, 0.05, 400)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((70, 75, 90), (35, 38, 50)), D45, props=p_recap,
          front=lambda img: kenji(img, 230, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Mochi's meow hit #1 worldwide.", "Kenji carried the litter box."], 0.4, 460, 38)]),
    scene(SKY, D45, props=p_logo, kenji_=dict(cx=250, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: an airline.", "Planes owned: 0."], 0.4, 450, 42)]),
    scene(SKY, D45, props=p_fleet,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 2", 0.05), CS(["The fleet: one used school bus", "with cardboard wings."], 0.3, 450, 38),
                 BS(["Wings are", "wings."], 2.0, (300, 760), 42)]),
    scene(TERM, D45, props=p_license,
          front=lambda img: kenji(img, 230, 1520, 0.45, "intense"),
          items=[B("DAY 3", 0.05), CS(["Pilot training: a flight", "video game. Level 1."], 0.3, 450, 40)]),
    scene(TERM, D45, props=p_fees,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 4", 0.05), CS(["Tickets: $49. Plus fees."], 0.3, 440, 42),
                 BS(["Budget", "airline."], 2.0, (280, 720), 42)]),
    scene(SKY, 4.0, props=p_meal,
          front=lambda img: kenji(img, 230, 1520, 0.45, "joy"),
          items=[B("DAY 5", 0.05), CS(["In-flight meal:", "one peanut. Shared."], 0.3, 450, 42)]),
    scene(((40, 30, 30), (15, 10, 10)), D45, props=p_board,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "shout"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("FIRST FLIGHT", 0.05, xy=(265, 260), color=WH), CS(["40 passengers. Runway:", "the highway."], 0.3, 450, 42)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, kenji_=dict(cx=270, cy=1530, s=0.75, expr="shock"),
          front=lambda img: (sweat(D(img), 520, 1330, 1.3), sweat(D(img), 80, 1390, 1.0)),
          items=[CS(["It never left the ground.", "Aviation board: furious."], 0.2, 430, 40),
                 XS("-$60,000", R, 130, 1.6, (465, 640), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(TERM, D45, props=p_twist,
          items=[CS(["Airport security scans a bag.", "Mochi is asleep inside."], 0.2, 440, 38),
                 XS("A PERFECT LOAF", Y, 96, 2.0, (465, 660), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_viral,
          items=[CS(["The guard posts the X-ray."], 0.2, 440, 42),
                 XS("88 MILLION LIKES", WH, 92, 1.6, (465, 650), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.6, 2.2, 14), speed=SL())),
    scene(((70, 20, 120), (20, 10, 40)), D45, ht=(255, 255, 255, 30), props=p_air,
          items=[CS(["An airline for cats launches."], 0.2, 430, 42),
                 CS(["3,000,000 bookings. Day one."], 1.6, 600, 42, bg=Y)]),
    scene(((250, 235, 210), (215, 185, 150)), D45, props=p_final,
          kenji_=dict(cx=250, cy=1440, s=0.6, expr="shock"),
          items=[CS(["Kenji finally gets to fly."], 0.2, 430, 42),
                 CS(["Seat: the overhead bin."], 2.0, 590, 42, bg=Y)]),
    endcard_safe([("PART 20:", Y), ("KENJI BECOMES", WH), ("A FASHION ICON", G)], 4.2, acc=("crown", "glasses")),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep19", scenes, tension_idx=7, fail_idx=8, twist_idx=9, dings=[(10, 1.6), (11, 1.6)], booms=[(8, 0.3)],
        check="--check" in sys.argv)
