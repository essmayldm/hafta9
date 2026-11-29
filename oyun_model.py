# ============================================================================
# Hafta 9 Laboratuvarı - Görev 5 Modeli: Hedefi Vur Oyun Modeli
# Öğrenci Adı Soyadı : Esma Yıldırım
# Öğrenci Numarası   : 20253004004
# Ders               : Python ile Programlama
# Tarih              : 29.11.2026
# Açıklama           : Tkinter içermeyen Oyun model sınıfı. Puanı, kalan
#                      süreyi (30 sn), hedef konumunu tutar ve isabeti hesaplar.
# ============================================================================

import math
import random


class Oyun:
    """Hedefi Vur oyununun durumunu ve kurallarını yöneten model sınıfı."""

    def __init__(self, genislik=420, yukseklik=260, yaricap=20, sure=30):
        # Oyun alanını, süreyi ve başlangıç hedef konumunu ayarlar.
        self.genislik = genislik
        self.yukseklik = yukseklik
        self.yaricap = yaricap
        self.puan = 0
        self.kalan_sure = sure
        self.aktif = True
        self.hedef_x = genislik // 2
        self.hedef_y = yukseklik // 2
        self.yeni_hedef()

    def yeni_hedef(self):
        # Hedefi oyun alanı sınırları içinde rastgele yeni bir konuma taşır.
        self.hedef_x = random.randint(self.yaricap, self.genislik - self.yaricap)
        self.hedef_y = random.randint(self.yaricap, self.yukseklik - self.yaricap)

    def isabet_mi(self, x, y):
        # Tıklanan noktanın hedef dairesinin içinde olup olmadığını math.hypot ile kontrol eder.
        mesafe = math.hypot(x - self.hedef_x, y - self.hedef_y)
        return mesafe <= self.yaricap

    def tikla(self, x, y):
        # Oyun aktifken isabet varsa puanı artırır, hedefi taşır ve True döndürür.
        if self.aktif and self.isabet_mi(x, y):
            self.puan += 1
            self.yeni_hedef()
            return True
        return False

    def saniye_ilerle(self):
        # Kalan süreyi 1 saniye azaltır; süre kalırsa hedefi taşır, biterse oyunu durdurur.
        if not self.aktif:
            return False
        if self.kalan_sure > 0:
            self.kalan_sure -= 1
        if self.kalan_sure <= 0:
            self.kalan_sure = 0
            self.aktif = False
            return False
        self.yeni_hedef()
        return True
