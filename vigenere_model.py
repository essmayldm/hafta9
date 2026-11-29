# ============================================================================
# Hafta 9 Laboratuvarı - Görev 3 Modeli: Vigenère Şifreleme Modülü
# Öğrenci Adı Soyadı : Esma Yıldırım
# Öğrenci Numarası   : 20253004004
# Ders               : Python ile Programlama
# Tarih              : 29.11.2026
# Açıklama           : Hafta 8 vigenere(metin, anahtar, yon) fonksiyonunu
#                      içerir. Liste ve sözlük kullanılmamıştır.
# ============================================================================


def anahtar_dogrula(anahtar):
    # Anahtarın boş olmadığını ve yalnızca İngilizce harflerden oluştuğunu doğrular.
    if not anahtar or not anahtar.isalpha():
        raise ValueError("Anahtar boş olamaz ve yalnızca harflerden oluşmalıdır.")
    if not anahtar.isascii():
        raise ValueError("Anahtar yalnızca ASCII harflerden (A-Z, a-z) oluşmalıdır.")


def vigenere(metin, anahtar, yon=1):
    # Metni verilen anahtar ve yöne (1: şifrele, -1: çöz) göre Vigenère ile işler.
    anahtar_dogrula(anahtar)
    if yon not in (1, -1):
        raise ValueError("Yön değeri 1 (şifrele) veya -1 (çöz) olmalıdır.")

    temiz_anahtar = anahtar.upper()
    anahtar_uzunlugu = len(temiz_anahtar)
    anahtar_indeksi = 0
    sonuc = ""

    for karakter in metin:
        if "A" <= karakter <= "Z" or "a" <= karakter <= "z":
            taban = ord("A") if karakter.isupper() else ord("a")
            kaydirma = ord(temiz_anahtar[anahtar_indeksi % anahtar_uzunlugu]) - ord("A")
            yeni_kod = (ord(karakter) - taban + yon * kaydirma) % 26 + taban
            sonuc += chr(yeni_kod)
            anahtar_indeksi += 1
        else:
            sonuc += karakter

    return sonuc
