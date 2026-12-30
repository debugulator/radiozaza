# Radio Za-Za

The homepage at **[radiozaza.com](https://radiozaza.com)**. It introduces [Dead Air](https://deadair.radiozaza.com), a live world map of conflict, disasters and internet outages, which has [its own repo](https://github.com/debugulator/deadair).

## How it works

A static page with no build step, no outside requests and no tracking. Everything is in `site/`:

```
index.html     the homepage
404.html       shown for any address that doesn't exist
style.css      how both pages look
signal.js      moves the ZA-ZA line on computers with a mouse
dead-air.svg   the Dead Air logo
icon.svg       browser tab icon (icon-180.png is for home screens)
share.png      the picture shown when someone shares the link
fonts/         Overpass, under the SIL Open Font License
```

The page opens lit. After about two seconds the signal dies, and hovering the top section brings it back. The timings are at the top of `signal.js`. Phones, tablets and anyone who asks their device for less motion get the still, lit page.

Each push to `main` publishes `site/` to GitHub Pages in about a minute.

## Preview it locally

```
python3 -m http.server -d site
```

## The song list

This address used to hold a radio station song list. It's kept in the `archive/song-list` branch.
