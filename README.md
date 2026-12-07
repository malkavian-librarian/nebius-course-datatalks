# Nebius × DataTalksClub course

My homework, notes and artifacts for the DataTalksClub course on generative media with Nebius AI Cloud, one folder per lesson.

## Lessons

| Lesson | Topic | Highlights |
|--------|-------|------------|
| [lesson_1](lesson_1/NOTES.md) | Generative music: ACE-Step 1.5 on a Nebius H100 Endpoint | 10 cyberpunk / synthwave tracks (30 s each), median 5.24 s per track, ≈ $0.0025 per track at N = 1000 |

## Lesson 1 audio

10 instrumental tracks, 30 s each, generated with ACE-Step 1.5 from one prompt:
*dark synthwave, cyberpunk city at night, rain, pulsing analog bass, arpeggiated synths, gated reverb drums, ominous pads, 100 BPM, instrumental, cinematic*

| # | Track | Generation time |
|---|-------|-----------------|
| 1 | [cyberpunk_01.mp3](lesson_1/audio/cyberpunk_01.mp3) | 5.09 s |
| 2 | [cyberpunk_02.mp3](lesson_1/audio/cyberpunk_02.mp3) | 5.06 s |
| 3 | [cyberpunk_03.mp3](lesson_1/audio/cyberpunk_03.mp3) | 5.25 s |
| 4 | [cyberpunk_04.mp3](lesson_1/audio/cyberpunk_04.mp3) | 5.22 s |
| 5 | [cyberpunk_05.mp3](lesson_1/audio/cyberpunk_05.mp3) | 5.29 s |
| 6 | [cyberpunk_06.mp3](lesson_1/audio/cyberpunk_06.mp3) | 5.25 s |
| 7 | [cyberpunk_07.mp3](lesson_1/audio/cyberpunk_07.mp3) | 5.32 s |
| 8 | [cyberpunk_08.mp3](lesson_1/audio/cyberpunk_08.mp3) | 5.23 s |
| 9 | [cyberpunk_09.mp3](lesson_1/audio/cyberpunk_09.mp3) | 5.20 s |
| 10 | [cyberpunk_10.mp3](lesson_1/audio/cyberpunk_10.mp3) | 5.31 s |

Raw timings: [times.json](lesson_1/audio/times.json)

## Stack

- Nebius AI Cloud: Endpoints on preemptible GPUs
- ACE-Step 1.5 for music generation
- Python + `requests` for timed API runs
