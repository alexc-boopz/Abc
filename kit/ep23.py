import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
ATTIC = ((205, 180, 150), (140, 110, 85))
NIGHT = ((30, 40, 80), (10, 12, 30))
CAPE = (200, 30, 50)
BLUE = (40, 110, 220)


def cape(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.poly([P(-110, -150), P(110, -150), P(170, 170), P(60, 130), P(0, 180), P(-60, 130), P(-170, 170)],
           fill=CAPE, width=7)
    d.line([P(-110, -150), P(110, -150)], width=12)


def goggles(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.line([P(-150, 0), P(150, 0)], fill=(40, 40, 50), width=int(16 * s))
    for sx in (-1, 1):
        d.ell((*P(sx * 60 - 50, -40), *P(sx * 60 + 50, 40)), fill=(120, 210, 240), width=7)


def tree(d, x, y):
    d.rect((x - 35, y, x + 35, y + 420), fill=(120, 80, 50), width=7)
    d.line([(x, y + 120), (x + 190, y - 20)], fill=(120, 80, 50), width=34)
    d.line([(x, y + 120), (x + 190, y - 20)], fill=INK, width=4)
    for cx, cy, r in [(x - 100, y - 40, 150), (x + 90, y - 120, 160), (x + 200, y + 10, 130)]:
        d.ell((cx - r, cy - r, cx + r, cy + r), fill=(60, 150, 70), width=7)


def p_hook(img):
    d = D(img)
    cape(d, 740, 1200, 1.1)
    d.rect((600, 1440, 920, 1520), fill=WH, width=6, r=10)
    d.text((760, 1480), "POWERS: 0", 54, R, font=ANTON)


def p_recap(img):
    d = D(img)
    d.rect((500, 900, 880, 1300), fill=(20, 20, 25), width=10, r=14)
    d.text((690, 990), "MOCHI:", 70, (230, 190, 90), font=ANTON)
    d.text((690, 1080), "THE MOVIE", 60, WH, font=ANTON)
    d.text((690, 1200), "best actor (napping)", 28, WH, font=ARCH)


def p_name(img):
    d = D(img)
    d.ell((470, 860, 900, 1290), fill=BLUE, width=10)
    d.ell((520, 910, 850, 1240), fill=Y, width=6)
    d.text((685, 1030), "CAPTAIN", 60, INK, font=ANTON)
    d.text((685, 1120), "KENJI", 80, CAPE, font=ANTON)


def p_costume(img):
    d = D(img)
    d.rect((470, 840, 890, 1340), fill=WH, width=8, r=10)
    d.text((680, 900), "THE SUIT", 54, INK, font=ANTON)
    for i, (a, b) in enumerate([("cape", "a bedsheet"), ("mask", "swim goggles"), ("boots", "rain boots"),
                                ("total", "$11")]):
        d.text((580, 990 + i * 85), a, 34, INK, font=ARCH)
        d.text((785, 990 + i * 85), b, 30, R if i == 3 else BLUE, font=ANTON)


def p_power(img):
    d = D(img)
    d.rect((470, 860, 890, 1300), fill=(20, 20, 30), width=8, r=10)
    d.text((680, 920), "SUPERPOWER", 52, Y, font=ANTON)
    d.text((680, 1040), "being", 44, WH, font=ARCH)
    d.text((680, 1130), "VERY", 70, CAPE, font=ANTON)
    d.text((680, 1220), "confident", 44, WH, font=ARCH)


def p_sidekick(img):
    d = D(img)
    # pigeon
    d.ell((560, 1060, 820, 1260), fill=(150, 155, 170), width=7)
    d.ell((520, 960, 660, 1100), fill=(150, 155, 170), width=7)
    d.ell((560, 1000, 590, 1030), fill=INK, width=0)
    d.poly([(520, 1030), (470, 1045), (522, 1060)], fill=(240, 170, 60), width=5)
    d.ell((540, 990, 640, 1040), fill=(20, 20, 30), width=4)
    cape(d, 730, 1170, 0.45)
    d.rect((500, 1300, 860, 1370), fill=Y, width=5, r=8)
    d.text((680, 1335), "PIGEON BOY", 44, INK, font=ANTON)


def p_hotline(img):
    d = D(img)
    d.rect((500, 860, 860, 1330), fill=(230, 40, 60), width=8, r=30)
    d.rect((540, 900, 820, 1060), fill=(150, 220, 160), width=5, r=8)
    d.text((680, 945), "HERO LINE", 34, INK, font=ANTON)
    d.text((680, 1010), "1 CALL", 46, INK, font=ANTON)
    for r in range(3):
        for c in range(3):
            d.rect((560 + c * 85, 1090 + r * 75, 630 + c * 85, 1150 + r * 75), fill=WH, width=4, r=8)


def p_tree(img):
    d = D(img)
    tree(d, 600, 900)
    d.text((790, 860), "?", 90, WH, font=ANTON)


def p_fail(img):
    d = D(img)
    tree(d, 650, 860)
    cape(d, 820, 940, 0.4)
    d.rect((540, 1300, 920, 1380), fill=CAPE, width=7, r=10)
    d.text((730, 1340), "FIRE DEPT. INVOICE", 36, WH, font=ANTON)


def p_twist(img):
    d = D(img)
    d.rect((0, 1300, 1080, 1920), fill=(110, 110, 120), width=0, outline=None)
    tree(d, 200, 820)
    cat(img, 560, 1200, 0.3, "stare")
    # thief with a purse, flattened
    d.rect((470, 1300, 830, 1380), fill=(40, 40, 50), width=7, r=30)
    d.rect((780, 1260, 860, 1330), fill=(230, 80, 160), width=6, r=10)
    d.text((650, 1430), "purse thief (flat)", 34, WH, font=ARCH)


def p_viral(img):
    d = D(img)
    d.rect((200, 860, 730, 1320), fill=WH, width=8, r=16)
    d.rect((230, 890, 700, 1180), fill=(150, 200, 240), width=5, r=10)
    cape(D(img), 465, 1115, 0.35)
    cat(img, 465, 1080, 0.32, "smug")
    d.text((465, 1240), "#SUPERMOCHI", 56, R, font=ANTON)


def p_comic(img):
    d = D(img)
    d.rect((200, 860, 730, 1360), fill=Y, width=10, r=8)
    d.rect((200, 860, 730, 960), fill=CAPE, width=10, r=8)
    d.text((465, 910), "CAPTAIN WHISKERS", 50, WH, font=ANTON)
    cape(d, 465, 1180, 0.6)
    cat(img, 465, 1180, 0.33, "smug", acc=("crown",))
    d.text((465, 1320), "ISSUE #1  .  SOLD OUT", 28, INK, font=ARCH)


def p_final(img):
    d = D(img)
    d.rect((0, 1500, 1080, 1920), fill=(70, 70, 85), width=0, outline=None)
    # beam
    d.poly([(560, 1180), (700, 1180), (930, 760), (600, 760)], fill=(255, 240, 150), outline=None, width=0)
    d.ell((650, 690, 900, 900), fill=INK, outline=None, width=0)
    d.text((775, 795), "K", 110, (255, 240, 150), font=ANTON)
    d.rect((520, 1380, 870, 1450), fill=WH, width=5, r=8)
    d.text((695, 1415), "ROLE: THE SIGNAL", 38, INK, font=ANTON)


def flashlight(img):
    d = D(img)
    kenji(img, 330, 1440, 0.55, "shock")
    d.rect((540, 1150, 720, 1210), fill=(60, 60, 70), width=6, r=10)


scenes = [
    scene(((20, 30, 80), (150, 20, 40)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=240, cy=1320, s=0.8, expr="intense"),
          items=[TS([("HE BECAME A", WH), ("SUPERHERO", Y), ("WITH NO POWERS.", Y)], 118, 0.05, 400)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((70, 75, 90), (35, 38, 50)), D45, props=p_recap,
          front=lambda img: kenji(img, 230, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Kenji's movie got 0%.", "Mochi won best actor."], 0.4, 460, 38)]),
    scene(ATTIC, D45, props=p_name, kenji_=dict(cx=250, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: save the city.", "Then charge the city."], 0.4, 450, 40)]),
    scene(ATTIC, D45, props=p_costume,
          front=lambda img: (kenji(img, 230, 1520, 0.45, "smug"), goggles(D(img), 230, 1335, 0.42)),
          items=[B("DAY 2", 0.05), CS(["The suit is ready."], 0.3, 450, 42),
                 BS(["Aerodynamic."], 2.0, (300, 760), 44)]),
    scene(ATTIC, D45, props=p_power,
          front=lambda img: kenji(img, 230, 1520, 0.45, "intense"),
          items=[B("DAY 3", 0.05), CS(["Tests his powers", "in mom's attic."], 0.3, 450, 42)]),
    scene(ATTIC, D45, props=p_sidekick,
          front=lambda img: kenji(img, 230, 1520, 0.45, "joy"),
          items=[B("DAY 4", 0.05), CS(["Recruits a sidekick.", "Paid in breadcrumbs."], 0.3, 450, 40)]),
    scene(((40, 40, 50), (15, 15, 20)), 4.0, props=p_hotline,
          front=lambda img: kenji(img, 230, 1520, 0.45, "shock"),
          items=[B("DAY 5", 0.05), CS(["The hero line rings!", "It's mom: \"take out the trash.\""], 0.3, 450, 36)]),
    scene(NIGHT, D45, props=p_tree,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "shout"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("EMERGENCY", 0.05, xy=(260, 260), color=WH), CS(["Real call: a cat stuck in a tree.", "He climbs..."], 0.3, 450, 38)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, kenji_=dict(cx=270, cy=1530, s=0.75, expr="shock"),
          front=lambda img: (sweat(D(img), 520, 1330, 1.3), sweat(D(img), 80, 1390, 1.0)),
          items=[CS(["Cape snags. Fire trucks come.", "To rescue KENJI."], 0.2, 430, 38),
                 XS("-$18,000", R, 130, 1.6, (465, 640), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(((150, 190, 230), (230, 210, 180)), D45, props=p_twist,
          items=[CS(["The \"stuck\" cat was Mochi. Napping.", "He hops down... onto a purse thief."], 0.2, 430, 34),
                 XS("CAUGHT.", Y, 130, 2.0, (465, 680), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_viral,
          items=[CS(["A news camera got all of it."], 0.2, 440, 40),
                 XS("110 MILLION VIEWS", WH, 86, 1.6, (465, 650), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.6, 2.2, 14), speed=SL())),
    scene(((70, 20, 120), (20, 10, 40)), D45, ht=(255, 255, 255, 30), props=p_comic,
          items=[CS(["A comic company signs a hero.", "Not Kenji."], 0.2, 430, 38),
                 CS(["Key to the city: Mochi."], 1.6, 620, 40, bg=Y)]),
    scene(NIGHT, D45, props=p_final, front=flashlight,
          items=[CS(["Kenji finally joins the team."], 0.2, 430, 40),
                 CS(["He holds the flashlight. All night.", ], 2.0, 590, 38, bg=Y)]),
    endcard_safe([("PART 24:", Y), ("KENJI GOES ON", WH), ("A GAME SHOW", G)], 4.2, acc=("crown",)),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep23", scenes, tension_idx=7, fail_idx=8, twist_idx=9, dings=[(10, 1.6), (11, 1.6)], booms=[(8, 0.3)],
        check="--check" in sys.argv)
