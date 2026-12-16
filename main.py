# Restoran Sipariş ve Hesap Bölüşme Uygulaması
# Siparişleri kişilere göre kaydeder, ortak yemekleri eşit böler,
# servis ücretini ekler ve herkesin ödeyeceği tutarı yazdırır.

# ---------- 1. MENÜ ----------
# İki liste: aynı sıradaki yemek ve fiyat birbirine karşılık gelir
menu_isimleri = ["Mercimek Çorbası", "Kelle Paça Çorba" , "Karışık Izgara", "Adana Kebap",
                 "Kuşbaşılı Kaşarlı Pide", "Salata", "Baklava", "Ayran", "Kola", "Soda", "Çay"]
menu_fiyatlari = [80, 190, 320, 280, 350, 90, 150, 30, 45, 35, 20]

print("=== Restoran Sipariş ve Hesap Bölüşme ===")

# ---------- 2. KİŞİLERİ AL ----------
kisi_sayisi = 0
while kisi_sayisi < 1:
    try:
        kisi_sayisi = int(input("Kaç kişisiniz? "))
    except ValueError:
        print("Lütfen sayı girin!")

kisiler = []     # kişilerin isimleri
odenecek = []    # her kişinin yemek toplamı (aynı sırada)
for i in range(kisi_sayisi):
    isim = input(str(i + 1) + ". kişinin adı: ")
    kisiler.append(isim)
    odenecek.append(0)

# ---------- 3. SİPARİŞLERİ AL ----------
siparis_listesi = []   # ekrana yazdırmak için sipariş özetleri

while True:
    print("\n--- MENÜ ---")
    for i in range(len(menu_isimleri)):
        print(str(i + 1) + ". " + menu_isimleri[i] + " - " + str(menu_fiyatlari[i]) + " TL")
    print("0. Siparişi bitir")

    try:
        secim = int(input("Yemek numarası: "))
        if secim == 0:
            break
        if secim < 1 or secim > len(menu_isimleri):
            print("Böyle bir yemek yok!")
            continue

        adet = int(input("Adet: "))
        if adet < 1:
            print("Adet en az 1 olmalı!")
            continue

        print("Kişiler:")
        for i in range(len(kisiler)):
            print(str(i + 1) + ". " + kisiler[i])
        kimler = input("Kimler için? (örn: 1 veya 1,3 veya hepsi): ")

        # Seçilen kişilerin numaralarını listeye koy
        secilenler = []
        if kimler.strip().lower() == "hepsi":
            for i in range(len(kisiler)):
                secilenler.append(i)
        else:
            for parca in kimler.split(","):
                numara = int(parca) - 1
                if numara < 0 or numara >= len(kisiler):
                    print("Geçersiz kişi numarası!")
                    secilenler = []
                    break
                if numara not in secilenler:
                    secilenler.append(numara)

        if len(secilenler) == 0:
            continue

    except ValueError:
        print("Lütfen geçerli bir sayı girin!")
        continue

    # Tutarı hesapla ve seçilen kişilere eşit böl
    tutar = menu_fiyatlari[secim - 1] * adet
    pay = tutar / len(secilenler)
    for numara in secilenler:
        odenecek[numara] = odenecek[numara] + pay

    isimler = ""
    for numara in secilenler:
        isimler = isimler + kisiler[numara] + " "
    siparis_listesi.append(str(adet) + " x " + menu_isimleri[secim - 1] + " = " + str(tutar) + " TL (" + isimler.strip() + ")")
    print("Eklendi!")

# ---------- 4. SERVİS ÜCRETİ ----------
servis_orani = -1
while servis_orani < 0:
    try:
        servis_orani = float(input("\nServis ücreti yüzdesi (örn: 10): "))
    except ValueError:
        print("Lütfen sayı girin!")

# ---------- 5. HESABI YAZDIR ----------
print("\n========== SİPARİŞLER ==========")
for satir in siparis_listesi:
    print(satir)

print("\n========== KİŞİ BAŞI HESAP ==========")
ara_toplam = 0
for i in range(len(kisiler)):
    servis = odenecek[i] * servis_orani / 100
    toplam = odenecek[i] + servis
    ara_toplam = ara_toplam + odenecek[i]
    print(f"{kisiler[i]}: {odenecek[i]:.2f} TL + servis {servis:.2f} TL = {toplam:.2f} TL")

genel_servis = ara_toplam * servis_orani / 100
print("\n------------------------------")
print(f"Ara toplam: {ara_toplam:.2f} TL")
print(f"Servis (%{servis_orani:g}): {genel_servis:.2f} TL")
print(f"GENEL TOPLAM: {ara_toplam + genel_servis:.2f} TL")
