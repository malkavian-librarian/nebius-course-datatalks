# Lesson #1 — Homework answers & notes

DataTalksClub × Nebius course, Homework 1 (generative media run).
Date of run: 2026-12-07.

## Answers

| # | Question | Answer |
|---|----------|--------|
| Q1 | Creative idea | A short instrumental score for a cyberpunk scene: synthwave arpeggios, a dark analog bass and a dystopian, rain-soaked city mood. Music is the hardest modality to keep consistent across a run, and a cyberpunk soundtrack gives a clear sound to aim for. The same idea can be reused in Homework 3. |
| Q2 | Model | ACE-Step 1.5 |
| Q3 | Modality | Music |
| Q4 | How you ran it | Endpoint (Nebius cookbook template, called remotely) |
| Q5 | GPU | H100 (SXM, preemptible) |
| Q6 | Median generation time | **5.24 s** (range 5.06–5.32 s, 10 runs) |
| Q7 | Projected cost per asset at N = 1000 | **≈ $0.0025** (see calculation; uses an estimated price and a placeholder startup time) |

## Setup

- Template: ACE-Step 1.5 from the Nebius cookbook, deployed as a **preemptible Endpoint on an H100 SXM**.
- API: `POST /v1/audio/generations` (found in the Endpoint's `/docs` schema).
- Use the Endpoint's **public tunnel URL**. The private address (`10.0.0.x`) is only reachable inside Nebius's network.
- The tunnel returns `404 "No tunnel has this address"` or `503 no healthy upstream` while the Endpoint is still starting. Wait for **RUNNING**. Tunnel URLs change when a deployment restarts.

Prompt used for all 10 tracks (fixed length, 30 s each):

```
dark synthwave, cyberpunk city at night, rain, pulsing analog bass, arpeggiated synths,
gated reverb drums, ominous pads, 100 BPM, instrumental, cinematic
```

## Measurement method

- 10 calls to the Endpoint, one call per track, all the same length (30 s), timed client-side.
- The times include the network round trip, so they are slightly higher than the GPU-only time.
- Median of 10 = average of the 5th and 6th fastest times.
- First answer from the server: 23:39:08.

### Results

- Tracks generated: 10 distinct 30-second MP3s
- Median: **5.24 s**
- Min / max: 5.06 s / 5.32 s

## Cost calculation (lesson 05 method)

Formulas:

- Price per second = H100 preemptible $/h ÷ 3600
- Fixed cost = (startup + model load, s) × price per second
- Variable cost per asset = median generation time × price per second
- **Cost per asset at N = 1000 = fixed cost ÷ 1000 + variable cost**

Worked at **$1.60/h** (estimated eu-north1 H100 spot price, late November 2026) and a **placeholder 300 s** for startup + load:

| Item | Calculation | Result |
|------|-------------|--------|
| Price per second | 1.60 / 3600 | $0.000444/s |
| Variable cost per asset | 5.24 × 1.60 / 3600 | ≈ $0.00233 |
| Fixed cost | 300 × 1.60 / 3600 | ≈ $0.133 |
| Fixed cost spread over 1000 | 0.133 / 1000 | ≈ $0.000133 |
| **Cost per asset at N = 1000** | 0.00233 + 0.000133 | **≈ $0.0025** |
| Total for 1000 tracks | 0.0025 × 1000 | ≈ $2.46 |

> Before submitting, replace the two assumptions with real values from the Nebius console: the actual startup + model-load time (Endpoint logs/events) and the H100 preemptible price at the time of the run. Spot prices float: an average of about $0.80/h over 8–21 October, and about $1.60/h in late November (fourweekmba.com analysis).

## Lessons / gotchas

- **Answer honestly from your own run.** Q6 and Q7 are measurements, not numbers to copy from elsewhere.
- No credits yet? A free Kaggle or Colab T4 is a valid fallback. Pick "Other" for the GPU and say so.
- **Turn on Endpoint authentication.** This Endpoint had none, so anyone with the URL could have used the H100 on our card.
- **Delete the Endpoint right after the run.** A preemptible H100 that is left running keeps billing.
- Keep every asset the same length, or the median won't mean much.
- Keep tokens out of chats and scripts: read them from environment variables.

## Files

- `run10.py`: the timing script (template from the session, with the route set to `/v1/audio/generations`)
- `audio/`: generated tracks (only `cyberpunk_01.mp3` was downloaded locally. The other 9 tracks and `times.json` are still in the claude.ai chat.)
