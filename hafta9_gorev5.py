# ============================================================================
# Hafta 9 Laboratuvarı - Görev 5: Hedefi Vur Oyunu
# Öğrenci Adı Soyadı : Esma Yıldırım
# Öğrenci Numarası   : 20253004004
# Ders               : Python ile Programlama
# Tarih              : 29.11.2026
# Açıklama           : Oyun model sınıfını kullanan Tkinter Hedefi Vur oyunu.
#                      Canvas üzerinde hedef çizer, tıklamada isabet kontrolü
#                      yapar ve after(1000, ...) ile süreyi yönetir.
# ============================================================================

import tkinter as tk
from tkinter import messagebox
from oyun_model import Oyun


class HedefiVurPenceresi:
    """Hedefi Vur oyununun görsel arayüzünü ve zamanlayıcısını yöneten sınıf."""

    def __init__(self):
        # Ana pencereyi, Oyun modelini, durum değişkenini ve arayüzü kurar.
        self.p = tk.Tk()
        self.p.title("Hedefi Vur")
        self.p.resizable(False, False)

        self.oyun = Oyun(genislik=420, yukseklik=260, yaricap=20, sure=30)
        self.durum_var = tk.StringVar()
        self.zamanlayici_id = None

        self.bilesenleri_olustur()
        self.durum_guncelle()
        self.hedef_ciz()
        self.zamanlayici_id = self.p.after(1000, self.saniye_tik)

    def bilesenleri_olustur(self):
        # Üst durum etiketini ve oyun Canvas'ını pack ile yerleştirir.
        self.durum_etiket = tk.Label(
            self.p, textvariable=self.durum_var, font=("Helvetica", 12, "bold")
        )
        self.durum_etiket.pack(pady=(8, 6))

        self.tuval = tk.Canvas(
            self.p,
            width=self.oyun.genislik,
            height=self.oyun.yukseklik,
            bg="white",
            highlightthickness=1,
        )
        self.tuval.pack(padx=12, pady=(0, 12))
        self.tuval.bind("<Button-1>", self.tuvale_tiklandi)

    def durum_guncelle(self):
        # Puan ve kalan süre metnini StringVar üzerinden günceller.
        self.durum_var.set(
            f"Puan: {self.oyun.puan}   Süre: {self.oyun.kalan_sure} sn"
        )

    def hedef_ciz(self):
        # Canvas'ı temizleyip modeldeki güncel konumda turuncu hedef daireyi çizer.
        self.tuval.delete("all")
        if not self.oyun.aktif:
            return
        x = self.oyun.hedef_x
        y = self.oyun.hedef_y
        r = self.oyun.yaricap
        self.tuval.create_oval(
            x - r, y - r, x + r, y + r, fill="orange", outline="black", width=2
        )

    def tuvale_tiklandi(self, olay):
        # Tıklama koordinatını modele iletir; isabet varsa puanı ve hedefi yeniler.
        if self.oyun.tikla(olay.x, olay.y):
            self.durum_guncelle()
            self.hedef_ciz()

    def saniye_tik(self):
        # Her saniye süreyi azaltır, hedefi kaydırır; süre bitince oyunu sonlandırır.
        devam = self.oyun.saniye_ilerle()
        self.durum_guncelle()
        self.hedef_ciz()

        if devam:
            self.zamanlayici_id = self.p.after(1000, self.saniye_tik)
        else:
            if self.zamanlayici_id is not None:
                self.p.after_cancel(self.zamanlayici_id)
                self.zamanlayici_id = None
            messagebox.showinfo(
                "Süre Bitti", f"Oyun tamamlandı!\nToplam Puanınız: {self.oyun.puan}"
            )

    def baslat(self):
        # Pencere olay döngüsünü başlatır.
        self.p.mainloop()


if __name__ == "__main__":
    uygulama = HedefiVurPenceresi()
    uygulama.baslat()
