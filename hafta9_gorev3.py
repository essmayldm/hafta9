# ============================================================================
# Hafta 9 Laboratuvarı - Görev 3: Vigenère Arayüzü
# Öğrenci Adı Soyadı : Esma Yıldırım
# Öğrenci Numarası   : 20253004004
# Ders               : Python ile Programlama
# Tarih              : 29.11.2026
# Açıklama           : Hafta 8 vigenere(metin, anahtar, yon) fonksiyonunu
#                      import eden Tkinter arayüzü. Anahtar doğrulama ve
#                      <Return> kısayolu içerir. Liste/sözlük içermez.
# ============================================================================

import tkinter as tk
from tkinter import messagebox
from vigenere_model import vigenere


class VigenereArayuzu:
    """Vigenère şifreleme ve çözme arayüzünü sağlayan Tkinter sınıfı."""

    def __init__(self):
        # Ana pencereyi, değişkenleri, arayüzü ve Enter tuşu bağlamasını kurar.
        self.p = tk.Tk()
        self.p.title("Vigenère Şifreleme")
        self.p.resizable(False, False)

        self.metin_var = tk.StringVar()
        self.anahtar_var = tk.StringVar()
        self.sonuc_var = tk.StringVar(value="")

        self.bilesenleri_olustur()
        self.p.bind("<Return>", self.enter_ile_sifrele)

    def bilesenleri_olustur(self):
        # Metin/anahtar girişleri, Şifrele/Çöz düğmeleri ve sonuç etiketini grid ile yerleştirir.
        tk.Label(self.p, text="Metin:").grid(
            row=0, column=0, padx=(12, 6), pady=(12, 6), sticky="e"
        )
        self.metin_giris = tk.Entry(self.p, textvariable=self.metin_var, width=28)
        self.metin_giris.grid(
            row=0, column=1, columnspan=2, padx=(6, 12), pady=(12, 6), sticky="we"
        )

        tk.Label(self.p, text="Anahtar:").grid(
            row=1, column=0, padx=(12, 6), pady=6, sticky="e"
        )
        self.anahtar_giris = tk.Entry(self.p, textvariable=self.anahtar_var, width=28)
        self.anahtar_giris.grid(
            row=1, column=1, columnspan=2, padx=(6, 12), pady=6, sticky="we"
        )

        self.sifrele_dugme = tk.Button(
            self.p, text="Şifrele", width=12, command=lambda: self.islem_yap(1)
        )
        self.sifrele_dugme.grid(row=2, column=1, padx=(6, 4), pady=8)

        self.coz_dugme = tk.Button(
            self.p, text="Çöz", width=12, command=lambda: self.islem_yap(-1)
        )
        self.coz_dugme.grid(row=2, column=2, padx=(4, 12), pady=8)

        self.sonuc_etiket = tk.Label(
            self.p, textvariable=self.sonuc_var, fg="navy", width=36, anchor="w"
        )
        self.sonuc_etiket.grid(
            row=3, column=0, columnspan=3, padx=12, pady=(4, 12), sticky="we"
        )

    def enter_ile_sifrele(self, olay):
        # Enter (<Return>) tuşuna basıldığında şifreleme işlemini tetikler.
        self.islem_yap(1)

    def islem_yap(self, yon):
        # Metin ve anahtarı alır; vigenere fonksiyonu ile şifreler veya çözer.
        metin = self.metin_var.get()
        anahtar = self.anahtar_var.get().strip()
        try:
            sonuc = vigenere(metin, anahtar, yon)
        except ValueError as hata:
            messagebox.showerror("Geçersiz Anahtar", str(hata))
            return

        self.sonuc_var.set(sonuc)

    def baslat(self):
        # Pencere olay döngüsünü başlatır.
        self.p.mainloop()


if __name__ == "__main__":
    uygulama = VigenereArayuzu()
    uygulama.baslat()
