import sys, wave
import numpy as np
sys.path.insert(0, "/home/claude/video")
from safe import *
import run_ep
from run_ep import run
from ep33 import pigeon, window
from ep10 import hana

# Part 35: Mom tells all. FORMAT: Interview / documentary (mockumentary).
# Pays off Part 34's tease ("Mom has receipts"). Kenji pays $40 for a documentary about his
# "legacy"; mom, Gerald, the pigeon and Hana tell the truth. Ending: callback to Part 30's
# "FREE KITTEN (bites)" box: mom's proudest moment is "the day he moves out", Kenji ends up
# on the curb in a FREE (bites) box, and Mochi climbs in with him. Nobody really wins.
HAND = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"
MONO = "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf"
PURPLE = (175, 95, 190)
PURPLE_SH = (140, 70, 155)
HAIRG = (215, 215, 225)
NAVY = (45, 55, 95)
# muted "documentary grade" palettes, one per set
DOC_WARM = ((205, 175, 140), (110, 80, 60))
DOC_SAGE = ((170, 185, 160), (60, 75, 65))
DOC_BLUE = ((150, 170, 195), (45, 55, 80))
DOC_ROSE = ((215, 165, 165), (110, 60, 75))
DOC_PARK = ((185, 210, 170), (70, 110, 90))
DOC_CAFE = ((230, 200, 170), (140, 95, 80))
DOC_NIGHT = ((70, 75, 110), (20, 20, 40))
STREET = ((150, 165, 190), (80, 85, 100))


# ---------------------------------------------------------------- doc chrome
def lower_third(name, title, t=0.35, y=1440, accent=(255, 200, 60)):
    fn = ImageFont.truetype(ANTON, 64)
    ft = ImageFont.truetype(ARCH, 30)
    w = int(max(fn.getlength(name), ft.getlength(title))) + 90
    w = min(w, 760)
    h = 150
    im = Image.new("RGBA", (w + 10, h + 10), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rectangle([8, 10, w + 8, h + 8], fill=(0, 0, 0, 120))
    dr.rectangle([0, 0, w, 88], fill=(250, 250, 248))
    dr.rectangle([0, 88, w, h], fill=(25, 22, 30))
    dr.rectangle([0, 0, 16, h], fill=accent)
    dr.text((40, 44), name, font=fn, fill=INK, anchor="lm")
    dr.text((40, 119), title, font=ft, fill=accent, anchor="lm")
    return dict(img=im, t=t, xy=(70 + w / 2, y), pop=False)


def subtitle(text, t, y=1290, x=SX, size=44, col=(255, 240, 120)):
    tb = text_block([(text, col)], size, font=ARCH, stroke=6, shadow=True, maxw=760)
    return dict(img=tb, t=t, xy=(x, y), pop=False)


def chrome(d, tc="00:00:12:04", rec=True):
    # REC dot + timecode, top-left; thin corner brackets like a camera viewfinder
    if rec:
        d.ell((60, 85, 100, 125), fill=(235, 40, 40), width=0)
        d.text((112, 105), "REC", 40, WH, font=ANTON, anchor="lm", stroke=3)
    d.text((215, 105), tc, 34, WH, font=MONO, anchor="lm", stroke=3)
    for (x, y, sx, sy) in ((40, 60, 1, 1), (1040, 60, -1, 1), (40, 1860, 1, -1), (1040, 1860, -1, -1)):
        d.line([(x, y + sy * 70), (x, y), (x + sx * 70, y)], fill=WH, width=6)


def wall(d, col, y=1250):
    d.rect((0, y, 1080, 1920), fill=col, width=0, outline=None)
    d.line([(0, y), (1080, y)], fill=tuple(max(0, c - 40) for c in col), width=8)


def couch(d, y=1250, col=(120, 140, 110)):
    d.rect((60, y - 230, 1020, y + 60), fill=col, width=7, r=40)
    d.rect((30, y - 120, 160, y + 200), fill=col, width=7, r=30)
    d.rect((920, y - 120, 1050, y + 200), fill=col, width=7, r=30)
    d.rect((140, y + 20, 940, y + 230), fill=tuple(max(0, c - 20) for c in col), width=7, r=26)


def lamp(d, x, y):
    d.line([(x, y), (x, y + 560)], fill=(60, 50, 40), width=10)
    d.poly([(x - 90, y + 60), (x + 90, y + 60), (x + 60, y - 60), (x - 60, y - 60)], fill=(255, 235, 180), width=6)
    d.ell((x - 70, y + 540, x + 70, y + 590), fill=(60, 50, 40), width=5)


def frame(d, x0, y0, x1, y1, inner=(150, 200, 230)):
    d.rect((x0, y0, x1, y1), fill=(220, 180, 90), width=7, r=6)
    d.rect((x0 + 22, y0 + 22, x1 - 22, y1 - 22), fill=inner, width=5)


def plant(d, x, y, s=1.0):
    for a in (-0.9, -0.4, 0.0, 0.4, 0.9):
        d.line([(x, y), (x + math.sin(a) * 170 * s, y - math.cos(a) * 220 * s)], fill=(70, 150, 80), width=int(26 * s))
    d.poly([(x - 80 * s, y), (x + 80 * s, y), (x + 60 * s, y + 150 * s), (x - 60 * s, y + 150 * s)],
           fill=(200, 110, 70), width=6)


# ---------------------------------------------------------------- characters
def mom(img, cx, cy, s=1.0, mood="smile"):
    d = D(img)
    P = lambda x, y: (cx + x * s, cy + y * s)
    lw = max(4, int(7 * s))
    # cardigan body
    d.poly([P(-300, 300), P(-120, 200), P(120, 200), P(300, 300), P(360, 900), P(-360, 900)], fill=PURPLE, width=lw)
    d.poly([P(-110, 205), P(0, 330), P(110, 205)], fill=WH, width=lw)          # blouse collar
    d.line([P(0, 330), P(0, 880)], fill=PURPLE_SH, width=lw)
    for k in range(4):
        d.ell((*P(-14, 400 + k * 110), *P(14, 428 + k * 110)), fill=(250, 230, 140), width=3)
    for k in range(9):                                                         # pearls
        a = math.pi * (0.15 + 0.7 * k / 8)
        x, y = 105 * math.cos(a), 215 + 95 * math.sin(a)
        d.ell((*P(x - 14, y - 14), *P(x + 14, y + 14)), fill=(250, 248, 240), width=3)
    # neck and head
    d.rect((*P(-50, 120), *P(50, 230)), fill=SKIN, width=lw)
    d.ell((*P(-90, -300), *P(90, -150)), fill=HAIRG, width=lw)                 # bun
    d.ell((*P(-170, -220), *P(170, 150)), fill=HAIRG, width=lw)                # hair back
    d.ell((*P(-140, -170), *P(140, 140)), fill=SKIN, width=lw)                 # face
    d.poly([P(-150, -60), P(-130, -190), P(0, -220), P(130, -190), P(150, -60), P(60, -140), P(-60, -150)],
           fill=HAIRG, width=lw)
    ey = -20
    # round glasses
    for sx in (-1, 1):
        d.ell((*P(sx * 60 - 48, ey - 45), *P(sx * 60 + 48, ey + 45)), fill=(235, 245, 255), width=lw)
        if mood == "flat":
            d.line([P(sx * 60 - 24, ey + 4), P(sx * 60 + 24, ey + 4)], width=lw + 2)
        elif mood == "sly":
            d.arc((*P(sx * 60 - 22, ey - 10), *P(sx * 60 + 22, ey + 22)), 200, 340, width=lw + 2)
        else:
            d.ell((*P(sx * 60 - 13, ey - 16), *P(sx * 60 + 13, ey + 16)), fill=INK, width=0, outline=None)
    d.line([P(-12, ey - 5), P(12, ey - 5)], width=lw - 2)
    # cheeks
    for sx in (-1, 1):
        d.ell((*P(sx * 95 - 24, 50), *P(sx * 95 + 24, 80)), fill=(255, 170, 170), width=0, outline=None)
    if mood in ("smile", "sly"):
        d.arc((*P(-45, 40), *P(45, 100)), 20, 160, width=lw)
    else:
        d.line([P(-35, 85), P(35, 85)], width=lw)


def shoebox(d, cx, cy, s=1.0, lid=False):
    P = lambda x, y: (cx + x * s, cy + y * s)
    d.rect((*P(-170, -80), *P(170, 90)), fill=(230, 140, 60), width=6, r=6)
    if not lid:
        for k in range(5):
            d.rect((*P(-140 + k * 55, -140 - (k % 2) * 30), *P(-90 + k * 55, -60)), fill=WH, width=4)
    d.rect((*P(-130, -20), *P(130, 50)), fill=WH, width=4, r=6)
    d.text(P(0, 15), "RECEIPTS", int(40 * s), INK, font=ANTON)


def gerald(img, cx, cy, s=1.0):
    d = D(img)
    P = lambda x, y: (cx + x * s, cy + y * s)
    lw = max(4, int(7 * s))
    d.poly([P(-310, 300), P(-120, 200), P(120, 200), P(310, 300), P(360, 900), P(-360, 900)], fill=NAVY, width=lw)
    d.poly([P(-100, 205), P(0, 380), P(100, 205)], fill=WH, width=lw)
    d.poly([P(-22, 230), P(22, 230), P(34, 420), P(0, 460), P(-34, 420)], fill=(200, 40, 50), width=lw - 2)
    # sash
    d.poly([P(-260, 280), P(-170, 250), P(260, 760), P(190, 820)], fill=(250, 250, 250), width=lw)
    d.text(P(20, 520), "EX-MAYOR", int(44 * s), (200, 40, 50), font=ANTON)
    d.rect((*P(-50, 120), *P(50, 230)), fill=SKIN, width=lw)
    d.ell((*P(-150, -190), *P(150, 150)), fill=SKIN, width=lw)                 # bald head
    for sx in (-1, 1):
        d.ell((*P(sx * 150 - 30, -40), *P(sx * 150 + 30, 50)), fill=SKIN, width=lw)       # ears
        d.ell((*P(sx * 125 - 40, -120), *P(sx * 125 + 25, -10)), fill=HAIRG, width=0, outline=None)
        d.ell((*P(sx * 55 - 12, -50), *P(sx * 55 + 12, -20)), fill=INK, width=0, outline=None)
        d.line([P(sx * 55 - 35, -80), P(sx * 55 + 30, -72)], width=lw + 2)
    d.poly([P(-90, 50), P(0, 25), P(90, 50), P(70, 85), P(0, 65), P(-70, 85)], fill=(235, 235, 240), width=lw - 2)
    d.line([P(-30, 110), P(30, 110)], width=lw)
    d.ell((*P(-15, -10), *P(15, 30)), fill=SKIN_SH, width=0, outline=None)


def boom_mic(d, x0, y0, x1, y1):
    d.line([(x0, y0), (x1, y1)], fill=(60, 60, 70), width=14)
    d.ell((x1 - 70, y1 - 40, x1 + 70, y1 + 40), fill=(130, 130, 140), width=6)
    for k in range(5):
        d.line([(x1 - 55 + k * 27, y1 - 30), (x1 - 55 + k * 27, y1 + 30)], fill=(90, 90, 100), width=4)


def director_chair(d, cx, cy):
    d.rect((cx - 170, cy - 30, cx + 170, cy + 20), fill=(30, 30, 35), width=6)
    d.rect((cx - 150, cy - 260, cx + 150, cy - 170), fill=(30, 30, 35), width=6)
    d.text((cx, cy - 215), "DIRECTOR", 46, WH, font=ANTON)
    for sx in (-1, 1):
        d.line([(cx - 150, cy + 20), (cx + 150, cy + 300)] if sx < 0 else [(cx + 150, cy + 20), (cx - 150, cy + 300)],
               fill=(140, 90, 50), width=16)


def curb_box(d, cx, cy):
    d.poly([(cx - 300, cy - 170), (cx + 300, cy - 170), (cx + 270, cy + 160), (cx - 270, cy + 160)],
           fill=(205, 150, 90), width=8)
    d.poly([(cx - 300, cy - 170), (cx - 380, cy - 260), (cx - 240, cy - 250), (cx - 200, cy - 170)],
           fill=(225, 175, 115), width=6)
    d.poly([(cx + 300, cy - 170), (cx + 380, cy - 260), (cx + 240, cy - 250), (cx + 200, cy - 170)],
           fill=(225, 175, 115), width=6)
    d.text((cx, cy - 40), "FREE", 120, INK, font=HAND)
    d.text((cx, cy + 80), "(bites)", 64, INK, font=HAND)


def house(d):
    d.rect((520, 250, 1080, 1180), fill=(230, 200, 170), width=8)
    d.poly([(480, 280), (800, 40), (1120, 280)], fill=(170, 80, 70), width=8)
    d.rect((610, 700, 790, 1180), fill=(120, 70, 50), width=7)
    d.ell((750, 930, 775, 955), fill=Y, width=3)
    window(d, 850, 420, 1030, 580, inside=(255, 220, 150))


# ---------------------------------------------------------------- scene props
def p_hook(img):
    d = D(img)
    wall(d, (150, 110, 85))
    frame(d, 560, 200, 900, 480, inner=(200, 225, 240))
    cat(img, 730, 390, 0.42, "smug", acc=("crown",))
    d = D(img)
    d.text((730, 520), "my son", 34, INK, font=HAND)
    couch(d, 1330, (140, 160, 125))
    lamp(d, 140, 640)


def f_hook(img):
    mom(img, 500, 960, 0.95, "sly")
    shoebox(D(img), 640, 1370, 1.05)
    chrome(D(img), "00:00:00:01")


def p_title(img):
    d = D(img)
    wall(d, (40, 35, 45), 1500)
    for k in range(4):        # spotlight cone
        d.poly([(465 - 40 - k * 10, 0), (465 + 40 + k * 10, 0), (465 + 330 - k * 40, 1500), (465 - 330 + k * 40, 1500)],
               fill=None, outline=(255, 250, 220), width=2)
    director_chair(d, 430, 1380)


def f_title(img):
    kenji(img, 430, 1000, 0.42, "smug")
    d = D(img)
    director_chair(d, 430, 1480)
    cat(img, 840, 1520, 0.36, "stare")
    boom_mic(D(img), 860, 1400, 560, 780)


def p_kenji(img):
    d = D(img)
    wall(d, (110, 90, 120))
    for k in range(3):
        d.rect((560 + k * 120, 240 + k * 50, 640 + k * 120, 1250), fill=(255, 215, 90), width=5)   # "trophies"
        d.text((600 + k * 120, 210 + k * 50), "#1", 40, Y, font=ANTON, stroke=4)
    d.text((720, 160), "(he bought these)", 30, WH, font=HAND, stroke=3)


def f_kenji(img):
    kenji(img, 420, 1050, 0.5, "smug")
    chrome(D(img), "00:00:04:12")


def p_mom(img):
    d = D(img)
    wall(d, (150, 110, 85))
    frame(d, 560, 200, 900, 480, inner=(200, 225, 240))
    cat(img, 730, 390, 0.42, "smug", acc=("crown",))
    d = D(img)
    d.text((730, 520), "my son", 34, INK, font=HAND)
    couch(d, 1330, (140, 160, 125))
    plant(d, 960, 900, 0.8)


def f_mom(mood):
    def f(img):
        mom(img, 470, 980, 0.95, mood)
        chrome(D(img), "00:00:07:40")
    return f


def p_receipts(img):
    d = D(img)
    wall(d, (150, 110, 85))
    couch(d, 1330, (140, 160, 125))


def f_receipts(img):
    mom(img, 330, 1060, 0.8, "flat")
    d = D(img)
    shoebox(d, 480, 1420, 0.9, lid=False)
    rr = random.Random(5)
    for k in range(9):         # receipts flying out
        x, y = 560 + rr.uniform(0, 330), 300 + rr.uniform(0, 650)
        a = rr.uniform(-0.5, 0.5)
        pts = [(-45, -60), (45, -60), (45, 60), (-45, 60)]
        ca, sa = math.cos(a), math.sin(a)
        d.poly([(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in pts], fill=WH, width=4)
    chrome(d, "00:00:09:03")


def p_gerald(img):
    d = D(img)
    wall(d, (95, 110, 140))
    d.line([(820, 160), (820, 1250)], fill=(200, 180, 120), width=12)       # flag pole
    d.poly([(820, 180), (1030, 220), (820, 380)], fill=(230, 60, 60), width=6)
    frame(d, 120, 180, 420, 420, inner=(240, 230, 200))
    d.text((270, 270), "VOTE", 48, (40, 50, 110), font=ANTON)
    d.text((270, 330), "GERALD", 48, (40, 50, 110), font=ANTON)


def f_gerald(img):
    gerald(img, 470, 980, 0.95)
    chrome(D(img), "00:00:14:22")


def p_pigeon(img):
    d = D(img)
    wall(d, (110, 150, 110), 1300)
    d.rect((60, 1180, 1000, 1240), fill=(150, 100, 60), width=7, r=10)     # bench
    d.rect((60, 1060, 1000, 1110), fill=(150, 100, 60), width=7, r=10)
    for x in (140, 920):
        d.rect((x - 20, 1240, x + 20, 1420), fill=(60, 60, 70), width=6)
    plant(d, 960, 1150, 0.7)


def f_pigeon(img):
    d = D(img)
    pigeon(d, 470, 1000, 1.25, flip=False, band=False)
    # tiny lapel mic
    d.ell((450, 1010, 480, 1040), fill=(30, 30, 30), width=3)
    chrome(d, "00:00:18:09")


def p_hana(img):
    d = D(img)
    wall(d, (170, 120, 100))
    for k in range(3):
        d.ell((560 + k * 150, 180, 640 + k * 150, 260), fill=(255, 240, 180), width=5)   # cafe bulbs
        d.line([(600 + k * 150, 0), (600 + k * 150, 180)], width=4)
    d.rect((80, 1180, 1000, 1240), fill=(110, 70, 50), width=7)
    d.ell((720, 1100, 820, 1190), fill=WH, width=5)   # coffee cup
    d.rect((735, 1070, 805, 1110), fill=(120, 80, 50), width=0, outline=None)


def f_hana(img):
    hana(img, 450, 820, 1.5, "flat")
    chrome(D(img), "00:00:21:30")


def p_final(img):
    p_mom(img)


def f_final(img):
    mom(img, 470, 980, 0.95, "smile")
    d = D(img)
    for k in range(5):
        sparkle(d, 200 + k * 140, 640 + (k % 2) * 50, 22, fill=(255, 250, 200))
    chrome(d, "00:00:26:58")


def p_curb(img):
    d = D(img)
    house(d)
    d.rect((0, 1180, 1080, 1920), fill=(120, 125, 135), width=0, outline=None)
    d.rect((0, 1180, 1080, 1230), fill=(190, 190, 195), width=5)
    rr = random.Random(9)
    for _ in range(50):
        x, y = rr.uniform(0, 1080), rr.uniform(0, 1150)
        d.line([(x, y), (x - 8, y + 40)], fill=(220, 230, 255), width=3)


def f_curb(img):
    d = D(img)
    kenji(img, 360, 1130, 0.36, "shock")
    d = D(img)
    curb_box(d, 450, 1390)
    cat(img, 700, 1250, 0.33, "neutral")
    d = D(img)
    d.text((940, 500), "click.", 40, WH, font=HAND, stroke=4)   # mom locking the window


def p_end(img):
    d = D(img)
    wall(d, (40, 30, 50), 1500)
    house(d)


# ---------------------------------------------------------------- scenes
scenes = [
    # 0 hook: quote + doc frame, doubles as the thumbnail
    scene(DOC_WARM, 2.8, ht=(255, 255, 255, 18), props=p_hook, front=f_hook,
          items=[XS("MOM TELLS ALL", WH, 118, 0.1, (465, 250), ang=-3, wob=2),
                 CS(["\"I have 29 years", "of receipts.\""], 0.7, 460, 48, bg=(255, 235, 150)),
                 lower_third("KENJI'S MOM", "has receipts", 1.1, accent=(255, 120, 200))],
          fx=dict(zoom=(1.1, 1.0), shake=(0.0, 0.3, 10))),
    # 1 title card
    scene(DOC_NIGHT, 2.6, props=p_title, front=f_title,
          items=[TS([("KENJI:", WH), ("A LEGEND", Y)], 104, 0.1, 330),
                 CS(["a documentary by Kenji", "(budget: $40, all his)"], 0.8, 590, 38, bg=WH),
                 CS(["boom mic: Mochi"], 1.5, 1180, 34, bg=(255, 200, 120), x=640)]),
    # 2 Kenji talking head
    scene(DOC_ROSE, 2.6, props=p_kenji, front=f_kenji,
          items=[BS(["My mom?", "My #1 fan."], 0.15, (380, 330), 46, tail="left"),
                 lower_third("KENJI", "visionary, 29, lives with mom", 0.3, accent=(255, 150, 60))]),
    # 3 Mom: beautiful baby ... then he talked
    scene(DOC_WARM, 3.4, ht=(255, 255, 255, 14), props=p_mom, front=f_mom("smile"),
          items=[lower_third("MOM", "#1 fan (allegedly)", 0.1, accent=(255, 120, 200)),
                 subtitle("\"He was a beautiful baby.\"", 0.4, 560),
                 XS("...then he talked.", WH, 84, 1.9, (420, 1260), ang=-3, wob=3)],
          fx=dict(zoom=(1.0, 1.1))),
    # 4 receipts: callbacks to old parts
    scene(DOC_SAGE, 3.6, props=p_receipts, front=f_receipts,
          items=[XS("THE RECEIPTS", Y, 96, 0.05, (465, 190), ang=3, wob=2),
                 CS(["Part 11: my fence  -$9,000"], 0.5, 380, 34, bg=WH, x=470),
                 CS(["Part 17: my backyard  -$35,000"], 1.1, 500, 34, bg=WH, x=470),
                 CS(["Part 30: my WASHER", "(400 energy drinks)"], 1.7, 640, 34, bg=WH, x=470),
                 CS(["Total: -$1,000,000-ish"], 2.5, 800, 40, bg=(255, 120, 120), x=470)],
          fx=dict(shake=(2.5, 2.9, 10))),
    # 5 Gerald
    scene(DOC_BLUE, 3.2, props=p_gerald, front=f_gerald,
          items=[lower_third("GERALD", "ex-mayor, lost to a cat (Part 8)", 0.1, accent=(120, 180, 255)),
                 subtitle("\"He got 3 votes.\"", 0.4, 540),
                 subtitle("\"One was the pigeon.\"", 1.2, 640),
                 subtitle("\"The pigeon regrets it.\"", 2.0, 740, col=(255, 150, 150))]),
    # 6 the pigeon
    scene(DOC_PARK, 2.6, props=p_pigeon, front=f_pigeon,
          items=[lower_third("THE PIGEON", "roommate, 47-1 vs Kenji", 0.1, accent=(150, 230, 200)),
                 XS("\"coo.\"", WH, 110, 0.5, (300, 330), wob=3),
                 subtitle("[translated: \"I'll be back for the bed.\"]", 1.2, 520, size=36)]),
    # 7 Hana (Part 10)
    scene(DOC_CAFE, 2.0, props=p_hana, front=f_hana,
          items=[lower_third("HANA", "dated him on TV (Part 10)", 0.05, accent=(255, 140, 170)),
                 XS("\"Who?\"", WH, 130, 0.5, (300, 300), ang=-4, wob=3)]),
    # 8 Mom: proudest moment (the twist)
    scene(DOC_WARM, 3.8, ht=(255, 255, 255, 14), props=p_final, front=f_final,
          items=[CS(["Last question: your", "proudest moment?"], 0.05, 200, 38, bg=(40, 35, 45), fg=WH),
                 subtitle("\"The day he moved out.\"", 0.8, 560, size=48),
                 BS(["I NEVER", "MOVED OUT."], 1.8, (250, 410), 40, tail="left"),
                 XS("\"...tomorrow.\"", (255, 120, 200), 96, 2.7, (440, 1300), ang=-4, wob=3)],
          fx=dict(zoom=(1.0, 1.08))),
    # 9 callback ending: the FREE (bites) box from Part 30, Mochi climbs in too
    scene(STREET, 4.0, props=p_curb, front=f_curb,
          items=[XS("THE NEXT DAY", WH, 90, 0.05, (300, 170), ang=-3, wob=2),
                 CS(["remember the box from Part 30?"], 0.7, 320, 36, bg=WH, x=380),
                 CS(["Mochi climbed in too."], 2.0, 470, 40, bg=(255, 200, 120), x=380),
                 subtitle("(nobody asked him to)", 2.8, 580, size=34, col=WH, x=380)],
          fx=dict(zoom=(1.08, 1.0))),
]


def endcard35(dur=3.2):
    return scene(((60, 50, 80), (15, 10, 25)), dur, ht=(255, 255, 255, 16), props=p_end,
                 front=lambda img: (kenji(img, 260, 1380, 0.42, "shock"), cat(img, 520, 1500, 0.3, "smug")),
                 items=[TS([("PART 36:", Y), ("HOMELESS", WH), ("(+1 CAT)", (255, 190, 120))], 104, 0.1, 330),
                        CS(["Follow. Mom changed the locks."], 0.9, 640, 38, bg=(255, 120, 200), fg=INK, wob=3),
                        dict(img=text_block([("not financial advice. obviously.", (230, 230, 245))], 36, font=ARCH,
                                            stroke=4, shadow=False, maxw=760), t=1.5, xy=(SX, 760), pop=False)])


scenes.append(endcard35())


# ---------------------------------------------------------------- custom score: soft doc piano, 92 BPM, F major
def score(path, starts, end, tension, fail, twist, dings=(), booms=(), seed=35):
    SR = 44100
    N = int(SR * end)
    mix = np.zeros(N)
    rng = np.random.default_rng(seed)
    note = lambda m: 440 * 2 ** ((m - 69) / 12)

    def add(sig, t, g=1.0):
        i = int(t * SR)
        if 0 <= i < N:
            j = min(N, i + len(sig))
            mix[i:j] += sig[: j - i] * g

    def piano(m, dur, dec=3.0):
        t = np.arange(int(dur * SR)) / SR
        f = note(m)
        s = sum(np.sin(2 * np.pi * f * k * t) * a for k, a in ((1, 1.0), (2, 0.35), (3, 0.12), (4, 0.05)))
        return s * np.exp(-t * dec) * np.minimum(1, t / 0.003)

    def pad(m, dur):
        t = np.arange(int(dur * SR)) / SR
        s = np.sin(2 * np.pi * note(m) * t) + 0.5 * np.sin(2 * np.pi * note(m) * 1.003 * t)
        return s * np.minimum(1, t / 0.4) * np.minimum(1, (dur - t) / 0.4)

    def brush():
        n = int(0.12 * SR)
        return rng.standard_normal(n) * np.exp(-np.linspace(0, 7, n)) * 0.12

    def thud():
        t = np.arange(int(0.6 * SR)) / SR
        return np.sin(2 * np.pi * np.cumsum(45 + 60 * np.exp(-t * 10)) / SR) * np.exp(-t * 6)

    def scratch():
        n = int(0.35 * SR)
        t = np.arange(n) / SR
        f = 900 * (1 + 0.8 * np.sin(2 * np.pi * 7 * t))
        return (rng.standard_normal(n) * 0.5 + np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t * 6) * 0.6

    def whoosh(d=0.3):
        n = int(d * SR)
        s = np.cumsum(rng.standard_normal(n))
        s -= np.linspace(s[0], s[-1], n)
        s /= np.max(np.abs(s)) + 1e-9
        return s * np.sin(np.linspace(0, np.pi, n)) * 0.5

    beat = 60 / 92
    prog = [(53, [65, 69, 72]), (50, [62, 65, 69]), (46, [62, 65, 70]), (48, [64, 67, 72])]   # F Dm Bb C

    def keys(t0, t1, tr=0, sad=False):
        t, b = t0, 0
        while t < t1 - 0.05:
            root, ch = prog[(b // 4) % 4]
            if sad:
                ch = [c - (1 if c % 12 in (9, 4) else 0) for c in ch]
            if b % 4 == 0:
                add(pad(root - 12 + tr, min(beat * 4, t1 - t)), t, 0.12)
                add(piano(root + tr, beat * 2, 2.0), t, 0.25)
            add(piano(ch[b % 3] + 12 + tr, beat * 1.2, 3.5), t, 0.16)
            add(piano(ch[(b + 1) % 3] + 12 + tr, beat * 0.8, 4.0), t + beat / 2, 0.09)
            if b % 2 == 1:
                add(brush(), t, 1.0)
            b += 1
            t += beat

    keys(0.3, twist)
    # "...then he talked." record scratch + thud
    add(scratch(), tension[0] + 1.85, 0.9)
    add(thud(), tension[0] + 1.95, 0.8)
    # receipts: thuds as each one lands (fail scene)
    for k in range(4):
        add(thud(), fail + 0.35 + k * 0.6, 0.6)
    # twist: proudest moment -> curb. keys turn minor, slower
    keys(twist, end - 0.2, tr=0, sad=True)
    for s in starts[1:]:
        add(whoosh(), s - 0.15, 0.5)
    add(thud(), 0.0, 1.0)
    for t in booms:
        add(thud(), t, 0.9)
        add(scratch(), t - 0.05, 0.5)
    for t in dings:
        add(piano(84, 0.6, 5), t, 0.25)
        add(piano(91, 0.6, 5), t + 0.07, 0.2)
    fo = int(0.6 * SR)
    mix[-fo:] *= np.linspace(1, 0, fo)
    mix = np.tanh(mix * 1.1)
    mix /= np.max(np.abs(mix)) + 1e-9
    pcm = (mix * 0.89 * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(np.repeat(pcm[:, None], 2, axis=1).tobytes())


run_ep.build_audio = score

if __name__ == "__main__":
    if check_safe(scenes) and "--force" not in sys.argv:
        sys.exit("fix safe-zone issues first")
    # tension = "then he talked" (3), fail = receipts (4), twist = proudest moment (8)
    run("ep35", scenes, tension_idx=3, fail_idx=4, twist_idx=8,
        dings=[(5, 0.4), (5, 1.2), (5, 2.0), (7, 0.5)], booms=[(8, 2.7), (9, 2.0)],
        check="--check" in sys.argv)
