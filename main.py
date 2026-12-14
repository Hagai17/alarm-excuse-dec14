import os

LINE = "Sorry, you unplugged me to charge your phone \u2014 it's at 100%, I'm at 0%, and dead clocks don't do wake-up calls."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
