import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)
text = 'Midnight Miso-Butter Toast: one thick slice of day-old sourdough, toasted hard. Mash 1 tbsp salted butter with 2 tsp white miso, spread it on the hot slice so it melts into every hole. Dust 1 tsp white sugar over the top and broil 60 seconds until it blisters into a crackling brulee lid. Finish with a crack of black pepper. Sweet, salty, savoury layers; a shattering top, a warm umami middle - four pantry things, five minutes, no tools.'
with open(os.path.join(OUT, "entry.txt"), "w") as f:
    f.write(text)
