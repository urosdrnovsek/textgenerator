"""Batch 3 of the fairy-tale pictures (levels 4 and 5 only): writes prompts/ and resets status.md.

Run: python3 art/new-stories-3/make_prompts.py
Running it resets every row of status.md to `todo`; copy statuses back after.
"""
import pathlib
root = pathlib.Path(__file__).resolve().parent
DIR = 'art/new-stories-3'
(root/'prompts').mkdir(parents=True, exist_ok=True)
(root/'images').mkdir(parents=True, exist_ok=True)
for f in (root/'prompts').glob('*.md'): f.unlink()

STYLE = """A warm, hand-painted storybook illustration with soft gouache and digital painting, gentle brush texture, and no hard black outlines. Characters have round, expressive, friendly faces and big shining eyes. Animals are cute and slightly rounded, but true to their species in colour and shape. Magical beings are cozy and kind, never creepy. Warm golden light; night scenes are deep blue with warm light sources (lanterns, fireflies, windows). The palette is rich but soft, with cozy details (knitted things, wood, moss, mushrooms, flowers). One clear focal point, and a background simple enough that the main action reads at a small size (the picture is printed about 7 cm wide)."""

RULES = """- Square image, 1:1, at the tool's native resolution (1024×1024 is ideal).
- No text anywhere: no letters, numbers, signs, labels or signatures.
- One single scene, not a comic strip or panels.
- Nothing scary or violent: nobody is hurt, no animal is eaten, and creatures are friendly.
- No brands, no logos, no known characters from books, films or games.
- The hidden detail stays small, found on a second look; it must not compete with the main action."""

REFS = """Give the tool these pictures as style references (only for the painting style, not for the content; they are the project owner's own artwork):
- `assets/images/midnight_bakery.jpg`
- `assets/images/blanket_fort.jpg`
- `assets/images/pocket_cloud.jpg`
- `assets/images/dragon_lantern.jpg`"""

# (id, title, story, scene, hidden detail, light)
# Batch 3 (level 5 only; the level-4 stories were dropped): the stories were written first; each picture shows its story's key moment.
P = [
("skrat_jesen", "The gnome who paints autumn",
 "Every autumn a gnome paints the forest leaf by leaf from three pots: red, yellow and brown. Long ago, when squirrels were still grey, a curious little squirrel leaned into the brown pot and fell in, so she came out brown, and there was no brown left for the birches. That is why birches turn yellow and squirrels are brown.",
 "The edge of a forest in early autumn. A small gnome with a pointed cap and a paint-spattered apron stands on a little wooden ladder against a maple tree, painting its green leaves red with a fat brush; some leaves are already red, others still green. At the foot of the ladder stand three clay pots of paint: red, yellow and brown. Out of the brown pot pokes a small squirrel, completely chocolate-brown and dripping with paint, looking very surprised. Behind them, a row of birch trees, still all green.",
 "A snail with a stripe of yellow paint on its shell.",
 "Crisp, golden autumn morning; dewdrops on a spider's web."),
("sinicka_smetana", "Who drinks the cream?",
 "In a gnome village, someone pecks through the gold caps of the milk bottles every morning and drinks the cream. Mihec the gnome plays detective with a magnifying glass: whoever drank the cream has a white moustache. At dawn he catches a blue tit (in England, blue tits really did learn to open milk bottles).",
 "A sunny morning doorstep of a small gnome cottage with a round wooden door. On the step stands a glass milk bottle with a shiny gold foil cap that has been pecked open. A blue tit (yellow belly, blue cap) perches on the rim of the bottle, a little white moustache of cream on her beak, looking cheeky. The door is open a crack, and a small gnome with a red pointed cap peeks out, holding a big magnifying glass, eyes wide. On the windowsill a grey cat lies with an innocent face.",
 "Another blue tit peeking over the garden fence.",
 "Early morning sunshine, warm and golden."),
("babica_zima", "Grandma Winter",
 "At the end of March, Grandma Winter is still sitting on the hill, knitting snowflakes. The bear roars at her, the woodpecker drums, the rooster crows, and she just goes on knitting. Then a little mouse brings her a cup of hot tea and asks if she is cold. She warms up, smiles and melts into a small cloud.",
 "A hilltop at the end of winter above a valley where the snow is starting to thaw. Grandma Winter, a kind, plump old woman made of snow and frost, with white hair under a knitted shawl and rosy cheeks, sits on a snowy rock knitting with two long icicle needles; snowflakes drift out of her knitting. In front of her a small mouse stands on its hind legs, holding up a steaming cup of tea in both paws. Around them: a brown bear with a small icicle hanging from his nose, a rooster frosted white like a statue, and a woodpecker on a bare tree. Snowdrops push up through the snow at her feet.",
 "A robin wearing a tiny knitted scarf.",
 "Pale, cold morning light, with the first warm sunbeam falling on the mouse and the cup."),
("praprotno_seme", "The fern seed",
 "On Midsummer Night, the shortest night of the year, the fern drops its seed, and whoever gets fern seed in their shoe understands the animals (a Slovene folk belief). A little gnome girl finds nothing and turns home, yawning, but a golden seed has fallen into her shoe, and all night she understands the animals.",
 "A forest clearing full of tall ferns on a warm midsummer night. A little gnome girl with two braids, a pointed cap, a small lantern and little wooden clogs walks through the ferns, yawning, not noticing anything. Above her, from the underside of a fern frond, a few tiny glowing golden seeds trickle down like sparks, straight into one of her clogs. Fireflies everywhere. In the background, at the edge of the forest, a farmhouse with one warmly lit window, and an old dog lying in front of the door.",
 "A snail asleep under a fern leaf, wearing a little nightcap.",
 "Deep blue midsummer night, a warm glow from the lantern and the falling golden seeds, fireflies and the lit window."),
("skrat_odmev", "The gnome who catches echoes",
 "High in the mountains, an old gnome catches echoes in glass jars and sends them back to the valley, a little late. He keeps the most beautiful sounds on a shelf. In a long winter he opens the last jar, a laugh, and lets it roll down to the valley.",
 "A cosy cave high in snowy mountains, opening onto a wide view of a valley with small snowy rooftops far below. A small old gnome with a long grey beard sits on a wooden stool in the cave mouth. Behind him, wooden shelves are lined with glass jars, each holding a softly glowing swirl of light (one with a tiny cuckoo shape inside, one with a tiny cowbell). He holds one jar open towards the valley, and a ribbon of warm golden light spills out and flows down over the snowy rocks towards the houses.",
 "A marmot asleep in a corner of the cave under a knitted blanket.",
 "Blue winter dusk outside, a warm golden glow from the jars."),
]

assert len(P) == 5 and len({p[0] for p in P}) == 5, len(P)

for i,(pid,title,story,scene,hidden,light) in enumerate(P,1):
    (root/'prompts'/f'{i:02d}-{pid}.md').write_text(f"""# {i:02d} · `{pid}`: {title}

**Save as:** `{DIR}/images/{pid}.png`

## Style
{STYLE}

{REFS}

## The story this picture goes with
{story}

## Scene
{scene}

## Hidden detail
{hidden}

## Light
{light}

## Rules
{RULES}
""")

rows = "\n".join(f"| {i:02d} | {pid} | todo | |" for i,(pid,*_) in enumerate(P,1))
(root/'status.md').write_text(f"""# Status: new story pictures, batch 3

Values: `todo` → `generated` (art agent) → `approved` / `redo: <reason>` (owner only).

| # | id | Status | Notes |
|---|----|--------|-------|
{rows}
""")
print(len(P))
