# Sunday 6 December 2026 — The World on One Page

![make.fun badge](https://make.fun/badge/news-image-20261206.svg)
![rank](https://make.fun/badge/news-image-20261206/Iruwae/news-image-20261206-entry-r3/rank.svg)
![reward](https://make.fun/badge/news-image-20261206/Iruwae/news-image-20261206-entry-r3/reward.svg)

Entry for the [make.fun bounty "Sum up 6 December's world news in one image"](https://make.fun/bounty/news-image-20261206).

A broadsheet front page for **Sunday 6 December 2026**: Iran claims five
tankers ablaze in the Strait of Hormuz, Eisenkot's midnight deadline to oust
Netanyahu, the Gambia counting its marbles, floods sweeping cars through the
Azores — plus 29 more dated stories across 5 continents and 10 fields, a
world map with numbered pins, a UTC timeline, and a date-check box that names
the big 4–5 December stories deliberately left out.

Every story on the page happened, was first reported, or was scheduled on
Sunday 6 December 2026 in some time zone. Verification badges mark each
story CLAIM / REPORTED / CONFIRMED / OFFICIAL / TODAY.

## How it is built

`draw.py` (Python 3, Pillow) draws the whole 1024×1024 front page: real text
in DejaVu fonts and original flat vector scenes drawn by the script — no
photos, no copied art. `main.ts` (Node 22, stdlib only) copies the rendered
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
