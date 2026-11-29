# ============================================================================
# Hafta 9 Laboratuvarı - Görev 1: Sıcaklık Dönüştürücü
# Öğrenci Adı Soyadı : Esma Yıldırım
# Öğrenci Numarası   : 20253004004
# Ders               : Python ile Programlama
# Tarih              : 29.11.2026
# Açıklama           : Tkinter ile sıcaklık dönüştürücü arayüzü. Grid
#                      yerleşimi, StringVar get/set ve hatalı girişlerde
#                      messagebox.showerror kullanır. Liste/sözlük içermez.
# ============================================================================

import tkinter as tk
from tkinter import messagebox
from sicaklik_model import SicaklikModeli


class SicaklikDonusturucu:
    """Santigrat ve Fahrenhayt dönüşümü yapan Tkinter pencere sınıfı."""

    def __init__(self):
        # Pencereyi, model nesnesini, değişkenleri ve arayüz bileşenlerini kurar.
        self.p = tk.Tk()
        self.p.title("Sıcaklık")
        self.p.resizable(False, False)

        self.model = SicaklikModeli()
        self.girdi_var = tk.StringVar()
        self.sonuc_var = tk.StringVar(value="")

        self.bilesenleri_olustur()

    def bilesenleri_olustur(self):
        # Giriş kutusu, dönüşüm düğmeleri ve sonuç etiketini grid ile yerleştirir.
        self.girdi_kutusu = tk.Entry(
            self.p, textvariable=self.girdi_var, width=14, justify="center"
        )
        self.girdi_kutusu.grid(row=0, column=0, columnspan=2, padx=12, pady=(12, 8))

        self.c_f_dugme = tk.Button(
            self.p,
            text="°C → °F",
            width=10,
            command=lambda: self.donustur("CF"),
        )
        self.c_f_dugme.grid(row=1, column=0, padx=(12, 4), pady=4)

        self.f_c_dugme = tk.Button(
            self.p,
            text="°F → °C",
            width=10,
            command=lambda: self.donustur("FC"),
        )
        self.f_c_dugme.grid(row=1, column=1, padx=(4, 12), pady=4)

        self.sonuc_etiket = tk.Label(
            self.p, textvariable=self.sonuc_var, fg="blue", width=24
        )
        self.sonuc_etiket.grid(row=2, column=0, columnspan=2, padx=12, pady=(8, 12))

    def donustur(self, yon):
        # Girilen sıcaklığı seçilen yöne göre dönüştürür; geçersizse hata gösterir.
        try:
            deger = self.model.dogrula(self.girdi_var.get())
        except ValueError:
            messagebox.showerror("Hatalı Giriş", "Lütfen geçerli bir sayı girin.")
            return

        if yon == "CF":
            sonuc = self.model.c_den_f_ye(deger)
            self.sonuc_var.set(f"{deger:.2f} °C = {sonuc:.2f} °F")
        else:
            sonuc = self.model.f_den_c_ye(deger)
            self.sonuc_var.set(f"{deger:.2f} °F = {sonuc:.2f} °C")

    def baslat(self):
        # Pencere olay döngüsünü başlatır.
        self.p.mainloop()


if __name__ == "__main__":
    uygulama = SicaklikDonusturucu()
    uygulama.baslat()
