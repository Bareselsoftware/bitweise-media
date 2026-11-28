"""Tag 19 – Rate mal: Was frisst am meisten Datenvolumen? (Video, Musik, Chatten; Insta als Nachsatz)
(Format v3 + Experiment Mitmach-Einstieg: Frage mit 3 Optionen in Sek. 0–5, 3-s-Countdown, dann Auflösung; Tempo 0,82).
Fakten (bewusst gerundet, mit „bis zu“/„meist“):
- Video-Streaming: Netflix-Hilfe nennt ca. 1 GB/h in SD und bis zu 3 GB/h in HD (UHD bis 7 GB/h) → „bis zu drei Gigabyte“.
- Musik-Streaming: Spotify-Qualitätsstufen 24–320 kbit/s → 320 kbit/s × 3600 s / 8 ≈ 144 MB/h, Standard 96 kbit/s ≈ 43 MB/h
  → „meist unter hundertfünfzig Megabyte“.
- Chatten (Textnachrichten): wenige KB pro Nachricht → „fast nichts“, solange keine Fotos/Videos verschickt werden.
- Instagram-Reels sind Videos und spielen automatisch ab → „frisst also auch ordentlich“ (keine Zahl, da stark schwankend).
- Tipps: Video-Qualität senken, Datensparmodus (gibt es in vielen Apps und im Handy selbst), Serien/Musik im WLAN herunterladen."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from stil import *
import stil
import math

say.__defaults__ = (0.82,)
stil.AUSSPRACHE_WORT["Gigabyte"] = "Gigabait"   # sonst „Gigabüte“
stil.AUSSPRACHE_WORT["Megabyte"] = "Megabait"
stil.AUSSPRACHE_WORT["Reels"] = "Riels"         # sonst deutsch „Rehls“
LABEL = "RATE MAL"
COUNT = 3.0

VOICE = timeline([
    "Dein Datenvolumen ist schon wieder leer?",
    "Was frisst am meisten?",
    ("Eine Stunde Video?", 0.2),
    "Eine Stunde Musik?",
    "Oder eine Stunde Chatten? Rate mit!",
    ("Video. Mit Abstand.", COUNT),
    "Serie in guter Qualität: bis zu drei Gigabyte.",
    "Musik: meist unter hundertfünfzig Megabyte.",
    "Chatten: fast nichts.",
    "Ohne Fotos und Videos.",
    ("Und Insta? Reels sind auch Videos.", 0.3),
    "Die fressen auch ordentlich.",
    ("Speicher dir das.", 0.35),
    "Videoqualität runter.",
    "Den Datensparmodus einschalten.",
    "Serien im WLAN herunterladen.",
    ("Wie viel Gigabyte hast du im Monat?", 0.3),
    "Nur die Zahl in die Kommentare!",
])
WORDS = word_timings(VOICE)
END = VOICE[-1][0] + say(VOICE[-1][1])[1] + 0.7
CD0 = VOICE[4][0] + say(VOICE[4][1])[1] + 0.05
PAUSE = (CD0 - 0.06, VOICE[5][0] + 0.01)

T1 = VOICE[5][0] - 0.12
T2 = VOICE[10][0] - 0.15
T3 = VOICE[12][0] - 0.15


def _pick(q, i, kind="video"):
    return {h["id"]: h for h in stock_search(q, kind, n=12, lang="en")}[i]


CLIP_WATCH = Clip(stock_get(_pick("watching video smartphone", 79154)), start=0.5)  # Handy quer, Video läuft (2021)
CLIP_EAR = Clip(stock_get(_pick("headphones music phone", 84583)), start=0.5)       # Ohrhörer (2021)
CLIP_SCROLL = Clip(stock_get(_pick("watching video smartphone", 3180)), start=0.5)  # Daumen scrollt Feed (2016)
CLIP_HAND = Clip(stock_get(_pick("watching video smartphone", 3176)), start=0.0)  # Finger tippt aufs Handy (2016)

E = {k: at(WORDS, k) for k in ["leer?", "frisst", "Video?", "Musik?", "Chatten?", "Rate",
                               "Abstand.", "drei", "Musik:", "Chatten:", "Ohne", "Insta?", "Reels",
                               "ordentlich.", "Speicher", "Videoqualität", "Datensparmodus", "WLAN",
                               "Gigabyte", "Zahl"]}
E["Video"] = at(WORDS, "Video.")


def pop(t, t0, d=0.18):
    x = max(0.0, min(1.0, (t - t0) / d))
    return x * (1 + 0.25 * math.sin(math.pi * x)) if x < 1 else 1.0


def big(d, y, s, size, col, k, dy=30):
    if k <= 0:
        return
    f = font(BLACK, max(8, int(size * (0.7 + 0.3 * min(k, 1.2)))))
    d.text((W // 2, y + int(dy * (1 - min(k, 1)))), s, font=f, fill=mix(BG, col, min(k, 1)), anchor="mm")


def check(d, cx, cy, s, col, a):
    c = mix(BG, col, a)
    d.line([(cx - 22 * s, cy), (cx - 6 * s, cy + 16 * s), (cx + 24 * s, cy - 18 * s)], fill=c, width=int(9 * s), joint="curve")


def meter(d, y, frac, col, label):
    """Datenvolumen-Balken, der sich leert."""
    x0, x1 = 160, 920
    d.text((x0, y - 22), label, font=font(MONO, 40), fill=GR, anchor="ls")
    d.rounded_rectangle([x0, y, x1, y + 70], radius=35, fill=PANEL, outline=mix(BG, col, 0.7), width=4)
    if frac > 0.02:
        d.rounded_rectangle([x0 + 6, y + 6, x0 + 6 + max(58, (x1 - x0 - 12) * frac), y + 64], radius=29, fill=col)


OPTS = [("Video?", "A", "1 STUNDE VIDEO"), ("Musik?", "B", "1 STUNDE MUSIK"), ("Chatten?", "C", "1 STUNDE CHATTEN")]


def option(d, i, k):
    if k <= 0:
        return
    a = min(1, k); y = 760 + i * 128; dx = int(40 * (1 - a))
    d.rounded_rectangle([110 + dx, y, 970, y + 110], radius=55, fill=mix(BG, PANEL, a), outline=mix(BG, CY, a), width=4)
    d.ellipse([132 + dx, y + 14, 214 + dx, y + 96], fill=mix(BG, CY, a))
    d.text((173 + dx, y + 55), OPTS[i][1], font=font(BLACK, 50), fill=BG, anchor="mm")
    d.text((245 + dx, y + 57), OPTS[i][2], font=font(BLACK, 56), fill=mix(BG, WH, a), anchor="lm")


def s1(t):  # Hook (leerer Datenbalken + Zeile ab Frame 0) + Raten + Countdown
    img = stock_bg(CLIP_WATCH, t, dim=0.62)
    img = punch(img, t)
    d = ImageDraw.Draw(img); header(d, LABEL)
    big(d, 370, "DATENVOLUMEN", 100, WH, 1.0, dy=0)
    big(d, 470, "SCHON WIEDER LEER?", 76, RD, 1.0, dy=0)
    frac = max(0.04, 0.55 * (1 - ease(t / 2.2)))   # Balken läuft in den ersten Sekunden leer
    meter(d, 630, frac, RD if frac < 0.2 else SUB_HL, "NOCH ÜBRIG")
    E_OPT = [E["Video?"], E["Musik?"], E["Chatten?"]]
    for i in range(3):
        option(d, i, pop(t, E_OPT[i] - 0.08))
    if t >= CD0 - 0.05:
        n = 3 - int((t - CD0) / (COUNT / 3))
        if n >= 1:
            ph = ((t - CD0) % (COUNT / 3)) / (COUNT / 3)
            r = 72; cy = 1222
            d.ellipse([W // 2 - r, cy - r, W // 2 + r, cy + r], outline=mix(BG, SUB_HL, 0.35), width=10)
            d.arc([W // 2 - r, cy - r, W // 2 + r, cy + r], -90, -90 + 360 * (1 - ph), fill=SUB_HL, width=10)
            sz = int(110 * (1 + 0.25 * (1 - ease(ph / 0.25))))
            d.text((W // 2, cy), str(n), font=font(BLACK, sz), fill=SUB_HL, anchor="mm")
    elif t >= E["Rate"] - 0.05:
        k = pop(t, E["Rate"] - 0.05)
        d.text((W // 2, 1222), "RATE MIT!", font=font(BLACK, 76), fill=mix(BG, SUB_HL, min(1, k)), anchor="mm")
    return img


def hbar(d, y, frac, col, a, lab, val):
    x0, x1 = 110, 970
    d.text((x0, y - 24), lab, font=font(BLACK, 50), fill=mix(BG, WH, a), anchor="ls")
    d.text((x1, y - 24), val, font=font(BLACK, 50), fill=mix(BG, col, a), anchor="rs")
    d.rounded_rectangle([x0, y, x1, y + 80], radius=40, fill=mix(BG, PANEL, a))
    if frac > 0:
        d.rounded_rectangle([x0, y, x0 + max(80, (x1 - x0) * frac), y + 80], radius=40, fill=mix(BG, col, a))


def s2(t0):  # Auflösung A + Vergleich pro Stunde
    t = t0 + T1
    bgclip = CLIP_EAR if E["Musik:"] - 0.2 <= t < E["Chatten:"] - 0.2 else CLIP_WATCH
    img = stock_bg(bgclip, t0 + 3, dim=0.76); d = ImageDraw.Draw(img); header(d, LABEL)
    k = pop(t, E["Video"] - 0.05)
    if k > 0:  # Stempel A
        a = min(1, k); s = 1 + 0.35 * (1 - min(1, k))
        d.rounded_rectangle([W // 2 - int(360 * s), 400 - int(70 * s), W // 2 + int(360 * s), 400 + int(70 * s)],
                            radius=24, fill=mix(BG, GN, a))
        d.text((W // 2, 400), "A: VIDEO", font=font(BLACK, int(76 * s)), fill=BG, anchor="mm")
    if t > E["Abstand."] - 0.1:
        a = ease((t - E["Abstand."] + 0.1) / 0.3)
        d.text((W // 2, 535), "PRO STUNDE", font=font(MONO, 44), fill=mix(BG, CY, a), anchor="mm")
    kv = t - E["drei"] + 0.3
    if kv > 0:
        hbar(d, 680, ease(kv / 0.8), RD, min(1, kv * 3), "Serie / Video", "bis 3 GB")
    km = t - E["Musik:"] + 0.1
    if km > 0:
        hbar(d, 880, 0.05 * ease(km / 0.5), SUB_HL, min(1, km * 3), "Musik", "< 150 MB")
    kc = t - E["Chatten:"] + 0.1
    if kc > 0:
        hbar(d, 1080, 0.0, GN, min(1, kc * 3), "Chatten (Text)", "fast 0")
    ks = pop(t, E["Ohne"] - 0.05)
    if ks > 0:
        d.text((W // 2, 1235), "…ohne Fotos und Videos", font=font(SEMI, 48), fill=mix(BG, GR, min(1, ks)), anchor="mm")
    return img


def s3(t0):  # Insta / Reels
    t = t0 + T2
    img = stock_bg(CLIP_SCROLL, t0, dim=0.66); d = ImageDraw.Draw(img); header(d, LABEL)
    big(d, 470, "UND INSTA?", 110, CY, pop(t, E["Insta?"] - 0.1))
    kr = pop(t, E["Reels"] - 0.05)
    if kr > 0:
        a = min(1, kr)
        d.rounded_rectangle([150, 600, 930, 730], radius=65, fill=mix(BG, PANEL, a), outline=mix(BG, SUB_HL, a), width=5)
        d.text((W // 2, 667), "REELS = VIDEOS", font=font(BLACK, 72), fill=mix(BG, SUB_HL, a), anchor="mm")
    ko = pop(t, E["ordentlich."] - 0.35)
    if ko > 0:
        big(d, 880, "frisst auch ordentlich", 70, RD, ko)
        ph = (t * 1.6) % 1.0   # Scroll-Pfeil nach oben, wiederholt
        y = 1110 - 90 * ease(ph)
        d.polygon([(W // 2, y - 36), (W // 2 - 36, y + 12), (W // 2 + 36, y + 12)], fill=mix(BG, WH, 1 - ph))
    return img


def card(d, y, k, title, sub, col=GN):
    if k <= 0:
        return
    kk = min(1, k)
    d.rounded_rectangle([90, y, 990, y + 150], radius=28, fill=mix(BG, PANEL, kk), outline=mix(BG, col, kk * 0.8), width=4)
    check(d, 165, y + 75, 1.15, col, kk)
    d.text((240 + int(30 * (1 - kk)), y + 72), title, font=font(BLACK, 56), fill=mix(BG, WH, kk), anchor="ls")
    d.text((240, y + 122), sub, font=font(SEMI, 38), fill=mix(BG, GR, kk), anchor="ls")


def s4(t0):  # Tipps + Interaktionsfrage
    t = t0 + T3
    img = stock_bg(CLIP_HAND, t0, dim=0.72); d = ImageDraw.Draw(img); header(d, LABEL)
    big(d, 370, "SPEICHER DIR DAS", 74, CY, pop(t, E["Speicher"] - 0.05))
    card(d, 430, pop(t, E["Videoqualität"] - 0.1), "Videoqualität runter", "in der App einstellen")
    card(d, 600, pop(t, E["Datensparmodus"] - 0.1), "Datensparmodus an", "gibt's in vielen Apps")
    card(d, 770, pop(t, E["WLAN"] - 0.3), "Im WLAN herunterladen", "Serien & Musik vorher laden", col=SUB_HL)
    kq = pop(t, E["Gigabyte"] - 0.3)
    if kq > 0:
        a = min(1, kq)
        d.rounded_rectangle([140, 965, 940, 1085], radius=60, fill=mix(BG, PANEL, a), outline=mix(BG, SUB_HL, a), width=4)
        d.text((W // 2, 1027), "Wie viel GB im Monat?", font=font(BLACK, 58), fill=mix(BG, SUB_HL, a), anchor="mm")
    kc = pop(t, E["Zahl"] - 0.2)
    if kc > 0:
        d.text((W // 2, 1150), "Nur die Zahl – ab in die Kommentare!", font=font(BLACK, 48), fill=mix(BG, WH, min(1, kc)), anchor="mm")
    kf = pop(t, END - 1.0)
    if kf > 0:
        d.text((W // 2, 1245), "Folgen = morgen schlauer", font=font(BLACK, 52), fill=mix(BG, CY, min(1, kf)), anchor="mm")
    return img


SCENES = [("s1", s1, T1), ("s2", s2, T2 - T1), ("s3", s3, T3 - T2), ("s4", s4, END - T3)]

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for st, txt in VOICE:
            print(f"{st:5.2f}–{st + say(txt)[1]:5.2f}  {txt}")
        print("END", END, "CD0", CD0)
        print(stills(SCENES, "/home/claude/bitweise-out/tag19", voice=VOICE))
    else:
        print(build(SCENES, "tag19_datenvolumen", seed=19, voice=VOICE, pausen_ok=[PAUSE],
                    typing=[(CD0, 3, COUNT / 3)]))
        write_credits("Tag 19 – Rate mal: Was frisst am meisten Datenvolumen?")
