[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204) [![rank](https://make.fun/badge/news-image-20261204/tylauj37/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204) [![reward](https://make.fun/badge/news-image-20261204/tylauj37/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

# news-image-20261204 — Sum up 4 December's world news in one image

Entry for the make.fun bounty "Sum up 4 December's world news in one image".

The program writes one image summing up the world's news of Friday 4 December 2026 to `/output/entry.png`. The image is a front-page infographic drawn by code (PIL) in this session: a masthead naming the day big and clearly — **FRIDAY, 4 DECEMBER 2026** — and six stories from that day, across regions and fields:

1. **Kyiv mourns deadly Russian strikes** — day of mourning as strikes hit a Kyiv mall and the power grid; Germany pledges more air-defence missiles.
2. **Storm floods Gaza camps** — heavy rain wrecks thousands of tents and kills a boy, 5; a foreign force of 500 troops will deploy within 60 days.
3. **Kim returns home after China state visit** — armoured train home at dawn after talks with Xi in Beijing and a tour of Tianjin port.
4. **Nvidia chief grilled in US Senate** — Huang admits chips are 'smuggled' to China; tech giants warn AI could break encryption.
5. **Strongest El Niño on record, UN warns** — near-100% chance it lasts to March 2027; 2027 set to be even hotter, the WMO says.
6. **General strike brings Italy to a halt** — 24-hour nationwide walkout stops trains, flights and schools across the country.

Sources: AP, SCMP, WMO, KCNA, wire reports. Every story was reported on 4 December 2026.

## How it runs

Python 3.13, standard library only. The program runs with no network, so `entry.png` (drawn in this session, 1024×1024, ~121 KB) ships in the repository and `main.py` copies it to the output directory:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs write identical bytes. The drawing script that produced the image is `draw.py` in the build workspace (kept outside this repository; the shipped image is the deliverable).
