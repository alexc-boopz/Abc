import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
NEON = ((60, 20, 110), (200, 40, 140))
CLOSET = ((170, 140, 110), (110, 85, 60))
STAGE = ((40, 20, 70), (10, 5, 25))


def mic(d, cx, cy, s=1.0):
    d.line([(cx, cy + 60 * s), (cx, cy + 320 * s)], fill=(60, 60, 70), width=int(12 * s))
    d.line([(cx - 80 * s, cy + 320 * s), (cx + 80 * s, cy + 320 * s)], fill=(60, 60, 70), width=int(12 * s))
    d.rect((cx - 28 * s, cy + 40 * s, cx + 28 * s, cy + 110 * s), fill=(80, 80, 90), width=5, r=8)
    d.ell((cx - 50 * s, cy - 50 * s, cx + 50 * s, cy + 50 * s), fill=(190, 190, 200), width=6)
    for k in (-25, 0, 25):
        d.line([(cx - 40 * s, cy + k * s), (cx + 40 * s, cy + k * s)], fill=(120, 120, 130), width=3)


def notes(d, x, y, s=1.0, c=Y):
    for i, (dx, dy) in enumerate(((0, 0), (90, -60), (180, -10))):
        X, Yy = x + dx * s, y + dy * s
        d.ell((X - 22 * s, Yy - 16 * s, X + 22 * s, Yy + 16 * s), fill=c, width=4)
        d.line([(X + 20 * s, Yy), (X + 20 * s, Yy - 80 * s)], fill=INK, width=5)


def window(d, cx, cy, s=1.0, broken=False):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.rect((*P(-130, -150), *P(130, 150)), fill=(180, 220, 250), width=8)
    d.line([P(0, -150), P(0, 150)], fill=INK, width=6)
    d.line([P(-130, 0), P(130, 0)], fill=INK, width=6)
    if broken:
        for a, b in (((-60, -60), (-130, -150)), ((-60, -60), (0, -100)), ((-60, -60), (-100, 30)),
                     ((60, 60), (130, 150)), ((60, 60), (110, -10)), ((60, 60), (10, 120))):
            d.line([P(*a), P(*b)], fill=INK, width=4)


def pigeon(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.poly([P(-90, 20), P(-150, -10), P(-100, 50)], fill=(110, 115, 135), width=5)
    d.ell((*P(-90, -40), *P(70, 70)), fill=(150, 155, 175), width=6)
    d.ell((*P(30, -100), *P(110, -20)), fill=(120, 130, 160), width=6)
    d.ell((*P(68, -72), *P(84, -56)), fill=(255, 140, 0), width=3)
    d.poly([P(108, -62), P(140, -50), P(106, -42)], fill=(255, 190, 60), width=4)
    d.line([P(-10, 70), P(-20, 110)], fill=(230, 80, 80), width=6)
    d.line([P(20, 70), P(30, 110)], fill=(230, 80, 80), width=6)


def p_hook(img):
    d = D(img)
    window(d, 700, 1080, 1.0, broken=True)
    mic(d, 520, 1150, 0.7)
    d.rect((540, 1300, 860, 1380), fill=WH, width=6, r=10)
    d.text((700, 1340), "WINDOWS: 0", 44, R, font=ANTON)


def p_recap(img):
    d = D(img)
    d.line([(560, 1100), (860, 1100)], fill=(160, 165, 180), width=16)
    d.line([(710, 1100), (710, 1320)], fill=(160, 165, 180), width=20)
    d.rect((590, 1320, 830, 1370), fill=(120, 125, 140), width=6, r=6)
    d.text((710, 1030), "MOCHI LAND", 48, INK, font=ANTON)


def p_poster(img):
    d = D(img)
    d.rect((460, 800, 880, 1320), fill=(255, 120, 200), width=8, r=10)
    d.text((670, 880), "K-ENJI", 96, WH, font=ANTON, stroke=4)
    d.text((670, 990), "THE BOY BAND", 40, INK, font=ARCH)
    d.text((670, 1060), "(OF ONE)", 36, INK, font=ARCH)
    notes(d, 560, 1220, 0.8, Y)


def p_band(img):
    d = D(img)
    for i, x in enumerate((500, 600, 700, 800)):
        kenji(img, x, 1180, 0.18, ["joy", "smug", "intense", "shout"][i])
    d.rect((470, 1330, 880, 1400), fill=Y, width=6, r=10)
    d.text((675, 1365), "ALL 4 MEMBERS: KENJI", 34, INK, font=ANTON)


def p_studio(img):
    d = D(img)
    mic(d, 560, 950, 0.6)
    d.ell((680, 940, 880, 1140), fill=(200, 230, 255), width=8)
    for a in range(0, 360, 90):
        import math
        r = math.radians(a + 20)
        d.line([(780, 1040), (780 + 80 * math.cos(r), 1040 + 80 * math.sin(r))], fill=(80, 120, 170), width=14)
    d.line([(780, 1140), (780, 1260)], fill=INK, width=10)
    d.rect((720, 1260, 840, 1290), fill=(90, 90, 100), width=5, r=6)
    d.rect((660, 1330, 890, 1400), fill=WH, width=5, r=8)
    d.text((775, 1365), "AUTOTUNE", 40, INK, font=ANTON)


def p_lyrics(img):
    d = D(img)
    d.rect((470, 800, 880, 1360), fill=(255, 252, 235), width=8, r=6)
    d.text((675, 860), "\"MONEY (PLEASE)\"", 40, R, font=ANTON)
    for i in range(5):
        d.text((675, 950 + i * 70), "money. please.", 34, INK, font=ARCH)
    d.text((675, 1310), "(x40)", 34, (120, 120, 130), font=ARCH)


def p_video(img):
    d = D(img)
    d.poly([(560, 1250), (900, 800), (900, 1100)], fill=(255, 250, 190), width=0, outline=None)
    d.rect((500, 1230, 600, 1290), fill=(70, 70, 80), width=6, r=8)
    d.ell((740, 840, 860, 960), fill=(200, 205, 215), width=6)
    for k in range(4):
        d.line([(745, 870 + k * 25), (855, 870 + k * 25)], fill=(150, 155, 170), width=3)
    d.line([(800, 780), (800, 840)], fill=INK, width=4)
    d.rect((560, 1340, 880, 1410), fill=WH, width=5, r=8)
    d.text((720, 1375), "BUDGET: $0", 42, INK, font=ANTON)


def p_garage(img):
    d = D(img)
    d.rect((0, 1380, 1080, 1920), fill=(110, 110, 120), width=0, outline=None)
    d.rect((440, 820, 920, 900), fill=(200, 200, 210), width=6)
    for k in range(4):
        d.line([(440, 900 + k * 0), (920, 900)], fill=INK, width=4)
    d.text((680, 860), "MOM'S GARAGE", 42, INK, font=ANTON)
    d.ell((560, 1150, 640, 1230), fill=SKIN, width=5)
    d.rect((545, 1230, 655, 1380), fill=(200, 100, 160), width=5, r=14)
    pigeon(d, 780, 1290, 0.55)
    d.rect((520, 1410, 860, 1480), fill=Y, width=5, r=8)
    d.text((690, 1445), "CROWD: 2", 40, INK, font=ANTON)


def p_fail(img):
    d = D(img)
    for i, (x, y) in enumerate(((560, 930), (790, 930), (560, 1210), (790, 1210))):
        window(d, x, y, 0.6, broken=True)


def p_twist(img):
    d = D(img)
    mic(d, 560, 1000, 0.6)
    cat(img, 720, 1200, 0.42, "happy")
    d.rect((470, 1370, 890, 1440), fill=WH, width=5, r=8)
    d.text((680, 1405), "TRACK 2: \"mrrp\"", 40, INK, font=ANTON)


def p_chart(img):
    d = D(img)
    d.rect((150, 840, 780, 1360), fill=(20, 25, 45), width=10, r=14)
    d.text((465, 910), "GLOBAL TOP 50", 48, G, font=ANTON)
    rows = [("#1", "Meow (Please)", Y), ("#2", "literally anything", WH), ("#3", "also cats", WH)]
    for i, (n, t, c) in enumerate(rows):
        d.text((250, 1010 + i * 110), n, 52, c, font=ANTON)
        d.text((510, 1010 + i * 110), t, 38, c, font=ARCH)


def p_tour(img):
    d = D(img)
    d.rect((0, 1300, 1080, 1920), fill=(30, 20, 50), width=0, outline=None)
    for i in range(16):
        x = 100 + i * 52
        d.ell((x - 20, 1330 + (i % 2) * 18, x + 20, 1370 + (i % 2) * 18), fill=(70, 60, 100), width=0, outline=None)
    d.poly([(300, 760), (380, 1260), (220, 1260)], fill=(255, 250, 200), width=0, outline=None)
    d.poly([(630, 760), (710, 1260), (550, 1260)], fill=(255, 250, 200), width=0, outline=None)
    cat(img, 465, 1150, 0.4, "smug", acc=("crown", "glasses"))


def p_final(img):
    d = D(img)
    d.rect((560, 1150, 880, 1280), fill=(120, 190, 230), width=8, r=10)
    d.rect((580, 1120, 860, 1170), fill=(225, 225, 235), width=6, r=8)
    for x in (620, 680, 740, 800):
        d.ell((x - 8, 1130, x + 8, 1146), fill=(170, 150, 120), width=0, outline=None)
    d.rect((540, 1320, 900, 1390), fill=WH, width=5, r=8)
    d.text((720, 1355), "WORLD TOUR CREW", 38, INK, font=ANTON)


scenes = [
    scene(((255, 60, 150), (90, 20, 140)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=240, cy=1320, s=0.8, expr="shout"),
          items=[TS([("HE HIT ONE NOTE.", WH), ("40 WINDOWS", Y), ("EXPLODED.", Y)], 112, 0.05, 400)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((70, 75, 90), (35, 38, 50)), D45, props=p_recap,
          front=lambda img: kenji(img, 230, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Mochi's box became a theme park.", "Kenji became the turnstile."], 0.4, 460, 36)]),
    scene(NEON, D45, props=p_poster, kenji_=dict(cx=250, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: pop star.", "Talent: 0. Confidence: 100."], 0.4, 450, 40)]),
    scene(NEON, D45, props=p_band,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 2", 0.05), CS(["He forms a boy band.", "He is every member."], 0.3, 450, 42),
                 BS(["The quiet", "one is me."], 2.0, (300, 760), 40)]),
    scene(CLOSET, D45, props=p_studio,
          front=lambda img: kenji(img, 230, 1520, 0.45, "intense"),
          items=[B("DAY 3", 0.05), CS(["Studio: his closet.", "Autotune: a desk fan."], 0.3, 450, 42)]),
    scene(NEON, D45, props=p_lyrics,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 4", 0.05), CS(["He writes the hit single."], 0.3, 440, 42),
                 BS(["Deep.", "Personal."], 2.0, (280, 720), 42)]),
    scene(((20, 20, 40), (60, 40, 90)), 4.0, props=p_video,
          front=lambda img: kenji(img, 230, 1520, 0.45, "joy"),
          items=[B("DAY 5", 0.05), CS(["Music video effects:", "a flashlight and foil."], 0.3, 450, 40)]),
    scene(STAGE, D45, props=p_garage,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "shout"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("CONCERT NIGHT", 0.05, xy=(270, 260), color=WH), CS(["He goes for the high note."], 0.3, 440, 42)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, kenji_=dict(cx=270, cy=1530, s=0.75, expr="shock"),
          front=lambda img: (sweat(D(img), 520, 1330, 1.3), sweat(D(img), 80, 1390, 1.0)),
          items=[CS(["Every window on the street:", "gone."], 0.2, 430, 42),
                 XS("-$22,000", R, 130, 1.6, (465, 640), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(CLOSET, D45, props=p_twist,
          items=[CS(["But on the recording...", "Mochi meowed. On beat."], 0.2, 440, 40),
                 XS("THE MEOW IS IN KEY", Y, 84, 2.0, (465, 660), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_chart,
          items=[CS(["The remix drops. 500M streams."], 0.2, 440, 40),
                 XS("#1 IN 40 COUNTRIES", WH, 84, 1.6, (465, 650), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.6, 2.2, 14), speed=SL())),
    scene(((70, 20, 120), (20, 10, 40)), D45, ht=(255, 255, 255, 30), props=p_tour,
          items=[CS(["Mochi: sold-out world tour."], 0.2, 430, 42),
                 CS(["He does not perform. He naps.", "Fans scream anyway."], 1.6, 600, 36, bg=Y)]),
    scene(((250, 235, 210), (215, 185, 150)), D45, props=p_final,
          kenji_=dict(cx=250, cy=1440, s=0.6, expr="shock"),
          items=[CS(["Kenji is on the tour too."], 0.2, 430, 42),
                 CS(["He carries the litter box."], 2.0, 590, 40, bg=Y)]),
    endcard_safe([("PART 19:", Y), ("KENJI STARTS", WH), ("AN AIRLINE", G)], 4.2, acc=("crown", "glasses")),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep18", scenes, tension_idx=7, fail_idx=8, twist_idx=9, dings=[(10, 1.6), (11, 1.6)], booms=[(8, 0.3)],
        check="--check" in sys.argv)
