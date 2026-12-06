import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
SEA_SKY = ((120, 210, 255), (200, 240, 255))
SAND = (245, 215, 150)
WATER = (40, 150, 210)


def sea(d, y=1380):
    d.rect((0, y, 1080, 1920), fill=WATER, width=0, outline=None)
    for i in range(6):
        yy = y + 40 + i * 90
        for x in range(-40, 1080, 160):
            d.arc((x, yy, x + 120, yy + 50), 200, 340, fill=(200, 240, 255), width=6)


def islet(d, cx, cy, w=180, palm=True):
    d.ell((cx - w, cy - 40, cx + w, cy + 40), fill=SAND, width=6)
    if palm:
        d.line([(cx, cy - 10), (cx + 20, cy - 230)], fill=(140, 95, 55), width=22)
        d.line([(cx, cy - 10), (cx + 20, cy - 230)], fill=INK, width=4)
        for dx, dy in ((-110, -190), (130, -200), (-80, -270), (110, -270)):
            d.poly([(cx + 20, cy - 230), (cx + 20 + dx, cy - 230 + dy * 0.4 + 40), (cx + 20 + dx * 0.6, cy - 230 + dy * 0.4 + 70)],
                   fill=(70, 190, 90), width=5)


def flamingo(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.ell((*P(-110, -40), *P(110, 50)), fill=(255, 130, 180), width=7)
    d.ell((*P(-60, -15), *P(60, 25)), fill=(255, 190, 215), width=4)
    d.line([P(80, -10), P(110, -150)], fill=INK, width=int(30 * s) + 6)
    d.line([P(80, -10), P(110, -150)], fill=(255, 130, 180), width=int(30 * s))
    d.ell((*P(85, -200), *P(155, -130)), fill=(255, 130, 180), width=6)
    d.poly([P(150, -175), P(190, -150), P(148, -145)], fill=INK, width=3)


def p_hook(img):
    d = D(img)
    sea(d, 1300)
    islet(d, 690, 1330, 110)
    d.rect((520, 1430, 860, 1500), fill=WH, width=6, r=10)
    d.text((690, 1465), "TOTAL SIZE: 6 FT", 42, R, font=ANTON)


def p_recap(img):
    d = D(img)
    d.rect((500, 880, 880, 1300), fill=(20, 20, 25), width=10, r=14)
    d.text((690, 970), "MAISON MOCHI", 48, (230, 190, 90), font=ANTON)
    d.text((690, 1080), "one sock", 40, WH, font=ARCH)
    d.text((690, 1170), "$3,000", 70, G, font=ANTON)


def p_listing(img):
    d = D(img)
    d.rect((450, 820, 900, 1300), fill=WH, width=8, r=14)
    d.rect((470, 840, 880, 1060), fill=(150, 220, 255), width=5, r=8)
    d.rect((470, 990, 880, 1060), fill=WATER, width=0, outline=None)
    islet(d, 675, 1000, 90)
    d.text((675, 1120), "PRIVATE ISLAND", 46, INK, font=ANTON)
    d.text((675, 1195), "$800 (or best offer)", 30, (120, 120, 130), font=ARCH)
    d.text((675, 1255), "BUY NOW", 34, G, font=ANTON)


def p_arrive(img):
    d = D(img)
    sea(d, 1300)
    islet(d, 690, 1320, 140)
    d.rect((520, 860, 880, 940), fill=Y, width=5, r=8)
    d.text((700, 900), "\"ISLAND\"", 50, INK, font=ANTON)


def p_resort(img):
    d = D(img)
    d.rect((460, 840, 900, 1330), fill=(255, 250, 235), width=8, r=12)
    d.text((680, 900), "KENJI RESORT", 52, (20, 120, 180), font=ANTON)
    rows = [("rooms", "1 hammock"), ("pool", "the ocean"), ("wifi", "shouting"), ("per night", "$2,000")]
    for i, (a, b) in enumerate(rows):
        d.text((560, 990 + i * 85), a, 32, INK, font=ARCH)
        d.text((780, 990 + i * 85), b, 32, R if i == 3 else (20, 120, 180), font=ANTON)


def p_ferry(img):
    d = D(img)
    sea(d, 1280)
    flamingo(d, 680, 1300, 1.2)
    d.rect((520, 860, 860, 940), fill=WH, width=5, r=8)
    d.text((690, 900), "KENJI FERRY", 50, INK, font=ANTON)


def p_bookings(img):
    d = D(img)
    d.rect((470, 860, 890, 1300), fill=(20, 25, 45), width=10, r=12)
    d.text((680, 930), "BOOKED", 60, Y, font=ANTON)
    d.text((680, 1060), "30", 140, G, font=ANTON)
    d.text((680, 1200), "influencers", 38, WH, font=ARCH)


def p_tide(img):
    d = D(img)
    sea(d, 1250)
    islet(d, 690, 1290, 120)
    d.rect((480, 860, 880, 960), fill=(20, 25, 45), width=8, r=10)
    d.text((680, 910), "HIGH TIDE: 6 PM", 46, Y, font=ANTON)


def p_fail(img):
    d = D(img)
    sea(d, 1180)
    d.line([(700, 1200), (720, 1000)], fill=(140, 95, 55), width=22)
    for dx in (-110, 130, -80, 110):
        d.poly([(720, 1000), (720 + dx, 980), (720 + dx * 0.6, 1020)], fill=(70, 190, 90), width=5)
    d.rect((540, 1300, 880, 1380), fill=WH, width=6, r=10)
    d.text((710, 1340), "ISLAND: GONE", 46, R, font=ANTON)


def fail_front(img):
    d = D(img)
    kenji(img, 270, 1530, 0.75, "shock")
    d.rect((0, 1560, 1080, 1920), fill=WATER, width=0, outline=None)
    sweat(d, 520, 1330, 1.3)


def p_twist(img):
    d = D(img)
    sea(d, 1300)
    d.line([(560, 1320), (580, 1000)], fill=(140, 95, 55), width=22)
    for dx in (-140, 150, -90, 120):
        d.poly([(580, 1000), (580 + dx, 980), (580 + dx * 0.6, 1030)], fill=(70, 190, 90), width=5)
    cat(img, 590, 930, 0.32, "smug", acc=("glasses",))


def p_viral(img):
    d = D(img)
    d.rect((200, 860, 730, 1320), fill=WH, width=8, r=16)
    d.rect((230, 890, 700, 1180), fill=(150, 220, 255), width=5, r=10)
    d.rect((230, 1080, 700, 1180), fill=WATER, width=0, outline=None)
    d.line([(450, 1180), (465, 1010)], fill=(140, 95, 55), width=14)
    cat(img, 470, 975, 0.2, "smug", acc=("crown",))
    d.text((465, 1240), "#KINGOFTHEPALM", 48, (20, 120, 180), font=ANTON)


def p_isle(img):
    d = D(img)
    d.rect((150, 880, 780, 1340), fill=(20, 120, 180), width=10, r=16)
    d.text((465, 960), "MOCHI ISLAND", 72, WH, font=ANTON, stroke=3)
    d.text((465, 1050), "open 2 hours a day (low tide)", 28, Y, font=ARCH)
    cat(img, 465, 1230, 0.3, "smug", acc=("crown", "glasses"))


def p_final(img):
    d = D(img)
    sea(d, 1450)
    d.ell((520, 1420, 860, 1490), fill=SAND, width=6)


def final_front(img):
    kenji(img, 690, 1160, 0.35, "shock")
    d = D(img)
    for dx, dy in ((-130, -40), (140, -50), (-90, -110), (110, -110)):
        d.poly([(690, 1030), (690 + dx, 1030 + dy), (690 + dx * 0.6, 1030 + dy + 40)], fill=(70, 190, 90), width=5)


scenes = [
    scene(((40, 150, 220), (10, 60, 120)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=240, cy=1320, s=0.8, expr="joy"),
          items=[TS([("HE BOUGHT A", WH), ("PRIVATE ISLAND", Y), ("FOR $800.", Y)], 118, 0.05, 400)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((70, 75, 90), (35, 38, 50)), D45, props=p_recap,
          front=lambda img: kenji(img, 230, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Mochi's one sock went viral.", "Kenji became a mannequin."], 0.4, 460, 38)]),
    scene(SEA_SKY, D45, props=p_listing, kenji_=dict(cx=250, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["Kenji finds a private island", "online. Only $800."], 0.4, 450, 40)]),
    scene(SEA_SKY, D45, props=p_arrive,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 2", 0.05), CS(["It's 6 feet wide.", "One palm tree (plastic)."], 0.3, 450, 40),
                 BS(["Cozy."], 2.0, (300, 760), 46)]),
    scene(SEA_SKY, D45, props=p_resort,
          front=lambda img: kenji(img, 230, 1520, 0.45, "intense"),
          items=[B("DAY 3", 0.05), CS(["Opens a luxury resort.", "$2,000 a night."], 0.3, 450, 42)]),
    scene(SEA_SKY, D45, props=p_ferry,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 4", 0.05), CS(["The ferry: one inflatable", "flamingo. Seats 1."], 0.3, 440, 40),
                 BS(["Seats 30 if", "you believe."], 2.0, (300, 760), 40)]),
    scene(((255, 200, 120), (255, 140, 90)), 4.0, props=p_bookings,
          front=lambda img: kenji(img, 230, 1520, 0.45, "joy"),
          items=[B("DAY 5", 0.05), CS(["30 influencers book", "a \"sunset retreat\"."], 0.3, 450, 42)]),
    scene(((40, 30, 30), (15, 10, 10)), D45, props=p_tide,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "shout"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("SUNSET", 0.05, xy=(235, 260), color=WH), CS(["Everyone is on the island.", "The water is rising."], 0.3, 450, 40)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, front=fail_front,
          items=[CS(["High tide. The island sinks.", "Coast guard rescue bill:"], 0.2, 430, 40),
                 XS("-$70,000", R, 130, 1.6, (465, 640), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(SEA_SKY, D45, props=p_twist,
          items=[CS(["One guest never got wet.", "Mochi. On top of the palm."], 0.2, 440, 40),
                 XS("BONE DRY", Y, 110, 2.0, (465, 660), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_viral,
          items=[CS(["The rescue chopper films him."], 0.2, 440, 40),
                 XS("95 MILLION VIEWS", WH, 90, 1.6, (465, 650), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.6, 2.2, 14), speed=SL())),
    scene(((70, 20, 120), (20, 10, 40)), D45, ht=(255, 255, 255, 30), props=p_isle,
          items=[CS(["The sandbar gets a new name."], 0.2, 430, 40),
                 CS(["Waitlist: 900,000."], 1.6, 600, 42, bg=Y)]),
    scene(((250, 235, 210), (215, 185, 150)), D45, props=p_final,
          front=final_front,
          items=[CS(["Kenji still works on the island."], 0.2, 430, 38),
                 CS(["Job: the new palm tree."], 2.0, 590, 42, bg=Y)]),
    endcard_safe([("PART 22:", Y), ("KENJI MAKES", WH), ("A MOVIE", G)], 4.2, acc=("crown", "glasses")),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep21", scenes, tension_idx=7, fail_idx=8, twist_idx=9, dings=[(10, 1.6), (11, 1.6)], booms=[(8, 0.3)],
        check="--check" in sys.argv)
