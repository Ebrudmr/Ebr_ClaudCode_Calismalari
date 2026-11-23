"""Ulaş Önsal Fitness hesabına "spinning +1" DM'i gönderir.

Kullanım:
    python dm_gonder.py            # mesajı gönderir
    python dm_gonder.py --deneme   # mesajı yazar ama göndermez (test için)
"""
import datetime
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HEDEF = "KULLANICI_ADI"  # Ulaş Önsal Fitness'ın @kullanıcı adı (başında @ olmadan)
MESAJ = "spinning +1"

KLASOR = Path(__file__).parent
PROFIL = KLASOR / "ig_profil"
DENEME = "--deneme" in sys.argv


def zaman():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


if HEDEF == "KULLANICI_ADI":
    sys.exit("HATA: dm_gonder.py içindeki HEDEF değerine hesabın kullanıcı adını yazın.")
if not PROFIL.exists():
    sys.exit("HATA: Önce 'python giris_yap.py' ile Instagram'a giriş yapın.")

with sync_playwright() as p:
    tarayici = p.chromium.launch_persistent_context(str(PROFIL), headless=False)
    sayfa = tarayici.new_page()
    try:
        sayfa.goto(f"https://www.instagram.com/{HEDEF}/")
        if "/accounts/login" in sayfa.url:
            sys.exit(f"{zaman()} HATA: Oturum kapanmış. 'python giris_yap.py' ile yeniden giriş yapın.")

        sayfa.get_by_role("button", name=re.compile("Mesaj gönder|Message")).first.click()

        # "Bildirimleri aç" penceresi çıkarsa kapat
        try:
            sayfa.get_by_role("button", name=re.compile("Şimdi değil|Not Now")).click(timeout=5000)
        except Exception:
            pass

        kutu = sayfa.locator('div[role="textbox"][contenteditable="true"]').first
        kutu.click()
        kutu.press_sequentially(MESAJ, delay=80)
        if not DENEME:
            sayfa.keyboard.press("Enter")
        sayfa.wait_for_timeout(3000)
        sayfa.screenshot(path=str(KLASOR / f"kanit_{datetime.date.today()}.png"))
        durum = "DENEME (gönderilmedi)" if DENEME else "GÖNDERİLDİ"
        print(f"{zaman()} {durum}: @{HEDEF} -> {MESAJ!r}")
    except Exception as hata:
        sayfa.screenshot(path=str(KLASOR / f"kanit_{datetime.date.today()}_hata.png"))
        sys.exit(f"{zaman()} HATA: {hata}")
    finally:
        tarayici.close()
