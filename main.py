# script by @Instel12 on Github
# huge thanks to @SWEetOverflows on Youtube for showing how this works

seconds = 600 # 10 min
brush = "🖌️"
char = "•"
cooldown = 3 # gives 3 seconds before it starts

import os

def convtime(seconds):
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    return f"{hours:02}:{minutes:02}:{secs:02},000"

def getbar(amount, total, length, char):
    progress = amount / total
    filled = int(progress * length)
    empty = length - filled
    percent = progress * 100

    bar = char * filled + " " * empty
    return f"{bar}"


output = "1\n00:00:00,000 --> " + convtime(seconds) + "\n" + brush + "\n\n"

for i in range(seconds-cooldown):
    output = output + str(i+cooldown) + "\n" + convtime(i+cooldown) + " --> " + convtime(seconds) + "\n" + char + "\n<div></div>\n\n"
    os.system("cls" if os.name == "nt" else "clear")
    print("Generating...")
    print("["+getbar(i,seconds, 25, "#")+"]")

os.system("cls" if os.name == "nt" else "clear")
print("Done!")
print("["+ "#"*25 + "]")

with open("paint.srt", "w", encoding="utf-8") as file:
    file.write(output)
