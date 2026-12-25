import os

LINE = "I resolved to quit hitting snooze this year. I broke it at 12:01 a.m. on January 1 — I snoozed the countdown, then slept through my fresh start."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
