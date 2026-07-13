# =========================================================
# KUZEM Kafe Kasa Sistemi - Ödev 1
# Konular: input, strip, title, isdigit, len, dilimleme,
#          upper, f-string (:.2f), if/elif/else, iç içe koşul
# =========================================================

print("=" * 40)
print("      KUZEM KAFE'YE HOŞ GELDİNİZ")
print("=" * 40)

# ---------- 1) MÜŞTERİ KAYDI ----------
ad = input("Adınız ve soyadınız: ").strip().title()
if ad == "":
    ad = "Misafir"
    print("İsim girilmedi, 'Misafir' olarak devam ediliyor.")

# ---------- 2) TELEFON DOĞRULAMA + 3) MÜŞTERİ KODU ----------
telefon = input("Telefon numaranız (10 hane, örn 5551112233): ").strip()

if telefon.isdigit() and len(telefon) == 10:
    # Adın ilk 3 harfi (dilimleme) + telefonun son 2 hanesi
    musteri_kodu = ad[:3].upper() + telefon[-2:]
else:
    print("Telefon kaydedilemedi.")
    musteri_kodu = ad[:3].upper() + "00"

print(f"Müşteri kodunuz: {musteri_kodu}")

# ---------- 4) MENÜ ----------
urun1 = "Türk Kahvesi"
fiyat1 = 85.00
urun2 = "Latte"
fiyat2 = 120.00
urun3 = "Cheesecake"
fiyat3 = 180.00
urun4 = "Serpme Kahvaltı"
fiyat4 = 250.00

print("\n----------- MENÜ -----------")
print(f"1) {urun1} - {fiyat1:.2f} TL")
print(f"2) {urun2} - {fiyat2:.2f} TL")
print(f"3) {urun3} - {fiyat3:.2f} TL")
print(f"4) {urun4} - {fiyat4:.2f} TL")
print("----------------------------\n")

# ---------- 5) SİPARİŞ (3 ürün) ----------
toplam = 0.0

# 1. ürün
secim1 = input("1. ürünün numarası: ").strip()
if secim1 == "1":
    toplam = toplam + fiyat1
    print(f"{urun1} eklendi.")
elif secim1 == "2":
    toplam = toplam + fiyat2
    print(f"{urun2} eklendi.")
elif secim1 == "3":
    toplam = toplam + fiyat3
    print(f"{urun3} eklendi.")
elif secim1 == "4":
    toplam = toplam + fiyat4
    print(f"{urun4} eklendi.")
else:
    print("Geçersiz ürün numarası")

# 2. ürün
secim2 = input("2. ürünün numarası: ").strip()
if secim2 == "1":
    toplam = toplam + fiyat1
    print(f"{urun1} eklendi.")
elif secim2 == "2":
    toplam = toplam + fiyat2
    print(f"{urun2} eklendi.")
elif secim2 == "3":
    toplam = toplam + fiyat3
    print(f"{urun3} eklendi.")
elif secim2 == "4":
    toplam = toplam + fiyat4
    print(f"{urun4} eklendi.")
else:
    print("Geçersiz ürün numarası")

# 3. ürün
secim3 = input("3. ürünün numarası: ").strip()
if secim3 == "1":
    toplam = toplam + fiyat1
    print(f"{urun1} eklendi.")
elif secim3 == "2":
    toplam = toplam + fiyat2
    print(f"{urun2} eklendi.")
elif secim3 == "3":
    toplam = toplam + fiyat3
    print(f"{urun3} eklendi.")
elif secim3 == "4":
    toplam = toplam + fiyat4
    print(f"{urun4} eklendi.")
else:
    print("Geçersiz ürün numarası")

print(f"\nAra toplam: {toplam:.2f} TL")

# ---------- 6) KADEMELİ İNDİRİM (İÇ İÇE KOŞUL) ----------
ogrenci = input("Öğrenci misiniz? (E/H): ").strip().upper()

if toplam >= 500:
    if ogrenci == "E":
        indirim_orani = 20      # %15 + %5 öğrenci
    else:
        indirim_orani = 15
elif toplam >= 300:
    if ogrenci == "E":
        indirim_orani = 15      # %10 + %5 öğrenci
    else:
        indirim_orani = 10
else:
    if ogrenci == "E":
        indirim_orani = 5       # %0 + %5 öğrenci
    else:
        indirim_orani = 0

# ---------- BONUS: KUPON KODU ----------
kupon = input("Kupon kodunuz (yoksa boş geçin): ").strip().upper()
if kupon == "KUZEM10":
    indirim_orani = indirim_orani + 10
    print("Kupon uygulandı: ekstra %10 indirim!")
elif kupon == "":
    print("Kupon kullanılmadı.")
else:
    print("Geçersiz kupon")

indirim_tutari = toplam * indirim_orani / 100
odenecek = toplam - indirim_tutari

print(f"İndirim oranı: %{indirim_orani}")
print(f"Ödenecek tutar: {odenecek:.2f} TL")

# ---------- 7) ÖDEME ----------
para_ustu = 0.0
odeme_turu = ""     # boş kalırsa fiş yazdırılmayacak

secim = input("\nÖdeme türü seçin (1-Nakit / 2-Kart): ").strip()
if secim == "1":
    verilen = float(input("Verilen para (TL): "))
    if verilen >= odenecek:
        para_ustu = verilen - odenecek
        odeme_turu = "nakit"
    else:
        print("Yetersiz ödeme!")
elif secim == "2":
    print("Ödeme onaylandı")
    odeme_turu = "kart"
else:
    print("Geçersiz seçim! Fiş yazdırılmayacak.")

# ---------- 8) FİŞ ----------
if odeme_turu != "":
    # BONUS: baş harfler ("Ayşe Yılmaz" -> "A.Y.")
    parcalar = ad.split()
    if len(parcalar) >= 2:
        bas_harfler = parcalar[0][0] + "." + parcalar[1][0] + "."
    else:
        bas_harfler = parcalar[0][0] + "."

    print()
    print("=" * 32)
    print("        KUZEM KAFE FİŞİ")
    print("=" * 32)
    print(f"Müşteri      : {bas_harfler}")
    print(f"Müşteri Kodu : {musteri_kodu}")
    print(f"Ara Toplam   : {toplam:.2f} TL")
    print(f"İndirim (%{indirim_orani}) : {indirim_tutari:.2f} TL")
    print(f"Ödenecek     : {odenecek:.2f} TL")
    if odeme_turu == "nakit":
        print(f"Para Üstü    : {para_ustu:.2f} TL")
    print("=" * 32)
    print("Bizi tercih ettiğiniz için teşekkürler!")