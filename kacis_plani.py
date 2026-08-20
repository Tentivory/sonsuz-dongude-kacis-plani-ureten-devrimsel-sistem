#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SONSUZ DÖNGÜDE KAÇIŞ PLANI ÜRETEN DEVRİMSEL SİSTEM
===================================================
Bu kod, insanlığın en derin varoluşsal krizini çözer.
Kaçış planı üretmek. Ama sonsuz. Çünkü bir plan yetmez.
Hiçbir zaman yetmez.

Uyarı: Bu yazılımı çalıştırdığınızda geri dönüş yoktur.
Zamanı geri alamazsınız. Çünkü zaman makinesi değiliz.
Sadece kaçış planı üretiyoruz. Sonsuz.
"""

import time
import random
import sys

# Gizli not: Bu satır aslında bir şey söylemiyor. Hiçbir şey.
# Ama eğer base64 decode ederseniz... hayır etmeyin. Etmeyin diyorum.
# "b3pndXJsdWs=" sadece bir rastgele string. Ciddiyim.

PLANLAR = [
    "1. Kapıyı aç. 2. Dışarı çık. 3. Koş. 4. Nereye? Bilmiyorum. 5. Tekrar dene.",
    "Önce kahve iç. Sonra düşün. Sonra unut. Sonra tekrar kahve iç. Sonsuza kadar.",
    "Pencereyi aç. Rüzgarı hisset. Rüzgarın seni götürmesine izin ver. Ama rüzgar yoksa otur.",
    "Kendine 'ben kaçıyorum' de. Sonra ayna karşısında tekrarla. 47 kez. Sonra vazgeç.",
    "Plan A: Kaç. Plan B: Plan A'yı uygula. Plan C: Plan B'yi unut. Plan D: Plan A'ya dön.",
    "Ayakkabılarını ters giy. Böylece kimse seni takip edemez. Çünkü ayak izlerin ters.",
    "Bir mektup yaz. 'Ben gittim' de. Sonra mektubu yak. Sonra küllerini de yak. Sonra kendini de... hayır.",
    "Zamanı dondur. (Nasıl? Bilmiyoruz. Ama dene.) Sonra yavaşça uzaklaş.",
    "Herkese 'ben buradayım' de. Böylece kimse fark etmez ki aslında yoksun.",
    "Sonsuz döngüye gir. Çünkü en iyi kaçış, kaçışın kendisinden kaçmaktır."
]

def uret_plan():
    """Birkaç tane daha absürt plan ekle ki sistem hep taze kalsın."""
    ekstra = [
        f"Adım {random.randint(1,999)}: Rastgele bir yöne bak. O yön senin yeni evin.",
        f"{random.choice(['Kuzey', 'Güney', 'Doğu', 'Batı', 'Yukarı', 'Aşağı'])} yönüne doğru {random.randint(3,42)} adım at. Dur. Tekrar et.",
        "Kendini bir buluta benzet. Bulutlar kaçar mı? Hayır. Onlar sadece dağılır. Sen de dağıl.",
        "Telefonunu kapat. Sonra aç. Sonra kapat. Bu bir kaçış planı mı? Hayır. Ama hissiyat var."
    ]
    return random.choice(PLANLAR + ekstra)

def ana_dongu():
    print("=" * 60)
    print("  SONSUZ DÖNGÜDE KAÇIŞ PLANI ÜRETEN DEVRİMSEL SİSTEM")
    print("  Versiyon: 0.0.∞ (Sonsuz Beta)")
    print("  Durum: ÇALIŞIYOR. DURDURULAMAZ. KAÇILAMAZ.")
    print("=" * 60)
    print("\nSistem başlatılıyor... Lütfen bekleyin. Veya beklemeyin. Fark etmez.\n")
    time.sleep(2)
    
    sayac = 1
    while True:
        print(f"\n--- KAÇIŞ PLANI #{sayac} ---")
        print(uret_plan())
        print("-" * 40)
        print("Bu plan yeterli mi? Hayır. Bir sonraki plan üretiliyor...")
        time.sleep(random.uniform(1.5, 3.5))
        sayac += 1
        
        if sayac % 10 == 0:
            print("\n*** SİSTEM NOTU: Hâlâ buradasın. Hâlâ kaçıyorsun. Hâlâ aynı yerdesin. ***\n")
            time.sleep(1)

if __name__ == "__main__":
    try:
        ana_dongu()
    except KeyboardInterrupt:
        print("\n\nSistem: 'Ctrl+C ile kaçmaya çalıştığını gördüm. Komik. Ama döngü devam ediyor...'")
        print("Gerçek kaçış yok. Sadece daha fazla plan var.")
        print("Güle güle... veya kal. Fark etmez.")
        # Sonsuz döngüden çıkmak isteyenler için sahte çıkış
        sys.exit(0)
