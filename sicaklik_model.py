# ============================================================================
# Hafta 9 Laboratuvarı - Görev 1 Modeli: Sıcaklık Dönüştürücü
# Öğrenci Adı Soyadı : Esma Yıldırım
# Öğrenci Numarası   : 20253004004
# Ders               : Python ile Programlama
# Tarih              : 29.11.2026
# Açıklama           : Santigrat ve Fahrenhayt sıcaklık birimleri arasında
#                      dönüşüm yapan model sınıfını içerir.
# ============================================================================

import math


class SicaklikModeli:
    """Sıcaklık dönüşüm hesaplamalarını gerçekleştiren model sınıfı."""

    def dogrula(self, deger_metni):
        # Metin biçimindeki girdiyi kontrol eder ve sonlu bir float döndürür.
        temiz = deger_metni.strip().replace(",", ".")
        if not temiz:
            raise ValueError("Lütfen bir sıcaklık değeri girin.")
        deger = float(temiz)
        if not math.isfinite(deger):
            raise ValueError("Geçerli bir sayısal sıcaklık değeri girin.")
        return deger

    def c_den_f_ye(self, santigrat):
        # Santigrat değerini Fahrenhayt birimine dönüştürür.
        return santigrat * 9.0 / 5.0 + 32.0

    def f_den_c_ye(self, fahrenhayt):
        # Fahrenhayt değerini Santigrat birimine dönüştürür.
        return (fahrenhayt - 32.0) * 5.0 / 9.0
