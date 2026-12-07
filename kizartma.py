#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ebedi Ekmek Kızartma Makinesi - Daha da Ebedi Sürüm
Asla bitmeyen kızartma simülatörü, artık daha yavaş
"""

import time
import random

# Gizli not: bazen sistemler de ekmek gibi kızarmadan bekler
# base64: ZWtkZWsga2l6YXJtYXlhbiBkZW1va3Jhc2kgZ2liaSBiaXIgçZXkgw6dpbGVyaXkgdG9zdCBnaWJp

mesajlar = [
    "Ekmek dilimi makineye yerleştirildi. Kızartma başlıyor...",
    "Isı yükseliyor. Ekmek henüz farkında değil.",
    "Kızartıyor... Kızartıyor... Kızartıyor...",
    "Biraz daha kızarsın mı acaba? Hayır, ebedi olmalı.",
    "Kahvaltı için bekleyenler üzülmesin, bu normaldir.",
    "Makine \"Ben hazırım\" demeyi reddediyor.",
    "Sonsuzluk başladı. Çıkış yok.",
    "Daha da yavaş kızartıyoruz. Sabır taşı çatlayacak."
]

def ebedi_kizartma():
    print("=== EBEDİ EKMEK KIZARTMA MAKİNESİ BAŞLADI (DAHA EBEDİ SÜRÜM) ===")
    print("Uyarı: Bu program asla bitmez. Ctrl+C ile kurtulabilirsiniz. Belki.")
    print()
    
    sayac = 0
    while True:
        mesaj = random.choice(mesajlar)
        print(f"[{sayac}] {mesaj}")
        time.sleep(1.5)  # Daha yavaş, daha ebedi
        sayac += 1
        if sayac > 1000000:
            print("Hata: Sonsuzluk bile sınırlı çıktı. Yeniden başlıyoruz.")
            sayac = 0

if __name__ == "__main__":
    try:
        ebedi_kizartma()
    except KeyboardInterrupt:
        print("\n\nKızartma durduruldu. Ama ekmek hala kızarmadı. Gerçek hayat da böyle mi?")
