"""istek/*.json dosyalarindaki satirlari Inworld ile seslendirir, ses/<ad>/ klasorune yazar.
Degismeyen satirlar yeniden uretilmez. Anahtar yalnizca GitHub secret'tan okunur."""
import base64, hashlib, json, os, pathlib, sys, time, urllib.error, urllib.request
KEY = os.environ.get("INWORLD_API_KEY", "").strip()
URL = "https://api.inworld.ai/tts/v1/voice"
def call(body):
    r = urllib.request.Request(URL, json.dumps(body).encode(), {"Authorization": "Basic " + KEY, "Content-Type": "application/json"})
    for i in range(3):
        try:
            with urllib.request.urlopen(r, timeout=90) as x: return json.load(x)
        except urllib.error.HTTPError as e:
            msg = e.read().decode("utf8", "replace")[:400].replace(KEY or "\0", "***")
            if e.code not in (429, 500, 502, 503, 504) or i == 2: raise RuntimeError(f"HTTP {e.code}: {msg}")
            time.sleep(4 * (i + 1))
bad = 0
for p in sorted(pathlib.Path("istek").glob("*.json")):
    d = json.loads(p.read_text("utf8")); out = pathlib.Path("ses") / p.stem; out.mkdir(parents=True, exist_ok=True); log = []
    if not KEY: (out / "durum.json").write_text('[{"hata":"INWORLD_API_KEY yok"}]'); sys.exit(1)
    for l in d["satirlar"]:
        body = {"text": (f"[{l['ton']}] " if l.get("ton") else "") + l["metin"], "voiceId": l["ses"], "modelId": "inworld-tts-2", "language": "tr-TR",
                "deliveryMode": l.get("mod", "BALANCED"), "timestampType": "WORD",
                "audioConfig": {"audioEncoding": "WAV", "sampleRateHertz": 48000, "speakingRate": l.get("hiz", 1.0)}}
        h = hashlib.sha1(json.dumps(body, sort_keys=True).encode()).hexdigest(); w = out / (l["k"] + ".wav"); j = out / (l["k"] + ".json")
        if w.exists() and j.exists() and json.loads(j.read_text())["h"] == h: log.append({"k": l["k"], "ok": "ayni"}); continue
        try:
            r = call(body); w.write_bytes(base64.b64decode(r["audioContent"]))
            j.write_text(json.dumps({"h": h, "zaman": r.get("timestampInfo", {}).get("wordAlignment", {}), "kullanim": r.get("usage")}, ensure_ascii=False)); log.append({"k": l["k"], "ok": "yeni"})
        except Exception as e: bad += 1; log.append({"k": l["k"], "hata": str(e)})
    (out / "durum.json").write_text(json.dumps(log, ensure_ascii=False, indent=1)); print(log)
sys.exit(1 if bad else 0)
