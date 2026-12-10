import os

line = "I'm the Roomba. I've mapped Maya's house 214 times, and last night I moved her charger two inches. She hasn't noticed."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
