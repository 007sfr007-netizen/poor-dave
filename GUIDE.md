# Poor Dave: how an episode is made

YouTube Shorts series (channel "Poor Dave", @DaveHasBadLuck). Something impossible happens to Dave. The science is right, his luck is terrible. English on the channel, plus a Turkish version so the owner can review it.

## Every episode
- 35-50 s, vertical 1080x1920, 9-13 short scenes, new picture every 2-5 s. Dave's trouble shows in the first 3 s.
- One question that has a real answer. Check every number against two sources (web search) before writing. Round honestly, say "about" when it is.
- It HAPPENS to Dave; it is not a lecture. Simple spoken English, sentences under 15 words, numbers written as words in the voice text.
- Running gags, varied each time: the neighbor in his armchair blames Dave ("Was this you?!"); the cat is always one step ahead and always fine (plant a clue early, pay it off near the end).
- Last scene: endcard(), "Poor Dave." plus an invitation to pick what happens next.
- Cartoon harm only: no blood, no death, no real people, brands, politics or tragedies. General audience, not made for kids.
- Each episode needs its own story, places, new drawings and jokes. Do not reuse an old plot or copy other channels. Near-identical videos can cost the channel its monetization.
- Turkish lines are natural Turkish, not word for word; metric units there. On-screen text must follow s.lang.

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
