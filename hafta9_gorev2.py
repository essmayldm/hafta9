# ============================================================================
# Hafta 9 Laboratuvarı - Görev 2: VKİ Hesaplayıcı
# Öğrenci Adı Soyadı : Esma Yıldırım
# Öğrenci Numarası   : 20253004004
# Ders               : Python ile Programlama
# Tarih              : 29.11.2026
# Açıklama           : Hafta 7 VKI model sınıfını kullanan Tkinter arayüzü.
#                      DoubleVar ve IntVar ile kilo/boy alır; kategori rengini
#                      config(fg=...) ile günceller. Liste/sözlük içermez.
# ============================================================================

import tkinter as tk
from tkinter import messagebox
from vki_model import VKI


class VKIHesaplayici:
    """Vücut Kitle İndeksi hesaplayan Tkinter pencere sınıfı."""

    def __init__(self):
        # Ana pencereyi, Tkinter değişkenlerini ve bileşenleri başlatır.
        self.p = tk.Tk()
        self.p.title("VKİ")
        self.p.resizable(False, False)

        self.kilo_var = tk.DoubleVar(value=70.0)
        self.boy_var = tk.IntVar(value=175)
        self.sonuc_var = tk.StringVar(value="")

        self.bilesenleri_olustur()

    def bilesenleri_olustur(self):
        # Etiketleri, giriş kutusunu, boy ölçeğini ve hesapla düğmesini grid ile yerleştirir.
        tk.Label(self.p, text="Kilo (kg)").grid(
            row=0, column=0, padx=(12, 6), pady=(12, 6), sticky="e"
        )
        self.kilo_giris = tk.Entry(
            self.p, textvariable=self.kilo_var, width=10, justify="right"
        )
        self.kilo_giris.grid(row=0, column=1, padx=(6, 12), pady=(12, 6), sticky="w")

        tk.Label(self.p, text="Boy (cm)").grid(
            row=1, column=0, padx=(12, 6), pady=6, sticky="e"
        )
        self.boy_olcek = tk.Scale(
            self.p,
            from_=140,
            to=210,
            orient=tk.HORIZONTAL,
            variable=self.boy_var,
            length=120,
        )
        self.boy_olcek.grid(row=1, column=1, padx=(6, 12), pady=6, sticky="w")

        self.hesapla_dugme = tk.Button(
            self.p, text="Hesapla", command=self.hesapla, width=12
        )
        self.hesapla_dugme.grid(row=2, column=0, columnspan=2, padx=12, pady=8)

        self.sonuc_etiket = tk.Label(self.p, textvariable=self.sonuc_var, width=24)
        self.sonuc_etiket.grid(row=3, column=0, columnspan=2, padx=12, pady=(4, 12))

    def hesapla(self):
        # Kilo ve boy verilerini okuyup VKI modelini çalıştırır, sonucu renkle yazar.
        try:
            kilo = self.kilo_var.get()
            boy = self.boy_var.get()
            vki_nesnesi = VKI(kilo, boy)
        except (tk.TclError, ValueError):
            messagebox.showerror(
                "Hatalı Giriş", "Lütfen 0'dan büyük geçerli bir kilo değeri girin."
            )
            return

        deger = vki_nesnesi.hesapla()
        durum, renk = vki_nesnesi.durum_ve_renk()
        self.sonuc_var.set(f"VKİ: {deger:.2f} · {durum}")
        self.sonuc_etiket.config(fg=renk)

    def baslat(self):
        # Pencere olay döngüsünü başlatır.
        self.p.mainloop()


if __name__ == "__main__":
    uygulama = VKIHesaplayici()
    uygulama.baslat()
