# Radio Za-Za!

Every radio station's tracklist from Leonida, with a Spotify link for every song we could find. Live at **[radiozaza.com](https://radiozaza.com)**.

Unofficial fan project. Not affiliated with Rockstar Games, Take-Two Interactive or Spotify. No music is hosted here.

## How the site is built

```
src/data.json               every station and song (one song per line)
src/pause.template.html     homepage, the pause-menu design   -> radiozaza.com/
src/classic.template.html   the original design              -> radiozaza.com/classic/
assets/                     blurred background images
scripts/build.py            checks the data, then puts it into the templates and writes _site/
scripts/make_bg.py          rebuilds assets/ from the three cover images
```

Each push to `main` runs `scripts/build.py` in GitHub Actions and publishes `_site/` to GitHub Pages. It goes live in about a minute.

## Updating songs

Edit `src/data.json`. Each song is one line:

```json
{"s": "Vice City FM", "a": "Talk Talk", "t": "Talk Talk", "id": 456, "sp": "6Vipnok4Hf5xpH6eJaxvr0"}
```

- `s`: the station. It must match a station name exactly.
- `a`, `t`: the artist and the title.
- `id`: a unique number. For a new song, use the next free one.
- `sp`: the Spotify track id (the part after `open.spotify.com/track/`). Leave it out if the song isn't on Spotify.

Bump `version` and `updated` at the top of the file, then commit. The build stops with a clear error if a song has an unknown station, a duplicate id or a malformed Spotify id. Station song counts are worked out automatically.

To preview locally, run `python3 scripts/build.py`, then `python3 -m http.server -d _site`.
