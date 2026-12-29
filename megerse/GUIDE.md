# Meğerse (Türkçe Shorts kanalı, Poor Dave'den tamamen ayrı)
Günde iki video: 13.00 ve 19.00 (Türkiye saati). Buffer ile yayınlanır (YouTube kanalı "Meğerse", channelId 6b337320ff36e1dda2258235, organizationId 6b336c34b3882d0ac9c39203).

## İçerik
- İlginç, doğru bilgiler; önce Türkiye'den, araya herkesin merak ettiği sorular. Aynı günün iki videosu farklı türden olsun (ör. tarih + gündelik merak).
- Giriş hep "Bunu biliyor muydunuz?" ve hemen ardından en şaşırtıcı bilgi. Selam, tanıtım yok.
- Kapanış: en vurucu bilgi, "Meğerse..." cümlesi, ekranda MEĞERSE!. Sahibinin isteği: "Yarın ne öğrenelim, yorumlara yaz" gibi istek YOK.
- Her bilgi iki kaynaktan. Rivayetse videoda "anlatılana göre" de. Kaynaklar script'in başına yazılır.
- Siyaset, parti, dini tartışma, gerçek kişilerin karikatürü, marka, trajedi yok. Parti simgesi sanılacak çizim yok (ör. ampul).
- Poor Dave karakterleri kullanılmaz (sarı yüzlü Dave, gri gözlüklü kedi, koltuklu komşu). Karakterler videonun konusuna göre değişir; kendi hikâyesi, mekânı ve esprisi olur. Önceki videoların kopyası gibi olmasın.
- 35-50 sn, 9-11 kısa sahne. Kısa, konuşma dilinde cümleler; sayılar yazıyla. Küçük komik ayrıntı baştan ekilir, sonda karşılığını bulur (001'de tavuk).

## Yapım
`bash kit/setup.sh`, sonra `megerse/mNNN.py` yaz. Örnek: `megerse/m001.py` (çizim yardımcıları orada: rect box poly glow amca kadin tavuk lamba koy kuyu; gerekenleri kopyala). Episode(100+no, ..., work='/tmp/megerse').
    python3 -W ignore megerse/mNNN.py voice tr
    python3 megerse/mNNN.py stills tr      # bak, düzelt, tekrarla
    python3 megerse/mNNN.py render tr megerse/videos/NNN.mp4
Yazılar y 330-450; çizim ve etiketler y 520-1700, x 60-1020. Yüzün ve yazının üstüne bir şey gelmez, etiket kutusundan taşmaz.
`megerse/videolar.json`: yapılanlar ve fikirler.

## Yayın sınırı (29 Aralık 2026)
Buffer'ın ücretsiz planı YouTube'da kanal başına 24 saatte 1 video yayınlıyor. Buffer hakkı 13.00 videosuna gider. 19.00 videosu için bir Metricool bağlantısı varsa onunla sıraya konur (ücretsiz planda ayda 20 gönderi). Yoksa video, başlık ve açıklamasıyla sahibine gönderilir, elle yükler.
