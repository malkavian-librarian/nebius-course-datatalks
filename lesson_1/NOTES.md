# Lesson 1: Generative music on a Nebius H100

DataTalksClub × Nebius course, Homework 1. Run date: 2026-12-07.

A short cyberpunk / synthwave score generated with ACE-Step 1.5 on a preemptible H100 Endpoint, 10 tracks of 30 s each, timed and priced.

## Answers

| # | Question | Answer |
|---|----------|--------|
| Q1 | Creative idea | A short instrumental score for a cyberpunk scene: synthwave arpeggios, a dark analog bass and a dystopian, rain-soaked city mood. Music is the hardest modality to keep consistent across a run, and a cyberpunk soundtrack gives a clear sound to aim for. I can reuse the idea in Homework 3. |
| Q2 | Model | ACE-Step 1.5 |
| Q3 | Modality | Music |
| Q4 | How I ran it | Endpoint (Nebius cookbook template, called remotely) |
| Q5 | GPU | H100 SXM (preemptible) |
| Q6 | Median generation time | **5.24 s** |
| Q7 | Projected cost per asset at N = 1000 | **≈ $0.0025** (see the cost section) |

## Setup

- **Model:** ACE-Step 1.5, the music template from the Nebius cookbook
- **Deployment:** preemptible Endpoint, 1× H100 SXM, region eu-north1
- **API:** `POST /v1/audio/generations` (from the Endpoint's `/docs` schema)
- **Client:** [`run10.py`](run10.py) makes 10 sequential calls and times each one on the client side

Prompt (the same for all 10 tracks, each 30 s long):

```
dark synthwave, cyberpunk city at night, rain, pulsing analog bass, arpeggiated synths,
gated reverb drums, ominous pads, 100 BPM, instrumental, cinematic
```

## Results

Raw timings: [`audio/times.json`](audio/times.json)

| Track | Time (s) |
|-------|----------|
| [cyberpunk_01](audio/cyberpunk_01.mp3) | 5.09 |
| [cyberpunk_02](audio/cyberpunk_02.mp3) | 5.06 |
| [cyberpunk_03](audio/cyberpunk_03.mp3) | 5.25 |
| [cyberpunk_04](audio/cyberpunk_04.mp3) | 5.22 |
| [cyberpunk_05](audio/cyberpunk_05.mp3) | 5.29 |
| [cyberpunk_06](audio/cyberpunk_06.mp3) | 5.25 |
| [cyberpunk_07](audio/cyberpunk_07.mp3) | 5.32 |
| [cyberpunk_08](audio/cyberpunk_08.mp3) | 5.23 |
| [cyberpunk_09](audio/cyberpunk_09.mp3) | 5.20 |
| [cyberpunk_10](audio/cyberpunk_10.mp3) | 5.31 |

| Statistic | Value |
|-----------|-------|
| Median | **5.24 s** (mean of the 5th and 6th fastest: 5.233 and 5.252) |
| Mean | 5.22 s |
| Min / max | 5.06 s / 5.32 s |
| Spread | 0.26 s (about 5%) |

All 10 tracks are distinct 30-second MP3s. The times are measured on the client, so they include the network round trip. Generation time is very stable: about 5.2 s of GPU time for 30 s of audio, roughly 6× faster than real time.

## Cost (lesson 05 method)

Formulas:

- Price per second = H100 preemptible $/h ÷ 3600
- Fixed cost = (startup + model load, in s) × price per second
- Variable cost per asset = median generation time × price per second
- **Cost per asset at N = 1000 = fixed cost ÷ 1000 + variable cost**

Inputs:

- H100 preemptible price: **$1.60/h** (eu-north1 spot price in late November 2026; spot prices float, and the 8–21 October average was about $0.80/h)
- Startup + model load: **300 s** (estimate for image pull plus model load)

| Item | Calculation | Result |
|------|-------------|--------|
| Price per second | 1.60 / 3600 | $0.000444 |
| Variable cost per asset | 5.24 × 1.60 / 3600 | $0.00233 |
| Fixed cost | 300 × 1.60 / 3600 | $0.133 |
| Fixed cost per asset at N = 1000 | 0.133 / 1000 | $0.000133 |
| **Cost per asset at N = 1000** | 0.00233 + 0.000133 | **≈ $0.0025** |
| Total for 1000 tracks | 0.0025 × 1000 | ≈ $2.46 |

At this scale the fixed cost is only about 5% of the total, so the price per asset is almost entirely GPU time per track.

## Lessons learned

- **Use the public tunnel URL.** The Endpoint's private address (`10.0.0.x`) only works inside Nebius's network.
- **Wait for RUNNING.** While the Endpoint starts up, the tunnel returns `404 "No tunnel has this address"` or `503 no healthy upstream`. Tunnel URLs also change when a deployment restarts.
- **Turn on Endpoint authentication.** Without it, anyone with the URL can use your GPU.
- **Delete the Endpoint right after the run.** A preemptible H100 keeps billing while it runs.
- **Keep every asset the same length,** or the median time means little.
- **Keep tokens in environment variables,** not in scripts.
- **No credits yet?** A free Kaggle or Colab T4 is a valid fallback for the timing run. Choose "Other" for the GPU.

## Files

```
lesson_1/
├── NOTES.md          # this file
├── run10.py          # timing script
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
