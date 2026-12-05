# agent-review2 — сборка видео
1. `node render.js START END out.mp4` — рендер кадров из ../agent-review2.html (1080x1920, 30fps, всего 4416 кадров; гонять 4 части параллельно: 0-1103, 1103-2206, 2206-3309, 3309-4416), затем склейка ffmpeg concat.
2. `python3 sfx.py` — синтез SFX/музыки (нужны cuts.json, dings.json).
3. Микс: озвучка vo2.mp3 с adelay=3200, SFX ×0.55, alimiter, -t 147.2.
Озвучка (vo2.mp3) генерируется ElevenLabs (eleven_v3), тайминги слов — words.json.
