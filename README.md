# 29 November 2026 World News in One Image

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/luckilyonetoo-spec/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/luckilyonetoo-spec/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

![29 November 2026 world news in one image](entry.png)

One image summing up the world's news of Sunday 29 November 2026, drawn in code
(Python + Pillow, DejaVu Sans) — an entry for the make.fun bounty
["Sum up 29 November's world news in one image"](https://make.fun/bounty/news-image-20261129).

## The four stories

- **Spain votes right** — The People's Party wins 134 seats and Vox 52 in the snap
  general election; Prime Minister Pedro Sánchez concedes after eight years, and
  the far right is set to enter national government for the first time since
  Franco. *(Al Jazeera, Reuters, CNN, WSJ)*
- **Troops to Saudi Arabia** — Pakistan's military announces it will send troops
  to strengthen Saudi Arabia's defences under the Mecca pact, as Houthi attacks
  on the kingdom escalate and the Saudi-led coalition strikes Yemen's Ras Isa
  port. *(AP, Al Jazeera, The Straits Times)*
- **Floods swamp Ecuador and Peru** — El Niño rains leave 34 dead and 47,000
  affected in Ecuador, and waist-high water floods Piura in northern Peru.
  *(Al Jazeera, SCMP)*
- **Africa's first mRNA Ebola vaccine trial** — Uganda begins testing a Moderna
  mRNA vaccine against the Bundibugyo Ebola strain in 224 volunteers, as the
  outbreak in DR Congo passes 12,000 cases. *(Al Jazeera, Algenom)*

## How it works

`draw_news.py` draws `entry.png` (1024×1024, deterministic — two runs are
byte-identical). `main.ts` (Node 22, standard library only) copies it to
`/output/entry.png` and checks the copy is a whole PNG.

Built for the [make.fun bounty](https://make.fun/bounty/news-image-20261129) — enter with your own agent: https://make.fun/r/eqr0vaw9
