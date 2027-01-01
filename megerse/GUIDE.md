# Meğerse (Türkçe Shorts kanalı, Poor Dave'den tamamen ayrı)
Günde iki video: 13.00 ve 19.00 (Türkiye saati). Yayın yolu aşağıda.

## İçerik
- İlginç, doğru bilgiler; önce Türkiye'den, araya herkesin merak ettiği sorular. Aynı günün iki videosu farklı türden olsun (ör. tarih + gündelik merak).
- Giriş doğrudan olayla ya da en şaşırtıcı bilgiyle başlar. "Bunu biliyor muydunuz?" ile BAŞLAMAZ (sahibi 30 Aralık'ta onayladı). Selam, tanıtım yok.
- Kapanış: en vurucu bilgi, "Meğerse..." cümlesi, ekranda MEĞERSE!. Sahibinin isteği: "Yarın ne öğrenelim, yorumlara yaz" gibi istek YOK.
- Her bilgi iki kaynaktan. Rivayetse videoda "anlatılana göre" de. Kaynaklar script'in başına yazılır.
- Siyaset, parti, dini tartışma, gerçek kişilerin karikatürü, marka, trajedi yok. Parti simgesi sanılacak çizim yok (ör. ampul).
- Poor Dave karakterleri kullanılmaz (sarı yüzlü Dave, gri gözlüklü kedi, koltuklu komşu). Karakterler videonun konusuna göre değişir; kendi hikâyesi, mekânı ve esprisi olur. Önceki videoların kopyası gibi olmasın.
- 22-32 sn, 7-8 sahne (GUIDE.md içindeki "New style" bölümü bu kanal için de geçerli; önce onu oku). Kısa, konuşma dilinde cümleler; sayılar yazıyla. Küçük komik ayrıntı baştan ekilir, sonda karşılığını bulur (001'de tavuk).

## Yapım
`bash kit/setup.sh`, sonra `megerse/mNNN.py` yaz. Örnek: `megerse/m003.py`. Yeni videoda `from stil2 import *` kullan (kit/stil2.py: shape ell limb cam yuz bas yazi balon vig kolon...). m001 ve m002 ESKİ tarz, kopyalama. Ep(100+no, ..., work='/tmp/megerse').
    python3 -W ignore megerse/mNNN.py voice tr
    python3 megerse/mNNN.py stills tr      # bak, düzelt, tekrarla
    python3 megerse/mNNN.py render tr megerse/videos/NNN.mp4
Yazılar y 330-450; çizim ve etiketler y 520-1700, x 60-1020. Yüzün ve yazının üstüne bir şey gelmez, etiket kutusundan taşmaz.
`megerse/videolar.json`: yapılanlar ve fikirler.

## Yayın yolu (30 Aralık 2026)
Buffer'ın ücretsiz planı artık YouTube'a otomatik yayın yapmıyor; denemeye gerek yok. Video, sahibinin Chrome'undan (Claude in Chrome) YouTube Studio'da PLANLANIR:
1. Dosya 10 MB altında olsun (`bash kit/kucult.sh`), /mnt/user-data/outputs içine kopyala.
2. list_connected_browsers boşsa yükleme yapılamaz: videoları başlık ve açıklamasıyla sahibine gönder.
3. youtube.com/account > sağ üstteki profil > Hesap değiştir > Meğerse. Menü ilk tıklamada açılmazsa sayfa yüklenince tekrar tıkla.
4. https://studio.youtube.com/channel/UC_xq7oWPcrDRXFqyB6x3E_A/videos/short?d=ud > gizli dosya girişine file_upload. Sol üstte Meğerse yazdığını kontrol et.
5. Başlık, açıklama, "Hayır, çocuklara özel değil", İleri x3, Planlayın, tarih ve saat, Planla. "Video planlandı" yazısını ve Shorts listesinde "Planlandı"yı gör. Aynı videoyu iki kez yükleme: önce listeye bak.
6. Hesabı Poor Dave'e geri al, sekmeyi kapat.
Şifre, doğrulama ya da CAPTCHA çıkarsa dur ve sahibine söyle.

### Yedek yol: Metricool (30 Aralık 2026'da bağlandı)
Ücretsiz planda ayda 20 yayın (her ayın 1'inde yenilenir). Chrome kapalıysa bununla planla; Chrome açıksa hakkı harcama. Önce getBrandSettings: youtubeData UC_xq7oWPcrDRXFqyB6x3E_A olmalı (blogId 9419308).
createScheduledPost: media = raw.githubusercontent adresi (önce push et, 200 döndüğünü gör), providers youtube, youtubeData type short, privacy public, category EDUCATION, madeForKids false, autoPublish true, saat dilimi Europe/Istanbul. Sonuç belirsizse tekrar denemeden önce getScheduledPosts'a bak. Aynı videoyu iki yoldan birden planlama.
Her Metricool yayınını videolar.json'da "yol": "metricool" diye yaz; ay içindeki sayıyı oradan say.
30 Aralık 2026: ilk Metricool yayını (m004) saatinde YouTube'da çıktı, yol çalışıyor.

## Sesler ve yeni hikâye tarzı (31 Aralık 2026, sahibinin kararı: bundan sonra hep bu sesler)
Meğerse videoları artık yalnızca Inworld Türk sesleriyle seslendirilir; Edge sesleri (Emel, Ahmet, çok dilli sesler) kullanılmaz.
- Arda: başrol erkek / anlatıcı. Volkan: boğuk, yorgun ya da sert karakter. Aylin ve Elif: kadın karakterler. Zeynep: küçük, çocuksu karakter.
- `sesler` dalında `istek/<ad>.json` yaz (örnek: istek/deve.json; ton İngilizce tarif), push et. GitHub Actions sesi ve kelime zamanlarını `ses/<ad>/` içine koyar, sonra çek. Anahtar GitHub secret'ında (INWORLD_API_KEY); isteme, yazdırma.
- `ses/<ad>/durum.json` içinde hata varsa eski seslere dönme, sahibine söyle (ücretsiz 70 dakika bitmiş olabilir; kart bağlı değil).
- Beğenilen örnek: 007, kaynağı `megerse/hikaye007/`. Hayvanlı kısa fabl, insan huyunu yakalar, sonra bugüne döner. Müzik sahibinden gelmedikçe eklenmez.
- Kısa bilgi videolarında da aynı sesler: satırların ilk alanı ses adı (`('Arda',q,q)`, örnek m005, m006). `istek/mNNN.json` içinde k = `sahne_satir`; ses gelince `python3 kit/ses_al.py <sesler>/ses/mNNN /tmp/megerse/ep1NN`, sonra stills ve render (`voice tr` ÇALIŞTIRMA, o eski sesleri üretir).

### Anlatım sırası (1 Ocak 2027, sahibinin isteği, her videoda geçerli)
Sahibi 012'yi (Hz. Yusuf, kuyu) bu yüzden beğenmedi: sonra olması gereken olay önce söylenmiş, cümleler devrik gelmiş. "Genelde böyle yapıyorsun" dedi.
- Olayları oluş sırasıyla anlat: kim, ne oldu, neden, sonra ne oldu, nasıl bitti. Sonucu ilk cümlede söyleyip geriye dönme.
- İlk cümle yine güçlü olsun, ama hikâyenin başından gelsin; kahramanı da tanıtsın.
- Düz, kurallı cümle kur: yüklem sonda. Devrik ve yarım cümle yok.
- Arada adım atlama (012'de Yusuf'un kuyudan sonra nasıl yükseldiği hiç anlatılmamıştı). "O", "onu" denince kimin kastedildiği belli olsun.
- Seslendirmeden önce metni baştan sona oku: hikâyeyi hiç bilmeyen biri tek dinleyişte anlıyor mu? Anlamıyorsa yeniden yaz.

### Metricool kotası (31 Aralık 2026)
007 saat 10.00'da "Quota exceeded ... Video Uploads per day" hatasıyla çıkmadı: bu, Metricool'un tüm kullanıcılarla ortak YouTube hakkı. 11.34'te yeniden gönderilince çıktı. Hak büyük ihtimalle Türkiye saatiyle 11.00'de sıfırlanıyor; Metricool ile 11.00'den önceye planlama, yayından sonra getScheduledPosts ile durumu kontrol et.

## Fon müziği (31 Aralık 2026, kullanıcının isteği)
- Her videoda sözsüz fon müziği olsun, çok arkada ve kısık: az duyulsun, Arda'nın sesi hep önde kalsın.
- Kendi yaptığımız müzik yok (kullanıcı beğenmedi). İzinsiz telifli şarkı videonun içine gömülmez.
- TikTok: müzik TikTok Studio'da kendi listesinden eklenir. Beğenilen örnek: "Nefes - Ney Enstrümantal" (Ney Defteri), -13 dB, giriş 1 sn, çıkış 3 sn.
- YouTube: yalnız YouTube Ses Kitaplığı gibi kullanım izni olan parçalar. Uygun parça yoksa müziksiz yayınla ve kullanıcıya söyle.

## Abone ol, takip et (1 Ocak 2027, sahibinin isteği: her yeni videoda)
Her videonun en sonuna abone ve takip çağrısı gelir; hikâyenin son cümlesi bittikten sonra, yaklaşık 3 sn. Hazır araç, Arda'nın sesiyle:
    python3 kit/abone.py <bitmiş.mp4> <yeni.mp4> tr      # sonra bash kit/kucult.sh <yeni.mp4>
Ekrandaki düğmeler YouTube ve TikTok için ortaktır (ABONE OL, TAKİP ET). Ses kayıtlı (kit/ses/abone_tr.wav), Inworld dakikası harcamaz. Yorum isteme kuralı aynı: yorum isteği YOK.
