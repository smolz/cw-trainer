# CW Trainer user guide

For version 1.0.0. The same subjects are covered more briefly under **Help** in the app.

**Contents**

1. [Terms used here](#1-terms-used-here)
2. [Open or install the app](#2-open-or-install-the-app)
3. [Your first lesson](#3-your-first-lesson)
4. [Receiving](#4-receiving)
5. [Call signs](#5-call-signs)
6. [Sending](#6-sending)
7. [Practice QSOs](#7-practice-qsos)
8. [Progress and weak characters](#8-progress-and-weak-characters)
9. [Settings](#9-settings)
10. [Sync, backup and privacy](#10-sync-backup-and-privacy)
11. [Your own server and the AI partner](#11-your-own-server-and-the-ai-partner)
12. [Fixing problems](#12-fixing-problems)

## 1. Terms used here

| Term | Meaning |
|---|---|
| **Character speed** | How fast each letter is sent. Called Letters in lessons. |
| **Effective speed** | The overall speed once the gaps are counted. Called Spacing in lessons. |
| **Farnsworth spacing** | Letters sent fast, with longer gaps between them. |
| **Prosign** | Letters sent as one character with no gap, such as AR or SK. Shown with a line over them, or inside < >. |
| **Iambic** | A paddle that alternates dits and dahs while both sides are squeezed. |
| **QSO** | A contact between two stations. |
| **QRS** | Please send slower. |

## 2. Open or install the app

Open https://smolz.github.io/cw-trainer/ in a browser. After the first visit it also works with no internet.

| Device | How to install it |
|---|---|
| iPhone or iPad | Open it in Safari, tap Share, then Add to Home Screen. |
| Android | Open it in Chrome, open the menu, then Install app or Add to Home screen. |
| Mac | In Safari, choose File, then Add to Dock. In Chrome, use the install icon in the address bar. |

You can also download the repository and open `index.html` on a computer. That copy works offline but cannot be installed, and it has no recorded band noise.

**Updates:** close the app and open it twice. The first time downloads the update, and the second shows it.

## 3. Your first lesson

1. On **Receive**, choose Koch order or LICW order.
2. Tap **Start** next to New pair (New set in LICW order).
3. Listen to each new character until it sounds familiar, then start the drill.
4. Type what you hear. The app moves on by itself when you are right.
5. When you pass, it offers the next step.

Do the same on **Send** once you know a few characters by ear. Try **QSO** when you can copy a call sign.

## 4. Receiving

![The Receive page at level 7 in Koch order](docs/images/receive.png)

**Two orders.** Koch order has 22 levels and usually adds two characters at a time. LICW order is the Long Island CW Club's; it has 15 levels and usually adds three at a time. You can switch at any time, and each keeps its own place.

**Up to three steps in each level**

1. **New pair:** only the new characters.
2. **Everything so far:** all characters up to this level.
3. **Weak characters:** the ones you miss or answer slowly.

Groups start at one character and climb to five, then vary at random. 90% passes. Use **Jump to a level** to go anywhere.

**Single letters only** sends one character at a time. To work on a single letter, turn it on, pick the letter under **Build your own drill**, and start the drill.

### During a lesson

![A lesson after a mistake, with the right answer and its code above what was typed](docs/images/receive-lesson.png)

| Button | What it does |
|---|---|
| **Play again** | Repeats the group. It does not count against you. |
| **Show code** | Shows the dits and dahs of the character you are stuck on. That character counts as missed. |
| **Missed one** | Holds the place of a character you did not catch, so you can type the rest. |
| **Done** | Checks your answer early, when you typed fewer characters than were sent. |
| **Next** | Goes on after a mistake. Otherwise the lesson goes on by itself after 2 seconds. |
| **Stop** | Asks first, then ends the lesson. The characters you answered still count. |

The bars at the top stand for the groups. A taller bar is a longer group, green was right, and red had a mistake.

The sliders change volume, noise, letter speed and spacing. A speed change starts with the next group, or when you tap Play again.

**With a keyboard:** Space for missed one, Enter for done or next, ← to play again, ↓ to show the code. For prosigns: `=` BT, `+` AR, `*` SK, `&` BK.

### Show dits and dahs

| Choice | What you see |
|---|---|
| **Off** (default) | Nothing unless you tap Show code. Best for learning by sound. |
| **After I answer** | The code of every character once you have answered. |
| **While it plays** | Each character's code as it sounds. You are then reading more than listening, so response times are not recorded and your accuracy will look better than by ear. |

### Choosing speeds

If it feels too fast, lower the spacing first and keep the letters fast. Slow letters tempt you to count dits and dahs, which gets in the way later.

## 5. Call signs

![Call sign practice on the Receive page, with country buttons](docs/images/call-signs.png)

Scroll down the Receive page to **Call signs**. Pick one or more countries, or use North America, Europe or World to pick a whole region.

- Busier countries come up more often.
- **Sometimes add /P, /M, /QRP or /7** adds endings heard from portable, mobile and low-power stations.
- **Only characters I've learned** leaves out anything you have not reached. Every call sign needs a number, so this starts working once you have learned one.

The calls are made up; any match with a real station is chance. Your answers count toward each character's results, but not toward passing a level.

## 6. Sending

![A sending lesson with on-screen paddles](docs/images/send-lesson.png)

You can send with:

- the on-screen paddles,
- a straight key, or
- a real paddle through a VBand-type USB adapter.

Those adapters act as a keyboard: left Ctrl is dit and right Ctrl is dah. The `[` and `]` keys work too. Your dits and dahs appear as you key. **Hear it** plays the group, and **Clear** starts it over.

**Speed** is how fast the paddles make dits and dahs. **Spacing** decides how long a pause ends a letter or a word. Set it lower than the speed if letters get split while you think. Both are separate from the receiving speeds.

**Free sending** on the Send page decodes anything you send, with no lesson.

### Test a paddle

A web page cannot tell when you plug in an adapter. Use **Test a paddle** on the Send page to see what arrives from each side. You can change the speed and key type there, and swap dit and dah.

### Key types

| Type | How it behaves |
|---|---|
| **Iambic A** | A squeeze alternates, and stops when you let go. |
| **Iambic B** | As A, but adds one more element after you let go of a squeeze. |
| **One at a time** | Squeezing does nothing. A paddle that was already held is ignored until you let go of it. Suits touch screens and anyone who does not squeeze. |
| **Straight key** | You time each dit and dah yourself. |

### If you get extra dits or dahs

1. **Check the sound.** Bluetooth headphones play the tone late, so you hold the paddle too long. Use the speaker or wired headphones.
2. **Check the key type.** If an extra element after a squeeze surprises you, use iambic A. If G comes out as Q, or P as `.--.-`, try one at a time.
3. **Read the timing** under the wrong character. It shows when each paddle went down (↓) and up (↑), in milliseconds.
4. **Lower the sending speed** until each character comes out clean.

## 7. Practice QSOs

![A POTA contact, with the plain English meaning and the code list at the right](docs/images/qso.png)

Add your call sign, name and state in Settings first. Then choose a kind of contact, your part, and the other station's speed.

| Kind | What you exchange |
|---|---|
| **POTA** | Signal report and state |
| **SOTA** | Signal report and summit reference |
| **Slow speed contest** | Name and state, like the K1USN SST |
| **Field Day** | Class and section |
| **SKCC** | Report, state, name and number |
| **Brass Knuckle Gang** | Report, state, BKG number and a proper roger (EN EN) |
| **Ragchew** | Report, name, QTH, rig, antenna and weather |

**On your turn,** key it or type it. Your turn ends after a pause, which is shorter after K, BK or SK.

- **Show their text** shows what they send, highlights the current letter, and puts it in plain English.
- **What do I send?** suggests your next transmission and stays on until you hide it.
- **The log** is for what you copy. Tap **Check my log** to see how you did.
- **Band noise** adds hiss and static. Start around a quarter.

**Real procedure works.** For example:

- `AGN` or `?` asks for a repeat.
- `STATE?` or `NAME?` asks for one item.
- `QRS` slows them down.

If they send part of your call and a question mark, send your call again. The stations are made up.

## 8. Progress and weak characters

![The Progress page, with weak characters outlined in red](docs/images/progress.png)

Each character shows three figures, with receiving and sending tracked separately:

- **Percent right,** over your last 20 tries.
- **Seconds,** your usual time to answer (receiving only). It is the middle of your last 10 times, and appears after three timed answers.
- **Tries.**

**A character is weak** after three tries if it is below 90%. In receiving it is also weak if it is slow: over a second, and at least half as long again as your usual character.

**How times are measured:** from the end of the sound to your key press, for right answers to a character sent on its own. Single letters only fills them in fastest. Wireless headphones can make the times longer.

## 9. Settings

| Setting | Range | Default |
|---|---|---|
| Character speed | 5 to 40 wpm | 20 |
| Effective speed | 3 to 40 wpm | 10 |
| Tone | 300 to 1000 Hz | 600 |
| Volume | 0 to 100% | 60 |
| Band noise | Generated, or Recorded on the air | Generated |
| Groups per lesson | 10 to 60 | 25 |
| Longest group | 1 to 5 | 5 |
| Random lengths | On or off | On |
| Passing score | 70 to 100% | 90 |
| After a mistake, go on after | 0 to 15 s; 0 waits for Next | 2 |
| Key type | See [Key types](#key-types) | Iambic A |
| Sending speed | 5 to 40 wpm | 15 |
| Sending spacing | 3 to 40 wpm | 10 |
| Swap paddles | On or off | Off |

**Your station** holds the details used in practice QSOs. The app's version is at the bottom of the page.

## 10. Sync, backup and privacy

Your progress and settings stay in your browser on your device. Nothing is sent anywhere unless you turn on sync or the AI partner.

- **Backup:** on Progress, use Save to a file. Loading a file adds to what is there.
- **Sync** needs a server that someone runs (next section). Enter its code on each device under Settings. Results from different devices are combined, and lessons never need the server.
- **One sync code is one person.** Do not share yours: it gives access to your progress and lets others use your AI key.
- **Clearing the browser's data** erases progress that is not synced or saved.
- **To share the app,** send the web address, or use Save a copy to share in Help. Neither includes your details.

## 11. Your own server and the AI partner

`server.py` serves the app and adds sync. It needs Python 3.8 or later:

```
python3 server.py
```

1. It prints a sync code. Enter it under Settings on each device.
2. It listens on 127.0.0.1 port 8075. Put an HTTPS proxy such as Caddy, nginx or Apache in front of it, so that phones can install the app.
3. Keep the `data` folder private, and back it up. One server keeps one person's progress.

**AI partner (optional).** The built-in partner follows a script and needs no internet. For freer conversation, put an API key in `data/ai-key.txt` on the server and turn on **Use an AI for QSOs** in Settings. The default is Google Gemini; the notes at the top of `server.py` cover other providers. Your station details and what you send go to that provider. If it cannot answer, the built-in partner takes over.

## 12. Fixing problems

| Problem | What to do |
|---|---|
| **No sound** | Check the volume in the app and on the device. After switching apps, tap the screen once. If it stays quiet, close the app and open it again. |
| **Still no sound** | Help, Fixing problems has a **Sound check** with two sounds. Which one you hear shows which part is failing. |
| **Sound is late** | That is Bluetooth. It does no harm when receiving. For sending, use the speaker or wired headphones. |
| **The paddle does nothing** | Run Test a paddle. If nothing arrives, try the adapter on a computer. Some phones do not pass it to web apps. |
| **A new feature is missing** | Close the app and open it twice. |
| **Progress is missing** | The installed app and the browser keep separate progress. Use sync, or save and load a file. |
