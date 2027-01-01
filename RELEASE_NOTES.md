# CW Trainer release notes

Newest first. The app shows its version at the bottom of Settings (from 1.0.0).

**How the numbers work:** the first number changes for a major step, the second for new features, and the third for fixes and small adjustments.

**About versions before 1.0.0:** the app had no version numbers until 1.0.0. The 0.x entries were written afterwards, on December 29, 2026, from the web server's log, saved copies, change scripts and the Git history. The dates come from those records, but the 0.x numbers were assigned later, so no copy of the app shows one. Several small updates are grouped where they belong together. Times are US Pacific. The Git history starts at 0.18.0.

| Version | Date | Main change |
|---|---|---|
| [1.4.2](#142) | Dec 31, 2026 | Fixes from a review of 1.4.1 |
| [1.4.1](#141) | Dec 31, 2026 | Fixes from a review of 1.4.0 |
| [1.4.0](#140) | Dec 31, 2026 | Hands-free call signs, numbers, your own text, CWT and park-to-park contacts, practice time |
| [1.3.2](#132) | Dec 31, 2026 | Fixes from a review of 1.3.1 |
| [1.3.1](#131) | Dec 30, 2026 | Fixes from a review of 1.3.0 |
| [1.3.0](#130) | Dec 30, 2026 | Speed ladder, hands-free head copy, sending words, drills for mix-ups, uneven sending |
| [1.2.4](#124) | Dec 30, 2026 | A small code cleanup |
| [1.2.3](#123) | Dec 30, 2026 | Fixes and speedups from a review of 1.2.2 |
| [1.2.2](#122) | Dec 30, 2026 | Fixes from a review of 1.2.1 |
| [1.2.1](#121) | Dec 29, 2026 | Fixes from a review of 1.2.0 |
| [1.2.0](#120) | Dec 29, 2026 | Scan to sync inside the app, signal-to-noise readout, Escape key |
| [1.1.0](#110) | Dec 29, 2026 | Themes, band conditions, words, contest pileup and practice log |
| [1.0.1](#101) | Dec 29, 2026 | Weak character lessons and lesson pace fixed |
| [1.0.0](#100) | Dec 29, 2026 | First numbered version |
| [0.20.2](#0202) | Dec 26, 2026 | Call signs moved on the Receive page |
| [0.20.1](#0201) | Dec 26, 2026 | Squeezed buttons fixed |
| [0.20.0](#0200) | Dec 26, 2026 | Recorded band noise |
| [0.19.1](#0191) | Dec 25, 2026 | Shorter wait after a mistake |
| [0.19.0](#0190) | Dec 25, 2026 | Dits and dahs on screen |
| [0.18.0](#0180) | Dec 25, 2026 | Published on GitHub |
| [0.17.0](#0170) | Dec 25, 2026 | Band noise in receiving lessons |
| [0.16.0](#0160) | Dec 25, 2026 | Call sign practice |
| [0.15.1](#0151) | Dec 25, 2026 | Extra dits and dahs fixed |
| [0.15.0](#0150) | Dec 25, 2026 | One paddle at a time |
| [0.14.0](#0140) | Dec 25, 2026 | Lessons go on after a mistake |
| [0.13.2](#0132) | Dec 21, 2026 | Colored figures on Progress |
| [0.13.1](#0131) | Dec 21, 2026 | iPhone sound fixed |
| [0.13.0](#0130) | Dec 21, 2026 | Slow characters count as weak |
| [0.12.0](#0120) | Dec 21, 2026 | Response times |
| [0.11.1](#0111) | Dec 20, 2026 | First try at the iPhone sound problem |
| [0.11.0](#0110) | Dec 20, 2026 | Single letters only |
| [0.10.0](#0100) | Dec 20, 2026 | Help pages |
| [0.9.0](#090) | Dec 20, 2026 | Receiving speed during a lesson |
| [0.8.0](#080) | Dec 20, 2026 | Larger layout on tablets |
| [0.7.0](#070) | Dec 20, 2026 | Volume sliders, Stop asks first |
| [0.6.0](#060) | Dec 20, 2026 | Code list, plain English, band noise |
| [0.5.0](#050) | Dec 20, 2026 | Hints and own speed in QSOs |
| [0.4.0](#040) | Dec 20, 2026 | Partner speed and letter highlighting |
| [0.3.2](#032) | Dec 20, 2026 | Keyer mode and contact bounce |
| [0.3.1](#031) | Dec 20, 2026 | Sending speed on the paddle test |
| [0.3.0](#030) | Dec 20, 2026 | Paddle test |
| [0.2.0](#020) | Dec 20, 2026 | AI partner through the server |
| [0.1.1](#011) | Dec 20, 2026 | Sync settings and tablet layout |
| [0.1.0](#010) | Dec 20, 2026 | First version |

## 1.4.2

December 31, 2026

Small fixes from an outside review of 1.4.1.

- **Park to park:** your partner now always asks for a park that is missing. Before, a report sent twice with a missed space before the state, such as `5NN 5NNTX`, could pass for one.
- **Portable call signs:** with a call such as W1234/P in Settings, the call is no longer read as a report or a park.
- **CWT:** the letters of a mistyped name or of a state are no longer taken for a member number.
- **Your own text:** AR, SK, BK and BT without brackets are no longer explained as signals when they are sent as letters.

## 1.4.1

December 31, 2026

Fixes from an outside review of 1.4.0.

- **Your own text, hands-free, on an iPhone or iPad:** a line with words the recorded voice does not have is now read by the device's voice. Before, it stayed silent for several seconds.
- **Your own text:** AR, SK, BK, BT and KN on a line of their own, or word by word, are now sent as two letters. Use `+`, `*`, `&` and `=` for the signals AR, SK, BK and BT. `<KN>` also becomes the letters K N, because there is no key to answer it with.
- **Practice time** keeps counting in a hands-free lesson of very short words.
- **Play again** in a hands-free lesson keeps your Time to check, and plays again if the sound was cut off.
- **Your rhythm** starts again when you change your speed in a QSO or the paddle test. The pause after **Clear** or **Repeat (AGN)** no longer counts as a gap.
- **Park to park:** a report is no longer found inside a park number, such as US 15NN. Parks outside the US are recognized when yours is not in Settings.
- **CWT:** a short member number with only some of its digits cut, such as N09 for 909, is understood.

## 1.4.0

December 31, 2026

**Receiving**

- **Head copy for call signs**, also hands-free, with each call sign spelled aloud.
- **Numbers and references**: serial numbers, reports, parks, summits and grid squares, with cut numbers if you like.
- **Your own text**: practice words or phrases that you type or paste, receiving or sending.
- **Close the spacing gap**: a speed ladder that raises only the spacing until it matches your letters.
- **The screen stays on** during a hands-free lesson, where the browser allows it.
- **Time to check** sets how long each hands-free answer stays, from 1 to 5 seconds.
- **P or Space** stops the countdown after a mistake, and **P** pauses a hands-free lesson.
- Recorded voices you no longer use can be removed from the device.

**Sending**

- **My station**: practice sending your own call sign, name, state and other details.
- **Your rhythm** at the end of a sending lesson and of a QSO.
- **Ultimatic** keyer mode: a squeeze repeats the paddle you pressed last.

**Practice QSOs**

- **CWT**, the CWops weekly test: name, and member number or state.
- **POTA park to park**: both of you give a park reference.
- **Stations land slightly off your pitch**, 20 to 60 Hz, as on the air. Turn it off under Band conditions.
- **Tap a contact in the practice log** to see what was sent and which answers were right. The newest 50 keep that.
- Asking `NR?` in a contact without a number now gets their last transmission again. Before, they could send an SKCC number.

**Progress**

- **Practice time** for today, the last 7 days and each of the last 30, with your streak. With sync on, all your devices count together. It starts with this version.
- **Speed ladder bests** for each kind of lesson.

**Mixed versions:** a device still on 1.3 syncs as before and keeps the new data without showing it. To use the new features on a device, update it.

## 1.3.2

December 31, 2026

Small fixes from an outside review of 1.3.1.

- With the Hands-free pause at 0, no recorded voice is downloaded, also when the device lists its own voices late.
- A new version that also changes the offline part of the app now brings its new recorded voices with it.
- Keyboard shortcuts, such as switching to another app, no longer wake the sound while the "Sound is paused" card is up.
- A paddle pressed on that card no longer leaves a stray entry in the timing line.

## 1.3.1

December 30, 2026

Fixes from an outside review of 1.3.0.

- With a keyboard or a paddle, a key pressed on the "Sound is paused" card only brings the sound back. Before, it also counted as an answer or keyed the paddle.
- Recorded voices are saved once and fetched again only with a new version. Before, some servers sent about 1 MB each time the app opened.
- All clips of a recorded voice share one decoder. An iPhone or iPad allows only a few, and could have fallen back to its own voice.
- The note under the Voice list is right as soon as you choose another voice, also on a computer.
- The Voice list appears and disappears with the Hands-free pause slider.
- The volume slider changes a recorded voice while it speaks, also with band noise on.
- With Show dits and dahs set to While it plays, there is no Show code button, because the codes are shown anyway.
- Tapping Show while a hands-free lesson is paused no longer speaks.

## 1.3.0

December 30, 2026

**Receiving**

- **Speed ladder** for call signs and typed words: up 1 wpm after two right in a row, down 1 after a miss. It keeps your best and leaves your speed settings alone.
- **Hands-free head copy:** the answer appears after a pause you choose, which counts down on the page, and the lesson goes on by itself. It can also speak the answer, in one of four recorded voices or in one of your device's own.
- **Vary pitch between groups,** so you do not get used to one tone.
- **Drill confused pairs** on the Progress page, for characters you mix up, such as H and 5. A pair leaves the list once you have both right 20 times in a row.
- **Show code** shows a whole group as it plays, instead of one character per tap. What you got right with its help is now green with a dashed line, not red.
- **Pause** stops the countdown after a mistake, so you can study it.

**Sending**

- **Words and exchanges** on the Send page: abbreviations, common words and phrases to send.
- **Removed:** the key type called Paddle, one at a time. A device that used it changes to iambic A.
- **Rhythm readout** in free sending and the paddle test, with what to aim for. It measures your letter and word gaps, and says when letters are far enough apart to be read as separate words.
- **Keyboard keys** can be changed for each device: Z and X, Space, or your own.

**QSOs**

- **Their sending** in Band conditions makes the other station sound like a person: Machine, Human or Straight key.

**Other**

- After you switch apps in a lesson or QSO, a card says that the sound is paused and that a tap continues.
- Moving a slider saves once instead of at every step.
- The app no longer rewrites its saved copy each time it opens when nothing changed.
- Sync keeps data from newer versions that this one does not know.

## 1.2.4

December 30, 2026

- A small code cleanup in the QR scanner, with a test for it. Nothing works differently.

## 1.2.3

December 30, 2026

Fixes and speedups from an outside review of 1.2.2.

**QSOs and lessons**

- Text you have half typed in **Or type it** stays when you tap **What do I send?** or **End**, or when a message appears above it. The on-screen paddles also stay in place, so a paddle you are holding is not cut off.
- Paddles and **Send** do nothing while "End this QSO?" or "Stop this lesson?" is on screen. What you typed is kept. A paddle you are holding when the question comes up stops sending.
- `GA` is read as Georgia after a name or a Field Day class, not as "good afternoon". A repeated `BKG 73 73` is no longer listed as "best regards".
- The AI partner's replies are no longer thrown away when they contain `DE` for Delaware.
- The Timing line no longer goes missing in a long paddle test or free sending session.

**Speed**

- On an iPhone or iPad, received code is prepared about four times as fast before it plays.
- The Receive page no longer slows down with **Exchanges** and **Only characters I've learned** both chosen at a low level.
- Band noise and static are made once and used again, so coming back to the app is quicker.
- The list of codes beside a QSO is no longer redrawn with every word, so you can scroll or select in it while they send.

**Sync and server**

- Scanning a QR code works even when the saved server address is not a valid one. Before, the page stayed on the camera picture.
- A space before or after the model name in `ai.json` is ignored.

## 1.2.2

December 30, 2026

Fixes from an outside review of 1.2.1.

**Lessons**

- In Exchanges, you can now mark the first character of a later word as missed. The **Missed one** button always counts. With a keyboard, the first Space between two words is just a space, and a second one means missed. Before, both did nothing there.
- **Clear** in a sending lesson also clears the dits and dahs on screen and the timing. Before, the Timing line could describe what you sent before Clear. The line also no longer goes missing in a long sending session.
- On an iPhone or iPad, the answer after a mistake stays on screen until you have tapped to turn the sound back on, and the screen says so.

**QSOs**

- Nothing is sent while you are in another tab or app, or while "End this QSO?" is on screen. That covers your partner's nudges after 15 seconds, their replies, and text you had half sent. The 15 seconds start again when you are back.
- **End** stops what your partner is sending. **Keep going** plays it again.
- `TNX FR RPT` is read as thanks again. 1.2.1 broke that spelling.

**Plain English**

- `73` is read as a number in `73 F`, `73 W` and `BKG 73`.
- `DE` and `AR` are read as Delaware and Arkansas where a state belongs, on the QSO page, in Exchanges and in the list of codes.

**Practice log**

- Export ADIF no longer fails when a contact from an imported file has no end time.

## 1.2.1

December 29, 2026

Fixes from an outside review of 1.2.0.

**Lessons and QSOs**

- Leaving the app right after an answer no longer plays the next group while it is out of sight. The group, or your partner's reply in a QSO, now waits until you are back.
- In a Brass Knuckle Gang QSO, `EN EN` is accepted as the answer to `PROPER R?`.
- `TNX RPT`, `TU RPT`, `FB RPT` and similar are read as thanks for the report. `RPT`, `PSE RPT` and `AGN` still ask for a repeat.
- A chat with your own words ends when `SK` or `E E` is followed by call signs or `K`, and `73 DEGREES` or `73 YRS` no longer ends it.

**Screen**

- On phones, the last button in Band noise and Text size was partly cut off. A row of buttons that does not fit now goes on to a second row. This was also checked with the larger text sizes, where other rows and two pages were too wide.

**Progress and settings**

- Importing a progress file brings back a practice log that was cleared after the file was made.
- A damaged progress file no longer changes anything while the app says "Nothing was changed". Damaged entries in an otherwise good file are skipped.
- Out-of-range values from a file or another device are refused for more settings, such as the pileup size and volume.

**Server**

- A space at the end of the address in `ai.json` is ignored. A broken-off answer from the AI service, or a wrong address, now gives a clear message.

## 1.2.0
December 29, 2026

- **New:** when practice takes a character off your weak list, the score screen says so. It also says when the list is empty.
- **New:** the Escape key stops a lesson or QSO, and closes free sending and the paddle test. It asks first when the Stop button would. Escape again keeps going, and the left and right arrows move between the two answers.
- **New:** Scan QR code, under Settings, Sync between devices. The app reads the code with the device's camera, so an app on an iPhone or iPad Home Screen can be connected by scanning. If the code is for another server, the app asks before it connects.
- **New:** the noise sliders show the signal-to-noise ratio (S/N) in dB, as heard through a 400 Hz filter. The recorded noise is spread wider than the generated hiss, so it reads higher at the same setting.
- **New:** 20 m band, a second band noise recording. It was made directly from a receiver, so it sounds even and full. The first recording is now called Radio speaker.
- **Changed:** on tablets and computers, the lesson sliders are under their labels where there is no room beside them.
- **Fixed:** a copy opened as a file in Chrome could look like a new app, with no progress, about 3 times in 100. Chrome sometimes gives such a page the wrong storage. The app now reloads itself until it finds your progress. The web version was never affected.
- **Changed:** a new copy starts at 18 wpm characters (was 20), a 540 Hz tone (was 600) and 18 wpm sending (was 15). Devices that already use the app keep their settings.
- **Fixed:** the lesson no longer moves on behind the "Stop this lesson?" question.
- **Fixed after a third outside review:** the camera always goes off when scanning stops; a character that was only slow has to get faster before the weak list message mentions it; S/N is right when the recorded noise cannot load; Escape does not turn lost sound back on.
- **Fixed after a fourth outside review, progress:** a backup loaded after Erase progress now brings your results and levels back; before, it said so but added nothing. Loading a backup no longer replaces what is on the device. Changing an unrelated setting can no longer spoil the spacing, and a setting it had already spoiled is repaired.
- **Fixed after a fourth outside review, contacts:** `73 HPE CU AGN` is a goodbye, not a request to repeat. When they ask for your report, name or state, you can send just that. `IC 7300` and `73 F` no longer end a contact, and valid AI replies with BKG numbers, summits or watts are no longer thrown away.
- **Fixed after a fourth outside review, other:** a straight key's tone stops if you tap Clear while holding it; a group no longer starts twice when you tap Play again right away; Stop ends the countdown after a mistake; a second copy of the app in a folder below the first opens correctly.
- **For your own server:** `qr-reader.js` and `band-20m.m4a` are new files, and `server.py` has changed. Copy all three. The reader is jsQR, under the Apache License 2.0; see `qr-reader.LICENSE.txt`.

## 1.1.0
December 29, 2026

- **New:** nine themes under Settings, Look: Auto, Light, Dark, Night red, Terminal (green on black), Console (amber on black), Midnight navy, Earth and Bright.
- **New:** a choice of accent colors, and a text size setting for each device.
- **New:** Band conditions, under Settings and on the QSO page: other stations nearby (QRM), fading (QSB) and static crashes (QRN). They are used in QSOs, and in receiving lessons if you turn that on. Listen plays a station with your settings while you change them.
- **New:** Words and exchanges, on the Receive page: CW abbreviations with their meanings, common words, and short phrases from contacts. They can keep to the characters you have learned.
- **New:** Head copy for words and exchanges: listen without typing, show the answer, and say whether you had it.
- **New:** Contest pileup, a practice QSO in which two to six stations call you at once, each on its own pitch, speed and strength. You work ten of them.
- **New:** a practice log of finished contacts on the QSO page, which syncs with your progress and exports as an ADIF file. The stations are made up, so do not upload the file to LoTW, eQSL, QRZ or POTA.
- **New:** Repeat (AGN) in a QSO plays the other station's last transmission again.
- **New:** Match my sending speed, on the QSO page: the other station sends as fast as you do.
- **New:** sync is set up in the app. The first device taps Set up sync. To add another, tap Add a device, then scan the QR code or enter a six-digit number on the other one. The number works once, for 10 minutes.
- **Changed:** `server.py` no longer makes a sync code when it first starts. Open the app soon after starting it and tap Set up sync, because the first device to do so owns the code. A server that already has a code keeps it.
- **New:** Update ready appears when a newer version has been downloaded, with a Reload button. Opening the app twice is no longer needed, except to get this version.
- **Changed:** the station you are copying stays at the same level when you add noise, static or other stations. It used to get quieter.
- **Changed:** the generated band noise is now steady hiss. Its static crashes moved to the QRN setting, which starts at 0.
- **Fixed:** in a practice QSO, `RST?` got the state instead of the signal report.
- **Fixed:** in a practice QSO that you run, words such as KEENE or TULSA could end the contact, because they contain EE or TU. Only whole words now count as a goodbye.
- **Fixed:** a practice QSO could get stuck when the other station's call sign contained AGN or RPT.
- **Fixed:** with Show dits and dahs set to While it plays, Play again showed the codes at once instead of as each character sounded.
- **Fixed:** a damaged backup file or synced setting could stop the Receive page from opening. Such a value is now ignored.
- **Fixed:** `server.py` no longer prints the sync code each time it starts. It is in `data/sync-code.txt`.
- **New:** the tests are now in the `tests` folder.
- **Fixed after a second outside review, sync:** a newly connected device shows your theme and settings at once; a sync code typed by hand is used only when you tap the button; a scanned QR code is no longer lost if a lesson is open; a contact finished after the log was cleared elsewhere is kept; settings made by a newer version are no longer removed by an older one (from this version on).
- **Fixed after a second outside review, QSOs:** touching the paddle just before the other station answers no longer loses the answer. In a contest pileup, a call followed by R ends the contact, a partial call such as W5NN? is understood, each contact logs its own report, and the letters are highlighted when one station sends.
- **Fixed after a second outside review, sound:** other stations and static stop when the sound connection is lost; code stops when you leave the app on an iPhone or iPad, and the volume slider works there during a transmission; band noise stops on a lesson's score screen; the recorded noise is tried again after a failed download.
- **Fixed after a second outside review, updates:** Later is remembered until you open the app again; updates no longer wait up to 10 minutes on GitHub Pages; a new version also refreshes icons and recordings; the app opens behind servers that redirect `/index.html`.

## 1.0.1
December 29, 2026

- **Fixed:** a weak character lesson with only one weak character sent almost nothing else. One weak character is now about a third of the lesson, and two are about half.
- **Fixed:** in receiving lessons, the pause between a right answer and the next group now follows the spacing setting. It was always about 1.1 seconds. At 18 wpm with spacing at 8, it is now 2 seconds.

## 1.0.0
December 29, 2026

- The version number appears at the bottom of Settings.
- No other changes from 0.20.2. This is the first version with a number and a Git tag (`v1.0.0`).

## 0.20.2
December 26, 2026, 17:45

- **Changed:** on the Receive page, Call signs is now below Jump to a level.

## 0.20.1
December 26, 2026, 17:35

- **Fixed:** the buttons for Show dits and dahs and for Band noise were squeezed on some screens.

## 0.20.0
December 26, 2026, 17:29

- **New:** recorded band noise, a loop of real noise from a quiet stretch of HF. Choose Generated or Recorded on the air under Settings, Sound. The recording works offline once the app is installed. A copy opened as a file plays the generated noise instead.

## 0.19.1
December 25, 2026, 21:02

- **Changed:** after a mistake, a lesson goes on after 2 seconds by default, instead of 5.

## 0.19.0
December 25, 2026, 20:56

- **New:** Show dits and dahs on the Receive page: Off, After I answer, or While it plays.
- **New:** when you send, your dits and dahs appear as you key them. After a mistake, the right code is shown with what you keyed below it.

## 0.18.0
December 25, 2026, 20:26

- **New:** the app is public on GitHub under the MIT license, and can be installed from its GitHub Pages address.
- **Changed:** a copy on GitHub Pages knows that it has no sync server of its own, so Settings asks for a server address there.

## 0.17.0
December 25, 2026, 19:47

- **New:** a Noise slider in receiving lessons. Until now, only practice QSOs had band noise.

## 0.16.0
December 25, 2026, 19:30 to 19:34

- **New:** call sign practice on the Receive page. Calls are made up in the formats of 21 countries, and you can pick several countries or a whole region. Busier countries come up more often.
- **New:** US calls use all the usual formats, with the less common ones coming up less often.
- **New:** optional endings such as /P, /M, /QRP and /7, and an option to use only characters you have learned.

## 0.15.1
December 25, 2026, 18:45 to 18:49

- **Fixed:** extra dits and dahs on Android, such as G coming out as Q. Android repeated the key press while a paddle was held and did not mark it as a repeat, so the app took each one as a new press. The app now ignores them.
- **New:** a wrong character and the paddle test show when each paddle went down and up.
- **New:** for troubleshooting, an option under Help can send paddle timing to your own sync server. It is off by default.

## 0.15.0
December 25, 2026, 18:32

- **New:** a key type called Paddle, one at a time. It ignores a paddle that was already held when you pressed the other one, which avoids squeezes you did not intend.

## 0.14.0
December 25, 2026, 18:01

- **New:** after a mistake, the lesson goes on by itself after a time you set, 5 seconds by default. 0 waits for you to tap Next.
- **New:** speed and spacing sliders on the sending screen.
- **New:** sending has its own spacing setting, separate from receiving.

## 0.13.2
December 21, 2026, 03:36

- **Changed:** the three figures for each character on the Progress page have their own colors.

## 0.13.1
December 21, 2026, 01:13

- **Fixed:** received code was sometimes silent on an iPhone. It now plays through the media player, as a video would.
- **New:** a Sound check under Help, Fixing problems, plays both kinds of sound separately.

## 0.13.0
December 21, 2026, 00:35

- **New:** in receiving, a slow character counts as weak even when you get it right, so it appears in weak character lessons.

## 0.12.0
December 21, 2026, 00:18

- **New:** the app records how long you take to answer each character and shows it on the Progress page.

## 0.11.1
December 20, 2026, 23:41

- **Changed:** the app asks iOS to play sound in Silent Mode as soon as it opens. This was meant to fix missing sound on an iPhone, but did not. 0.13.1 fixed it.

## 0.11.0
December 20, 2026, 23:33

- **New:** Single letters only, on the Receive page, sends one character at a time instead of groups.
- **Fixed:** the sliders on the first screen of a receiving lesson were out of line.

## 0.10.0
December 20, 2026, 23:15

- **New:** Help pages, with a Help button on every main page.
- **New:** Save a copy to share, which makes a single file with none of your details in it.

## 0.9.0
December 20, 2026, 23:01

- **New:** sliders for letter speed and spacing during a receiving lesson.
- **New:** a Done button checks an answer early.
- **Changed:** clearer wording on the button that confirms stopping.

## 0.8.0
December 20, 2026, 22:40

- **Changed:** text, keys and paddles grow to fill larger screens, such as an iPad or an Android tablet.

## 0.7.0
December 20, 2026, 22:29

- **New:** a volume slider on the lesson, QSO, free sending and paddle test screens.
- **Changed:** Stop asks for confirmation once a lesson has started.

## 0.6.0
December 20, 2026, 19:09

- **New:** a list of the codes and abbreviations used in QSOs, with their meanings.
- **New:** what the other station sends is also shown in plain English, as it is sent.
- **New:** separate letter and spacing speeds for the partner.
- **New:** a band noise slider in practice QSOs.
- **New:** a Next QSO button when a contact is finished.

## 0.5.0
December 20, 2026, 18:48

- **New:** What do I send? stays on until you hide it, and follows the contact as it goes.
- **New:** your own sending speed can be changed during a QSO, and your dits and dahs show as you key.
- **New:** the paddle test shows the sound delay the device reports, to explain late sound on Bluetooth headphones.
- **Changed:** End asks for confirmation.
- **Changed:** the QSO page shows both speeds: letters, and with spacing.
- **Fixed:** the sound comes back after switching to another app.
- **Fixed:** the partner could get stuck on your call sign.
- **Fixed:** uneven gaps between dits and dahs.

## 0.4.0
December 20, 2026, 18:26

- **New:** the current letter is highlighted while the other station sends.
- **New:** buttons for the other station's speed, before and during a QSO.

## 0.3.2
December 20, 2026, 18:14

- **New:** the paddle test shows the dits and dahs of each letter, and has a button for the keyer mode.
- **Fixed:** paddle contacts that chatter as they open or close no longer add an element.

## 0.3.1
December 20, 2026, 18:05

- **New:** the sending speed can be changed on the paddle test screen.

## 0.3.0
December 20, 2026, 18:01

- **New:** a paddle test shows what arrives from each side of a connected paddle and can swap dit and dah.
- **New:** support for browsers that report Ctrl and its side without a key code.

## 0.2.0
December 20, 2026, 17:54

- **New:** the server can pass practice QSOs to an AI provider, so the API key stays on the server and devices need only the sync code.

## 0.1.1
December 20, 2026, 17:33

- **New:** a button that shows or hides the sync code.
- **Changed:** the server address works with or without `https://`, and Settings says when to leave it empty.
- **Changed:** on small tablets held sideways, the keyboard and paddles sit beside the text so that everything fits.

## 0.1.0
December 20, 2026, 17:25

The first version put on a server.

- Receiving and sending lessons in Koch or LICW order: new characters, everything so far, then weak characters. Groups climb from one character to five.
- Tracks missed characters and builds drills from them.
- Adjustable speed, Farnsworth spacing and tone.
- Dits and dahs shown only when you ask.
- On-screen paddles, and VBand-type USB adapters.
- Practice QSOs with a built-in partner: POTA, SOTA, slow speed contest, Field Day, SKCC, Brass Knuckle Gang and ragchew.
- Works offline, installs like an app, and can sync between devices through your own server.
