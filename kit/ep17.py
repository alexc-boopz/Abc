import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
SKY = ((120, 200, 255), (200, 240, 255))
LOT = ((180, 220, 150), (110, 160, 90))
DUSK = ((255, 150, 120), (120, 70, 140))
GRASS = (100, 170, 80)


def flag(d, x, y, c=R):
    d.line([(x, y), (x, y - 120)], fill=INK, width=6)
    d.poly([(x, y - 120), (x + 60, y - 100), (x, y - 80)], fill=c, width=4)


def gate(d, cx, cy, s=1.0, sign="KENJI LAND"):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.rect((*P(-220, -160), *P(-170, 200)), fill=(230, 80, 90), width=6)
    d.rect((*P(170, -160), *P(220, 200)), fill=(230, 80, 90), width=6)
    d.rect((*P(-250, -240), *P(250, -140)), fill=Y, width=7, r=14)
    d.text(P(0, -190), sign, int(62 * s), INK, font=ANTON)
    for x in (-200, 200):
        d.ell((*P(x - 22, -290), *P(x + 22, -246)), fill=(255, 120, 200), width=4)
        d.line([P(x, -246), P(x, -240)], fill=INK, width=3)


def cart(d, cx, cy, s=1.0, ang_up=False):
    P = lambda x, y: (cx + x * s, cy + y * s)
    for i in range(5):
        d.line([P(-110 + i * 50, -70), P(-90 + i * 45, 30)], fill=(150, 155, 170), width=5)
    d.poly([P(-130, -80), P(130, -80), P(100, 40), P(-100, 40)], fill=None, width=8)
    d.line([P(130, -80), P(170, -120)], fill=INK, width=8)
    for x in (-80, 80):
        d.ell((*P(x - 22, 50), *P(x + 22, 94)), fill=(60, 60, 70), width=5)


def ticket(d, cx, cy, s=1.0, txt="$80"):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.rect((*P(-170, -80), *P(170, 80)), fill=(255, 200, 80), width=7, r=12)
    d.line([P(80, -80), P(80, 80)], fill=INK, width=4)
    d.text(P(-40, -25), "ADMIT ONE", int(40 * s), INK, font=ANTON)
    d.text(P(-40, 35), txt, int(54 * s), R, font=ANTON)
    d.text(P(125, 0), "K", int(60 * s), INK, font=ANTON)


def cardbox(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.rect((*P(-130, -60), *P(130, 90)), fill=(205, 160, 105), width=7)
    d.poly([P(-130, -60), P(-170, -120), P(-60, -120), P(-20, -60)], fill=(225, 180, 125), width=6)
    d.poly([P(130, -60), P(170, -120), P(60, -120), P(20, -60)], fill=(225, 180, 125), width=6)


def p_hook(img):
    d = D(img)
    d.rect((0, 1400, 1080, 1920), fill=GRASS, width=0, outline=None)
    cart(d, 680, 1180, 1.3)
    d.rect((520, 1340, 860, 1420), fill=WH, width=6, r=10)
    d.text((690, 1380), "THE RIDE: A CART", 40, R, font=ANTON)


def p_recap(img):
    d = D(img)
    d.rect((480, 900, 880, 1220), fill=(20, 25, 45), width=10, r=14)
    d.text((680, 990), "MOCHI, P.I.", 64, Y, font=ANTON)
    d.text((680, 1080), "SUSPECT #3", 44, WH, font=ARCH)
    d.text((680, 1160), "(KENJI)", 34, (200, 200, 210), font=ARCH)


def p_plan(img):
    d = D(img)
    d.rect((440, 820, 900, 1300), fill=WH, width=8, r=10)
    d.text((670, 880), "KENJI LAND", 56, (230, 60, 120), font=ANTON)
    for i, s in enumerate(["+ rides", "+ snacks", "? land"]):
        d.text((670, 980 + i * 90), s, 46, INK, font=ARCH)


def p_lot(img):
    d = D(img)
    d.rect((0, 1380, 1080, 1920), fill=GRASS, width=0, outline=None)
    gate(d, 680, 1150, 0.75)
    d.rect((540, 1400, 830, 1470), fill=WH, width=5, r=8)
    d.text((685, 1435), "MOM'S BACKYARD", 34, INK, font=ANTON)


def p_coaster(img):
    d = D(img)
    d.rect((0, 1380, 1080, 1920), fill=GRASS, width=0, outline=None)
    d.line([(450, 1340), (600, 1000), (760, 1340), (900, 1150)], fill=(150, 90, 50), width=18)
    for x, y in ((520, 1180), (680, 1170), (830, 1250)):
        d.line([(x, y), (x, 1380)], fill=(150, 90, 50), width=10)
    d.rect((560, 1010, 660, 1060), fill=(60, 140, 230), width=5, r=8)
    d.ell((570, 1050, 600, 1080), fill=INK, width=0, outline=None)
    d.ell((620, 1050, 650, 1080), fill=INK, width=0, outline=None)
    d.rect((560, 1430, 880, 1500), fill=Y, width=5, r=8)
    d.text((720, 1465), "TOP SPEED: 2 MPH", 34, INK, font=ANTON)


def p_haunted(img):
    d = D(img)
    d.rect((480, 860, 880, 1380), fill=(240, 240, 245), width=8, r=16)
    d.line([(480, 1080), (880, 1080)], fill=INK, width=6)
    d.rect((820, 940, 850, 1020), fill=(180, 180, 190), width=4, r=4)
    d.rect((820, 1140, 850, 1240), fill=(180, 180, 190), width=4, r=4)
    d.ell((570, 1150, 650, 1230), fill=(120, 200, 90), width=5)
    d.text((610, 1270), "MILK, 2019", 28, INK, font=ANTON)


def p_costume(img):
    d = D(img)
    cardbox(d, 690, 1220, 1.1)
    d.text((690, 1250), "MOCHI", 60, INK, font=ANTON)
    d.poly([(600, 1090), (630, 1000), (660, 1090)], fill=(205, 160, 105), width=6)
    d.poly([(720, 1090), (750, 1000), (780, 1090)], fill=(205, 160, 105), width=6)


def p_open(img):
    d = D(img)
    d.rect((0, 1380, 1080, 1920), fill=GRASS, width=0, outline=None)
    gate(d, 680, 1130, 0.75)
    ticket(d, 680, 1380, 0.7, "$80")
    flag(d, 470, 1390, Y)
    flag(d, 890, 1390, G)


def p_fail(img):
    d = D(img)
    d.rect((500, 860, 880, 1300), fill=WH, width=8, r=10)
    d.rect((500, 860, 880, 950), fill=R, width=8, r=10)
    d.text((690, 905), "INSPECTION", 48, WH, font=ANTON)
    for i, s in enumerate(["cart: a cart", "coaster: wood", "safety: vibes"]):
        d.text((690, 1010 + i * 80), s, 38, INK, font=ARCH)
    d.text((690, 1250), "CLOSED", 56, R, font=ANTON)


def p_twist(img):
    d = D(img)
    d.rect((0, 1380, 1080, 1920), fill=GRASS, width=0, outline=None)
    cardbox(d, 650, 1250, 1.0)
    cat(img, 650, 1170, 0.38, "happy")
    d.rect((470, 1360, 830, 1430), fill=WH, width=5, r=8)
    d.text((650, 1395), "TICKET BOX (EMPTY)", 34, INK, font=ANTON)


def p_line(img):
    d = D(img)
    d.rect((0, 1380, 1080, 1920), fill=GRASS, width=0, outline=None)
    for i in range(12):
        x = 160 + i * 62
        d.ell((x - 24, 1160 + (i % 2) * 14, x + 24, 1208 + (i % 2) * 14), fill=SKIN, width=4)
        d.rect((x - 26, 1210 + (i % 2) * 14, x + 26, 1330), fill=[(230, 80, 90), (80, 150, 230), (90, 200, 120)][i % 3], width=4, r=10)
    d.rect((260, 1360, 670, 1440), fill=Y, width=6, r=10)
    d.text((465, 1400), "WAIT: 6 HOURS", 44, INK, font=ANTON)


def p_park(img):
    d = D(img)
    d.rect((0, 1380, 1080, 1920), fill=GRASS, width=0, outline=None)
    gate(d, 465, 1150, 0.9, sign="MOCHI LAND")
    cardbox(d, 465, 1300, 0.55)
    cat(img, 465, 1250, 0.25, "smug", acc=("crown",))


def p_final(img):
    d = D(img)
    d.rect((0, 1380, 1080, 1920), fill=GRASS, width=0, outline=None)
    d.line([(560, 1180), (880, 1180)], fill=(160, 165, 180), width=16)
    d.line([(720, 1180), (720, 1400)], fill=(160, 165, 180), width=20)
    d.rect((600, 1400, 840, 1450), fill=(120, 125, 140), width=6, r=6)
    d.text((720, 1110), "TURNSTILE", 40, INK, font=ANTON)


scenes = [
    scene(((255, 90, 160), (120, 30, 120)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=240, cy=1320, s=0.8, expr="joy"),
          items=[TS([("HIS THEME PARK", WH), ("HAS ONE RIDE.", Y), ("IT'S A CART.", Y)], 112, 0.05, 400)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((70, 75, 90), (35, 38, 50)), D45, props=p_recap,
          front=lambda img: kenji(img, 230, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Mochi solved the diamond case.", "Kenji played Suspect #3."], 0.4, 460, 38)]),
    scene(SKY, D45, props=p_plan, kenji_=dict(cx=250, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: a theme park.", "Budget: $90 and a dream."], 0.4, 450, 40)]),
    scene(SKY, D45, props=p_lot,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 2", 0.05), CS(["The land: his mom's backyard.", "She said \"no.\""], 0.3, 450, 38),
                 BS(["I heard", "\"go.\""], 2.0, (300, 760), 42)]),
    scene(SKY, D45, props=p_coaster,
          front=lambda img: kenji(img, 230, 1520, 0.45, "intense"),
          items=[B("DAY 3", 0.05), CS(["The roller coaster:", "a ladder on a skateboard."], 0.3, 450, 40)]),
    scene(((90, 60, 120), (30, 20, 50)), D45, props=p_haunted,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 4", 0.05), CS(["The haunted house:", "his fridge."], 0.3, 440, 42),
                 BS(["Truly", "terrifying."], 2.0, (280, 720), 42)]),
    scene(SKY, 4.0, props=p_costume,
          front=lambda img: kenji(img, 230, 1520, 0.45, "joy"),
          items=[B("DAY 5", 0.05), CS(["The mascot: Kenji in a", "cardboard Mochi suit."], 0.3, 450, 40)]),
    scene(((40, 30, 30), (15, 10, 10)), D45, props=p_open,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "shout"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("OPENING DAY", 0.05, xy=(260, 260), color=WH), CS(["Tickets: $80.", "Then the city shows up."], 0.3, 450, 42)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, kenji_=dict(cx=270, cy=1530, s=0.75, expr="shock"),
          front=lambda img: (sweat(D(img), 520, 1330, 1.3), sweat(D(img), 80, 1390, 1.0)),
          items=[CS(["Safety inspector: 0 rides pass.", "Park shut down."], 0.2, 430, 40),
                 XS("-$35,000", R, 130, 1.6, (465, 640), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(LOT, D45, props=p_twist,
          items=[CS(["Meanwhile at the gate:", "Mochi finds the ticket box."], 0.2, 440, 40),
                 XS("HE SITS IN IT", Y, 96, 2.0, (465, 660), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_line,
          items=[CS(["Someone films it. 70M views."], 0.2, 440, 40),
                 XS("THE LINE TO SEE THE BOX", WH, 72, 1.6, (465, 650), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.6, 2.2, 14), speed=SL())),
    scene(DUSK, D45, ht=(255, 255, 255, 30), props=p_park,
          items=[CS(["MOCHI LAND opens. 1 ride: the box."], 0.2, 430, 36),
                 CS(["1,000,000 visitors."], 1.6, 590, 46, bg=Y)]),
    scene(((250, 235, 210), (215, 185, 150)), D45, props=p_final,
          kenji_=dict(cx=250, cy=1440, s=0.6, expr="shock"),
          items=[CS(["Kenji got a job at the park."], 0.2, 430, 42),
                 CS(["He is the turnstile."], 2.0, 590, 44, bg=Y)]),
    endcard_safe([("PART 18:", Y), ("KENJI BECOMES", WH), ("A POP STAR", G)], 4.2, acc=("crown", "glasses")),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep17", scenes, tension_idx=7, fail_idx=8, twist_idx=9, dings=[(10, 1.6), (11, 1.6)], booms=[(8, 0.3)],
        check="--check" in sys.argv)
