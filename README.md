# CW Trainer

Learn Morse code in the browser: receiving, sending and practice contacts. It runs offline once loaded, and installs on a phone or tablet like an app. Help is inside the app.

**Try it:** https://smolz.github.io/cw-trainer/

## What it does

- **Receiving:** Koch or LICW order, a level at a time. Each lesson climbs from single characters to groups of five. It tracks the characters you miss or answer slowly and drills them. Character speed, Farnsworth spacing, tone, volume and band noise are adjustable.
- **Call signs:** made-up calls in the formats of 21 countries, with busier countries coming up more often. Optional /P, /M, /QRP and call-area suffixes.
- **Sending:** on-screen paddles, a straight key, or a real paddle through a VBand-type USB adapter (left and right Ctrl). Iambic A, iambic B, or one paddle at a time. A paddle test shows what arrives from each side.
- **Practice QSOs:** POTA, SOTA, slow speed contest, Field Day, SKCC, Brass Knuckle Gang and ragchew, against a built-in partner that works offline.
- **Progress:** accuracy, response time and the most common mix-ups for each character.

![A receiving lesson: the right answer with its code, what was typed, and the on-screen keyboard](docs/images/receive-lesson.png)

## Documentation

- **[User guide](USER_GUIDE.md):** how to use every part of the app, with screenshots.
- **[Release notes](RELEASE_NOTES.md):** what changed in each version. The current version is 1.0.1; the app shows its version at the bottom of Settings.

## Using it

- **Phone, tablet or computer:** open the link above. To install it, use Add to Home Screen (iPhone and iPad: Share menu; Android: browser menu).
- **Offline on a Mac or PC:** download this repository and open `index.html` in a browser.

Progress is stored on each device. You can save it to a file and load it on another device from the Progress page.

## Optional: your own server, for sync and the AI partner

GitHub Pages only serves files, so syncing between devices and the AI practice partner need a small server of your own. `server.py` is one file and needs Python 3.8 or later:

```
python3 server.py
```

It prints a sync code; enter it, and the server's address, under Settings on each device. It listens on 127.0.0.1 port 8075, so put an HTTPS proxy such as Caddy, nginx or Apache in front of it. Keep its `data` folder private and back it up. One server keeps one person's progress.

**AI partner:** put an API key in `data/ai-key.txt` on the server. The default is Google Gemini; the notes at the top of `server.py` cover other providers. Practice text and your station details are sent to that provider. Without a key, the built-in partner works on its own.

## License

MIT. See [LICENSE](LICENSE).
