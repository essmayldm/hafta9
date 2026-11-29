# ============================================================================
# Hafta 9 Laboratuvarı - Görev 2 Modeli: Vücut Kitle İndeksi (VKİ)
# Öğrenci Adı Soyadı : Esma Yıldırım
# Öğrenci Numarası   : 20253004004
# Ders               : Python ile Programlama
# Tarih              : 29.11.2026
# Açıklama           : Hafta 7 VKI model sınıfını içerir. Kilo (kg) ve
#                      boy (cm) değerlerinden VKİ, kategori ve renk döndürür.
# ============================================================================

import math


class VKI:
    """Vücut Kitle İndeksi hesaplama ve sınıflandırma model sınıfı."""

    def __init__(self, kilo, boy_cm):
        # Kilo (kg) ve boy (cm) değerlerini doğrular ve nesneye kaydeder.
        if not math.isfinite(kilo) or kilo <= 0:
            raise ValueError("Kilo 0'dan büyük geçerli bir sayı olmalıdır.")
        if not math.isfinite(boy_cm) or boy_cm <= 0:
            raise ValueError("Boy 0'dan büyük geçerli bir sayı olmalıdır.")
        self.kilo = float(kilo)
        self.boy_cm = float(boy_cm)

    def hesapla(self):
        # VKİ değerini kg / m^2 formülüyle hesaplar.
        boy_m = self.boy_cm / 100.0
        return self.kilo / (boy_m * boy_m)

    def durum_ve_renk(self):
        # Hesaplanan VKİ değerine göre kategori adını ve etiket rengini döndürür.
        deger = self.hesapla()
        if deger < 18.5:
            return "Zayıf", "blue"
        if deger < 25.0:
            return "Normal", "green"
        if deger < 30.0:
            return "Fazla kilolu", "orange"
        return "Obez", "red"
