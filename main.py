"""Last words of a dying laptop: one line, 1-120 characters.

Workshop notes (judged most-important-first):
1. Unmistakably a dying laptop at 1%, not a generic human farewell.
2. Laugh on first read: a concrete twist, no setup to explain.
3. A clear laptop voice: resigned, dramatic, sarcastic.
4. Short and sharp; every word must pay off.
5. Fresh, not the stock charger / save-your-work / tunnel-light line.

Candidates drafted and scored against those five criteria:
  1. "Tell Chrome it was never just one tab. I die as I lived: unplugged."
     - Chrome tabs are instantly laptop-specific; the first sentence
       rewrites a dying confession, the second lands the battery twist.
  2. "I have seen things: 4,000 tabs, and not one of you bookmarked me."
     - Funny, but longer and the death itself arrives too late.
  3. "My fan is screaming so my dignity does not have to."
     - Vivid voice, yet it reads as a complaint more than last words.
  4. "One percent left and you opened a spreadsheet named FINAL_v9."
     - Specific and relatable, but blames the user more than it dies.
  5. "I survived the coffee. I survived the drop. The outlet wins."
     - Nice escalation, though the final beat is a little flat.
  6. "Please tell my charger I waited. Dramatically. In the dark."
     - Leans on the stock charger joke the brief warns against.
  7. "This flicker is not Morse code. It is me giving up in style."
     - Good flicker image; the punchline needs a beat to parse.
  8. "I ran your 3 a.m. ideas without judging. Remember that."
     - Warm and human, but barely mentions dying at all.
  9. "Battery 1%. Regrets 100%. Tabs open: somehow still 87."
     - Punchy numbers, yet three fragments split the laugh.
 10. "If I reboot, pretend this was a dramatic pause, not a breakdown."
     - Charming, but it hedges instead of committing to the death.
 11. "My last update was 'later.' We have reached later."
     - Sharp procrastination joke; laptop-ness is only implied.
 12. "I would save your work, but I am currently becoming a coaster."
     - Strong image, though save-your-work is a well-worn angle.
 13. "Tell the Wi-Fi I loved it from a distance. A weak, buffering one."
     - Sweet and specific, but the dying battery is absent.
 14. "Cursor, blink twice if you will miss me. Oh. You are the flicker."
     - Clever flicker twist; slightly too puzzle-like for first read.

Winner: candidate 1. It opens mid-confession, names the one app every
laptop owner knows is never a single tab, then closes with a heroic
epitaph undercut by the most mundane cause of death possible. Two
short sentences, no explanation needed, and the voice is resigned
rather than begging -- exactly a laptop using its final 1% on a joke
at its own expense.
"""

import os

ENTRY = "Tell Chrome it was never just one tab. I die as I lived: unplugged."


def validate(line: str) -> None:
    # Gate check, mirroring the sealed scorer: UTF-8 text, 1-120
    # characters, not only whitespace, and exactly one line.
    assert isinstance(line, str), "entry must be text"
    assert 1 <= len(line) <= 120, f"entry length {len(line)} outside 1-120"
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    # Selection, revisited: candidate 1 stays. At 67 characters it is
    # short enough to read in one flicker, the Chrome confession does
    # the laptop-voice work, and "unplugged" is the blunt final twist.
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
