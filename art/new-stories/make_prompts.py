import pathlib
root = pathlib.Path(__file__).resolve().parent
(root/'prompts').mkdir(parents=True, exist_ok=True)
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

P = [
("lisicka_sneg", "The fox cub's first snow",
 "A fox cub sees snow for the first time and dives into it nose first, the way grown-up foxes hunt mice under the snow.",
 "A snowy forest clearing in the early morning, with gentle snowflakes falling. A red fox cub has dived head-first into a deep snowdrift: only its back legs and its bushy tail with a white tip stick up out of the snow. A line of small paw prints leads to the hole, and a puff of snow still hangs in the air.",
 "A robin on a nearby branch, its head tilted, watching the tail.",
 "Soft pink-gold sunrise on white snow, blue shadows."),
("polz_hotel", "The snail hotel",
 "When it rains, a big kind snail opens its shell as a little hotel for the tiny garden creatures.",
 "A garden in the rain, under a big toadstool. A large, friendly snail with a big spiral shell. The shell has tiny round windows with warm light inside, a tiny wooden door and a little chimney with a curl of smoke. A ladybird, a small beetle and an ant peek out of the windows, dry and happy. Rain falls around them and drips off the toadstool's edge.",
 "A wet earthworm hurrying toward the snail, holding a leaf over its head like an umbrella.",
 "Grey-blue rainy light outside, warm yellow glow from the shell windows."),
("zaba_luna", "The frog and the moon",
 "A little frog thinks the moon has fallen into the pond and tries to fish it out.",
 "Night at a small pond with reeds and water lilies. A small green frog sits on a lily pad, reaching with a long reed toward the bright reflection of the full moon on the water. The real full moon is in the sky above, visible in the same picture. Ripples spread from the reed. Fireflies glow among the reeds.",
 "An owl on a branch at the edge, one eye open, looking amused.",
 "Deep blue night, silver moonlight, warm yellow dots of fireflies."),
("zmajcek_kihne", "The little dragon with a cold",
 "A little dragon catches a cold. When he sneezes, soap bubbles come out instead of fire. A tiny dwarf doctor comes to treat him.",
 "Inside a cozy cave furnished like a living room, with a rug, a lamp and a pile of cushions. A small, round, friendly green dragon wrapped in a knitted striped scarf, with a red nose and watery eyes, is mid-sneeze, blowing a big cloud of shimmering soap bubbles. In front of him, a tiny dwarf doctor (white beard, red pointed hat, little round spectacles, a big stethoscope) stands on a footstool holding out a steaming mug of tea. A bubble has just landed on the dwarf's nose. Bubbles fill the upper part of the picture.",
 "The dragon's tail curled around a hot-water bottle with a knitted cover.",
 "Warm lamp light, a rainbow sheen on the bubbles."),
("carovnica_metla", "The witch and the sleepy broom",
 "A young, friendly witch's old broom doesn't want to fly any more. It only wants to sweep, and does loops in the sky instead of flying straight.",
 "Night sky over crooked village rooftops with chimneys. A young, friendly witch (freckles, red hair in two braids, a patched purple dress, striped stockings) hangs on upside down to a broom that is doing a big loop in the air. The broom's bristles are sweeping a little cloud as if it were a floor, leaving a trail of stars like dust. Her black cat clings to the end of the broom with all four paws, holding her pointed hat in its mouth.",
 "In one lit window below, an old man in a nightcap looking up in surprise.",
 "Deep blue night, a big yellow moon, warm windows."),
("skorec_posnema", "The starling who copied every sound",
 "A young starling doesn't have his own song yet, so he copies every sound he hears. The old dwarf keeps running out because he thinks his kettle is whistling.",
 "A clearing with a dwarf's cottage built into a huge toadstool (round door, little windows, smoke from a crooked chimney) and a low twig fence. A shiny, speckled starling sits on the fence, its beak open, singing proudly. The old dwarf (long white beard, green pointed hat, slippers) has rushed out of his door holding a copper kettle that is clearly not steaming, looking at it in total confusion.",
 "A woodpecker on a nearby tree, looking around puzzled, as if it had heard its own drumming.",
 "A fresh spring morning, blossom on the branches."),
("zirafica", "The little giraffe who was afraid of heights",
 "A baby giraffe is afraid of heights: his head is so high up that he doesn't dare to look down.",
 "The African savanna with acacia trees. A baby giraffe stands with wobbly, slightly crossed legs and eyes squeezed shut, his long neck stretched up high. His mother bends her long neck down gently beside him, nose to nose. A small yellow bird sits on the baby's head.",
 "A tortoise at the bottom of the picture, looking up at the giraffe's head, very far away.",
 "Golden savanna light, a warm sky."),
("ledeni_skrat", "The frost dwarf",
 "On the coldest nights, a tiny frost dwarf paints ice ferns on the windows with a brush made of icicles. That's why windows have frost flowers in the morning.",
 "Night, close up on a frosty cottage window pane seen from outside. A tiny frost dwarf (as tall as a pine cone), with an icy white beard full of tiny icicles, a pale blue pointed hat and mittens, stands on the snowy windowsill, painting white feathery frost ferns on the glass with a slender icicle brush. Half the window is already covered in delicate frost patterns. Inside, behind the glass, a tabby cat presses its nose against the window, watching him, with warm firelight in the room behind it.",
 "A small pot of 'paint' next to the dwarf: a snail shell full of glittering snow.",
 "Cold blue night outside, warm orange glow from inside the window."),
("medvedek_ne_zaspi", "The bear cub who couldn't fall asleep",
 "It's time to sleep through the winter, but a bear cub can't fall asleep. He sits at the mouth of the den and watches the first snow.",
 "The entrance of a cozy den under big tree roots, at dusk. The first big snowflakes are falling. A small brown bear cub sits at the entrance, wide awake, eyes open, holding out a paw to catch a snowflake. Behind him inside the den, his big mother bear is curled up fast asleep with a gentle smile.",
 "A tiny dormouse, also awake, peeking out of a hole in the roots above, wrapped in a leaf like a blanket.",
 "Blue winter dusk outside; a soft warm glow inside the den."),
("padla_zvezdica", "The little star who fell",
 "A little star falls out of the sky into the forest. The forest animals work together to get her back up.",
 "Night in a forest clearing. A tiny glowing star with a sweet, sleepy face sits in a soft nest of moss, lighting the faces around her. Around her stand a badger holding a lantern, a hare, a squirrel and a hedgehog, all looking at her kindly. Behind them, an animal ladder is being built: a bear stands at the foot of a tall pine, with a fox on his shoulders and a squirrel on the fox, reaching up toward the sky. Above, in the starry sky, there is one small dark gap where she belongs.",
 "An owl on a branch holding a tiny cup of moonlight-coloured tea for the star.",
 "Deep blue starry night; the star lights everything around it softly gold."),
("pajek_rosa", "The spider's web in the dew",
 "Everyone keeps sweeping away a little spider's web. One misty morning the dew turns it into a sparkling necklace, and the tidy dwarf woman stops her broom and leaves it.",
 "The garden gate of a dwarf's toadstool cottage on a misty early morning. Across the gate hangs a big round spider's web covered in sparkling dewdrops like a pearl necklace, glowing in the first sunlight. A small, round, cute spider (friendly, not scary) sits at its centre. A tidy dwarf woman (round cheeks, white bun, red pointed hat, flowered apron) has stopped with a little broom in her hands, gazing at the web in wonder.",
 "A snail on the gatepost, also admiring the web.",
 "A soft, misty morning, the sun just breaking through, the drops shining."),
("velikan_vrtnar", "The giant gardener",
 "A kind, gentle giant plants whole trees like little seedlings. Where he steps, ponds are left behind, and the animals move in.",
 "Rolling green hills with a tiny village with red roofs in the valley below. A huge, kind, bearded giant in a patched shirt and straw hat kneels on a hill, carefully planting a whole full-grown tree into the ground as if it were a small seedling, his tongue poking out in concentration. Beside him rests his watering can, as big as a house. Behind him, his big footprints in the meadow have filled with water and become small ponds.",
 "A family of ducks swimming in one of the footprint ponds.",
 "A bright, fresh spring morning with soft clouds."),
]

P += [
("zmaj_pek", "The dragon baker",
 "A big gentle dragon is the village baker: he bakes the bread with his warm breath, very, very carefully.",
 "Dawn in front of a little stone bakery at the edge of a village. A big, gentle orange dragon wearing a white baker's apron and a floppy baker's hat breathes a soft, careful flame into a round stone oven, his eyes half-closed in concentration. On a wooden table beside him: round loaves, plaited bread and pretzels, golden and steaming. A small queue of forest animals waits with baskets: a hare, a badger and a hedgehog.",
 "A mouse under the table, carrying away a single crumb on its back.",
 "Pink-gold dawn, a warm orange glow from the oven."),
("krokodil_zobje", "The crocodile at the dentist",
 "A crocodile has a toothache. The only one brave enough to help is a tiny bird dentist with a toothbrush.",
 "A sunny riverbank. A big green crocodile lies with his mouth wide open, his eyes worried, a cheek slightly swollen and a knitted scarf tied around his jaw like a bandage. A tiny bird dentist (a small plover with a little white cap and a round mirror on its head) stands bravely inside his open mouth, scrubbing a big tooth with a tiny toothbrush. Behind, a hippo and a warthog sit waiting their turn on a log, looking nervous.",
 "A frog holding out a tiny cup of water for rinsing.",
 "Bright, warm midday sun, glittering river."),
("pingvin_poletje", "The penguin who went looking for summer",
 "A penguin has only ever seen ice. He floats away on a small piece of ice to find out what summer is.",
 "A small ice floe, slowly melting, has drifted up to a sunny sandy beach with palm trees. A penguin stands on it with a little bundle on a stick over his shoulder and a straw hat that is far too big, staring at the warm sand in wonder. Seagulls on the beach stare back at him in surprise.",
 "A crab on the sand holding out a tiny striped towel.",
 "Bright summer sun, turquoise sea."),
("strasilo", "The scarecrow who loved birds",
 "A scarecrow is supposed to scare the birds away, but he loves them too much. He lets a bird family build a nest in his hat.",
 "A golden wheat field at sunset. A friendly scarecrow with a stitched, kind smile, a patched coat and straw sticking out of the sleeves stands with outstretched arms. In his old straw hat there is a nest with a mother bird and three baby birds with open beaks. A sparrow sits on each outstretched arm, and he looks up at the nest happily.",
 "A field mouse peeking out of his coat pocket.",
 "Warm golden sunset, a long soft shadow."),
("jazbec_pospravlja", "The tidy badger",
 "A badger is the tidiest animal in the forest. Every spring he airs out his bedding of grass and leaves (real badgers really do this).",
 "A sunny spring forest clearing in front of a badger's burrow in a bank. A badger in a little apron is hanging bundles of dry grass and leaves on a washing line strung between two trees, a small feather duster tucked under his arm. A neat row of tiny boots stands by the burrow's entrance.",
 "A messy young fox peeking from behind a tree, leaves stuck in its fur, looking guilty.",
 "Fresh spring sunlight through young leaves."),
("pikapolonica_pike", "The ladybird who lost her spots",
 "A ladybird flies through the rain and her spots wash off. Her friends help her find new ones.",
 "A garden after rain, close up on a big green leaf with water drops. A ladybird with a plain red back, no spots at all, looks sad and surprised. A friendly beetle stands beside her holding a tiny brush, carefully painting one round black spot on her back. A red fly agaric toadstool with white dots stands next to them like a friend offering its spots.",
 "One black spot lying in the grass under the leaf, like a lost button.",
 "Fresh after-rain light, sparkling drops."),
("vilinska_posta", "The fairy post",
 "A tiny fairy is the forest's postwoman. She delivers letters riding a dragonfly.",
 "A sunny forest edge with ferns and flowers. A tiny fairy with shimmering wings, a little postbag full of leaf envelopes sealed with red berries, rides a blue dragonfly. She is handing a leaf envelope to a mouse, who opens a little round door in the roots of a tree, wearing an apron. The envelopes have no writing on them.",
 "A snail with a tiny parcel tied on its shell, heading the same way.",
 "Soft morning sunshine with floating light specks."),
("skratje_jagoda", "The dwarfs and the giant strawberry",
 "In the dwarfs' garden, one strawberry has grown as big as a pumpkin. All the dwarfs together try to bring it home.",
 "A garden path among strawberry plants. Four dwarfs (white beards, pointed hats in different colours) are pushing an enormous strawberry, as big as a pumpkin, in a wooden wheelbarrow up the path. One pulls with a rope, two push, and the smallest one rides on top of the strawberry, pointing the way. A bee hovers nearby, curious.",
 "A slug following them with a napkin tied around its neck.",
 "Warm early-summer afternoon sun."),
("lunin_skrat", "The moon dwarf",
 "Every night a little dwarf climbs up to the moon on a ladder and polishes it. Each night he polishes a little more of it, and that's why the moon grows.",
 "A deep blue night sky full of stars. A tall, thin wooden ladder leans against a big crescent moon. At the top, a small dwarf (white beard, dark blue pointed hat with a tiny star on the tip) polishes the moon with a big soft cloth, making it shine. Beside him on the ladder hangs a bucket full of glowing starlight. Far below, rooftops of a sleeping village.",
 "An owl flying up to the dwarf with a small sandwich in its beak.",
 "Deep blue night, silver moonlight, warm windows far below."),
("kameleon_odeja", "The chameleon on the quilt",
 "A chameleon changes colour to match whatever he sits on. One day he falls asleep on a patchwork quilt.",
 "A cozy room with a colourful patchwork quilt spread over a bed. A chameleon is asleep in the middle of the quilt, smiling, and his skin has turned into a patchwork of colourful squares just like the quilt, so he is almost invisible. A small gecko friend stands on the pillow, laughing, pointing at him.",
 "A ball of wool with knitting needles in a basket by the bed, in exactly the chameleon's usual green.",
 "Warm, soft morning light."),
("stonoga_cevlji", "The centipede buys shoes",
 "A centipede goes to the cobbler to buy new shoes. But how many shoes does a centipede need?",
 "A tiny cobbler's workshop under a tree root, with shelves of little shoes. A cheerful centipede sits on a bench with many legs stretched out, already wearing a long row of colourful little boots, with many more legs still bare. The cobbler, a mouse with spectacles and a leather apron, stands among towering stacks of shoe boxes, holding a measuring tape, mopping her forehead.",
 "One tiny boot that has rolled away and is being sniffed by a beetle.",
 "Warm workshop lantern light."),
("ostrizena_ovca", "The sheep who lost her wool",
 "In spring a sheep has her wool cut. Now she feels cold and bare, so her farmyard friends knit her a scarf.",
 "A green spring meadow by a farm fence. A freshly shorn sheep, thin and pink-white, stands shivering and shy, her knees together. A goat, a hen and a cow are wrapping a long, colourful, slightly crooked hand-knitted scarf around her neck. The hen still has knitting needles under her wing.",
 "A pile of fluffy white wool by the fence, with a bird pulling a tuft out of it for its nest.",
 "Fresh, slightly breezy spring sunshine."),
("morski_konjicek", "The seahorse dad",
 "In seahorses, it's the dad who carries the babies (that's true!). One day, all his babies are born at once.",
 "Under the sea, among swaying seagrass and coral. A proud orange seahorse dad, his tail curled around a strand of seagrass, and around him a cloud of tiny baby seahorses bursting out into the water like confetti. A crab and a little striped fish watch, amazed.",
 "A starfish on a rock, holding up one arm as if waving to the babies.",
 "Clear turquoise water, sunbeams slanting down from the surface."),
("medved_frizura", "The bear at the bird barber's",
 "In spring a bear's thick winter fur gets shaggy. The birds comb it and take the loose hair for their nests (birds really line their nests with fur).",
 "A sunny forest in spring. A big brown bear sits on a tree stump as if on a barber's chair, eyes closed, smiling with pleasure. Three small birds (a tit, a sparrow and a robin) work on his shaggy fur: one combs it with a tiny comb, the others fly off with tufts of brown fur in their beaks, toward nests in the branches.",
 "One nest on a branch already lined with soft brown bear fur, with three small eggs.",
 "Bright spring light, fresh green leaves."),
("kukavica_ura", "The cuckoo who overslept",
 "The little cuckoo in the dwarfs' cuckoo clock should call every hour, but one night she oversleeps.",
 "A cozy dwarf kitchen at night, lit by a single candle. On the wall hangs a carved wooden cuckoo clock (the face has no numbers, only dots). Its little door is open and the cuckoo bird leans out in a nightcap, yawning. Below, a dwarf family in long nightshirts and nightcaps (father, mother and a small child) stands in the doorway, the father holding the candle, all looking up at the clock.",
 "A mouse asleep inside the clock's pendulum case, curled up on the weight.",
 "Dark night, warm candlelight."),
("vetrcek", "The little wind",
 "A little wind is very playful: he blows away hats and laundry. Then he finds out what he's good for.",
 "A summer meadow full of dandelion clocks. A small, playful wind, painted as a soft white swirl with a chubby face and puffed cheeks, blows a stream of dandelion seeds across the meadow. A dwarf runs after his flying pointed hat. A ladybird rides on one of the floating dandelion seeds.",
 "A small red kite tangled in a bush, waiting for the wind.",
 "Bright summer light, a blue sky with soft clouds."),
("zaspani_trol", "The sleepy troll",
 "A big, gentle troll has been asleep for so long that grass and flowers grow on his back and goats graze there. In spring he wakes up and stretches.",
 "A green mountain landscape. What looks like a grassy hill is the back of a huge, sleepy, kind troll lying on his tummy, covered in moss, flowers and a small tree. Goats graze on his back. He has just opened one big, sleepy eye and is yawning enormously, and a flock of birds flutters up from his shoulder.",
 "A dwarf sitting on the troll's ear, fishing in a puddle on his shoulder.",
 "A soft spring morning, mist in the valleys."),
("levcek_rjove", "The lion cub who couldn't roar",
 "A lion cub wants to roar like his dad, but all that comes out is a tiny squeak.",
 "The African savanna at sunset. A lion cub stands on a rock, chest puffed out, mouth wide open, trying to roar with all his might, but only a tiny squeak comes out (shown with a very small, wobbly puff of breath). A family of meerkats on a termite mound stares at him, and one tries not to laugh. Behind, in the tall grass, his big father lion watches with a warm, amused smile.",
 "A butterfly sitting calmly on the cub's tail, not frightened at all.",
 "Warm orange sunset, long shadows."),
]

for i,(pid,title,story,scene,hidden,light) in enumerate(P,1):
    (root/'prompts'/f'{i:02d}-{pid}.md').write_text(f"""# {i:02d} · `{pid}`: {title}

**Save as:** `art/new-stories/images/{pid}.png`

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
(root/'status.md').write_text(f"""# Status: new story pictures

Values: `todo` → `generated` (art agent) → `approved` / `redo: <reason>` (owner only).

| # | id | Status | Notes |
|---|----|--------|-------|
{rows}
""")
print(len(P))
