# Tests

```
python3 tests/run.py            # everything, about 25 minutes
python3 tests/run.py --quick    # logic only, a few seconds
python3 tests/run.py pile words # only tests with these in the name; add -v to see their output
```

| Part | Needs | Covers |
|---|---|---|
| `*.test.js` | Node | Timing, scoring, weak characters, keyer, sync merging, call signs, QSOs, pileups, ADIF. These define how the app must behave on any platform. |
| `browser/` | Google Chrome, and `pip install playwright opencv-python-headless numpy` | The real app in a browser: sound levels and timing, lessons, sending, QSOs, offline use, sync, adding devices, layout |

Everything runs on a temporary copy, so your progress, sync code and `data` folder are never touched. Port 8075 must be free, so stop a local `server.py` first.

**Limits:** many browser tests only check that a feature runs without an error, and print measurements to read with `-v`. They use simulated phones and tablets, not real ones.
