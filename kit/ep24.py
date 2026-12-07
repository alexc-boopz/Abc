import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
ROOM = ((200, 215, 235), (140, 160, 190))
STAGE = ((40, 20, 90), (10, 5, 35))
GOLD = (230, 190, 90)
PURP = (110, 50, 200)


def podium(d, cx, cy, s=1.0, label="KENJI"):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.poly([P(-150, -60), P(150, -60), P(120, 260), P(-120, 260)], fill=PURP, width=7)
    d.rect((*P(-150, -100), *P(150, -40)), fill=GOLD, width=7, r=8)
    d.text(P(0, 80), label, int(54 * s), WH, font=ANTON)
    d.ell((*P(-40, -150), *P(40, -90)), fill=R, width=6)


def money_tree(d, x0, y0, hi):
    amts = ["$1,000,000", "$500,000", "$250,000", "$125,000", "$64,000", "$32,000"]
    for i, a in enumerate(amts):
        y = y0 + i * 70
        on = i == hi
        d.rect((x0, y, x0 + 330, y + 58), fill=GOLD if on else (30, 20, 70), width=4, r=10)
        d.text((x0 + 165, y + 29), a, 36, INK if on else WH, font=ANTON)


def p_hook(img):
    d = D(img)
    money_tree(d, 560, 880, 0)
    d.line([(560, 900), (890, 940)], fill=R, width=14)
    d.line([(560, 940), (890, 900)], fill=R, width=14)


def p_recap(img):
    d = D(img)
    d.rect((500, 900, 880, 1300), fill=Y, width=10, r=8)
    d.rect((500, 900, 880, 990), fill=(200, 30, 50), width=10, r=8)
    d.text((690, 945), "CAPTAIN", 46, WH, font=ANTON)
    d.text((690, 1060), "WHISKERS", 54, INK, font=ANTON)
    cat(img, 690, 1220, 0.2, "smug", acc=("crown",))


def p_essay(img):
    d = D(img)
    for k in range(3):
        d.rect((520 + k * 18, 860 + k * 18, 880 + k * 18, 1300 + k * 18), fill=(255, 252, 240), width=6, r=4)
    d.text((718, 920), "WHY ME (40 pages)", 34, INK, font=ANTON)
    for i in range(5):
        d.text((718, 1000 + i * 60), "money money", 30, (120, 120, 130), font=ARCH)


def p_study(img):
    d = D(img)
    d.rect((560, 840, 820, 1340), fill=(30, 30, 40), width=8, r=30)
    d.rect((580, 880, 800, 1290), fill=(90, 160, 240), width=4, r=10)
    d.text((690, 940), "TRIVIA", 46, WH, font=ANTON)
    d.text((690, 1060), "LEVEL", 40, WH, font=ANTON)
    d.text((690, 1160), "2", 110, Y, font=ANTON)


def p_buzzer(img):
    d = D(img)
    d.rect((560, 900, 820, 1200), fill=WH, width=8, r=12)
    d.ell((620, 960, 760, 1100), fill=(200, 200, 210), width=7)
    d.ell((650, 990, 730, 1070), fill=Y, width=5)
    d.text((690, 1150), "DING DONG", 36, INK, font=ANTON)
    d.rect((480, 1240, 910, 1310), fill=R, width=5, r=8)
    d.text((695, 1275), "NEIGHBORS: 14 complaints", 26, WH, font=ARCH)


def p_lifelines(img):
    d = D(img)
    d.rect((470, 860, 890, 1300), fill=(30, 20, 70), width=8, r=10)
    d.text((680, 920), "LIFELINES", 54, GOLD, font=ANTON)
    for i, (a, b) in enumerate([("phone a friend", "no friends"), ("backup 1", "mom"), ("backup 2", "the pigeon")]):
        d.text((585, 1010 + i * 85), a, 28, WH, font=ARCH)
        d.text((800, 1010 + i * 85), b, 32, Y if i else R, font=ANTON)


def p_show(img):
    d = D(img)
    for x in range(480, 900, 60):
        d.ell((x, 820, x + 22, 842), fill=Y, width=0)
    money_tree(d, 560, 870, 4)
    d.text((725, 1330), "ANSWERS SO FAR: A, A, A, A...", 24, WH, font=ARCH)


def p_question(img):
    d = D(img)
    d.rect((120, 880, 820, 1000), fill=(30, 20, 70), width=7, r=50)
    d.text((470, 940), "WHAT IS 2 + 2 ?", 60, WH, font=ANTON)
    for i, (k, v) in enumerate([("A", "3"), ("B", "4"), ("C", "22"), ("D", "fish")]):
        x = 140 + (i % 2) * 360
        y = 1040 + (i // 2) * 100
        d.rect((x, y, x + 320, y + 80), fill=(30, 20, 70), width=6, r=40)
        d.text((x + 160, y + 40), f"{k}: {v}", 40, Y if k == "D" else WH, font=ANTON)


def p_fail(img):
    d = D(img)
    d.rect((520, 860, 900, 1300), fill=WH, width=8, r=10)
    d.rect((520, 860, 900, 950), fill=R, width=8, r=10)
    d.text((710, 905), "FINAL ANSWER", 46, WH, font=ANTON)
    for i, s in enumerate(["\"it's a trick.\"", "D: fish", "winnings: $0"]):
        d.text((710, 1010 + i * 80), s, 32, INK, font=ARCH)
    d.text((710, 1250), "+ BROKE THE CHAIR", 36, R, font=ANTON)


def p_twist(img):
    d = D(img)
    d.rect((180, 840, 760, 1320), fill=(30, 20, 70), width=8, r=16)
    d.text((470, 890), "PHONE A FRIEND", 44, GOLD, font=ANTON)
    d.rect((470, 1160, 720, 1290), fill=(60, 60, 70), width=6, r=10)
    for c in range(3):
        d.rect((490 + c * 75, 1180, 545 + c * 75, 1230), fill=Y if c == 0 else WH, width=4, r=6)
    d.text((517, 1205), "4", 34, INK, font=ANTON)
    cat(img, 330, 1210, 0.26, "stare")


def p_viral(img):
    d = D(img)
    d.rect((200, 860, 730, 1320), fill=WH, width=8, r=16)
    d.rect((230, 890, 700, 1180), fill=(150, 200, 240), width=5, r=10)
    cat(img, 465, 1080, 0.32, "smug", acc=("glasses",))
    d.text((465, 1240), "#ITWAS4", 60, R, font=ANTON)


def p_newshow(img):
    d = D(img)
    d.rect((150, 880, 780, 1340), fill=(30, 20, 70), width=10, r=16)
    d.text((465, 950), "WHO WANTS TO", 54, WH, font=ANTON)
    d.text((465, 1030), "PET MOCHI?", 70, GOLD, font=ANTON)
    cat(img, 465, 1250, 0.27, "smug", acc=("crown",))


def p_final(img):
    d = D(img)
    d.ell((600, 1100, 820, 1180), fill=(120, 120, 130), width=7)
    d.ell((620, 1030, 800, 1140), fill=R, width=7)
    cat(img, 710, 960, 0.26, "smug", acc=("crown",))
    d.rect((520, 1330, 880, 1400), fill=WH, width=5, r=8)
    d.text((700, 1365), "ROLE: THE BUZZER", 38, INK, font=ANTON)


scenes = [
    scene(((40, 20, 90), (200, 40, 60)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=240, cy=1320, s=0.8, expr="shock"),
          items=[TS([("HE LOST", WH), ("$1,000,000", Y), ("ON 2 + 2.", Y)], 130, 0.05, 400)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((70, 75, 90), (35, 38, 50)), D45, props=p_recap,
          front=lambda img: kenji(img, 230, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Kenji tried to be a hero.", "Mochi got the comic book."], 0.4, 460, 38)]),
    scene(ROOM, D45, props=p_essay, kenji_=dict(cx=250, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: a TV game show.", "Prize: $1,000,000."], 0.4, 450, 40)]),
    scene(ROOM, D45, props=p_study,
          front=lambda img: kenji(img, 230, 1520, 0.45, "intense"),
          items=[B("DAY 2", 0.05), CS(["Studies for 7 days.", "On one trivia app."], 0.3, 450, 42),
                 BS(["Basically", "a professor."], 2.0, (300, 760), 40)]),
    scene(ROOM, D45, props=p_buzzer,
          front=lambda img: kenji(img, 230, 1520, 0.45, "shout"),
          items=[B("DAY 3", 0.05), CS(["Practices his buzzer", "on every doorbell."], 0.3, 450, 42)]),
    scene(ROOM, D45, props=p_lifelines,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 4", 0.05), CS(["Plans his lifelines."], 0.3, 450, 42),
                 BS(["Strong", "network."], 2.0, (300, 760), 42)]),
    scene(STAGE, 4.0, props=p_show,
          front=lambda img: kenji(img, 230, 1520, 0.45, "joy"),
          items=[B("SHOW DAY", 0.05, xy=(260, 260)), CS(["He guesses A on everything.", "14 in a row. Correct."], 0.3, 450, 38)]),
    scene(((20, 10, 50), (5, 0, 15)), D45, props=p_question,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "shock"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("$1,000,000", 0.05, xy=(260, 260), color=GOLD), CS(["The last question.", "He starts overthinking..."], 0.3, 450, 40)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, kenji_=dict(cx=270, cy=1530, s=0.75, expr="shock"),
          front=lambda img: (sweat(D(img), 520, 1330, 1.3), sweat(D(img), 80, 1390, 1.0)),
          items=[CS(["Wrong. He falls off the chair.", "The chair breaks."], 0.2, 430, 38),
                 XS("-$8,000", R, 130, 1.6, (465, 640), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(((60, 40, 110), (25, 15, 50)), D45, props=p_twist,
          items=[CS(["But the phone-a-friend line was live.", "Mochi stepped on the keypad."], 0.2, 430, 34),
                 XS("IT SAID \"4\".", Y, 120, 2.0, (465, 680), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_viral,
          items=[CS(["The clip: \"cat smarter than man\"."], 0.2, 440, 38),
                 XS("130 MILLION VIEWS", WH, 86, 1.6, (465, 650), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.6, 2.2, 14), speed=SL())),
    scene(((70, 20, 120), (20, 10, 40)), D45, ht=(255, 255, 255, 30), props=p_newshow,
          items=[CS(["The network gets a new star.", "Not Kenji."], 0.2, 430, 38),
                 CS(["Season 1: 40M viewers."], 1.6, 620, 40, bg=Y)]),
    scene(STAGE, D45, props=p_final,
          kenji_=dict(cx=250, cy=1440, s=0.6, expr="shock"),
          items=[CS(["Kenji gets his TV job back."], 0.2, 430, 40),
                 CS(["Mochi slaps him to answer.", ], 2.0, 590, 38, bg=Y)]),
    endcard_safe([("PART 25:", Y), ("KENJI BUILDS", WH), ("A ROBOT", G)], 4.2, acc=("glasses",)),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep24", scenes, tension_idx=7, fail_idx=8, twist_idx=9, dings=[(10, 1.6), (11, 1.6)], booms=[(8, 0.3)],
        check="--check" in sys.argv)
