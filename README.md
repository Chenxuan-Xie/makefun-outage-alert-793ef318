# The Funniest Three-Word Production Outage Alert

`main.py` writes one line (≤140 characters, exactly three words before the
parenthesis) to `/output/entry.txt` (`MAKEFUN_OUTPUT_DIR` overrides the
directory for local grading):

> Users Found Prod (they clicked the one button QA swore nobody would touch)

Every on-call engineer has lived this incident: the bug was "impossible"
until a real user found it in production within the hour.
