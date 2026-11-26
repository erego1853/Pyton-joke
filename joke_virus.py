#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
============================================================
  ULTRA MEGA JOKE VIRUS  (ZARARSIZ ŞAKA PROGRAMI)
============================================================

!!! BU GERÇEK BİR VİRÜS DEĞİLDİR !!!

Bu program SADECE ŞAKA amaçlıdır. Korkutucu görünen efektler gösterir
ama:
  - Hiçbir dosyayı silmez / değiştirmez / okumaz
  - Sisteme hiçbir şey yüklemez, kalıcı olmaz (startup / registry yok)
  - İnterneti / ağı kullanmaz
  - Kendini kopyalamaz, yayılmaz

Her an kapatmak için:  ESC tuşu  veya  Ctrl+C  (ya da Alt+F4)

Kullanım:
    python3 joke_virus.py

Sadece kendi bilgisayarında veya izin verdiğin kişilere şaka yapmak
için kullan. İyi eğlenceler!  :)
============================================================
"""

import random
import sys
import time

try:
    import tkinter as tk
    from tkinter import font as tkfont
except Exception:  # pragma: no cover
    print("Bu program icin 'tkinter' gerekli (cogu Python kurulumunda hazir gelir).")
    sys.exit(1)


# ----------------------------- Ayarlar -------------------------------------
GREEN = "#00ff41"
DARK_GREEN = "#003b00"
RED = "#ff2b2b"
BLACK = "#000000"
WHITE = "#e8e8e8"

MATRIX_CHARS = "01アカサタナハマヤラワ@#$%&*+=<>[]{}ABCDEF0123456789ハ力ツ"

FAKE_STEPS = [
    "root erisimi aliniyor",
    "guvenlik duvari devre disi birakiliyor",
    "sistem dosyalari taraniyor",
    "parolalar sifreleniyor",
    "webcam etkinlestiriliyor",
    "tum klasorler kilitleniyor",
    "yedekler siliniyor",
    "GPU asiri hizlandiriliyor",
    "bios'a baglaniliyor",
    "fidye notu hazirlaniyor",
]

SCARY_LINES = [
    ">>> BAGLANTI KURULDU",
    ">>> HEDEF SISTEM: LOCALHOST",
    ">>> YUK (payload) ENJEKTE EDILIYOR...",
    ">>> KERNEL MODULU YUKLENIYOR...",
    ">>> KULLANICI VERILERI OKUNUYOR...",
    ">>> !!! BU SADECE BIR SAKA !!!",
    ">>> DOSYALARINIZA HICBIR SEY OLMADI :)",
]


class JokeVirus:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("SYSTEM")
        self.root.configure(bg=BLACK)

        # Tam ekran yap ama KACIS yolu her zaman acik
        try:
            self.root.attributes("-fullscreen", True)
        except Exception:
            self.root.geometry("1000x700")

        self.w = self.root.winfo_screenwidth()
        self.h = self.root.winfo_screenheight()

        self.canvas = tk.Canvas(
            self.root, bg=BLACK, highlightthickness=0, width=self.w, height=self.h
        )
        self.canvas.pack(fill="both", expand=True)

        self.mono = tkfont.Font(family="Courier", size=14, weight="bold")
        self.big = tkfont.Font(family="Courier", size=46, weight="bold")

        # --- CIKIS tuslari (her zaman calisir) ---
        for key in ("<Escape>", "<Control-c>"):
            self.root.bind(key, self.quit)
        self.root.protocol("WM_DELETE_WINDOW", self.quit)

        # Kucuk bir yardim yazisi (kapanmayi bilsinler)
        self.hint = self.canvas.create_text(
            self.w // 2, self.h - 18,
            text="( Bu bir SAKA programidir - cikmak icin ESC )",
            fill=DARK_GREEN, font=("Courier", 11),
        )

        self.columns = max(1, self.w // 14)
        self.drops = [random.randint(-40, 0) for _ in range(self.columns)]
        self.running = True
        self.phase = "matrix"
        self.start = time.time()
        self.flash_items = []

        self.root.after(200, self.loop)

    # --------------------------------------------------------------------
    def quit(self, *_):
        self.running = False
        try:
            self.root.destroy()
        except Exception:
            pass

    # --------------------------------------------------------------------
    def loop(self):
        if not self.running:
            return
        elapsed = time.time() - self.start

        if elapsed < 6:
            self.phase = "matrix"
            self.draw_matrix()
        elif elapsed < 16:
            if self.phase != "hack":
                self.phase = "hack"
                self.canvas.delete("all")
                self._hack_log = []
            self.draw_hack()
        elif elapsed < 22:
            if self.phase != "glitch":
                self.phase = "glitch"
            self.draw_glitch()
        else:
            self.phase = "reveal"
            self.draw_reveal()
            return  # reveal kendi kendini yeniler

        self.root.after(60, self.loop)

    # ----------------------------- MATRIX -------------------------------
    def draw_matrix(self):
        self.canvas.delete("rain")
        for i in range(self.columns):
            x = i * 14
            y = self.drops[i] * 18
            ch = random.choice(MATRIX_CHARS)
            self.canvas.create_text(
                x, y, text=ch, fill=GREEN, font=self.mono, tags="rain", anchor="n"
            )
            # arkasinda sonuk bir iz
            self.canvas.create_text(
                x, y - 18, text=random.choice(MATRIX_CHARS),
                fill=DARK_GREEN, font=self.mono, tags="rain", anchor="n"
            )
            if y > self.h and random.random() > 0.975:
                self.drops[i] = random.randint(-20, 0)
            else:
                self.drops[i] += 1
        self.canvas.tag_raise(self.hint)

    # ------------------------------ HACK --------------------------------
    def draw_hack(self):
        if random.random() < 0.5:
            line = random.choice(SCARY_LINES)
        else:
            step = random.choice(FAKE_STEPS)
            pct = random.randint(1, 100)
            bar = "#" * (pct // 4) + "-" * (25 - pct // 4)
            line = f"[{bar}] %{pct:3d}  {step}"

        self._hack_log.append(line)
        self._hack_log = self._hack_log[-30:]

        self.canvas.delete("log")
        y = 40
        for ln in self._hack_log:
            color = RED if "!!!" in ln or "SAKA" in ln else GREEN
            self.canvas.create_text(
                30, y, text=ln, fill=color, font=self.mono, anchor="w", tags="log"
            )
            y += 20
        self.canvas.tag_raise(self.hint)

    # ----------------------------- GLITCH -------------------------------
    def draw_glitch(self):
        self.canvas.delete("all")
        bg = random.choice([BLACK, DARK_GREEN, "#200000", "#000020"])
        self.canvas.configure(bg=bg)
        for _ in range(40):
            x = random.randint(0, self.w)
            y = random.randint(0, self.h)
            txt = "".join(random.choice(MATRIX_CHARS) for _ in range(random.randint(3, 12)))
            self.canvas.create_text(
                x, y, text=txt, fill=random.choice([GREEN, RED, WHITE]),
                font=self.mono, anchor="w",
            )
        # Buyuk korkutucu yazi
        self.canvas.create_text(
            self.w // 2 + random.randint(-6, 6),
            self.h // 2 + random.randint(-6, 6),
            text="SYSTEM COMPROMISED",
            fill=random.choice([RED, GREEN, WHITE]),
            font=self.big,
        )

    # ----------------------------- REVEAL -------------------------------
    def draw_reveal(self):
        if not self.running:
            return
        self.canvas.delete("all")
        self.canvas.configure(bg=BLACK)
        self.canvas.create_text(
            self.w // 2, self.h // 2 - 90,
            text=":)", fill=GREEN, font=("Courier", 90, "bold"),
        )
        self.canvas.create_text(
            self.w // 2, self.h // 2 + 10,
            text="SAKA SAKA!  Bu bir SAKA programiydi.",
            fill=GREEN, font=("Courier", 30, "bold"),
        )
        self.canvas.create_text(
            self.w // 2, self.h // 2 + 60,
            text="Bilgisayarina HICBIR sey olmadi. Her sey guvende.",
            fill=WHITE, font=("Courier", 18),
        )
        self.canvas.create_text(
            self.w // 2, self.h // 2 + 120,
            text="Cikmak icin ESC'e bas.",
            fill=DARK_GREEN, font=("Courier", 16),
        )
        # Hafif yanip sonsun ki hareketli dursun
        self.root.after(500, self.draw_reveal)

    # --------------------------------------------------------------------
    def run(self):
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            self.quit()


def main():
    print(__doc__)
    try:
        input("Baslatmak icin ENTER'a bas (vazgecmek icin Ctrl+C)... ")
    except (EOFError, KeyboardInterrupt):
        print("\nIptal edildi.")
        return
    JokeVirus().run()
    print("Kapatildi. Iyi eglenceler! :)")


if __name__ == "__main__":
    main()
