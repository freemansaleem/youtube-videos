# Kahani Ped in 3D

- `kit.js` (three.js): `stage` light and sky, `fur` real shell fur on any shape, `ell/ball/cap/limb` building blocks, `eye`, `mouth`, characters `lion()` and `hare()`, `foliage`, `meadow` (grass, flowers, trees, bushes, clouds). Characters expose their joints in `userData`.
- `beispiel/`: a 12-second scene with four camera shots, acting, blinking and mouth movement. Start here.
- `cue.py`: timing file from the voices (../beispiel-loewe/tts.py makes voice.wav and meta.json).
- `film.py`: test pictures and filming. Filming can be stopped and continued: call it again until it prints ALL DONE.
- `kino-bild/szene.py`: one still picture in film quality with Blender (hair, eyes, depth of field) for thumbnails.
  `python3 szene.py <width> <samples> <out.png>`; 640 16 is a test of about 1 minute, 1280 40 the final picture of about 8 minutes.

Setup: `npm install` here (three.js); `pip install playwright soundfile bpy` (bpy only for the thumbnail). Uses /usr/bin/google-chrome.
Speed on 2 cores: about 3 s per frame at 1280 px, so 1 minute of film takes about 70 minutes.
