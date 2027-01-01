# CW Trainer user guide

For version 1.4.0. The same subjects are covered more briefly under **Help** in the app.

**Contents**

1. [Terms used here](#1-terms-used-here)
2. [Open or install the app](#2-open-or-install-the-app)
3. [Your first lesson](#3-your-first-lesson)
4. [Receiving](#4-receiving)
5. [Words and exchanges](#5-words-and-exchanges)
6. [Call signs](#6-call-signs)
7. [Sending](#7-sending)
8. [Practice QSOs](#8-practice-qsos)
9. [Progress and weak characters](#9-progress-and-weak-characters)
10. [Settings](#10-settings)
11. [Sync, backup and privacy](#11-sync-backup-and-privacy)
12. [Your own server and the AI partner](#12-your-own-server-and-the-ai-partner)
13. [Fixing problems](#13-fixing-problems)

## 1. Terms used here

| Term | Meaning |
|---|---|
| **Character speed** | How fast each letter is sent. Called Letters in lessons. |
| **Effective speed** | The overall speed once the gaps are counted. Called Spacing in lessons. |
| **Farnsworth spacing** | Letters sent fast, with longer gaps between them. |
| **Prosign** | Letters sent as one character with no gap, such as AR or SK. Shown with a line over them, or inside < >. |
| **Iambic** | A paddle that alternates dits and dahs while both sides are squeezed. |
| **QSO** | A contact between two stations. |
| **Pileup** | Several stations calling one station at the same time. |
| **QRM** | Interference from other stations. |
| **QRN** | Static, such as from lightning. |
| **QSB** | Fading. |
| **QRS** | Please send slower. |

## 2. Open or install the app

Open https://smolz.github.io/cw-trainer/ in a browser. After the first visit it also works with no internet.

| Device | How to install it |
|---|---|
| iPhone or iPad | Open it in Safari, tap Share, then Add to Home Screen. |
| Android | Open it in Chrome, open the menu, then Install app or Add to Home screen. |
| Mac | In Safari, choose File, then Add to Dock. In Chrome, use the install icon in the address bar. |

You can also download the repository and open `index.html` on a computer. That copy works offline, but it cannot be installed or scan a QR code, and it has no recorded band noise. Chrome is less reliable at keeping progress for a page opened this way, so back up from the Progress page now and then, or use the web version.

**Updates:** when a newer version has been downloaded, **Update ready** appears. Tap **Reload** to use it now, or **Later** to get it the next time you open the app.

If you are coming from 1.0.1 or older, close the app and open it twice. That one time, it cannot tell you that an update is ready.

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

**Vary pitch between groups** moves each group up or down by as much as 140 Hz, so you do not get used to one tone. Play again keeps the pitch of the group.

### During a lesson

![A lesson after a mistake, with the right answer and its code above what was typed](docs/images/receive-lesson.png)

| Button | What it does |
|---|---|
| **Play again** | Repeats the group. It does not count against you. |
| **Show code** | Receiving a group: shows the dits and dahs as they play, or all of them if the group has finished. Characters shown before you typed them do not count as right in the lesson score. If you got them right they are green, with a dashed line under them. Sending, or a character on its own: shows the one you are stuck on, which counts as missed. |
| **Missed one** | Holds the place of a character you did not catch, so you can type the rest. |
| **Done** | Checks your answer early, when you typed fewer characters than were sent. |
| **Pause** | After a mistake, stops the countdown so you can study it. Tap Next when you are ready. |
| **Next** | Goes on after a mistake. Otherwise the lesson goes on by itself after 2 seconds. |
| **Stop** | Asks first, then ends the lesson. The characters you answered still count. |

The bars at the top stand for the groups. A taller bar is a longer group, green was right, red had a mistake, and green stripes were right with the code shown.

The sliders change volume, noise, letter speed and spacing. A speed change starts with the next group, or when you tap Play again.

**With a keyboard:** Space for missed one, Enter for done or next, ← to play again, ↓ to show the code, Esc to stop. After a mistake, P or Space stops the countdown. In a hands-free lesson, P pauses and goes on. For prosigns: `=` BT, `+` AR, `*` SK, `&` BK.

**Esc** also stops a QSO, and closes free sending and the paddle test. Where the button would ask first, so does Esc; press it again to keep going.

### Show dits and dahs

| Choice | What you see |
|---|---|
| **Off** (default) | Nothing unless you tap Show code. Best for learning by sound. |
| **After I answer** | The code of every character once you have answered. |
| **While it plays** | Each character's code as it sounds. You are then reading more than listening, so response times are not recorded and your accuracy will look better than by ear. |

### Choosing speeds

If it feels too fast, lower the spacing first and keep the letters fast. Slow letters tempt you to count dits and dahs, which gets in the way later.

## 5. Words and exchanges

![Words and exchanges on the Receive page](docs/images/words.png)

On the Receive page, below the levels, pick one of three sets. The Send page has the same sets to send.

| Set | What you copy |
|---|---|
| **CW abbreviations** | Such as TNX or WX. The meaning is shown after you answer. |
| **Common words** | Everyday English. |
| **Exchanges** | Short phrases from contacts, such as a report and state. Typing the spaces is optional. With a keyboard, one Space between two words is just a space, and a second one means missed one. |

**Head copy** asks for no typing. Listen, say it to yourself, show the answer, and mark it **Got it** or **Missed it**. With a keyboard, Enter shows the answer and then means got it, and Space means missed it.

**Hands-free pause** appears when Head copy is on. At 0 you tap to see each answer. Above 0, the answer appears after that many seconds and the lesson goes on by itself, counting each one as right unless you tap **Missed it**. The seconds count down on the page, and **Pause** holds them. **Speak the answer** also reads out what it means.

**Voice** sets who speaks; **Hear it** plays it. The choice is kept on each device.

- **Recorded voices:** Emma and Lewis are British, Heart and Michael are American. They were made with a computer voice, and sound the same on every device. The first time you use one, the app downloads about 1 MB, and after that it works offline. Emma is chosen to begin with. These voices follow the Volume slider, like the Morse.
- **This device:** an accent, or one of the voices your device offers. These are always at full volume, so use the Volume slider in a lesson to set the Morse against them. An iPhone or iPad offers only the voices that came with it, not Siri's or ones you downloaded. It also turns the Morse down for a few seconds around these voices, so the app waits for it to come back before the next one. On an iPhone or iPad, a recorded voice is the better choice.

**Only characters I've learned** is on to begin with, so there may be few words at the first levels.

The screen stays on while a hands-free lesson runs, if the browser allows it. **Time to check** sets how long each answer stays, from 1 to 5 seconds.

If you have tried more than one recorded voice, the others stay saved. **Remove** under the Voice list deletes all but the chosen one.

Typed answers count toward each character's results. Head copy keeps a score for the lesson only. Neither one passes a level.

### Speed ladder

Turn on **Speed ladder** for typed words or for call signs. The lesson starts at your character speed, goes up 1 wpm after two right in a row, and down 1 after a miss. A group you got right with Show code changes nothing, but the count of two starts again. The score screen shows the fastest speed you copied, and your best so far. Your speed settings do not change.

If your spacing is slower than your letters, you can choose what the ladder raises:

- **Letters and spacing** raises both together.
- **Close the spacing gap** keeps the letters at your speed and raises only the spacing. Once there is no gap left, both go up. The top of the lesson shows both, such as 18/12 wpm, and it has a best of its own.

## 6. Call signs

![Call sign practice on the Receive page, with country buttons](docs/images/call-signs.png)

Scroll down the Receive page to **Call signs**. Pick one or more countries, or use North America, Europe or World to pick a whole region.

- Busier countries come up more often.
- **Sometimes add /P, /M, /QRP or /7** adds endings heard from portable, mobile and low-power stations.
- **Head copy** works as it does for [words](#5-words-and-exchanges), with the same hands-free pause and voice. The voice spells each call sign.
- **Only characters I've learned** leaves out anything you have not reached. Every call sign needs a number, so this starts working once you have learned one.

The calls are made up; any match with a real station is chance. Your answers count toward each character's results, but not toward passing a level.

### Numbers and references

![Numbers and references on the Receive page, with cut numbers on](docs/images/numbers.png)

Below the call signs. Pick what to copy:

| Kind | Examples |
|---|---|
| **Serial numbers** | 042, NR 108, 599 042 |
| **Reports and power** | 579, 100 W, 72 F |
| **Parks and summits** | US 1234, W7O/NC 048 (sent without the hyphen) |
| **Grid squares** | DM79, FN31PR |

**Cut numbers** sends some digits short, as in contests: N for 9, T for 0, and sometimes A for 1 and E for 5. You can type what was sent or the digit it stands for. References and grid squares are never cut.

### Your own text

**Practice your own text** is at the bottom of the Receive and Send pages. Type or paste words or phrases, one on each line, and choose **Line by line** or **Word by word**. Long lines are split. `=` means BT, `+` AR, `*` SK and `&` BK. Typed as plain letters, such as AR, they are sent as two letters. Also, characters that have no Morse code are left out. The text is kept on this device only.

## 7. Sending

![A sending lesson with on-screen paddles](docs/images/send-lesson.png)

You can send with:

- the on-screen paddles,
- a straight key, or
- a real paddle through a VBand-type USB adapter.

Those adapters act as a keyboard: left Ctrl is dit and right Ctrl is dah. The `[` and `]` keys work too, and you can [choose other keys](#keyboard-keys). Your dits and dahs appear as you key. **Hear it** plays the group, and **Clear** starts it over.

**Speed** is how fast the paddles make dits and dahs. **Spacing** decides how long a pause ends a letter or a word. Set it lower than the speed if letters get split while you think. Both are separate from the receiving speeds.

**Words and exchanges** on the Send page gives you abbreviations, words and phrases to send. You do not have to leave exact gaps between the words. **My station** makes phrases from your details in Settings, such as your call sign, name, state and park, so you practice what you send in every contact.

**Free sending** on the Send page decodes anything you send, with no lesson.

### Test a paddle

A web page cannot tell when you plug in an adapter. Use **Test a paddle** on the Send page to see what arrives from each side. You can change the speed and key type there, and swap dit and dah.

### Your rhythm

After a few characters, free sending and the paddle test show how evenly you send, with what to aim for:

| Reading | Meaning |
|---|---|
| **Fist** (straight key) | Your speed, how long your dahs are next to your dits (3 to 1 is standard), and the gap between letters. |
| **Rhythm** (paddles) | The gaps between letters and words. The app makes the dits and dahs, so those are always even. |

Standard gaps are 3 dits between letters and 7 between words. If your sending spacing is lower than your speed, the aim is a range, from the standard gap up to the one for that spacing.

The app finds the word gaps by comparing your gaps with each other, over your last 60 dits and dahs. If your letters are so far apart that they would be read as separate words, it says so. The same line is shown at the end of a sending lesson and of a practice QSO, once you have sent enough. The pauses between groups and between turns are left out.

In **Test a paddle**, a line between two letters marks a gap that was read as a new word.

Gaps are counted in dits. The number to aim for follows your sending spacing, so it is higher when the spacing is slower than the speed.

### Keyboard keys

If your keyboard has no right Ctrl, choose other keys in Settings, under Sending: Z and X, Space (for a straight key), or two keys of your own. This is kept on each device. Left and right Ctrl always work, so an adapter needs no change. Letters typed in a box are only typed.

### Key types

| Type | How it behaves |
|---|---|
| **Iambic A** | A squeeze alternates, and stops when you let go. |
| **Iambic B** | As A, but adds one more element after you let go of a squeeze. |
| **Ultimatic** | A squeeze repeats the paddle you pressed last. Let go of that one while still holding the other, and it goes back to the other. |
| **Straight key** | You time each dit and dah yourself. |

### If you get extra dits or dahs

1. **Check the sound.** Bluetooth headphones play the tone late, so you hold the paddle too long. Use the speaker or wired headphones.
2. **Check the key type.** If an extra element after a squeeze surprises you, use iambic A. If G comes out as Q, or P as `.--.-`, the first paddle was still held when the last element finished, so let go of it sooner.
3. **Read the timing** under the wrong character. It shows when each paddle went down (↓) and up (↑), in milliseconds.
4. **Lower the sending speed** until each character comes out clean.

## 8. Practice QSOs

![A POTA contact, with the plain English meaning and the code list at the right](docs/images/qso.png)

Add your call sign, name and state in Settings first. Then choose a kind of contact, your part, and the other station's speed.

| Kind | What you exchange |
|---|---|
| **POTA** | Signal report and state |
| **POTA park to park** | Report, park reference and state. Call them with `P2P` and your call |
| **SOTA** | Signal report and summit reference |
| **Slow speed contest** | Name and state, like the K1USN SST |
| **CWT** | Name, and CWops number or state |
| **Field Day** | Class and section |
| **SKCC** | Report, state, name and number |
| **Brass Knuckle Gang** | Report, state, BKG number and a proper roger (EN EN) |
| **Ragchew** | Report, name, QTH, rig, antenna and weather |
| **Contest pileup** | Report and state, from several stations at once. See [Contest pileup](#contest-pileup) |

**On your turn,** key it or type it. Your turn ends after a pause, which is shorter after K, BK or SK.

- **Show their text** shows what they send, highlights the current letter, and puts it in plain English.
- **What do I send?** suggests your next transmission and stays on until you hide it.
- **The log** is for what you copy. Tap **Check my log** to see how you did.
- **Repeat (AGN)** plays their last transmission again. It does not move the contact along.
- **Match my sending speed**, on the QSO page, makes them answer at the speed and spacing you key. Typed answers do not change it.
- **Band noise** adds hiss. Start around a quarter. [Band conditions](#band-conditions) adds the rest.

**Real procedure works.** For example:

- `AGN` or `?` asks for a repeat.
- `STATE?`, `PARK?`, `NR?` or `NAME?` asks for one item.
- `QRS` slows them down.

If they send part of your call and a question mark, send your call again. The stations are made up.

**Your park and CWops number** are in Settings, under Your station. Both are optional: without them, the hints use the park US 0001, and your state in a CWT. In the log, you can type a park with or without the hyphen.

### Contest pileup

![A contest pileup, with several stations calling](docs/images/pileup.png)

You call CQ, and two to six stations answer at once, each on its own pitch, speed and strength. You work ten of them.

1. Send `CQ TEST DE` and your call.
2. Pick one station. Send its call and a report, such as `K7ABC 5NN OR`. If you caught only part, send that part with a question mark, such as `K7?`, and only the stations that match come back.
3. Type what you copy in the boxes. `AGN`, `RST?` and `STATE?` ask for a repeat.
4. Send `TU`. That logs the station and shows what you got right. The rest call again.

If one character of a call is wrong, that station sends its call again to correct you.

### Practice log

![The practice log, with one contact open](docs/images/practice-log.png)

The QSO page keeps your last 1,000 finished contacts. The score is from the first time you checked, before the answers were shown.

**Tap a contact** to see which answers were right and what each of you sent. The newest 50 contacts keep that, and a long chat keeps only its last part. Contacts logged before version 1.4 do not have it.

**Export ADIF** saves a file that logging programs can read. **The stations are made up, so do not upload the file to LoTW, eQSL, QRZ or POTA.** It has no band or frequency, so some programs may ask for one.

### Band conditions

![Band conditions on the QSO page](docs/images/band-conditions.png)

Set these on the QSO page before you start, or in Settings. **Listen** plays a station calling CQ, and you can change the settings while it plays.

| Setting | What it does |
|---|---|
| **Band noise** | **Generated** is hiss shaped like a narrow CW filter. **20 m band** is a recording made directly from a receiver on 20 meters. **Radio speaker** is HF noise recorded in front of a radio's speaker. The slider shows the signal-to-noise ratio. |
| **Other stations (QRM)** | One, two or three stations near your frequency. |
| **Fading (QSB)** | The other station fades down and back up. Deep fading can drop below the noise. |
| **Their sending** | **Machine** is perfectly even. **Human** and **Straight key** are uneven, as from a real operator. |
| **Slightly off your pitch** | In a QSO, each station lands 20 to 60 Hz above or below your tone, and stays there for the whole contact. On unless you turn it off. |
| **Static crashes (QRN)** | Bursts of static that can hide a dit. |

**S/N** is the signal-to-noise ratio: how far the station is above the noise, in dB, as heard through a 400 Hz filter. 20 dB is easy copy. At 0 dB they are equally strong. It counts the noise slider only, not static crashes, fading or other stations.

QSOs always use what you set here. Receiving lessons use QRM, QSB, QRN and Their sending only if you turn on **Use in receiving lessons too**. Your answers still count, so expect lower accuracy.

## 9. Progress and weak characters

![The Progress page, with practice time at the top and weak characters outlined in red](docs/images/progress.png)

### Practice time

The top of the page shows your practice time today, over the last 7 days, and on each of the last 30 days.

- **What counts:** lessons, QSOs, free sending and the paddle test. The clock runs while something plays and for up to 30 seconds after your last key or tap. It stops during **Pause**, on score screens, and while the app is out of sight.
- **Streak:** days in a row with at least one minute. It lasts through today even if you have not practiced yet.
- **All your devices count together** if you use sync.
- **Speed ladder bests** shows the fastest you have copied in each kind of ladder lesson.

The app keeps the last 90 days, starting with version 1.4. Earlier practice was not timed.

### Characters

Each character shows three figures, with receiving and sending tracked separately:

- **Percent right,** over your last 20 tries.
- **Seconds,** your usual time to answer (receiving only). It is the middle of your last 10 times, and appears after three timed answers.
- **Tries.**

**A character is weak** after three tries if it is below 90%. In receiving it is also weak if it is slow: over a second, and at least half as long again as your usual character.

**When practice takes a character off the list,** the score screen at the end of the lesson says so.

**Most often mistaken** lists the pairs you mix up, such as H for 5. **Drill confused pairs** plays groups made of one pair at a time. A pair leaves the list once you have had both characters right 20 times in a row.

**How times are measured:** from the end of the sound to your key press, for right answers to a character sent on its own. Single letters only fills them in fastest. Wireless headphones can make the times longer.

## 10. Settings

| Setting | Range | Default |
|---|---|---|
| Theme | Nine; see below | Auto |
| Accent | Five colors, in the Auto, Light and Dark themes | Gold |
| Text size | Smaller to Largest, for this device only | Normal |
| Character speed | 5 to 40 wpm | 18 |
| Effective speed | 3 to 40 wpm | 10 |
| Tone | 300 to 1000 Hz | 540 |
| Volume | 0 to 100% | 60 |
| Band noise | Generated, 20 m band, or Radio speaker | Generated |
| Noise level in QSOs | 0 to 100% | 0 |
| Other stations (QRM) | Off, Light, Medium, Heavy | Off |
| Fading (QSB) | Off, Light, Deep | Off |
| Their sending | Machine, Human, Straight key | Machine |
| Static crashes (QRN) | 0 to 100% | 0 |
| Use in receiving lessons too | On or off | Off |
| Groups per lesson | 10 to 60 | 25 |
| Longest group | 1 to 5 | 5 |
| Random lengths | On or off | On |
| Passing score | 70 to 100% | 90 |
| After a mistake, go on after | 0 to 15 s; 0 waits for Next | 2 |
| Key type | See [Key types](#key-types) | Iambic A |
| Sending speed | 5 to 40 wpm | 18 |
| Sending spacing | 3 to 40 wpm | 10 |
| Swap paddles | On or off | Off |
| Keyboard keys | Ctrl and [ ], Z and X, Space, or your own; for this device only | Ctrl and [ ] |

**Themes:** Auto follows your device's light or dark setting. The others are Light, Dark, Night red (keeps your night vision), Terminal (green on black), Console (amber on black), Midnight navy, Earth and Bright.

![The Terminal theme](docs/images/theme-terminal.png)

**Your station** holds the details used in practice QSOs. The app's version is at the bottom of the page.

## 11. Sync, backup and privacy

Your progress and settings stay in your browser on your device. Nothing is sent anywhere unless you turn on sync or the AI partner.

- **Backup:** on Progress, use Save to a file. Loading a file adds to what is there.
- **Sync** needs a server that you run (next section). Lessons never need the server.
- **One sync code is one person.** Do not share yours: it gives access to your progress and lets others use your AI key.
- **Clearing the browser's data** erases progress that is not synced or saved.
- **To share the app,** send the web address, or use Save a copy to share in Help. Neither includes your details.

### Set up sync

1. On the first device, open the app from your server's address. Go to Settings, **Sync between devices**, and tap **Set up sync**.
2. To add another device, tap **Add a device** on one that syncs. It shows a QR code and a six-digit number.
3. On the other device, open the app and go to the same place in Settings. Tap **Scan QR code** and allow the camera, or enter the number. It works once, for 10 minutes.

The camera picture is read on the device and is not sent or saved.

**On an iPhone or iPad with the app on its Home Screen,** scan inside the app. If you use the device's own camera, the code opens in Safari, which keeps separate progress.

### How devices are combined

- **Results** from all your devices are added together. No device replaces another.
- **Levels and settings** follow the latest change, even if it goes back a level.
- **Erasing progress** erases it on every device, practice time included. The practice log stays; clear it on the QSO page.

## 12. Your own server and the AI partner

`server.py` serves the app and adds sync. It needs Python 3.8 or later:

```
python3 server.py
```

1. It listens on 127.0.0.1 port 8075. Put an HTTPS proxy such as Caddy, nginx or Apache in front of it, so that phones can install the app.
2. Open the app from that address and [set up sync](#set-up-sync). Do that soon after starting the server, because the first device to do so owns the sync code.
3. The code is kept in `data/sync-code.txt`. To start over, delete that file and restart the server. Your devices keep their progress.
4. Keep the `data` folder private, and back it up. One server keeps one person's progress.

**AI partner (optional).** The built-in partner follows a script and needs no internet. For freer conversation, put an API key in `data/ai-key.txt` on the server and turn on **Use an AI for QSOs** in Settings. The default is Google Gemini; the notes at the top of `server.py` cover other providers. Your station details and what you send go to that provider. If it cannot answer, the built-in partner takes over.

## 13. Fixing problems

| Problem | What to do |
|---|---|
| **No sound** | Check the volume in the app and on the device. After switching apps, a card says that the sound is paused; tap anywhere to continue. If it stays quiet, close the app and open it again. |
| **Still no sound** | Help, Fixing problems has a **Sound check** with two sounds. Which one you hear shows which part is failing. |
| **Sound is late** | That is Bluetooth. It does no harm when receiving. For sending, use the speaker or wired headphones. |
| **The paddle does nothing** | Run Test a paddle. If nothing arrives, try the adapter on a computer. Some phones do not pass it to web apps. |
| **A new feature is missing** | Tap Reload when Update ready appears. If it does not, close the app and open it twice. |
| **"The server did not accept the sync code"** | Tap **Connect again** in Settings. Your progress is still on the device. |
| **Progress is missing** | The installed app and the browser keep separate progress. Use sync, or save and load a file. |
