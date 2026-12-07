# Nebius × DataTalksClub course

My homework, notes and artifacts for the DataTalksClub course on generative media with Nebius AI Cloud, one folder per lesson.

## Lessons

| Lesson | Topic | Highlights |
|--------|-------|------------|
| [lesson_1](lesson_1/NOTES.md) | Generative music: ACE-Step 1.5 on a Nebius H100 Endpoint | 10 cyberpunk / synthwave tracks (30 s each), median 5.24 s per track, ≈ $0.0025 per track at N = 1000 |

---

## Lesson 1: Cyberpunk score with ACE-Step 1.5

**Idea:** a short instrumental score for a cyberpunk scene, with synthwave arpeggios, a dark analog bass and a dystopian, rain-soaked city mood.

### Homework answers

| # | Question | Answer |
|---|----------|--------|
| Q1 | Creative idea | Cyberpunk / synthwave instrumental score |
| Q2 | Model | ACE-Step 1.5 |
| Q3 | Modality | Music |
| Q4 | How I ran it | Endpoint (Nebius cookbook template) |
| Q5 | GPU | H100 SXM (preemptible) |
| Q6 | Median generation time | **5.24 s** |
| Q7 | Projected cost per asset at N = 1000 | **≈ $0.0025** |

### Results

| Metric | Value |
|--------|-------|
| Tracks | 10 × 30 s MP3 |
| Median / mean | 5.24 s / 5.22 s |
| Min / max | 5.06 s / 5.32 s |
| Speed | about 6× faster than real time |
| Cost per track at N = 1000 | ≈ $0.0025 (at $1.60/h for the H100, with 300 s startup + model load) |
| Total for 1000 tracks | ≈ $2.46 |

### Audio

All 10 tracks come from one prompt:

> dark synthwave, cyberpunk city at night, rain, pulsing analog bass, arpeggiated synths, gated reverb drums, ominous pads, 100 BPM, instrumental, cinematic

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

Raw timings: [times.json](lesson_1/audio/times.json) · Timing script: [run10.py](lesson_1/run10.py) · Full notes and cost calculation: [NOTES.md](lesson_1/NOTES.md)

---

## Repo structure

```
.
├── README.md
└── lesson_1/
    ├── NOTES.md          # answers, method, cost calculation, lessons learned
    ├── run10.py          # times 10 generations on the Endpoint
    └── audio/
        ├── cyberpunk_01.mp3
        ├── cyberpunk_02.mp3
        ├── cyberpunk_03.mp3
        ├── cyberpunk_04.mp3
        ├── cyberpunk_05.mp3
        ├── cyberpunk_06.mp3
        ├── cyberpunk_07.mp3
        ├── cyberpunk_08.mp3
        ├── cyberpunk_09.mp3
        ├── cyberpunk_10.mp3
        └── times.json    # raw generation times (s)
```

## Stack

- Nebius AI Cloud: Endpoints on preemptible GPUs
- ACE-Step 1.5 for music generation
- Python + `requests` for timed API runs
