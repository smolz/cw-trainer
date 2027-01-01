# CW Trainer

Learn Morse code in the browser: receiving, sending and practice contacts. It runs offline once loaded, and installs on a phone or tablet like an app. Help is inside the app.

**Try it:** https://smolz.github.io/cw-trainer/

## What it does

- **Receiving:** Koch or LICW order, a level at a time. Each lesson climbs from single characters to groups of five. It tracks the characters you miss or answer slowly and drills them. Character speed, Farnsworth spacing, tone, volume and band noise are adjustable.
- **Words and exchanges:** CW abbreviations with their meanings, common words, and phrases from contacts. Type them, copy in your head (hands-free if you like), or send them.
- **Call signs:** made-up calls in the formats of 21 countries, with busier countries coming up more often. Optional /P, /M, /QRP and call-area suffixes. A speed ladder finds how fast you can copy.
- **Sending:** on-screen paddles, a straight key, or a real paddle through a VBand-type USB adapter (left and right Ctrl). Iambic A, iambic B or Ultimatic. A paddle test shows what arrives from each side and how even your rhythm is. You can choose the keyboard keys.
- **Practice QSOs:** POTA, park to park, SOTA, slow speed contest, CWT, Field Day, SKCC, Brass Knuckle Gang and ragchew, against a built-in partner that works offline.
- **Contest pileup:** two to six stations call you at once, each on its own pitch, speed and strength.
- **Practice log:** keeps the contacts you finish, and exports them as an ADIF file.
- **Band conditions:** noise, other stations, fading, static crashes and uneven sending, in any amount. The noise can be a recording made on 20 meters, and its level is shown as a signal-to-noise ratio.
- **Progress:** practice time and streak, accuracy, response time and the most common mix-ups, with a drill for them.
- **Themes:** nine, including night red, plus text sizes.

![A receiving lesson: the right answer with its code, what was typed, and the on-screen keyboard](docs/images/receive-lesson.png)

## Documentation

- **[User guide](USER_GUIDE.md):** how to use every part of the app, with screenshots.
- **[Release notes](RELEASE_NOTES.md):** what changed in each version. The current version is 1.4.0; the app shows its version at the bottom of Settings.

## Using it

- **Phone, tablet or computer:** open the link above. To install it, use Add to Home Screen (iPhone and iPad: Share menu; Android: browser menu).
- **Offline on a Mac or PC:** download this repository and open `index.html` in a browser.

Progress is stored on each device. You can save it to a file and load it on another device from the Progress page.

## Optional: your own server, for sync and the AI partner

GitHub Pages only serves files, so syncing between devices and the AI practice partner need a small server of your own. `server.py` is one file and needs Python 3.8 or later:

```
python3 server.py
```

It listens on 127.0.0.1 port 8075, so put an HTTPS proxy such as Caddy, nginx or Apache in front of it. Open the app from the server's address, go to Settings, Sync between devices, and tap **Set up sync**. Do that soon after starting it, because the first device to do so owns the sync code. Add other devices by scanning a QR code in the app, or with a six-digit number. Keep its `data` folder private and back it up. One server keeps one person's progress.

**AI partner:** put an API key in `data/ai-key.txt` on the server. The default is Google Gemini; the notes at the top of `server.py` cover other providers. Practice text and your station details are sent to that provider. Without a key, the built-in partner works on its own.

## Tests

The `tests` folder has automatic checks of the lessons, contacts, sound, sync and updates. See [tests/README.md](tests/README.md).

## License

MIT. See [LICENSE](LICENSE).

`qr-reader.js` is [jsQR](https://github.com/cozmo/jsQR), under the Apache License 2.0. See [qr-reader.LICENSE.txt](qr-reader.LICENSE.txt).

The recorded voices (`voice-*.bin`) were made with [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M), a speech model under the Apache License 2.0. They are not recordings of people.
