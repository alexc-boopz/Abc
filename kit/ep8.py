import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
BLUE = (40, 90, 200)


def podium(img, cx, cy, s=1.0, label="KENJI", col=BLUE):
    d = D(img)
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.poly([P(-170, 0), P(170, 0), P(140, 380), P(-140, 380)], fill=(120, 80, 50), width=7)
    d.rect((*P(-150, 60), *P(150, 150)), fill=col, width=5)
    d.text(P(0, 105), label, int(56 * s), WH, font=ANTON)
    d.line([P(0, 0), P(-30, -120)], width=8)
    d.ell((*P(-55, -160), *P(-5, -110)), fill=(60, 60, 70), width=5)


def poster(d, x, y, w, h, lines, bg=WH, fg=INK, size=48, ang_tape=True):
    d.rect((x, y, x + w, y + h), fill=bg, width=6)
    for i, l in enumerate(lines):
        d.text((x + w / 2, y + 60 + i * (size + 16)), l, size, fg, font=ANTON)
    if ang_tape:
        d.rect((x + w / 2 - 50, y - 18, x + w / 2 + 50, y + 18), fill=(240, 230, 180), width=3)


def bar(d, x, y, w, frac, col, label):
    d.rect((x, y, x + w, y + 70), fill=(230, 230, 235), width=5, r=10)
    d.rect((x, y, x + max(20, int(w * frac)), y + 70), fill=col, width=5, r=10)
    d.text((x - 20, y + 35), label, 40, WH, font=ANTON, anchor="rm", stroke=4)


def ballot_box(img, cx, cy, s=1.0):
    d = D(img)
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.rect((*P(-200, -200), *P(200, 200)), fill=(70, 120, 210), width=8, r=10)
    d.rect((*P(-110, -215), *P(110, -185)), fill=INK, width=0)
    d.text(P(0, 30), "VOTE", int(90 * s), WH, font=ANTON, stroke=4)


def p_hook(img):
    ballot_box(img, 640, 1330, 0.9)
    cat(img, 640, 1050, 0.55, "smug", acc=("crown", "tie"))


def p_recap(img):
    d = D(img)
    d.rect((470, 760, 880, 900), fill=(90, 70, 220), width=7, r=14)
    d.text((675, 830), "MochiGPT  $1B", 52, WH, font=ANTON)
    d.rect((470, 960, 880, 1040), fill=Y, width=5, r=12)
    d.text((675, 1000), "kenji = training data", 28, INK, font=ARCH)
    cat(img, 660, 1300, 0.5, "smug", acc=("crown", "glasses", "tie"))


def p_announce(img):
    podium(img, 600, 1180, 0.9)
    d = D(img)
    for i in range(6):
        d.line([(160 + i * 140, 1700), (160 + i * 140, 1620)], fill=(255, 255, 255), width=4)


def p_napkins(img):
    d = D(img)
    poster(d, 110, 720, 330, 330, ["VOTE", "KENJI"], size=70)
    poster(d, 500, 760, 360, 300, ["he tried"], bg=(255, 250, 230), size=52)
    d.ell((540, 1120, 860, 1180), fill=(220, 220, 225), width=4)
    d.text((700, 1150), "(napkins)", 34, INK, font=ARCH)


def p_debate(img):
    kenji(img, 230, 1190, 0.33, "intense")
    podium(img, 230, 1250, 0.65, "KENJI")
    podium(img, 700, 1250, 0.65, "GERALD", col=(190, 40, 50))
    d = D(img)
    # Mayor Gerald: big suit silhouette
    d.rect((610, 950, 790, 1180), fill=(40, 40, 55), width=6, r=40)
    d.ell((640, 820, 760, 960), fill=SKIN, width=6)
    d.rect((650, 790, 750, 830), fill=(200, 200, 205), width=5, r=12)
    d.line([(670, 905), (730, 905)], width=6)


def p_polls(img):
    d = D(img)
    d.rect((80, 700, 880, 1300), fill=(20, 25, 45), width=8, r=16)
    d.text((480, 770), "LATEST POLL", 56, Y, font=ANTON)
    bar(d, 330, 880, 480, 0.94, (190, 40, 50), "GERALD")
    bar(d, 330, 1000, 480, 0.04, BLUE, "KENJI")
    bar(d, 330, 1120, 480, 0.02, (120, 120, 130), "\"a pigeon\"")


def p_billboard(img):
    d = D(img)
    d.line([(300, 1300), (300, 1700)], fill=(90, 90, 100), width=26)
    d.line([(660, 1300), (660, 1700)], fill=(90, 90, 100), width=26)
    d.rect((90, 760, 880, 1300), fill=WH, width=10)
    d.text((485, 900), "VOTE KENJI", 110, BLUE, font=ANTON)
    d.text((485, 1080), "HE'S BROKE", 120, R, font=ANTON)
    d.text((485, 1210), "(typo. it said \"BOLD\")", 36, INK, font=ARCH)


def p_count(img):
    d = D(img)
    d.rect((90, 760, 880, 1350), fill=(15, 20, 35), width=8, r=16)
    d.text((485, 830), "ELECTION NIGHT", 52, WH, font=ANTON)
    for i, (n, v) in enumerate([("GERALD", "9%"), ("KENJI", "3 votes"), ("WRITE-IN", "?????")]):
        y = 950 + i * 120
        d.text((150, y), n, 56, WH, font=ANTON, anchor="lm")
        d.text((830, y), v, 56, Y if i == 2 else WH, font=ANTON, anchor="rm")


def p_writein(img):
    d = D(img)
    for i, (x, y, a) in enumerate([(120, 760, 0), (480, 820, 0), (200, 1110, 0), (560, 1120, 0)]):
        d.rect((x, y, x + 300, y + 220), fill=WH, width=5)
        d.text((x + 150, y + 60), "write-in:", 32, (120, 120, 130), font=ARCH)
        d.text((x + 150, y + 140), "MOCHI", 70, R, font=ANTON)


def p_mayor(img):
    d = D(img)
    d.rect((360, 1400, 880, 1500), fill=(190, 40, 50), width=6, r=12)
    d.text((620, 1450), "MAYOR MOCHI", 64, WH, font=ANTON)
    cat(img, 560, 1150, 0.62, "smug", acc=("crown", "tie"))
    d.rect((690, 760, 720, 1000), fill=(150, 150, 160), width=4)
    d.rect((720, 760, 880, 850), fill=(255, 210, 40), width=4)


def p_law(img):
    d = D(img)
    d.rect((110, 720, 860, 1260), fill=(250, 240, 210), width=8, r=10)
    d.text((485, 790), "LAW #1", 70, INK, font=ANTON)
    d.text((485, 900), "Naps: mandatory.", 46, INK, font=ARCH)
    d.text((485, 980), "Lasers: illegal.", 46, INK, font=ARCH)
    d.text((485, 1060), "Kenji: also illegal?", 46, R, font=ARCH)
    d.ell((620, 1110, 800, 1230), outline=R, width=8)
    d.text((710, 1170), "PAW", 40, R, font=ANTON)


scenes = [
    scene(((255, 120, 40), (180, 20, 60)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=270, cy=1280, s=0.8, expr="shock"),
          items=[TS([("HE LOST AN", WH), ("ELECTION", Y)], 150, 0.05, 330),
                 TS([("TO HIS CAT.", R)], 140, 0.9, 640), CS(["by 91%."], 2.2, 820, 54, wob=2)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((230, 235, 245), (170, 180, 200)), D45, props=p_recap,
          items=[B("LAST TIME", 0.05), CS(["Mochi became an AI CEO.", "Kenji became the data."], 0.4, 460, 48)]),
    scene(((120, 170, 255), (220, 235, 255)), D45, kenji_=dict(cx=600, cy=1080, s=0.5, expr="shout"), front=p_announce,
          items=[B("DAY 1", 0.05), CS(["New plan: run for mayor.", "Then make cats illegal."], 0.4, 420, 46)]),
    scene(((250, 240, 225), (225, 205, 180)), D45, props=p_napkins, kenji_=dict(cx=250, cy=1500, s=0.5, expr="smug"),
          items=[B("DAY 2", 0.05), CS(["Campaign budget: $0."], 0.4, 450, 50),
                 XS("POSTERS: NAPKINS", BLUE, 90, 1.8, (465, 610), ang=-3)]),
    scene(((40, 50, 90), (15, 20, 40)), D45, props=p_debate,
          items=[B("DAY 4", 0.05, color=WH), CS(["The debate vs Mayor Gerald."], 0.3, 420, 44),
                 BS(["My plan:", "free wifi.", "In my room."], 1.4, (300, 760), 38)]),
    scene(((235, 235, 245), (200, 205, 220)), D45, props=p_polls, kenji_=dict(cx=230, cy=1500, s=0.48, expr="shock"),
          items=[B("DAY 6", 0.05), CS(["The polls:"], 0.3, 450, 52),
                 XS("KENJI: 4%", R, 110, 1.6, (465, 600), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_billboard,
          items=[B("DAY 7", 0.05, color=WH), CS(["Last $30,000 on one billboard."], 0.3, 450, 42)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.2, 1.8, 14))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=None, kenji_=dict(cx=465, cy=1300, s=0.95, expr="shock"),
          front=lambda img: (sweat(D(img), 760, 1080, 1.4), sweat(D(img), 190, 1140, 1.0)),
          items=[CS(["Printer typo. 2 million people saw it."], 0.2, 380, 38),
                 XS("-$30,000", R, 190, 1.3, (465, 600), ang=-4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(1.3, 2.1, 22))),
    scene(((20, 0, 10), (90, 10, 60)), D45, ht=(200, 60, 255, 60), props=p_count,
          items=[B("ELECTION NIGHT", 0.05, color=WH), CS(["Kenji: 3 votes.", "(him, his mom, the pigeon)"], 0.4, 460, 44)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 110), inner=520))),
    scene(((250, 230, 200), (230, 190, 150)), D45, props=p_writein,
          items=[CS(["But 400,000 people wrote in", "one name:"], 0.2, 430, 44),
                 XS("MOCHI.", R, 150, 2.0, (465, 1410), ang=-5)]),
    scene(((120, 180, 240), (200, 230, 255)), D45, props=p_mayor,
          front=lambda img: kenji(img, 190, 1480, 0.42, "shock"),
          items=[CS(["Mochi wins. By 91%."], 0.2, 380, 50),
                 CS(["He didn't even", "know he was running."], 1.8, 580, 42, bg=Y)]),
    scene(((250, 245, 230), (210, 200, 170)), D45, props=p_law, kenji_=dict(cx=240, cy=1500, s=0.45, expr="shock"),
          items=[CS(["Mayor Mochi's first law:"], 0.2, 450, 48),
                 XS("SIGNED.", G, 100, 3.0, (680, 1380), ang=-6)]),
    endcard_safe([("PART 9:", Y), ("KENJI OPENS", WH), ("A RAMEN SHOP", G)], 4.2, acc=("crown", "tie")),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep8", scenes, tension_idx=6, fail_idx=7, twist_idx=9, dings=[(5, 1.6), (11, 3.0)], booms=[(7, 1.3)],
        check="--check" in sys.argv)
