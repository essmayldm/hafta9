# ============================================================================
# Hafta 9 Laboratuvarı - Bonus: Kesir Hesap Makinesi
# Öğrenci Adı Soyadı : Esma Yıldırım
# Öğrenci Numarası   : 20253004004
# Ders               : Python ile Programlama
# Tarih              : 29.11.2026
# Açıklama           : Hafta 8 Kesir sınıfını model olarak kullanan Tkinter
#                      kesir hesap makinesi. +, -, ×, ÷ işlemleriyle sonucu
#                      sade kesir olarak gösterir; payda 0 ise hata verir.
# ============================================================================

import tkinter as tk
from tkinter import messagebox
from kesir_model import Kesir


class KesirHesapMakinesi:
    """İki kesir arasında dört işlem yapan Tkinter pencere sınıfı."""

    def __init__(self):
        # Ana pencereyi, kesir değişkenlerini ve arayüzü oluşturur.
        self.p = tk.Tk()
        self.p.title("Kesir Hesap Makinesi")
        self.p.resizable(False, False)

        self.pay1_var = tk.StringVar()
        self.payda1_var = tk.StringVar()
        self.pay2_var = tk.StringVar()
        self.payda2_var = tk.StringVar()
        self.sonuc_var = tk.StringVar(value="")

        self.bilesenleri_olustur()

    def bilesenleri_olustur(self):
        # İki kesir giriş alanını, işlem düğmelerini ve sonuç etiketini grid ile yerleştirir.
        tk.Label(self.p, text="1. Kesir:").grid(
            row=0, column=0, padx=(12, 6), pady=(12, 6), sticky="e"
        )
        tk.Entry(self.p, textvariable=self.pay1_var, width=6, justify="center").grid(
            row=0, column=1, padx=4, pady=(12, 6)
        )
        tk.Label(self.p, text="/").grid(row=0, column=2, pady=(12, 6))
        tk.Entry(self.p, textvariable=self.payda1_var, width=6, justify="center").grid(
            row=0, column=3, padx=(4, 12), pady=(12, 6)
        )

        tk.Label(self.p, text="2. Kesir:").grid(
            row=1, column=0, padx=(12, 6), pady=6, sticky="e"
        )
        tk.Entry(self.p, textvariable=self.pay2_var, width=6, justify="center").grid(
            row=1, column=1, padx=4, pady=6
        )
        tk.Label(self.p, text="/").grid(row=1, column=2, pady=6)
        tk.Entry(self.p, textvariable=self.payda2_var, width=6, justify="center").grid(
            row=1, column=3, padx=(4, 12), pady=6
        )

        dugme_cerceve = tk.Frame(self.p)
        dugme_cerceve.grid(row=2, column=0, columnspan=4, padx=12, pady=8)

        tk.Button(
            dugme_cerceve, text="+", width=4, command=lambda: self.islem_yap("+")
        ).pack(side=tk.LEFT, padx=4)
        tk.Button(
            dugme_cerceve, text="−", width=4, command=lambda: self.islem_yap("−")
        ).pack(side=tk.LEFT, padx=4)
        tk.Button(
            dugme_cerceve, text="×", width=4, command=lambda: self.islem_yap("×")
        ).pack(side=tk.LEFT, padx=4)
        tk.Button(
            dugme_cerceve, text="÷", width=4, command=lambda: self.islem_yap("÷")
        ).pack(side=tk.LEFT, padx=4)

        self.sonuc_etiket = tk.Label(
            self.p, textvariable=self.sonuc_var, fg="blue", width=26
        )
        self.sonuc_etiket.grid(row=3, column=0, columnspan=4, padx=12, pady=(4, 12))

    def kesir_oku(self, pay_var, payda_var):
        # StringVar'lardan tam sayı pay/payda değerlerini okur ve Kesir nesnesi döndürür.
        pay_metni = pay_var.get().strip()
        payda_metni = payda_var.get().strip()
        if not pay_metni or not payda_metni:
            raise ValueError("Lütfen tüm pay ve payda alanlarını tam sayı olarak girin.")
        pay = int(pay_metni)
        payda = int(payda_metni)
        return Kesir(pay, payda)

    def islem_yap(self, sembol):
        # Seçilen işlemi iki kesir üzerinde uygular ve sade sonucu ekrana yazar.
        try:
            k1 = self.kesir_oku(self.pay1_var, self.payda1_var)
            k2 = self.kesir_oku(self.pay2_var, self.payda2_var)
            if sembol == "+":
                sonuc = k1 + k2
            elif sembol == "−":
                sonuc = k1 - k2
            elif sembol == "×":
                sonuc = k1 * k2
            else:
                sonuc = k1 / k2
        except (ValueError, ZeroDivisionError) as hata:
            messagebox.showerror("Hatalı İşlem", str(hata))
            return

        self.sonuc_var.set(f"{k1} {sembol} {k2} = {sonuc}")

    def baslat(self):
        # Pencere olay döngüsünü başlatır.
        self.p.mainloop()


if __name__ == "__main__":
    uygulama = KesirHesapMakinesi()
    uygulama.baslat()
