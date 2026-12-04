import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
TRACK = (200, 80, 60)
SKY = ((120, 190, 255), (220, 240, 255))
GOLD = (255, 200, 40)


def pigeon(d, cx, cy, s=1.0, flip=False):
    f = -1 if flip else 1
    P = lambda x, y: (cx + f * x * s, cy + y * s)
    d.poly([P(-90, 20), P(-150, -10), P(-100, 50)], fill=(110, 115, 135), width=5)
    d.ell((*P(-90, -40), *P(70, 70)) if not flip else (*P(70, -40), *P(-90, 70)), fill=(150, 155, 175), width=6)
    d.ell((*P(30, -100), *P(110, -20)) if not flip else (*P(110, -100), *P(30, -20)), fill=(120, 130, 160), width=6)
    d.ell((*P(68, -72), *P(84, -56)) if not flip else (*P(84, -72), *P(68, -56)), fill=(255, 140, 0), width=3)
    d.poly([P(108, -62), P(140, -50), P(106, -42)], fill=(255, 190, 60), width=4)
    d.line([P(-10, 70), P(-20, 110)], fill=(230, 80, 80), width=6)
    d.line([P(20, 70), P(30, 110)], fill=(230, 80, 80), width=6)


def medal(d, cx, cy, s=1.0, color=GOLD, label="1"):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.poly([P(-60, -200), P(-10, -200), P(20, -60), P(-30, -60)], fill=(60, 110, 220), width=5)
    d.poly([P(60, -200), P(10, -200), P(-20, -60), P(30, -60)], fill=(220, 50, 60), width=5)
    d.ell((*P(-80, -80), *P(80, 80)), fill=color, width=7)
    d.ell((*P(-55, -55), *P(55, 55)), fill=None, width=4)
    d.text(P(0, 0), label, int(70 * s), INK, font=ANTON)


def track(d, y0=1300, lanes=4):
    d.rect((0, y0, 1080, 1920), fill=TRACK, width=0, outline=None)
    for i in range(lanes + 1):
        yy = y0 + 40 + i * 70
        d.line([(0, yy), (1080, yy)], fill=WH, width=5)


def flag(d, x, y):
    d.line([(x, y), (x, y + 420)], fill=(120, 90, 60), width=12)
    d.rect((x, y, x + 300, y + 190), fill=WH, width=6)
    d.ell((x + 100, y + 45, x + 200, y + 145), fill=(255, 110, 60), width=5)
    d.text((x + 150, y + 95), "K", 64, WH, font=ANTON, stroke=3)


def p_hook(img):
    d = D(img)
    track(d, 1350)
    d.rect((520, 820, 880, 1120), fill=(20, 25, 45), width=8, r=12)
    d.text((700, 880), "100m PB", 50, WH, font=ANTON)
    d.text((700, 1010), "41.0s", 110, R, font=ANTON, stroke=4)


def p_recap(img):
    d = D(img)
    d.rect((0, 1380, 1080, 1920), fill=(150, 110, 80), width=0, outline=None)
    d.poly([(380, 1180), (840, 1180), (820, 1340), (400, 1340)], fill=(200, 150, 90), width=7)
    cat(img, 610, 1170, 0.4, "neutral")
    tuna(img, 300, 1300, 0.5)


def p_plan(img):
    d = D(img)
    medal(d, 660, 1080, 1.4)
    d.text((660, 1290), "= 6 g of gold", 46, INK, font=ARCH)
    d.text((660, 1350), "(he did not check)", 34, (90, 90, 110), font=ARCH)


def p_country(img):
    d = D(img)
    d.rect((0, 1380, 1080, 1920), fill=(170, 130, 100), width=0, outline=None)
    flag(d, 520, 860)
    d.rect((470, 1320, 900, 1400), fill=WH, width=6, r=10)
    d.text((685, 1360), "POPULATION: 2", 40, INK, font=ANTON)


def p_train(img):
    d = D(img)
    d.rect((0, 1380, 1080, 1920), fill=(110, 170, 90), width=0, outline=None)
    pigeon(d, 760, 1240, 1.2, flip=True)
    for i in range(3):
        d.line([(880 + i * 10, 1180 + i * 30), (920 + i * 10, 1180 + i * 30)], fill=WH, width=6)


def p_sponsor(img):
    d = D(img)
    d.rect((480, 840, 880, 1140), fill=WH, width=8, r=14)
    d.text((680, 900), "SPONSOR DEAL", 48, INK, font=ANTON)
    d.text((680, 980), "Mom's Bakery", 40, (200, 90, 40), font=ARCH)
    d.text((680, 1070), "pay: 1 croissant", 36, INK, font=ARCH)
    d.poly([(560, 1260), (800, 1260), (760, 1200), (680, 1180), (600, 1200)], fill=(230, 160, 70), width=6)


def p_final_tension(img):
    d = D(img)
    track(d, 1300, 4)
    for i, x in enumerate((560, 700, 840)):
        d.rect((x - 40, 1000, x + 40, 1300), fill=(40, 40, 60), width=5, r=20)
        d.ell((x - 40, 930, x + 40, 1010), fill=(150, 110, 90), width=5)
    d.text((700, 860), "ON YOUR MARKS...", 54, WH, font=ANTON, stroke=4)


def p_fail(img):
    d = D(img)
    track(d, 1350)
    d.rect((480, 800, 900, 1000), fill=R, width=8, r=14)
    d.text((690, 900), "DISQUALIFIED", 66, WH, font=ANTON, stroke=3)
    d.line([(600, 1400), (700, 1440), (760, 1400)], fill=WH, width=8)


def p_twist(img):
    d = D(img)
    track(d, 1350)
    d.rect((780, 900, 800, 1350), fill=WH, width=4)
    d.line([(790, 900), (790, 1350)], fill=INK, width=4)
    cat(img, 540, 1240, 0.42, "happy")
    for i in range(4):
        y = 1150 + i * 40
        d.line([(160, y), (330, y)], fill=WH, width=7)
    for bx, by in ((680, 1020), (720, 990)):
        d.ell((bx - 22, by - 14, bx + 22, by + 14), fill=(255, 220, 80), width=4)


def p_record(img):
    d = D(img)
    d.rect((180, 820, 780, 1140), fill=(20, 25, 45), width=10, r=14)
    d.text((480, 890), "WORLD RECORD", 60, Y, font=ANTON)
    d.text((480, 1030), "9.02s", 130, G, font=ANTON, stroke=4)
    for i, x in enumerate((180, 340, 600, 760)):
        d.ell((x - 50, 1300, x + 50, 1400), fill=(150 + i * 20, 110, 90), width=5)
        d.line([(x - 40, 1310), (x - 70, 1240)], width=8)
        d.line([(x + 40, 1310), (x + 70, 1240)], width=8)


def p_podium(img):
    d = D(img)
    d.rect((350, 1200, 610, 1500), fill=WH, width=7)
    d.text((480, 1380), "1", 120, GOLD, font=ANTON, stroke=4)
    d.rect((100, 1300, 350, 1500), fill=(230, 230, 240), width=7)
    d.text((225, 1420), "2", 90, (170, 170, 180), font=ANTON, stroke=4)
    d.rect((610, 1340, 860, 1500), fill=(230, 230, 240), width=7)
    d.text((735, 1440), "3", 80, (200, 130, 70), font=ANTON, stroke=4)
    cat(img, 480, 1110, 0.42, "smug", acc=("glasses",))
    medal(d, 480, 1195, 0.45)
    pigeon(d, 225, 1240, 0.7)


def p_final(img):
    d = D(img)
    d.rect((0, 1380, 1080, 1920), fill=TRACK, width=0, outline=None)
    d.ell((560, 1180, 860, 1260), fill=(80, 140, 230), width=7)
    d.ell((590, 1190, 830, 1240), fill=(170, 220, 255), width=0, outline=None)
    d.text((710, 1310), "MOCHI", 40, INK, font=ANTON)


scenes = [
    scene(((255, 120, 40), (150, 20, 40)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=250, cy=1320, s=0.8, expr="intense"),
          items=[TS([("HE MADE THE OLYMPICS.", WH), ("HE CAN'T RUN.", Y)], 124, 0.05, 380),
                 CS(["training partner: a pigeon"], 1.4, 690, 42, wob=2)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((70, 75, 90), (35, 38, 50)), D45, props=p_recap,
          front=lambda img: kenji(img, 220, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["50,000 books became cat beds.", "Kenji got paid in tuna."], 0.4, 460, 42)]),
    scene(SKY, D45, props=p_plan, kenji_=dict(cx=250, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: win gold.", "Sell the medal."], 0.4, 450, 46)]),
    scene(((250, 235, 210), (215, 185, 150)), D45, props=p_country,
          front=lambda img: kenji(img, 240, 1520, 0.45, "smug"),
          items=[B("DAY 2", 0.05), CS(["No team will take him.", "So he starts a country."], 0.3, 450, 42),
                 BS(["The Republic", "of Kenji."], 2.0, (330, 800), 42)]),
    scene(SKY, D45, props=p_train,
          front=lambda img: kenji(img, 260, 1520, 0.45, "shock"),
          items=[B("DAY 3", 0.05), CS(["Training: get chased by", "the pigeon. Every morning."], 0.3, 450, 40),
                 XS("PIGEON: 3 - KENJI: 0", WH, 70, 2.2, (465, 680), ang=-3)]),
    scene(((255, 225, 190), (240, 180, 140)), D45, props=p_sponsor,
          front=lambda img: kenji(img, 240, 1520, 0.45, "joy"),
          items=[B("DAY 4", 0.05), CS(["First sponsor. Finally."], 0.3, 440, 46)]),
    scene(((40, 30, 30), (15, 10, 10)), D45, props=p_final_tension,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "intense"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("THE 100m FINAL", 0.05, color=WH), CS(["Lane 4. 2 billion watching."], 0.3, 450, 42)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, kenji_=dict(cx=280, cy=1530, s=0.75, expr="shock"),
          front=lambda img: (sweat(D(img), 530, 1330, 1.3), sweat(D(img), 80, 1390, 1.0)),
          items=[CS(["False start. Then he trips", "on his own shoelace."], 0.2, 430, 40),
                 XS("-$15,000", R, 130, 1.6, (465, 640), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(SKY, D45, props=p_twist,
          items=[CS(["Then Mochi sees a butterfly", "on the finish line."], 0.2, 440, 42),
                 XS("HE DOES NOT STOP", Y, 90, 2.0, (465, 660), ang=-4)],
          fx=dict(speed=SL(cy=1240))),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_record,
          items=[CS(["The clock was still running."], 0.2, 440, 44),
                 XS("FASTEST EVER", WH, 100, 1.6, (465, 640), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.6, 2.2, 14), speed=SL())),
    scene(((70, 20, 120), (20, 10, 40)), D45, ht=(255, 255, 255, 30), props=p_podium,
          items=[CS(["New event added overnight:"], 0.2, 430, 44),
                 CS(["THE CAT 100m. Pigeon took silver."], 1.6, 600, 40, bg=Y)]),
    scene(SKY, D45, props=p_final,
          kenji_=dict(cx=250, cy=1440, s=0.6, expr="shock"),
          items=[CS(["Mochi: gold medal.", "And a cereal box."], 0.2, 430, 46),
                 CS(["Kenji: carries the water bowl."], 2.0, 620, 38, bg=Y)]),
    endcard_safe([("PART 15:", Y), ("KENJI OPENS", WH), ("A BANK", G)], 4.2, acc=("crown", "glasses")),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep14", scenes, tension_idx=6, fail_idx=7, twist_idx=8, dings=[(9, 1.6), (10, 1.6)], booms=[(7, 0.3)],
        check="--check" in sys.argv)
