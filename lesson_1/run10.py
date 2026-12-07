"""Time 10 ACE-Step 1.5 generations on a Nebius Endpoint.

Usage:
    set EP to the Endpoint's public URL and TOKEN to its token (if auth is on), then:
    python run10.py

Note: this is the template from the lesson session with the route set to
/v1/audio/generations. Check the Endpoint's /docs for the exact payload and
response format (raw audio vs JSON/base64) before running.
"""
import os
import statistics
import time

import requests

EP = os.environ["EP"]
TOKEN = os.environ.get("TOKEN")
H = {"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}
ROUTE = "/v1/audio/generations"
payload = {
    "prompt": "dark synthwave, cyberpunk city at night, rain, pulsing analog bass, "
    "arpeggiated synths, gated reverb drums, ominous pads, 100 BPM, instrumental, cinematic",
    "duration": 30,
}

times = []
for i in range(10):
    t = time.time()
    r = requests.post(EP + ROUTE, json=payload, headers=H, timeout=600)
    r.raise_for_status()
    times.append(time.time() - t)
    with open(f"cyberpunk_{i + 1:02d}.mp3", "wb") as f:
        f.write(r.content)  # adjust if the response is JSON/base64
    print(i + 1, round(times[-1], 2), "s")

print("median:", round(statistics.median(times), 2), "s")
