# Spinning DM ajanı

Her pazartesi 10.00'da Instagram'da Ulaş Önsal Fitness hesabına **"spinning +1"** DM'i gönderir.
Ajan **kendi bilgisayarınızda** bir tarayıcı açıp sizin oturumunuzla mesajı yazar. Instagram'ın resmi
API'si birine ilk mesajı göndermeye izin vermediği için bu yöntem kullanılıyor.

> Not: Otomasyon Instagram'ın kullanım şartlarına aykırıdır. Haftada bir mesajda risk düşüktür,
> ama Instagram zaman zaman güvenlik doğrulaması isteyebilir.

## Kurulum

```bash
cd spinning-ajan
pip install -r requirements.txt
playwright install chromium
```

1. `dm_gonder.py` içindeki `HEDEF = "KULLANICI_ADI"` satırına hesabın kullanıcı adını yazın (başında `@` olmadan).
2. `python giris_yap.py` komutunu çalıştırın ve açılan pencerede Instagram'a giriş yapın. Oturum `ig_profil/`
   klasöründe saklanır. Bu klasör `.gitignore` dosyasında listelidir, paylaşmayın.

## Test

```bash
python dm_gonder.py --deneme   # mesajı kutuya yazar ama göndermez
```

Ekran görüntüsünü `kanit_YYYY-AA-GG.png` dosyasında kontrol edin. İsterseniz `HEDEF` alanına geçici olarak bir
arkadaşınızın hesabını yazıp gerçek gönderimi deneyin.

## Her pazartesi 10.00'a zamanlama

Zamanlamayı bilgisayarınız yapar; o saatte bilgisayar açık ve uyanık olmalıdır.

**Mac / Linux:** `crontab -e` komutuyla şu satırı ekleyin (yolu kendi klasörünüze göre düzeltin):

```
0 10 * * 1 cd ~/Ebr_ClaudCode_Calismalari/spinning-ajan && /usr/bin/env python3 dm_gonder.py >> log.txt 2>&1
```

Mac'in uykudan uyanması için: `sudo pmset repeat wakeorpoweron M 09:58:00`

**Windows:** Görev Zamanlayıcı → Temel Görev Oluştur → Haftalık, Pazartesi, 10:00 → Program olarak `python` girin,
bağımsız değişken olarak `dm_gonder.py` girin, "Başlangıç yeri" alanına bu klasörün tam yolunu yazın.

## Bakım

- Sonuçlar `log.txt` dosyasına, ekran görüntüleri `kanit_*.png` dosyalarına yazılır.
- Log'da "Oturum kapanmış" uyarısını görürseniz `python giris_yap.py` dosyasını yeniden çalıştırın.
- Buton bulunamazsa Instagram arayüzü değişmiş olabilir. Hata mesajını Claude Code'a verip seçiciyi düzelttirin.
