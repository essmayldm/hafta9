# ============================================================================
# Hafta 9 Laboratuvarı - Görev 4: Çizim Tahtası
# Öğrenci Adı Soyadı : Esma Yıldırım
# Öğrenci Numarası   : 20253004004
# Ders               : Python ile Programlama
# Tarih              : 29.11.2026
# Açıklama           : 420x220 Canvas üzerinde serbest çizim uygulaması.
#                      Üst Frame içinde renk Radiobutton'ları, kalınlık Scale
#                      ve Temizle düğmesi; altta parça sayısı etiketi bulunur.
# ============================================================================

import tkinter as tk


class CizimTahtasi:
    """Fare ile Canvas üzerine serbest çizim yapılabilen pencere sınıfı."""

    def __init__(self):
        # Ana pencereyi, çizim durumunu ve arayüz bileşenlerini başlatır.
        self.p = tk.Tk()
        self.p.title("Çizim Tahtası")
        self.p.resizable(False, False)

        self.renk_var = tk.StringVar(value="black")
        self.kalinlik_var = tk.IntVar(value=6)
        self.sayac_var = tk.StringVar(value="0 çizgi")

        self.son_x = None
        self.son_y = None
        self.parca_sayisi = 0

        self.bilesenleri_olustur()

    def bilesenleri_olustur(self):
        # Üst kontrol çerçevesini, Canvas alanını ve alt sayaç etiketini pack ile yerleştirir.
        ust_cerceve = tk.Frame(self.p)
        ust_cerceve.pack(padx=10, pady=(8, 4), fill=tk.X)

        tk.Radiobutton(
            ust_cerceve, text="Siyah", variable=self.renk_var, value="black"
        ).pack(side=tk.LEFT, padx=4)
        tk.Radiobutton(
            ust_cerceve, text="Kırmızı", variable=self.renk_var, value="red"
        ).pack(side=tk.LEFT, padx=4)
        tk.Radiobutton(
            ust_cerceve, text="Mavi", variable=self.renk_var, value="blue"
        ).pack(side=tk.LEFT, padx=4)

        self.kalinlik_olcek = tk.Scale(
            ust_cerceve,
            from_=1,
            to=10,
            orient=tk.HORIZONTAL,
            variable=self.kalinlik_var,
            length=100,
        )
        self.kalinlik_olcek.pack(side=tk.LEFT, padx=8)

        self.temizle_dugme = tk.Button(
            ust_cerceve, text="Temizle", command=self.temizle
        )
        self.temizle_dugme.pack(side=tk.RIGHT, padx=4)

        self.tuval = tk.Canvas(
            self.p, width=420, height=220, bg="white", highlightthickness=1
        )
        self.tuval.pack(padx=12, pady=4)

        self.tuval.bind("<Button-1>", self.cizime_basla)
        self.tuval.bind("<B1-Motion>", self.cizim_surdur)
        self.tuval.bind("<ButtonRelease-1>", self.cizimi_bitir)

        self.sayac_etiket = tk.Label(self.p, textvariable=self.sayac_var)
        self.sayac_etiket.pack(pady=(4, 10))

    def cizime_basla(self, olay):
        # Sol fare tuşuna basıldığında başlangıç noktasını kaydeder.
        self.son_x = olay.x
        self.son_y = olay.y

    def cizim_surdur(self, olay):
        # Fare sürüklenirken son noktadan yeni noktaya çizgi ekler ve sayacı günceller.
        if self.son_x is None or self.son_y is None:
            self.son_x = olay.x
            self.son_y = olay.y
            return

        self.tuval.create_line(
            self.son_x,
            self.son_y,
            olay.x,
            olay.y,
            fill=self.renk_var.get(),
            width=self.kalinlik_var.get(),
            capstyle=tk.ROUND,
            smooth=True,
        )
        self.son_x = olay.x
        self.son_y = olay.y
        self.parca_sayisi += 1
        self.sayac_var.set(f"{self.parca_sayisi} çizgi")

    def cizimi_bitir(self, olay):
        # Fare tuşu bırakıldığında son çizim koordinatlarını sıfırlar.
        self.son_x = None
        self.son_y = None

    def temizle(self):
        # Canvas üzerindeki tüm çizimleri siler ve parça sayacını sıfırlar.
        self.tuval.delete("all")
        self.parca_sayisi = 0
        self.sayac_var.set("0 çizgi")

    def baslat(self):
        # Pencere olay döngüsünü başlatır.
        self.p.mainloop()


if __name__ == "__main__":
    uygulama = CizimTahtasi()
    uygulama.baslat()
