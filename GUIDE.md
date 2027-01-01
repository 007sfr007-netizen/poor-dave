# Poor Dave: how an episode is made

YouTube Shorts series (channel "Poor Dave", @DaveHasBadLuck). Something impossible happens to Dave. The science is right, his luck is terrible. English on the channel, plus a Turkish version so the owner can review it.

## Every episode
- Vertical 1080x1920, 22-32 s (see New style). Dave's trouble shows in the first second or two.
- One question that has a real answer. Check every number against two sources (web search) before writing. Round honestly, say "about" when it is.
- It HAPPENS to Dave; it is not a lecture. Simple spoken English, sentences under 15 words, numbers written as words in the voice text.
- Running gags, varied each time: the neighbor in his armchair blames Dave ("Was this you?!"); the cat is always one step ahead and always fine (plant a clue early, pay it off near the end).
- Last scene: the joke lands, the narrator says "Poor Dave." and the label POOR DAVE pops up. The invitation to pick the next disaster goes into the description and the first comment, not into the video. After it comes the subscribe ending (owner's wish, 1 Jan 2027, every new video): `python3 kit/abone.py <in.mp4> <out.mp4> en|tr` after the render and before kucult.sh, about 3 s on top of the 22-32 s. For tr pass the voice of the narrator as 4th argument (speak('N', ..., 'tr')), not Arda's. In this channel change its spoken line now and then to fit the episode.
- Cartoon harm only: no blood, no death, no real people, brands, politics or tragedies. General audience, not made for kids.
- Each episode needs its own story, places, new drawings and jokes. Do not reuse an old plot or copy other channels. Near-identical videos can cost the channel its monetization.
- Turkish lines are natural Turkish, not word for word; metric units there. On-screen text must follow s.lang.

## New style (from 30 Dec 2026, asked for by the owner: better picture, better content)
The first videos (ep001-003, m001-002) are the OLD look: do not copy it. Half of the viewers swiped away in the first seconds, and nothing moved in the first 2.5 s.
Import `from stil2 import *` (kit/stil2.py). Models to follow: `episodes/ep004.py` (Dave) and `megerse/m003.py` (own characters and rooms).
- Hook: the most surprising thing is SEEN and SAID in the first second. No greeting, no "did you know", no introduction. The first frame must already be a strong picture (big face or big object).
- 22-32 s in all. 7-8 scenes, a new shot (cut, zoom, new angle) every 1-2 s: use `cam(p,x,y,zoom,rot,shake,t)` and split a scene at a spoken word with `w(s,'word')`.
- Full pictures: gradient skies, walls, light, foreground and background, texture. No empty coloured background. shape() shades; add a shadow or glow. Alternate wide shots and close-ups of faces.
- Faces act: f= smile talk sok bagir sik kotu uz ne; look=(x,y); wet=drops. One clear visual joke per scene, one running joke that pays off at the end.
- Last line lands the joke in under 4 s and leads back to the start, so that the Short loops.
- Labels with yazi(), bubbles with balon(). Never repeat the spoken caption as a label. Captions sit at y 340-450; labels y 540-760; nothing covers a face.
- Check with `python3 kit/kareler.py <script> <lang> /tmp/out` and LOOK at every sheet. Fix, repeat. Then render, then `bash kit/kucult.sh <video>`.
- New places and props for every episode. The bar: would a stranger stop scrolling at the first frame?
Dave's pieces in stil2: dave(wear='pajama|shorts|coat', tint, shades) kedi komsu gezegen uzay buz-like props in ep004.

## Tools
`bash kit/setup.sh` once per machine, then write `episodes/epNNN.py` (short model: `examples/smoke.py`; a full episode's drawings: `examples/ep001_drawing.py`, sound: `examples/ep001_sound.py`).

    from davekit import *
    Scene([(who, english, turkish), ...], draw, gap=.35, cap=True, music='calm|bounce|chase|None')
    Episode(number, [scenes], cues).main()

who: N (narrator), DAVE, NEIGHBOR. draw(p,t,s): p is the pen, t seconds, s.at start of each line, s.D length, s.lang.
Time events from s.at and s.D, never fixed seconds, because the languages differ in length. cues: (scene, time or lambda s:..., thud|pop|ding|alarm|screech|whoosh|crash|wind|splash).

    python3 -W ignore episodes/ep002.py voice        # both languages, prints timings
    python3 episodes/ep002.py stills en tr           # look at the sheets, fix, repeat
    python3 episodes/ep002.py render en videos/ep002.mp4
    python3 episodes/ep002.py render tr /tmp/ep002_tr.mp4

Pieces: person(p,face,t,hands,feet) with faces sleep scream meh angry (head centre 0,0; feet 335 below); bed flybed sleeper room clock neighbor cat cow tree cloud sky globe tag bub big endcard. Place with `with at(p,x,y,scale,rotation):`. Pen: p.line(points,width,color,jitter,close,fill) p.seg p.circ.
Layout: captions sit at y 330-450. Keep the picture and labels between y 520 and 1700, x 60-1020. Nothing overlaps a face or text.

## Before upload
Look at the stills of both languages: cropped things, overlaps, wrong language, unreadable text. Check that the length and both audio streams exist. Keep the file under 100 MB.
Record the episode in episodes.json. Turkish voices are CC0; do not use other voices without checking the licence.
