import sys
sys.path.insert(0, "/home/claude/video")
from safe import *
from run_ep import run

D45 = 4.5
SL = lambda cx=465, cy=1150, c=(255, 255, 255, 150), inner=380: dict(cx=cx, cy=cy, color=c, inner=inner)
GARAGE = ((190, 200, 205), (120, 130, 140))
OFFICE = ((225, 235, 240), (170, 190, 200))
METAL = (170, 180, 195)
CYAN = (60, 220, 230)


def robot(d, cx, cy, s=1.0, eyes=CYAN):
    P = lambda x, y: (cx + x * s, cy + y * s)
    # vacuum base
    d.ell((*P(-150, 150), *P(150, 250)), fill=(60, 60, 70), width=7)
    d.ell((*P(-120, 160), *P(120, 230)), fill=(90, 90, 100), outline=None, width=0)
    # toaster body
    d.rect((*P(-110, -60), *P(110, 170)), fill=METAL, width=7, r=int(30 * s))
    d.rect((*P(-60, -60), *P(-20, -40)), fill=INK, width=0)
    d.rect((*P(20, -60), *P(60, -40)), fill=INK, width=0)
    # head (a bucket)
    d.poly([P(-80, -200), P(80, -200), P(95, -80), P(-95, -80)], fill=(240, 170, 50), width=7)
    for sx in (-1, 1):
        d.ell((*P(sx * 40 - 20, -160), *P(sx * 40 + 20, -120)), fill=eyes, width=5)
    d.line([P(0, -200), P(0, -260)], width=int(8 * s) + 2)
    d.ell((*P(-15, -285), *P(15, -255)), fill=R, width=5)
    # mop arms
    for sx in (-1, 1):
        d.line([P(sx * 110, 20), P(sx * 190, 100)], fill=(150, 110, 70), width=int(14 * s) + 2)


def p_hook(img):
    d = D(img)
    robot(d, 720, 1180, 1.0)
    d.rect((560, 1450, 900, 1530), fill=WH, width=6, r=10)
    d.text((730, 1490), "COST: $31", 54, R, font=ANTON)


def p_recap(img):
    d = D(img)
    d.rect((500, 900, 880, 1300), fill=(30, 20, 70), width=10, r=14)
    d.text((690, 970), "WHO WANTS TO", 40, WH, font=ANTON)
    d.text((690, 1050), "PET MOCHI?", 54, (230, 190, 90), font=ANTON)
    d.text((690, 1200), "40M viewers", 32, WH, font=ARCH)


def p_idea(img):
    d = D(img)
    d.rect((480, 860, 880, 1300), fill=(255, 252, 240), width=8, r=6)
    d.text((680, 920), "THE PLAN", 54, INK, font=ANTON)
    for i, s in enumerate(["1. build robot", "2. robot does job", "3. Kenji naps", "4. $$$"]):
        d.text((680, 1010 + i * 75), s, 34, INK if i < 3 else (20, 150, 60), font=ARCH)


def p_parts(img):
    d = D(img)
    d.rect((470, 840, 890, 1340), fill=WH, width=8, r=10)
    d.text((680, 900), "PARTS", 56, INK, font=ANTON)
    for i, (a, b) in enumerate([("legs", "a robot vacuum"), ("body", "a toaster"), ("head", "a bucket"),
                                ("brain", "4 AA batteries")]):
        d.text((560, 990 + i * 85), a, 32, INK, font=ARCH)
        d.text((770, 990 + i * 85), b, 30, (20, 110, 200), font=ANTON)


def p_code(img):
    d = D(img)
    d.rect((470, 860, 890, 1300), fill=(20, 25, 30), width=8, r=10)
    d.text((680, 910), "kenjibot.py", 36, (140, 150, 160), font=ARCH)
    for i, s in enumerate(["def main():", "    do_job()", "    pls()", "# 1 video, 2x speed"]):
        d.text((680, 1000 + i * 70), s, 34, (90, 255, 130) if i < 3 else (140, 150, 160), font=ARCH)


def p_build(img):
    d = D(img)
    robot(d, 690, 1100, 0.85)
    d.rect((540, 1380, 840, 1450), fill=Y, width=5, r=8)
    d.text((690, 1415), "KENJI-BOT 3000", 40, INK, font=ANTON)


def p_orders(img):
    d = D(img)
    d.rect((470, 860, 890, 1300), fill=WH, width=8, r=10)
    d.rect((470, 860, 890, 960), fill=(20, 110, 200), width=8, r=10)
    d.text((680, 910), "RENT-A-BOT", 52, WH, font=ANTON)
    d.text((680, 1040), "$500 / day", 50, INK, font=ANTON)
    d.text((680, 1140), "orders: 40", 40, (20, 150, 60), font=ANTON)
    d.text((680, 1230), "robots built: 1", 30, R, font=ARCH)


def p_demo(img):
    d = D(img)
    d.rect((480, 1150, 900, 1230), fill=(140, 100, 70), width=7, r=6)
    for i in range(4):
        d.rect((520 + i * 95, 1060, 590 + i * 95, 1150), fill=WH, width=5)
    robot(d, 690, 900, 0.55, eyes=R)


def p_fail(img):
    d = D(img)
    d.rect((500, 860, 890, 1300), fill=WH, width=8, r=10)
    d.rect((500, 860, 890, 950), fill=R, width=8, r=10)
    d.text((695, 905), "DAMAGE", 54, WH, font=ANTON)
    for i, s in enumerate(["CEO's papers: eaten", "CEO's toupee: eaten", "toaster: on fire"]):
        d.text((695, 1010 + i * 80), s, 30, INK, font=ARCH)
    d.text((695, 1250), "40 REFUNDS", 44, R, font=ANTON)


def p_twist(img):
    d = D(img)
    d.rect((0, 1300, 1080, 1920), fill=(170, 160, 150), width=0, outline=None)
    d.ell((300, 1240, 640, 1350), fill=(60, 60, 70), width=7)
    cat(img, 470, 1200, 0.3, "happy", acc=("glasses",))
    for k in range(3):
        d.line([(200 - k * 40, 1260 + k * 30), (290 - k * 40, 1260 + k * 30)], fill=WH, width=8)


def p_viral(img):
    d = D(img)
    d.rect((200, 860, 730, 1320), fill=WH, width=8, r=16)
    d.rect((230, 890, 700, 1180), fill=(150, 200, 240), width=5, r=10)
    d.ell((350, 1110, 580, 1170), fill=(60, 60, 70), width=6)
    cat(img, 465, 1060, 0.27, "happy", acc=("glasses",))
    d.text((465, 1240), "#ROOMBACAT", 56, R, font=ANTON)


def p_brand(img):
    d = D(img)
    d.rect((150, 880, 780, 1340), fill=(20, 25, 30), width=10, r=16)
    d.text((465, 950), "MOCHIBOT", 72, CYAN, font=ANTON)
    d.text((465, 1035), "a vacuum with a cat seat", 30, WH, font=ARCH)
    d.ell((330, 1230, 600, 1300), fill=(60, 60, 70), width=6)
    cat(img, 465, 1170, 0.22, "smug", acc=("crown",))


def p_final(img):
    d = D(img)
    d.ell((560, 1180, 880, 1280), fill=(60, 60, 70), width=7)
    d.rect((600, 1060, 840, 1200), fill=(150, 150, 160), width=7, r=30)
    d.text((720, 1130), "DUST BAG", 36, INK, font=ANTON)
    cat(img, 720, 990, 0.24, "smug", acc=("crown",))
    d.rect((520, 1340, 900, 1410), fill=WH, width=5, r=8)
    d.text((710, 1375), "ROLE: THE DUST BAG", 36, INK, font=ANTON)


scenes = [
    scene(((20, 40, 70), (20, 150, 170)), 4.0, ht=(255, 255, 255, 40), props=p_hook,
          kenji_=dict(cx=240, cy=1320, s=0.8, expr="smug"),
          items=[TS([("HE BUILT A", WH), ("ROBOT", Y), ("TO DO HIS JOB.", Y)], 124, 0.05, 400)],
          fx=dict(zoom=(1.08, 1.0), shake=(0, 0.35, 18), speed=SL(cy=1200))),
    scene(((70, 75, 90), (35, 38, 50)), D45, props=p_recap,
          front=lambda img: kenji(img, 230, 1500, 0.45, "shock"),
          items=[B("LAST TIME", 0.05), CS(["Kenji lost $1M on 2 + 2.", "Mochi got the TV show."], 0.4, 460, 38)]),
    scene(GARAGE, D45, props=p_idea, kenji_=dict(cx=250, cy=1500, s=0.5, expr="joy"),
          items=[B("DAY 1", 0.05), CS(["New plan: a robot does", "all the work. Kenji naps."], 0.4, 450, 40)]),
    scene(GARAGE, D45, props=p_parts,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 2", 0.05), CS(["Parts from mom's kitchen."], 0.3, 450, 42),
                 BS(["She won't", "notice."], 2.0, (300, 760), 42)]),
    scene(GARAGE, D45, props=p_code,
          front=lambda img: kenji(img, 230, 1520, 0.45, "intense"),
          items=[B("DAY 3", 0.05), CS(["Writes the code.", "All of it."], 0.3, 450, 42)]),
    scene(GARAGE, D45, props=p_build,
          front=lambda img: kenji(img, 230, 1520, 0.45, "joy"),
          items=[B("DAY 4", 0.05), CS(["It's alive.", "It beeps. Once."], 0.3, 450, 42),
                 BS(["Basically", "Iron Man."], 2.0, (300, 760), 40)]),
    scene(((40, 40, 50), (15, 15, 20)), 4.0, props=p_orders,
          front=lambda img: kenji(img, 230, 1520, 0.45, "smug"),
          items=[B("DAY 5", 0.05), CS(["Rents it to companies.", "40 orders. 1 robot."], 0.3, 450, 40)]),
    scene(OFFICE, D45, props=p_demo,
          front=lambda img: (kenji(img, 250, 1520, 0.45, "shout"), sweat(D(img), 360, 1270, 1.0)),
          items=[B("DEMO DAY", 0.05, xy=(260, 260), color=WH), CS(["A big office. The CEO watches.", "\"do_job()\"..."], 0.3, 450, 38)],
          fx=dict(zoom=(1.0, 1.08), speed=SL(c=(0, 0, 0, 120), inner=520))),
    scene(((70, 0, 20), (20, 0, 10)), D45, props=p_fail, kenji_=dict(cx=270, cy=1530, s=0.75, expr="shock"),
          front=lambda img: (sweat(D(img), 520, 1330, 1.3), sweat(D(img), 80, 1390, 1.0)),
          items=[CS(["It only knows one job:", "vacuum EVERYTHING."], 0.2, 430, 38),
                 XS("-$45,000", R, 130, 1.6, (465, 640), ang=4, wob=3)],
          fx=dict(zoom=(1.0, 1.05), shake=(0.2, 1.2, 22))),
    scene(((230, 220, 200), (200, 185, 165)), D45, props=p_twist,
          items=[CS(["Back home, Mochi hops on", "the vacuum part. And rides it."], 0.2, 430, 36),
                 XS("VROOM.", Y, 130, 2.0, (465, 680), ang=-4)]),
    scene(((255, 170, 30), (255, 80, 40)), D45, props=p_viral,
          items=[CS(["Mom films it. Posts it."], 0.2, 440, 40),
                 XS("140 MILLION VIEWS", WH, 86, 1.6, (465, 650), ang=-4)],
          fx=dict(zoom=(1.0, 1.06), shake=(1.6, 2.2, 14), speed=SL())),
    scene(((70, 20, 120), (20, 10, 40)), D45, ht=(255, 255, 255, 30), props=p_brand,
          items=[CS(["A tech giant buys the idea.", "From Mochi."], 0.2, 430, 38),
                 CS(["Preorders: 5,000,000."], 1.6, 620, 40, bg=Y)]),
    scene(((250, 235, 210), (215, 185, 150)), D45, props=p_final,
          kenji_=dict(cx=250, cy=1440, s=0.6, expr="shock"),
          items=[CS(["Kenji gets a job at MochiBot."], 0.2, 430, 40),
                 CS(["He's in the box. With the dust.", ], 2.0, 590, 36, bg=Y)]),
    endcard_safe([("PART 26:", Y), ("KENJI BECOMES", WH), ("A FORTUNE TELLER", G)], 4.2, acc=("glasses",)),
]

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    run("ep25", scenes, tension_idx=7, fail_idx=8, twist_idx=9, dings=[(10, 1.6), (11, 1.6)], booms=[(8, 0.3)],
        check="--check" in sys.argv)
