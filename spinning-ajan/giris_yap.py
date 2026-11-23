"""Bir kerelik Instagram girişi.

Açılan tarayıcıda elle giriş yapın; oturum ./ig_profil klasöründe saklanır
ve dm_gonder.py bu oturumu kullanır. Şifreniz hiçbir dosyaya yazılmaz.
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

PROFIL = Path(__file__).parent / "ig_profil"

with sync_playwright() as p:
    tarayici = p.chromium.launch_persistent_context(str(PROFIL), headless=False)
    sayfa = tarayici.new_page()
    sayfa.goto("https://www.instagram.com/accounts/login/")
    input("Instagram'a giriş yapın (gerekirse 2FA kodunu da girin), sonra burada Enter'a basın...")
    tarayici.close()
