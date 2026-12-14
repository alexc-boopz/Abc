"""Music engine for the Kenji Shorts: real General MIDI instruments (tinysoundfont + the
TimGM6mb soundfont), arranged in code, plus reverb and synthesized sound effects.

Install once per machine:  pip install --break-system-packages --no-deps tinysoundfont
Soundfont: /usr/share/sounds/sf2/TimGM6mb.sf2 (falls back to any .sf2 found with `find / -name "*.sf2"`).

Typical use in an episode script:

    import music
    def score(path, starts, end, *_a, **_k):
        m = music.Mix(end)
        m.cue("jingle_bells", 0.0, starts[5], style="musicbox", bpm=96, minor=True)
        m.cue("carol_of_the_bells", starts[6], starts[7], style="tension", bpm=150)
        m.sfx("slam", 0.0); m.sfx("whoosh", starts[1] - 0.12)
        m.save(path)
    run_ep.build_audio = score

Every tune in CAROLS is public domain (published before 1929). Never add modern songs
(Rudolph, Frosty, Jingle Bell Rock, All I Want for Christmas, Last Christmas, etc.).
"""
import glob, wave
import numpy as np

SR = 44100
_SF_CANDIDATES = ["/usr/share/sounds/sf2/TimGM6mb.sf2", "/usr/share/sounds/sf2/FluidR3_GM.sf2"] + \
    glob.glob("/usr/share/**/*.sf2", recursive=True)

NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def n(name):
    """'C4' -> 60, 'F#4' -> 66, 'Bb3' -> 58."""
    p = NOTE[name[0]]
    i = 1
    while i < len(name) and name[i] in "#b":
        p += 1 if name[i] == "#" else -1
        i += 1
    return p + 12 * (int(name[i:]) + 1)


def mel(s):
    """'G4:1.5 F4:.5 R:1' -> [(1.5, 67), (.5, 65), (1, None)]"""
    out = []
    for tok in s.split():
        nm, d = tok.split(":")
        out.append((float(d), None if nm == "R" else n(nm)))
    return out


def chords(s):
    """'C:4 G7:2 Em:2' -> [(4,'C'), (2,'G7'), (2,'Em')]"""
    return [(float(d), c) for c, d in (t.split(":") for t in s.split())]


# ---------------------------------------------------------------- public-domain carols
# melody, chords (beats), meter (beats per bar), tonic (midi pitch class) for the minor flip
CAROLS = {
    # James Lord Pierpont, 1857
    "jingle_bells": dict(meter=4, tonic=7, melody=mel(
        "B4:1 B4:1 B4:2 B4:1 B4:1 B4:2 B4:1 D5:1 G4:1.5 A4:.5 B4:4 "
        "C5:1 C5:1 C5:1.5 C5:.5 C5:1 B4:1 B4:1 B4:.5 B4:.5 B4:1 A4:1 A4:1 B4:1 A4:2 D5:2 "
        "B4:1 B4:1 B4:2 B4:1 B4:1 B4:2 B4:1 D5:1 G4:1.5 A4:.5 B4:4 "
        "C5:1 C5:1 C5:1.5 C5:.5 C5:1 B4:1 B4:1 B4:.5 B4:.5 D5:1 D5:1 C5:1 A4:1 G4:4"),
        chords=chords("G:4 G:4 G:4 G:4 C:4 G:4 A:4 D:4 G:4 G:4 G:4 G:4 C:4 G:4 D:4 G:4")),
    # Welsh traditional (16th c.), English words 1862
    "deck_the_halls": dict(meter=4, tonic=0, melody=mel(
        "G4:1.5 F4:.5 E4:1 D4:1 C4:1 D4:1 E4:1 C4:1 D4:.5 E4:.5 F4:.5 D4:.5 E4:1.5 D4:.5 C4:1 B3:1 C4:2 "
        "G4:1.5 F4:.5 E4:1 D4:1 C4:1 D4:1 E4:1 C4:1 D4:.5 E4:.5 F4:.5 D4:.5 E4:1.5 D4:.5 C4:1 B3:1 C4:2 "
        "D4:1.5 E4:.5 F4:1 D4:1 E4:1.5 F4:.5 G4:1 D4:1 E4:.5 F#4:.5 G4:1 A4:.5 B4:.5 C5:1 B4:1 A4:1 G4:2 "
        "G4:1.5 F4:.5 E4:1 D4:1 C4:1 D4:1 E4:1 C4:1 A4:.5 A4:.5 A4:.5 A4:.5 G4:1.5 F4:.5 E4:1 D4:1 C4:2"),
        chords=chords("C:4 C:4 G:4 C:4 C:4 C:4 G:4 C:4 G:4 C:4 D:4 G:4 C:4 C:4 F:2 C:2 G:2 C:2")),
    # English West Country traditional (16th c.)
    "we_wish_you": dict(meter=3, tonic=7, melody=mel(
        "D4:1 G4:1 G4:.5 A4:.5 G4:.5 F#4:.5 E4:1 C4:1 E4:1 A4:1 A4:.5 B4:.5 A4:.5 G4:.5 F#4:1 D4:1 F#4:1 "
        "B4:1 B4:.5 C5:.5 B4:.5 A4:.5 G4:1 E4:1 D4:.5 D4:.5 E4:1 A4:1 F#4:1 G4:3"),
        chords=chords("D:1 G:3 C:3 A:3 D:3 B:3 Em:3 C:1.5 D:1.5 G:3")),
    # Mykola Leontovych, "Shchedryk" (1916); the ostinato is the famous part
    "carol_of_the_bells": dict(meter=3, tonic=7, melody=mel(
        "Bb4:1 A4:.5 Bb4:.5 G4:1 " * 4 +
        "D5:1 C5:.5 D5:.5 Bb4:1 " * 4 +
        "G5:1 F5:1 Eb5:1 D5:1 C5:1 Bb4:1 C5:1 D5:1 C5:1 Bb4:1 A4:1 G4:1"),
        chords=chords("Gm:3 F:3 Eb:3 D:3 " * 3)),
    # Franz Xaver Gruber, 1818
    "silent_night": dict(meter=3, tonic=0, melody=mel(
        "G4:.75 A4:.25 G4:.5 E4:1.5 G4:.75 A4:.25 G4:.5 E4:1.5 D5:1 D5:.5 B4:1.5 C5:1 C5:.5 G4:1.5 "
        "A4:1 A4:.5 C5:.75 B4:.25 A4:.5 G4:.75 A4:.25 G4:.5 E4:1.5 A4:1 A4:.5 C5:.75 B4:.25 A4:.5 "
        "G4:.75 A4:.25 G4:.5 E4:1.5 D5:1 D5:.5 F5:.75 D5:.25 B4:.5 C5:1.5 E5:1.5 "
        "C5:.75 G4:.25 E4:.5 G4:.75 F4:.25 D4:.5 C4:3"),
        chords=chords("C:3 C:3 G:3 C:3 F:3 C:3 F:3 C:3 G:3 C:3 C:1.5 G:1.5 C:3")),
    # English traditional (18th c.)
    "god_rest_ye": dict(meter=4, tonic=4, melody=mel(
        "E4:1 E4:1 B4:1 B4:1 A4:1 G4:1 F#4:1 E4:1 D4:1 E4:1 F#4:1 G4:1 A4:1 B4:3 "
        "E4:1 E4:1 B4:1 B4:1 A4:1 G4:1 F#4:1 E4:1 D4:1 E4:1 F#4:1 G4:1 A4:1 B4:3 "
        "B4:1 C5:1 B4:1 A4:1 G4:1 F#4:1 E4:1 D4:1 E4:.5 F#4:.5 G4:1 A4:1 B4:1 E4:4"),
        chords=chords("Em:4 C:2 B:2 Em:2 D:2 G:2 B:2 Em:4 C:2 B:2 Em:2 D:2 G:2 B:2 G:4 Em:2 B:2 C:2 B:2 Em:4")),
    # Lowell Mason, 1839 (melody after Handel)
    "joy_to_the_world": dict(meter=4, tonic=0, melody=mel(
        "C5:1 B4:.75 A4:.25 G4:1.5 F4:.5 E4:1 D4:1 C4:2 G4:.5 A4:1.5 A4:.5 B4:1.5 B4:.5 C5:3.5"),
        chords=chords("C:4 G:2 C:2 F:2 G:2 C:4")),
}

# ---------------------------------------------------------------- styles (GM program numbers)
STYLES = {
    # bouncy: glockenspiel lead, pizzicato off-beats, tuba, light kit, sleigh bells
    "jolly": dict(lead=[(9, 12, 100), (8, 0, 70)], comp=(45, 75), bass=(58, 95), drums=True, bells=True),
    # gentle / sad: music box over a soft string pad
    "musicbox": dict(lead=[(10, 12, 105)], pad=(48, 50), bass=None, drums=False, bells=False),
    # suspense: pizzicato ostinato, low strings, timpani, heartbeat
    "tension": dict(lead=[(45, 0, 110), (8, 12, 55)], pad=(48, 60), bass=(47, 100), drums=False, bells=False,
                    heartbeat=True),
    # victory: brass lead, strings, timpani, crash
    "triumph": dict(lead=[(61, 0, 110), (56, 12, 60)], pad=(48, 70), bass=(47, 105), drums=True, bells=True,
                    crash=True),
    # fast and silly: celesta lead, bassoon-ish clarinet bass, wood blocks
    "sneaky": dict(lead=[(8, 12, 100)], comp=(45, 70), bass=(70, 90), drums=False, bells=False, blocks=True),
}

QUAL = {"": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "m7": (0, 3, 7, 10)}


def chord_notes(name):
    root = NOTE[name[0]]
    i = 1
    if i < len(name) and name[i] in "#b":
        root += 1 if name[i] == "#" else -1
        i += 1
    return root, QUAL.get(name[i:], QUAL[""])


def _minor(p, tonic):
    """Major -> parallel minor: lower scale degrees 3, 6 and 7."""
    return p - 1 if (p - tonic) % 12 in (4, 9, 11) else p


class Mix:
    def __init__(self, length):
        self.length = float(length)
        self.N = int(SR * self.length)
        self.events = []          # (t, dur, ch, key, vel)
        self.programs = {}        # ch -> (bank, preset, is_drums)
        self.fx = np.zeros((self.N, 2))
        self._ch = 0
        self.rng = np.random.default_rng(7)

    # ---------------------------------------------------------- arranging
    def _chan(self, prog, drums=False):
        if drums:
            self.programs[9] = (128, 0, True)
            return 9
        for ch, (b, p, d) in self.programs.items():
            if p == prog and not d:
                return ch
        ch = self._ch if self._ch != 9 else 10
        self._ch = ch + 1
        self.programs[ch] = (0, prog, False)
        return ch

    def note(self, t, dur, ch, key, vel):
        if 0 <= t < self.length:
            self.events.append((t, max(0.05, dur), ch, int(key), int(max(1, min(127, vel)))))

    def cue(self, carol, t0, t1, style="jolly", bpm=120, transpose=0, minor=False, gain=1.0, start_beat=0.0):
        """Loop `carol` in `style` from t0 to t1 seconds. Notes stop cleanly at t1."""
        C, S = CAROLS[carol], STYLES[style]
        beat = 60.0 / bpm
        tonic = C["tonic"]
        mbeats = sum(d for d, _ in C["melody"])
        cbeats = sum(d for d, _ in C["chords"])
        meter = C["meter"]
        g = gain

        def P(p):
            p = p + transpose
            return _minor(p, (tonic + transpose) % 12) if minor else p

        def until(t, d):
            return min(d, t1 - t)

        # melody, looped
        b = -start_beat
        while t0 + b * beat < t1:
            for d, p in C["melody"]:
                t = t0 + b * beat
                if t >= t1:
                    break
                if p is not None and t >= t0:
                    for prog, oct_, vel in S["lead"]:
                        self.note(t, until(t, d * beat * 0.92), self._chan(prog), P(p) + oct_, vel * g)
                b += d
        # harmony, looped
        b = -start_beat
        while t0 + b * beat < t1:
            for d, cname in C["chords"]:
                t = t0 + b * beat
                if t >= t1:
                    break
                root, q = chord_notes(cname)
                tones = [P(48 + root + x) for x in q]
                broot = P(36 + root)
                if t >= t0:
                    if S.get("pad"):
                        prog, vel = S["pad"]
                        for k in tones:
                            self.note(t, until(t, d * beat), self._chan(prog), k, vel * g)
                    if S.get("comp"):        # off-beat stabs
                        prog, vel = S["comp"]
                        k = 1.0
                        while k < d:
                            for x in tones:
                                self.note(t + k * beat, until(t + k * beat, beat * 0.5), self._chan(prog), x + 12, vel * g)
                            k += 2.0 if meter == 4 else 1.0
                    if S.get("bass"):
                        prog, vel = S["bass"]
                        k = 0.0
                        while k < d:
                            self.note(t + k * beat, until(t + k * beat, beat * 0.9), self._chan(prog),
                                      broot + (7 if (k == 2.0 and prog == 58) else 0), vel * g)
                            k += 2.0 if meter == 4 else 3.0
                b += d
        # rhythm section
        dch = self._chan(0, drums=True)
        t, k = t0, 0
        while t < t1 - 0.02:
            pos = k % (meter * 2)          # eighth-note position in the bar
            if S.get("drums"):
                if pos == 0:
                    self.note(t, 0.2, dch, 36, 100 * g)
                if pos in ((2, 6) if meter == 4 else (2, 4)):
                    self.note(t, 0.2, dch, 38, 70 * g)
                self.note(t, 0.1, dch, 42, (60 if pos % 2 == 0 else 40) * g)
            if S.get("bells"):
                self.sleigh(t, 0.55 * g * (1.0 if pos % 2 == 0 else 0.6))
            if S.get("blocks") and pos % 2 == 0:
                self.note(t, 0.1, dch, 76 if pos % 4 == 0 else 77, 80 * g)
            if S.get("heartbeat") and pos in (0, 1):
                self.note(t, 0.2, dch, 36, (110 if pos == 0 else 80) * g)
            t += beat / 2
            k += 1
        if S.get("crash"):
            self.note(t0, 1.5, dch, 49, 100 * g)

    def sting(self, t, kind="ding", gain=1.0):
        """One-shot musical accents with real instruments."""
        if kind == "ding":
            ch = self._chan(14)                  # tubular bells
            self.note(t, 1.2, ch, 84, 100 * gain)
            self.note(t + 0.08, 1.2, ch, 91, 80 * gain)
        elif kind == "sad":                      # sad trombone, 4 steps down
            ch = self._chan(57)
            for i, p in enumerate((58, 57, 56, 55)):
                self.note(t + i * 0.42, 0.4 if i < 3 else 1.3, ch, p, 100 * gain)
        elif kind == "fanfare":
            ch = self._chan(56)
            for i, p in enumerate((67, 72, 76, 79)):
                self.note(t + i * 0.12, 0.6 if i < 3 else 1.2, ch, p, 110 * gain)
            self.note(t, 1.5, self._chan(0, drums=True), 49, 110 * gain)
        elif kind == "chime":                    # rising celesta gliss (magic / idea)
            ch = self._chan(8)
            for i, p in enumerate((72, 76, 79, 84, 88, 91)):
                self.note(t + i * 0.05, 0.6, ch, p, 90 * gain)
        elif kind == "question":                 # open chord left hanging
            ch = self._chan(8)
            for p in (69, 72, 76, 78):
                self.note(t, 1.2, ch, p, 90 * gain)

    # ---------------------------------------------------------- sound effects (synthesized)
    def _add(self, sig, t, g=1.0, pan=0.0):
        i = int(t * SR)
        if i >= self.N or i < 0:
            return
        j = min(self.N, i + len(sig))
        self.fx[i:j, 0] += sig[: j - i] * g * (1 - max(0, pan))
        self.fx[i:j, 1] += sig[: j - i] * g * (1 + min(0, pan))

    def sleigh(self, t, g=0.5):
        n = int(0.18 * SR)
        tt = np.arange(n) / SR
        s = np.zeros(n)
        for _ in range(5):
            f = self.rng.uniform(4500, 9500)
            off = int(self.rng.uniform(0, 0.03) * SR)
            s[off:] += np.sin(2 * np.pi * f * tt[: n - off]) * np.exp(-tt[: n - off] * 40)
        s += self.rng.standard_normal(n) * np.exp(-tt * 60) * 0.3
        self._add(s * 0.08, t, g, pan=self.rng.uniform(-0.3, 0.3))

    def sfx(self, kind, t, g=1.0):
        r = self.rng
        if kind in ("slam", "thud", "boom"):
            d = {"slam": 0.45, "thud": 0.5, "boom": 1.2}[kind]
            tt = np.arange(int(d * SR)) / SR
            f = (40 if kind == "boom" else 50) + 90 * np.exp(-tt * (8 if kind == "boom" else 18))
            s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * (3.5 if kind == "boom" else 8))
            s += r.standard_normal(len(tt)) * np.exp(-tt * (16 if kind == "boom" else 30)) * 0.5
            self._add(s, t, g)
        elif kind in ("whoosh", "wind"):
            d = 0.3 if kind == "whoosh" else 1.0
            nn = int(d * SR)
            s = np.cumsum(r.standard_normal(nn))
            s -= np.linspace(s[0], s[-1], nn)
            s /= np.max(np.abs(s)) + 1e-9
            self._add(s * np.sin(np.linspace(0, np.pi, nn)) * 0.5, t, g)
        elif kind == "scratch":
            nn = int(0.35 * SR)
            tt = np.arange(nn) / SR
            f = 900 * (1 + 0.8 * np.sin(2 * np.pi * 7 * tt))
            s = (r.standard_normal(nn) * 0.5 + np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-tt * 6) * 0.6
            self._add(s, t, g)
        elif kind == "pop":
            tt = np.arange(int(0.08 * SR)) / SR
            self._add(np.sin(2 * np.pi * (600 + 2400 * tt / 0.08) * tt) * np.exp(-tt * 40) * 0.4, t, g)

    def bed(self, kind, t0, t1, g=1.0):
        """Ambient loop: 'rain', 'wind', 'crowd'."""
        nn = int((t1 - t0) * SR)
        s = self.rng.standard_normal(nn)
        k = {"rain": 20, "wind": 400, "crowd": 60}[kind]
        s = np.convolve(s, np.ones(k) / k, mode="same")
        if kind == "wind":
            s *= 0.6 + 0.4 * np.sin(np.linspace(0, 6, nn))
            s *= 6
        env = np.minimum(1, np.minimum(np.arange(nn), nn - np.arange(nn)) / (0.2 * SR))
        self._add(s * env * 0.5, t0, g)

    # ---------------------------------------------------------- render
    def _synth(self):
        try:
            import tinysoundfont as tsf
        except ImportError:   # fresh machine: install the renderer (it pulls pyaudio, which we don't need)
            import subprocess, sys
            subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "--no-deps",
                            "tinysoundfont"], check=True)
            import tinysoundfont as tsf
        sfpath = next(p for p in _SF_CANDIDATES if p.endswith(".sf2") and __import__("os").path.exists(p))
        s = tsf.Synth(gain=-3, samplerate=SR)
        sf = s.sfload(sfpath)
        for ch, (bank, prog, drums) in self.programs.items():
            s.program_select(ch, sf, bank, prog, is_drums=drums)
        ev = []
        for t, d, ch, k, v in self.events:
            ev.append((t, 1, ch, k, v))
            ev.append((t + d, 0, ch, k, 0))
        ev.sort(key=lambda e: (e[0], e[1]))
        out = np.zeros((self.N + SR, 2), np.float32)
        pos = 0
        for t, on, ch, k, v in ev:
            i = min(int(t * SR), self.N + SR - 1)
            if i > pos:
                out[pos:i] = np.frombuffer(s.generate(i - pos), dtype=np.float32).reshape(-1, 2)
                pos = i
            (s.noteon(ch, k, v) if on else s.noteoff(ch, k))
        if pos < len(out):
            out[pos:] = np.frombuffer(s.generate(len(out) - pos), dtype=np.float32).reshape(-1, 2)
        return out[: self.N].astype(np.float64)

    @staticmethod
    def _reverb(x, seconds=1.4, wet=0.22):
        n = int(seconds * SR)
        r = np.random.default_rng(3)
        tt = np.arange(n) / SR
        L = len(x) + n
        size = 1 << (L - 1).bit_length()
        y = np.zeros((len(x), 2))
        for c in range(2):
            ir = r.standard_normal(n) * np.exp(-tt * 4.5)
            ir = np.convolve(ir, np.ones(8) / 8, mode="same")      # darker tail
            ir[: int(0.012 * SR)] = 0                              # pre-delay
            ir /= np.sqrt(np.sum(ir ** 2))
            wetc = np.fft.irfft(np.fft.rfft(x[:, c], size) * np.fft.rfft(ir, size), size)[: len(x)]
            y[:, c] = x[:, c] * (1 - wet) + wetc * wet * 1.6
        return y

    def save(self, path, fade=0.5):
        mus = self._synth() if self.events else np.zeros((self.N, 2))
        mus = self._reverb(mus)
        pk = np.max(np.abs(mus)) + 1e-9
        mus = mus / pk * 0.75
        mix = mus + self.fx
        fo = int(fade * SR)
        if fo:
            mix[-fo:] *= np.linspace(1, 0.35, fo)[:, None]
        mix = np.tanh(mix * 1.15)
        mix /= np.max(np.abs(mix)) + 1e-9
        pcm = (mix * 0.89 * 32767).astype(np.int16)
        with wave.open(path, "wb") as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes(pcm.tobytes())


if __name__ == "__main__":   # demo: render every carol in two styles to /home/claude/video/music_demo.wav
    m = Mix(70)
    t = 0.0
    for name, sty, bpm in [("jingle_bells", "jolly", 150), ("deck_the_halls", "sneaky", 140),
                           ("we_wish_you", "jolly", 160), ("carol_of_the_bells", "tension", 150),
                           ("silent_night", "musicbox", 72), ("god_rest_ye", "sneaky", 150),
                           ("joy_to_the_world", "triumph", 110), ("jingle_bells", "musicbox", 90)]:
        m.cue(name, t, t + 8.5, style=sty, bpm=bpm, minor=(name == "jingle_bells" and sty == "musicbox"))
        t += 8.75
    m.save("/home/claude/video/music_demo.wav")
    print("demo ok")
