# Kahani Ped: drawing kit

Own artwork and code for the Hindi story channel Kahani Ped.

- `art.py`: palette, helpers, monkey, crocodile, storyteller tree, river, jamun tree
- `art2.py`: lion, hare, elephant, bird, jungle, well (imports art.py)
- `rep.json`: pronunciation fixes for the Hindi phonemes
- `beispiel-loewe/`, `beispiel-affe/`: the two finished stories as examples
  - `lines.py` story text: (scene, [(speaker, sentence, pause)])
  - `tts.py` voices, writes voice.wav, meta.json (timing), env.json (mouth movement)
  - `r.py` one draw function per scene; `python3 r.py still scene:seconds`, `python3 r.py render scene ...`
  - `snd.py` music and effects, `th.py` thumbnail, `brand.py` channel art

Setup: `pip install kokoro-onnx soundfile cairocffi pangocffi pangocairocffi scipy`; put kokoro-v1.0.onnx and
voices-v1.0.bin (github.com/thewh1teagle/kokoro-onnx, release model-files-v1.0) next to this file, but do not commit them.
Font Khand Bold (github.com/google/fonts, ofl/khand) into ~/.fonts. Copy an example folder and work inside the copy.

Mix: ffmpeg -i v.mp4 -i voice.wav -i music.wav -i fx.wav -filter_complex "[1]aresample=48000,asplit[a][k];[2]aresample=48000,volume=0.28[m];[m][k]sidechaincompress=threshold=0.03:ratio=3.5:attack=40:release=500[d];[3]aresample=48000,volume=0.40[f];[a][d][f]amix=inputs=3:normalize=0,pan=stereo|c0=c0|c1=c0,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[o]" -map 0:v -map "[o]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart out.mp4
