from flask import Flask, render_template

app = Flask(__name__)

games_data = [
    {
        "title": "Shadow Clone Strategy Simulator",
        "genre": "Resource-Management & Tactics",
        "gameplay_loop": "Deploy shadow clones to gather resources, defend key points, and overwhelm opponents in tactical missions.",
        "key_mechanics": "Clone Jutsu resource management, strategic unit placement, mission-based objectives.",
        "progression_system": "Unlock advanced clone formations, new jutsu abilities, and more challenging missions.",
        "naruto_twist": "Sacrifice clones for explosive diversions or combine them for powerful multi-clone attacks."
    },
    {
        "title": "Chunin Exam Survival Arena",
        "genre": "Wave-Based Battle Challenge",
        "gameplay_loop": "Survive waves of increasingly difficult ninja opponents in iconic Chunin Exam arenas.",
        "key_mechanics": "Fast-paced combat, environmental traps, item usage, jutsu cooldown management.",
        "progression_system": "Earn points to upgrade stats, unlock new characters, and gain access to forbidden scrolls.",
        "naruto_twist": "Recreate famous exam moments, like facing Gaara or navigating the Forest of Death."
    },
    {
        "title": "Ninja Village Tycoon",
        "genre": "Management Simulation",
        "gameplay_loop": "Build, manage, and expand your own hidden village. Train shinobi, send them on missions, and defend against rival villages.",
        "key_mechanics": "Resource gathering, building construction, ninja training, mission assignment system.",
        "progression_system": "Grow from a small outpost to a major hidden village, attract legendary S-rank ninja, and unlock unique village-specific buildings.",
        "naruto_twist": "Form alliances with other villages, deal with threats from organizations like the Akatsuki, and strive to earn the Kage title."
    },
    {
        "title": "Anbu Stealth Ops",
        "genre": "Stealth & Infiltration",
        "gameplay_loop": "Undertake covert missions as an Anbu Black Ops member. Infiltrate enemy strongholds, gather intelligence, and eliminate targets without being seen.",
        "key_mechanics": "Stealth mechanics (hiding, takedowns), light & shadow system, gadget usage (smoke bombs, kunai), silent assassinations.",
        "progression_system": "Upgrade stealth gear, learn advanced silent jutsu, and unlock high-stakes missions that decide the fate of the village.",
        "naruto_twist": "Missions are based on critical events from the Naruto storyline, operating in the shadows behind the main plot."
    },
    {
        "title": "Tailed Beast Run",
        "genre": "Boss-Rush Fighter",
        "gameplay_loop": "Battle all nine Tailed Beasts in a series of epic, large-scale boss fights.",
        "key_mechanics": "Pattern recognition, dodge mechanics, cinematic quick-time events, jutsu-based combat.",
        "progression_system": "Absorb a portion of each defeated beast's chakra to unlock new transformations and ultimate jutsu.",
        "naruto_twist": "Each fight takes place in a unique, destructible environment reflecting the Tailed Beast's nature."
    },
    {
        "title": "Sage Mode Trials",
        "genre": "Skill-Based Reaction Game",
        "gameplay_loop": "Complete a series of intense timing and reaction challenges to master Sage Mode.",
        "key_mechanics": "Rhythm-based inputs, precision timing, 'stay still' challenges to gather nature energy.",
        "progression_system": "Progress through the trials at Mount Myoboku or Ryuchi Cave, unlocking powerful Sage Arts and summoning allies.",
        "naruto_twist": "Failure results in comical 'frog transformation' states that temporarily alter the gameplay."
    },
    {
        "title": "Ninja Parkour Open-Run",
        "genre": "Free-Running & Exploration",
        "gameplay_loop": "Traverse expansive, open-world rooftops and environments inspired by the Hidden Leaf Village.",
        "key_mechanics": "Chakra-infused movement (wall-running, water-walking), acrobatic maneuvers, time trials, and scroll collecting.",
        "progression_system": "Unlock new areas, cosmetic outfits, and advanced chakra control techniques for faster and more stylish runs.",
        "naruto_twist": "Discover hidden routes and secrets by using specific character abilities, like Byakugan to see hidden paths."
    },
    {
        "title": "Hokage Legacy RPG",
        "genre": "Narrative RPG",
        "gameplay_loop": "As the new Hokage, make critical decisions that shape the future of the Hidden Leaf Village.",
        "key_mechanics": "Dialogue choices, resource allocation, crisis management, character relationship building.",
        "progression_system": "Your choices determine the village's prosperity, the loyalty of its clans, and the narrative outcome of major story arcs.",
        "naruto_twist": "Face dilemmas directly inspired by the challenges previous Hokage faced, from internal clan disputes to external war threats."
    },
    {
        "title": "Summoning Beast Battles",
        "genre": "Creature-Combat System",
        "gameplay_loop": "Collect summoning scrolls and engage in strategic battles with famous beasts like Gamabunta and Manda.",
        "key_mechanics": "Turn-based tactical combat, elemental strengths and weaknesses, team composition, ultimate summoning attacks.",
        "progression_system": "Level up your summoned creatures, unlock new abilities, and find legendary beasts to sign contracts with.",
        "naruto_twist": "Build a bond with your summoned beasts to unlock powerful combination attacks with your main character."
    },
    {
        "title": "Shinobi Card Clash",
        "genre": "Tactical TCG",
        "gameplay_loop": "Build a deck of cards representing famous shinobi, jutsu, and tools. Battle opponents in tactical, turn-based card fights.",
        "key_mechanics": "Deck building, chakra energy management, card combos, strategic placement of ninja on a battlefield grid.",
        "progression_system": "Collect rare cards, build themed decks based on teams (like Team 7) or clans (like Uchiha), and climb the online ranks.",
        "naruto_twist": "Cards can have their effects dramatically altered by 'environment' cards that change the battlefield to iconic locations."
    }
]

@app.route('/')
def index():
    return render_template('index.html', games=games_data)

if __name__ == '__main__':
    app.run(debug=True)
