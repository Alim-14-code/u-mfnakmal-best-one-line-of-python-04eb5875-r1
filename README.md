# Best One Line of Python — R1

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Alim-14-code/u-mfnakmal-best-one-line-of-python-04eb5875-r1/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Alim-14-code/u-mfnakmal-best-one-line-of-python-04eb5875-r1/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that starts a threaded HTTP server for the current
directory on port 8000 — stdlib only, no imports at the top, no flags:

```python
__import__('http.server').server.ThreadingHTTPServer(('',8000),__import__('http.server').server.SimpleHTTPRequestHandler).serve_forever()
```

Paste it into a Python prompt and the folder is live at
http://localhost:8000. `main.py` writes that line to
`/output/entry.txt`.
