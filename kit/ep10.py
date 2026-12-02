import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
PINK = (255, 90, 150)


def heart(d, cx, cy, r, fill=PINK):
    d.ell((cx - r, cy - r * 0.8, cx, cy + r * 0.2), fill=fill, width=5)
    d.ell((cx, cy - r * 0.8, cx + r, cy + r * 0.2), fill=fill, width=5)
    d.poly([(cx - r + 4, cy - 0.1 * r), (cx + r - 4, cy - 0.1 * r), (cx, cy + r)], fill=fill, width=5)
    d.ell((cx - r + 8, cy - r * 0.7, cx - 6, cy + r * 0.1), fill=fill, width=0, outline=None)
    d.ell((cx + 6, cy - r * 0.7, cx + r - 8, cy + r * 0.1), fill=fill, width=0, outline=None)


def rose(d, cx, cy, s=1.0):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.line([P(0, 0), P(10, 260)], fill=(40, 140, 60), width=max(4, int(12 * s)))
    d.ell((*P(40, 100), *P(110, 140)), fill=(60, 170, 80), width=4)
    d.ell((*P(-55, -60), *P(55, 40)), fill=(220, 30, 60), width=6)
    d.arc((*P(-30, -40), *P(30, 15)), 180, 360, fill=INK, width=4)


def stage(img):
    d = D(img)
    d.rect((0, 1350, 1080, 1920), fill=(120, 30, 70), width=0, outline=None)
    d.ell((60, 1330, 900, 1450), fill=(200, 60, 110), width=6)
    for (x, y, r) in [(140, 760, 60), (820, 800, 50), (180, 1100, 40), (780, 1120, 70)]:
        heart(d, x, y, r)


def hana(img, cx, cy, s=1.0, mood="smile"):
    d = D(img)
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.ell((*P(-110, -230), *P(110, 60)), fill=(120, 60, 40), width=6)
    d.poly([P(-130, 120), P(130, 120), P(170, 520), P(-170, 520)], fill=(240, 80, 120), width=6)
    d.ell((*P(-85, -170), *P(85, 30)), fill=SKIN, width=6)
    d.rect((*P(-85, -175), *P(85, -110)), fill=(120, 60, 40), width=0, outline=None)
    d.rect((*P(-40, 30), *P(40, 125)), fill=SKIN, width=5)
    d.ell((*P(-50, -80), *P(-20, -40)), fill=INK, width=0)
    d.ell((*P(20, -80), *P(50, -40)), fill=INK, width=0)
    if mood == "smile":
        d.arc((*P(-30, -30), *P(30, 10)), 20, 160, width=5)
    else:
        d.line([P(-25, -5), P(25, -5)], width=5)


def p_hook(img):
    d = D(img)
    rose(d, 700, 1100, 1.0)
    car(img, 690, 1470, 0.25)
    d.text((690, 1540), "1:64 scale", 32, WH, font=ARCH, stroke=3)


def p_recap(img):
    d = D(img)
    d.rect((480, 1050, 880, 1300), fill=(190, 200, 215), width=8, r=10)
    d.rect((520, 1080, 840, 1220), fill=(120, 150, 190), width=5, r=20)
    for i in range(4):
        d.ell((540 + i * 70, 980 - (i % 2) * 20, 640 + i * 70, 1080 - (i % 2) * 20), fill=WH, width=5)
    d.ell((520, 760, 680, 920), fill=(255, 210, 40), width=7)
    d.text((600, 840), "★", 90, INK, font=CJK)
    d.text((760, 840), "Mochi's", 44, INK, font=ANTON)


def p_show(img):
    stage(img)
    d = D(img)
    d.rect((140, 900, 820, 1040), fill=(30, 20, 40), width=8, r=20)
    d.text((480, 970), "MILLIONAIRE MATCH", 64, PINK, font=ANTON)


def p_disguise(img):
    d = D(img)
    d.rect((150, 740, 470, 1060), fill=WH, width=6, r=14)
    d.ell((240, 800, 380, 940), fill=(230, 190, 60), width=7)
    d.ell((265, 825, 355, 915), fill=WH, width=4)
    d.text((310, 1000), "\"Rolex\" $12", 34, INK, font=ARCH)
    d.rect((510, 740, 830, 1060), fill=WH, width=6, r=14)
    d.poly([(570, 820), (770, 820), (800, 960), (540, 960)], fill=(25, 25, 30), width=6)
    d.poly([(640, 820), (700, 820), (670, 900)], fill=WH, width=4)
    d.text((670, 1000), "rented tux $300", 32, INK, font=ARCH)
    car(img, 640, 1180, 0.18)


def p_meet(img):
    stage(img)
    hana(img, 680, 1050, 0.85)


def p_rose(img):
    stage(img)
    hana(img, 680, 1050, 0.85)
    d = D(img)
    rose(d, 470, 1140, 0.8)


def p_jumbo(img):
    d = D(img)
    d.rect((90, 720, 880, 1200), fill=(20, 25, 45), width=10, r=14)
    d.text((485, 800), "LIVE BANK CHECK", 60, Y, font=ANTON)
    d.text((485, 960), "loading...", 70, WH, font=ANTON)
    d.rect((200, 1060, 770, 1110), fill=(60, 70, 90), width=4, r=10)
    d.rect((200, 1060, 690, 1110), fill=G, width=4, r=10)


def p_reveal(img):
    d = D(img)
    d.rect((90, 720, 880, 1080), fill=(20, 25, 45), width=10, r=14)
    d.text((485, 790), "BALANCE", 56, WH, font=ANTON)
    d.text((485, 950), "$3.12", 170, R, font=ANTON, stroke=6)


def p_walkon(img):
    stage(img)
    cat(img, 560, 1230, 0.6, "smug", acc=("crown", "tie"))
    d = D(img)
    d.rect((380, 1440, 760, 1520), fill=(190, 40, 50), width=5, r=12)
    d.text((570, 1480), "SURPRISE GUEST", 44, WH, font=ANTON)


def p_ratings(img):
    d = D(img)
    pts = [(120, 1400), (260, 1380), (400, 1390), (540, 1300), (680, 1000), (820, 760)]
    d.line(pts, fill=G, width=18)
    d.line([(100, 1450), (880, 1450)], fill=WH, width=6)
    d.line([(100, 1450), (100, 720)], fill=WH, width=6)


def p_bachelorcat(img):
    stage(img)
    d = D(img)
    d.rect((110, 720, 860, 840), fill=(30, 20, 40), width=8, r=20)
    d.text((485, 780), "THE BACHELOR: MOCHI", 62, PINK, font=ANTON)
    cat(img, 360, 1180, 0.4, "happy")
    cat(img, 560, 1200, 0.4, "stare")
    cat(img, 760, 1160, 0.45, "smug", acc=("crown",))


scenes = [
    scene(((255, 90, 150), (120, 20, 80)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=260, cy=1300, s=0.8, expr="smug"),
          items=[TS([("HE FAKED BEING", WH), ("A MILLIONAIRE", Y), ("ON LIVE TV.", Y)], 130, 0.05, 380),
                 CS(["his Lambo was 3 inches long."], 1.4, 760, 42, wob=2)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((230, 235, 245), (170, 180, 200)), D45, props=p_recap,
          front=lambda img: kenji(img, 250, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Mochi's nap got a star.", "Kenji got the dishes."], 0.4, 460, 46)]),
    scene(((60, 20, 60), (160, 40, 110)), D45, props=p_show, kenji_=dict(cx=470, cy=1480, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: find a rich", "girlfriend on a dating show."], 0.4, 450, 42)]),
    scene(((250, 240, 225), (225, 205, 180)), D45, props=p_disguise,
          front=lambda img: kenji(img, 230, 1500, 0.45, "smug"),
          items=[B("DAY 2", 0.05), CS(["The disguise:"], 0.3, 450, 50),
                 XS("+ THE LAMBO", Y, 80, 2.4, (640, 1320), ang=-4)]),
    scene(((60, 20, 60), (160, 40, 110)), D45, props=p_meet,
          front=lambda img: kenji(img, 250, 1480, 0.48, "intense"),
          items=[B("DAY 3", 0.05), CS(["Hana asks: \"What do you do?\""], 0.3, 440, 42),
                 BS(["Ramen. AI.", "Politics."], 1.6, (300, 760), 40)]),
    scene(((255, 170, 200), (255, 110, 160)), D45, props=p_rose,
          front=lambda img: kenji(img, 250, 1480, 0.48, "joy"),
          items=[B("DAY 4", 0.05, color=WH), CS(["Rose ceremony. Last rose goes to..."], 0.3, 440, 38),
                 XS("KENJI!", G, 130, 2.0, (465, 640), ang=-5)]),
    scene(((40, 30, 30), (15, 10, 10)), D45, props=p_jumbo,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "shock"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("FINALE", 0.05, color=WH), CS(["Host: \"Let's check your", "bank account. LIVE.\""], 0.4, 450, 42)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_reveal, kenji_=dict(cx=465, cy=1530, s=0.8, expr="shock"),
          front=lambda img: (sweat(D(img), 720, 1350, 1.3), sweat(D(img), 210, 1390, 1.0)),
          items=[CS(["40 million people watching."], 0.2, 420, 44),
                 XS("BROKE", R, 110, 1.6, (465, 1170), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(1.6, 2.4, 22))),
    scene(((60, 20, 60), (160, 40, 110)), D45, props=p_walkon,
          front=lambda img: hana(img, 820, 1250, 0.55),
          items=[CS(["Then Mayor Mochi", "walks on stage."], 0.2, 440, 48),
                 XS("THE CROWD SCREAMS", Y, 80, 2.2, (465, 660), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_ratings,
          items=[CS(["Hana: \"Is that your cat?\"", "...She picks Mochi."], 0.2, 440, 42),
                 XS("RATINGS x10", WH, 120, 2.0, (465, 640), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(2.0, 2.6, 14), speed=SL())),
    scene(((60, 20, 60), (160, 40, 110)), D45, ht=(255, 120, 200, 50), props=p_bachelorcat,
          items=[CS(["The network gives Mochi", "his own season."], 0.2, 460, 46),
                 CS(["25 cats. 1 crown."], 2.2, 1460, 42, bg=Y)]),
    scene(((120, 180, 240), (200, 230, 255)), None or D45,
          props=lambda img: rose(D(img), 650, 1150, 1.0),
          kenji_=dict(cx=330, cy=1420, s=0.6, expr="shock"),
          items=[CS(["Kenji's new job:", "carrying the roses."], 0.2, 420, 46),
                 CS(["Pay: $0. Plus 1 free rose."], 2.0, 640, 40, bg=Y)]),
    endcard_safe([("PART 11:", Y), ("KENJI BUYS", WH), ("A ROCKET", G)], 4.2, acc=("crown", "glasses")),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep10", scenes, tension_idx=6, fail_idx=7, twist_idx=8, dings=[(5, 2.0), (9, 2.0)], booms=[(7, 0.3)],
        check="--check" in sys.argv)
