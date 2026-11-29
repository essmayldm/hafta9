# ============================================================================
# Hafta 9 Laboratuvarı - Bonus Modeli: Kesir Sınıfı
# Öğrenci Adı Soyadı : Esma Yıldırım
# Öğrenci Numarası   : 20253004004
# Ders               : Python ile Programlama
# Tarih              : 29.11.2026
# Açıklama           : Hafta 8 Kesir sınıfını içerir. Kesirleri sadeleştirir
#                      ve dört işlem operatörlerini destekler.
# ============================================================================

import math


class Kesir:
    """Pay ve paydadan oluşan sadeleşebilir kesir model sınıfı."""

    def __init__(self, pay, payda=1):
        # Pay ve paydayı doğrular, işareti düzenler ve EBOB ile sadeleştirir.
        if payda == 0:
            raise ZeroDivisionError("Payda 0 olamaz.")
        if payda < 0:
            pay = -pay
            payda = -payda
        ebob = math.gcd(abs(pay), payda)
        self.pay = pay // ebob
        self.payda = payda // ebob

    def __add__(self, diger):
        # İki kesri toplar ve sade yeni bir Kesir döndürür.
        yeni_pay = self.pay * diger.payda + diger.pay * self.payda
        yeni_payda = self.payda * diger.payda
        return Kesir(yeni_pay, yeni_payda)

    def __sub__(self, diger):
        # İlk kesirden ikinci kesri çıkarır ve sade yeni bir Kesir döndürür.
        yeni_pay = self.pay * diger.payda - diger.pay * self.payda
        yeni_payda = self.payda * diger.payda
        return Kesir(yeni_pay, yeni_payda)

    def __mul__(self, diger):
        # İki kesri çarpar ve sade yeni bir Kesir döndürür.
        return Kesir(self.pay * diger.pay, self.payda * diger.payda)

    def __truediv__(self, diger):
        # İlk kesri ikinci kesre böler; bölen 0 ise hata fırlatır.
        if diger.pay == 0:
            raise ZeroDivisionError("Sıfır değerindeki kesre bölme yapılamaz.")
        return Kesir(self.pay * diger.payda, self.payda * diger.pay)

    def __str__(self):
        # Kesri okunabilir sade metin biçiminde döndürür.
        if self.payda == 1:
            return str(self.pay)
        return f"{self.pay}/{self.payda}"
