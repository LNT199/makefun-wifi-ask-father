from pathlib import Path

entry = "Sorry, your password is 'AskYourFather,' so I dropped your call and asked him. He said yes to your boss. You start Monday."
print(entry)

try:
    Path("/output/entry.txt").write_text(entry, encoding="utf-8")
except OSError:
    pass
