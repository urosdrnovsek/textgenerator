"""Batch 2 of the fairy-tale pictures: writes prompts/ and resets status.md.

Run: python3 art/new-stories-2/make_prompts.py
Running it resets every row of status.md to `todo`; copy statuses back after.
"""
import pathlib
root = pathlib.Path(__file__).resolve().parent
DIR = 'art/new-stories-2'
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
P = [
# --- Animals with a true-to-life quirk ---
("lenivec_zamuja", "The sloth who was late",
 "A sloth is so slow that he set off for his friend's birthday party a whole week early, and he is still late. Real sloths move so slowly that green algae grow in their fur.",
 "A sunny rainforest canopy. On a thick branch, a small birthday party is going on: a toucan, a little capuchin monkey and a red-eyed tree frog sit around a cake made of fruit, its candles burned right down. Above them, a three-toed sloth with a sweet, sleepy smile hangs upside down from a vine, very slowly reaching down with a present wrapped in a big leaf and tied with a vine. His shaggy fur has a soft green tint. The friends look up at him, laughing and waving.",
 "A small moth sitting in the sloth's fur, as if it lives there.",
 "Warm green-gold jungle light with sunbeams through the leaves."),
("rakec_hisa", "The hermit crab's new house",
 "A hermit crab has grown too big for his shell. When he finds a bigger one, all the crabs line up by size and swap houses, one after another (real hermit crabs really do this).",
 "A sunny sandy beach by the water's edge. A hermit crab, squeezed into a shell that is clearly far too small, stands in front of a big, beautiful empty spiral shell, looking at it with delight. Behind him, a neat row of hermit crabs waits in a line from biggest to smallest, each in a shell a little too small, each looking hopefully at the shell of the crab in front.",
 "The very smallest crab at the end of the line, trying on a sewing thimble.",
 "Bright summer morning, sparkling turquoise water."),
("krt_piknik", "The mole at the picnic",
 "A mole digs his tunnels without looking where he is going, because moles can hardly see. One day he pops up right in the middle of a picnic.",
 "A green meadow with a checked picnic blanket. A hare, a squirrel and a field mouse are having a picnic with little cups, berries and a small cake. In the middle of the blanket, a fresh molehill has burst up, scattering crumbs and berries, and a velvety black mole has popped out of it, blinking and squinting, with a teacup upside down on his head like a hat. The picnickers jump back in surprise, but the mouse is already laughing.",
 "An earthworm peeking out of the sugar bowl.",
 "Bright, soft early-summer sunshine."),
("veverica_gozd", "The forgetful squirrel",
 "In autumn a squirrel buries hundreds of nuts, and in spring she can't remember where. The nuts she forgets grow into young trees (real squirrels plant whole forests this way).",
 "A spring forest floor with moss and young grass. A red squirrel stands holding a big leaf as if it were a map, scratching her head and looking around in confusion. All around her, in odd places (between roots, beside a stone, next to a mushroom), tiny hazel and walnut seedlings with fresh green leaves are sprouting, some with a cracked nutshell still at their base.",
 "A jay hiding a nut in the moss behind a tree, glancing around secretly.",
 "Fresh green spring light, soft sunbeams."),
("flamingo_siv", "The grey flamingo chick",
 "Flamingo chicks are grey, not pink, and they don't know yet how to stand on one leg. A little chick is worried that he will never be pink.",
 "A shallow, calm lake with a flock of pink flamingos, all standing gracefully on one leg in the water. In front of them, a fluffy, round, grey flamingo chick tries to stand on one leg too, wobbling, fluffy wings spread out for balance, looking down at his grey feathers with a worried face. His pink mother bends her long neck down beside him, smiling gently.",
 "A tiny frog on a lily pad, also trying to balance on one leg.",
 "Soft pink-gold evening light reflected in the water."),
("napihnjena_ribica", "The shy pufferfish",
 "A little pufferfish puffs up into a ball whenever she gets scared or shy. Real pufferfish do this, so nobody can swallow them. Her friends show her that a round ball can be fun.",
 "A sunny coral reef. A small pufferfish has puffed herself up into a perfectly round ball with soft little spikes, cheeks blushing pink, eyes shy. Around her, friendly reef fish (striped damselfish and a little yellow butterflyfish) and a small sea turtle gently gather around and smile at her. A string of small bubbles rises from her mouth.",
 "A tiny shrimp hiding behind a shell, also blushing.",
 "Clear turquoise water, sunbeams slanting down from the surface."),
("metuljcek_krila", "The butterfly's first wings",
 "A butterfly has just climbed out of her chrysalis. Her wings are still soft and crumpled, and she must wait in the sun until they dry, before she can fly (that's true).",
 "Close-up on a twig in a summer garden. A young butterfly with a sweet face hangs under the empty, split-open chrysalis, her colourful wings still crumpled and soft like wet tissue paper, slowly unfolding. Below on a leaf, a grasshopper and a snail look up and cheer her on.",
 "A second chrysalis on a nearby twig, just starting to wiggle.",
 "Warm morning sun shining through the soft wings."),
("vidra_zonglira", "The juggling otter",
 "A young otter can juggle pebbles. Real otters really play with stones like this, just for fun. Every evening the river animals come to watch.",
 "A riverbank with smooth flat rocks. A young river otter lies on his back on a sunny rock, tongue out in concentration, juggling three smooth, round pebbles with his front paws. An audience on the bank watches in delight: two frogs, a kingfisher on a reed and a young beaver clapping its paws.",
 "One pebble that fell into the water, with a small fish looking at it in surprise.",
 "Warm golden late-afternoon light, glittering water."),
("rakun_pere", "The raccoon who washed everything",
 "A raccoon loves to dip everything into water and rub it with his little hands (real raccoons do this). One day he washes the dwarfs' whole laundry, including their hats.",
 "A little stream at the edge of a dwarf village with toadstool cottages. A cheerful raccoon with a black mask crouches on a stone in the stream, happily scrubbing a red pointed dwarf hat with his tiny hands. Beside him, on the bank, a neat pile of dripping socks, shirts and hats. A bald dwarf (white beard, no hat) runs toward him, holding his head, half laughing and half surprised.",
 "A frog on a lily pad, rinsing a tiny sock.",
 "Bright, fresh morning light."),
("pujsek_blato", "The piglet's mud spa",
 "A piglet loves mud. The farmyard animals think it's dirty, until she tells them the secret: mud keeps pigs cool and protects their skin from the sun (that's true).",
 "A sunny farmyard with a wooden fence. A pink piglet lies blissfully in a round mud puddle, eyes closed, with a mud mask on her face and two cucumber slices on her eyes. Beside her in the mud, a duck and a goat have joined her, also relaxing. A sunflower droops in the heat by the fence.",
 "A hen at the edge of the puddle, carefully testing the mud with one foot.",
 "Hot, bright summer midday sun."),
("povodni_konj", "The hippo who couldn't swim",
 "A baby hippo can't swim, and nor can any hippo! Real hippos walk and bounce along the river bottom. The little hippo is embarrassed until he shows the fish how he dances under water.",
 "An underwater view of a clear African river. A round baby hippo bounces along the sandy river bottom on tiptoes, cheeks puffed out, holding his breath, like a happy dancer. Small fish swim around him. At the top of the picture, at the water's surface, you can see his mother's head from below, with only her eyes and ears above the water.",
 "A turtle swimming above him, looking astonished.",
 "Green-gold underwater light, sunbeams from the surface."),
("racki_skrat", "The dwarf and the ducklings",
 "Ducklings follow the first moving thing they see after they hatch (that's true). These ducklings see a dwarf first, so now they follow him everywhere.",
 "A sunny forest path by a pond. A dwarf (white beard, green pointed hat, a basket of mushrooms on his arm) is walking along, looking back over his shoulder in surprise. Behind him, in a perfect line, march five fluffy yellow ducklings, copying his steps exactly. One duckling even has a tiny leaf on its head, like his hat.",
 "A piece of broken eggshell lying in the dwarf's basket among the mushrooms.",
 "Warm morning sunlight through leaves."),
("prvi_let", "The first flight",
 "Young birds leave the nest before they can fly well, and they practise by hopping and flapping (that's true). One little bird doesn't dare.",
 "A tree branch with a nest, in a spring garden. Two young birds are already flapping away into the air. The third, a round, fluffy fledgling, clings to the very edge of the branch with both feet, eyes squeezed shut, wings half open. Its mother sits beside it, gently encouraging. Below the tree, a rabbit and a mouse have piled up a soft heap of leaves and petals, just in case.",
 "A caterpillar on the same branch, also looking down nervously.",
 "Bright, fresh spring morning, blossom on the branches."),
("zebrica_crte", "The zebra foal and the stripes",
 "Every zebra has its own pattern of stripes, like a fingerprint. A newborn foal must learn her mother's stripes, so she can find her in the herd (that's true).",
 "The African savanna. A herd of zebras stands close together, all stripes. In the middle, a fluffy little zebra foal with brownish stripes looks around in confusion at so many striped legs and bodies. Her mother bends her head down to her lovingly, nose to nose.",
 "A small bird on one zebra's back, looking just as confused by the stripes.",
 "Warm golden afternoon light, long shadows."),
("ptic_modro", "The bird who loved blue",
 "The bowerbird decorates the front of his home with only blue things: flowers, feathers, berries and buttons (real bowerbirds really do this).",
 "An Australian forest floor. A satin bowerbird with glossy blue-black feathers and violet eyes proudly holds a blue flower in his beak. Behind him stands his bower: two rows of upright sticks forming a little avenue. In front of it, a neat, careful display of blue things: blue feathers, blue berries, blue flowers, blue buttons, a blue ribbon and a blue marble. A brown female bowerbird watches from a low branch, impressed.",
 "A small blue beetle sitting very still in the display, hoping not to be picked up.",
 "Dappled warm sunlight on the forest floor."),
("fenek_usesa", "The fennec fox's big ears",
 "A little fennec fox is teased for his enormous ears. But his ears can hear the tiniest sound in the desert, and one night they help him find a lost baby camel (fennec foxes really hear that well).",
 "Desert dunes at night under a sky full of stars. A small, sandy-coloured fennec fox with huge ears pricked up walks beside a fluffy baby camel, leading the way over a dune. On the top of the next dune, the mother camel looks toward them in relief, lit by moonlight.",
 "A jerboa hopping along behind them on its long legs.",
 "Deep blue starry night, silver moonlight on the sand."),
("kaca_koza", "The snake who lost her skin",
 "A grass snake slips out of her old skin and is frightened: she thinks she has lost herself. The mice find the empty skin and use it as a tunnel (real snakes shed their skin as they grow).",
 "A sunny meadow by a pond, with grass and a few stones. A friendly grass snake (olive-grey with yellow patches behind her head, big kind eyes) looks shiny and new, peering back in surprise at her old, see-through, papery skin lying in the grass behind her. Two mice are crawling through the empty skin as if it were a tunnel, giggling.",
 "A ladybird sitting on the snake's head, as if riding her.",
 "Warm, bright spring sunshine."),
# --- Magical beings ---
("duhec_tema", "The little ghost who was afraid of the dark",
 "A little ghost lives in an old attic, but he is afraid of the dark. The fireflies help him.",
 "An attic at night with old trunks, a rocking horse and round window. A small, round, friendly ghost (soft white, like a little cloud with a smile and big shy eyes, not a sheet) hides behind a trunk, peeking out nervously. Around him, a little group of fireflies glows warmly, lighting up his face. Through the round window, a big moon.",
 "A mouse in a nightcap peeking out of an old boot, holding a tiny candle.",
 "Deep blue night, warm yellow firefly light."),
("povodni_moz", "The water man's lost things",
 "Deep in the lake lives a kind water man. He collects everything people lose in the water and gives it back.",
 "Under the clear water of a lake, a cozy underwater room among waterweed and stones. A kind, round water man with greenish skin, a beard of soft waterweed and a little hat made of a lily pad sits on a rock, carefully polishing a pair of lost spectacles. Around him, on shelves made of driftwood, a neat collection of lost things: a rubber boot, a toy sailing boat, a key, a straw hat, a fishing float, a teddy bear. A crayfish and a little fish help sort them.",
 "A fish wearing a pair of lost spectacles, very pleased with itself.",
 "Green-gold underwater light, sunbeams from above."),
("jeti_skriva", "The shy yeti",
 "A big, fluffy yeti is very shy and always hides. But he is far too big for any hiding place.",
 "A snowy mountain slope with a few small pine trees. A huge, fluffy white yeti with a kind, shy face is trying to hide behind a pine tree that is much too thin and small, holding his breath, eyes squeezed shut. Big, round footprints in the snow lead straight to him. Two chamois and a marmot stand by the footprints, looking from the footprints to the yeti, amused.",
 "A small snowman beside the pine with a tuft of white yeti fur on its head.",
 "Bright winter morning, blue sky, sparkling snow."),
("vila_zvoncki", "The fairy who rang the snowdrops",
 "At the end of winter, a tiny fairy rings the snowdrops like little bells, and the sleepy animals wake up for spring.",
 "A forest floor at the very end of winter, with patches of melting snow and a carpet of white snowdrops. A tiny fairy with shimmering wings and a dress of green leaves flicks a snowdrop flower with her finger, and soft shimmering rings of sound float out of it. Nearby, a bumblebee yawns and stretches on a crocus, and a frog peeks sleepily out from under a leaf.",
 "A ladybird pushing open a leaf like a door, still in a nightcap.",
 "Soft, pale golden early-spring sunlight."),
("prinasalka_sanj", "The dream fairy",
 "Every night the dream fairy flies through the forest with a basket of dreams, and gives each sleeping animal the dream it likes best.",
 "A forest at night. A gentle fairy in a dark blue cloak with a lantern flies between the trees with a basket of glowing, floating dream bubbles. Inside each bubble is a tiny picture: a carrot, a nut, a fish-shaped cloud, a flower. She is softly placing a bubble with a carrot over a rabbit asleep in a hollow; a squirrel curled up in a tree hole already has a nut dream glowing above it.",
 "One dream bubble that floated away, with an owl gently batting at it.",
 "Deep blue night, warm lantern light, soft glow from the bubbles."),
("hisni_skrat", "The house dwarf",
 "In an old farmhouse lives a tiny house dwarf. At night, while everyone sleeps, he mends the socks, and in the morning a saucer of milk is waiting for him.",
 "An old farmhouse kitchen at night, lit by the glow of a tiled stove. A tiny house dwarf (no taller than a cup, with a grey beard, a brown pointed hat and a patched waistcoat) sits on a thimble on the table, darning a big striped sock with a needle as long as his arm. Next to him stand a small saucer of milk and a crumb of bread left for him. A cat sleeps curled up on the warm stove bench.",
 "A mouse quietly borrowing his spool of thread.",
 "Dark night, warm orange glow from the stove."),
("petelin_luna", "The rooster who woke the moon",
 "A young rooster is so eager to crow that he crows at midnight, and wakes up the moon instead of the sun.",
 "A farmyard at night. A young rooster stands on a fence post, chest out, beak wide open, crowing proudly. Above, a big full moon with a sleepy face and a little nightcap blinks down at him, annoyed and yawning. In the window of the henhouse, three hens in nightcaps look out sleepily.",
 "An owl on the barn roof, covering its beak with a wing, laughing.",
 "Deep blue night, silver moonlight, warm light from the henhouse window."),
("zmajevo_jajce", "The hen and the dragon egg",
 "A hen finds a big speckled egg and sits on it. What hatches is not a chick, but a tiny dragon who sneezes little smoke rings.",
 "A cozy farmyard nest of straw. A proud brown hen sits on top of an enormous speckled egg, far too big for her, as if she sits on a little hill. The egg has cracked, and a tiny, round, green baby dragon snout pokes out, blowing a small smoke ring. Three yellow chicks stand around in amazement.",
 "A farm cat behind the straw, holding a tiny bucket of water just in case.",
 "Warm morning light through the barn door."),
("zajcek_carodej", "The little rabbit magician",
 "A little rabbit wants to be a great magician, but his tricks always go a bit wrong. The audience loves him anyway.",
 "A forest clearing with a tree-stump stage and a little curtain made of leaves. A small rabbit in a black cape and a top hat waves a wand. Out of his top hat, instead of doves, comes a confused frog, a fountain of flowers and a long string of colourful scarves. In front of the stage, an audience of forest animals (a badger, a fox cub, squirrels and birds) laughs and claps.",
 "A mouse hiding in the magician's sleeve with a spare bunch of flowers.",
 "Warm evening light, little lanterns hanging from the branches."),
("smrecica", "The smallest fir tree",
 "In the winter forest, the smallest fir tree feels plain and grey. On the longest night, the animals decorate it.",
 "A snowy forest clearing at dusk. A small fir tree stands among tall ones. Forest animals decorate it lovingly: a squirrel hangs a pine cone, two bullfinches lay a garland of red rowan berries along its branches, a fox carefully places a glittering icicle, and a hare holds up a dried apple ring. The little tree looks happy and proud. A big moon rises behind the trees.",
 "A mouse family in a hole between the tree's roots, with a tiny lit window.",
 "Blue winter dusk, a warm golden glow around the decorated tree."),
("zobna_miska", "The tooth mouse",
 "When a little one loses a milk tooth, the tooth mouse comes at night, takes the tooth and leaves a small gift in its place.",
 "A cozy burrow bedroom at night. A little rabbit kit sleeps in a small wooden bed, smiling, with a gap in her front teeth. A tiny mouse with a lantern and a little sack over her shoulder tiptoes out from under the pillow, carrying a small white tooth. Under the pillow she has left a hazelnut wrapped in shiny gold foil.",
 "A baby mouse peeking out of the sack.",
 "Dark night, warm lantern glow."),
("oblacek_oblike", "The cloud who changed shapes",
 "A little cloud can change his shape. The animals in the meadow guess what he is, and he always tries to surprise them.",
 "A summer meadow full of flowers. A hare, a badger, a mouse and a duck lie on their backs in the grass, pointing up at the sky. Above, a fluffy white cloud with a friendly face has shaped himself into an elephant, trunk and all, and is grinning down at them.",
 "A second, tiny cloud trying to copy the elephant, but looking more like a potato.",
 "Bright summer sun, a deep blue sky."),
("vilinski_krog", "The fairy ring",
 "On summer nights, the fairies dance inside a ring of mushrooms. One night, a curious hare is invited to dance with them.",
 "A meadow at night. A perfect ring of small mushrooms glows softly in the grass. Inside it, tiny fairies with shimmering wings dance in a circle, holding hands. At the edge of the ring, a curious hare sits up with his ears raised, and one fairy floats toward him, holding out her hand to invite him in. Fireflies float above.",
 "A snail carrying a tiny lantern, hurrying to the dance, late.",
 "Deep blue night, soft glow from the mushrooms and the fireflies."),
]

assert len(P) == 30 and len({p[0] for p in P}) == 30, len(P)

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
(root/'status.md').write_text(f"""# Status: new story pictures, batch 2

Values: `todo` → `generated` (art agent) → `approved` / `redo: <reason>` (owner only).

| # | id | Status | Notes |
|---|----|--------|-------|
{rows}
""")
print(len(P))
