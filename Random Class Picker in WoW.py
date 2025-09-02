import random
import math

#The Two Playable Factions in WoW
faction = ["Alliance", "Horde"]

#The 8 available races to play on the Alliance Faction
alliance_race = ["Human", "Night Elf", "Gnome", "Dwarf", "Worgen", "Draenei", "Pandaren", "Dracthyr"]

#The 8 available races to play on the Horde Faction
horde_race =  ["Orc", "Tauren", "Undead", "Troll", "Blood Elf", "Goblin", "Pandaren", "Dracthyr"]

#All the classes each race can be
human_classes = ["Death Knight", "Druid", "Hunter", "Mage", "Monk", "Paladin", "Priest", "Rogue", "Shaman", "Warlock", "Warrior"]
nightelf_classes = ["Demon Hunter", "Druid", "Hunter", "Mage", "Monk", "Priest", "Rogue", "Warrior", "Warlock"]
gnome_classes = ["Mage", "Rogue", "Warlock", "Warrior", "Death Knight", "Priest", "Monk", "Hunter"]
dwarf_classes = ["Death Knight", "Hunter", "Mage", "Monk", "Paladin", "Priest", "Rogue", "Shaman", "Warlock", "Warrior"]
worgen_classes = ["Death Knight", "Druid", "Hunter", "Mage", "Priest", "Rogue", "Warlock", "Warrior", "Monk"]
draenei_classes = ["Death Knight", "Hunter", "Mage", "Monk", "Paladin", "Priest", "Shaman", "Warrior", "Rogue", "Warlock"]
pandaren_classes = ["Hunter", "Mage", "Monk", "Priest", "Rogue", "Shaman", "Warrior", "Warlock"]
dracthyr_classes = ["Evoker", "Hunter", "Mage", "Priest", "Rogue", "Warlock", "Warrior"]
orc_classes = ["Hunter", "Rogue", "Shaman", "Warlock", "Warrior", "Death Knight", "Mage", "Monk", "Priest"]
tauren_classes = ["Druid", "Hunter", "Shaman", "Warrior", "Death Knight", "Paladin", "Priest", "Monk", "Mage", "Rogue", "Warlock"]
undead_classes = ["Death Knight", "Hunter", "Mage", "Monk", "Priest", "Rogue", "Warlock", "Warrior"]
troll_classes = ["Warrior", "Rogue", "Hunter", "Mage", "Priest", "Shaman", "Druid", "Death Knight", "Warlock", "Monk"]
bloodelf_classes = ["Death Knight", "Demon Hunter", "Hunter", "Mage", "Monk", "Paladin", "Priest", "Rogue", "Warlock", "Warrior"]
goblin_classes = ["Death Knight", "Hunter", "Mage", "Monk", "Priest", "Rogue", "Shaman", "Warlock", "Warrior"]

#The function that selects the Faction
def random_faction_choice():
   random_faction = random.choice(faction)
   return random_faction

random_faction = random_faction_choice()

#This function selects the race within that faction
def random_race_choice():
    if random_faction == "Alliance":
        random_alliance_race = random.choice(alliance_race)
        return random_alliance_race
    elif random_faction == "Horde":
        random_horde_race = random.choice(horde_race)
        return random_horde_race

race_choice = random_race_choice()

#This function selects the race within that faction
def random_class_choice():
    if race_choice == "Human":
        random_class_choice = random.choice(human_classes)
        return random_class_choice
    elif race_choice == "Night Elf":
        random_class_choice = random.choice(nightelf_classes)
        return random_class_choice
    elif race_choice == "Gnome":
        random_class_choice = random.choice(gnome_classes)
        return random_class_choice
    elif race_choice == "Dwarf":
        random_class_choice = random.choice(dwarf_classes)
        return random_class_choice
    elif race_choice == "Worgen":
        random_class_choice = random.choice(worgen_classes)
        return random_class_choice
    elif race_choice == "Draenei":
        random_class_choice = random.choice(draenei_classes)
        return random_class_choice
    elif race_choice == "Pandaren":
        random_class_choice = random.choice(pandaren_classes)
        return random_class_choice
    elif race_choice == "Dracthyr":
        random_class_choice = random.choice(dracthyr_classes)
        return random_class_choice
    elif race_choice == "Orc":
        random_class_choice = random.choice(orc_classes)
        return random_class_choice
    elif race_choice == "Tauren":
        random_class_choice = random.choice(tauren_classes)
        return random_class_choice
    elif race_choice == "Undead":
        random_class_choice = random.choice(undead_classes)
        return random_class_choice
    elif race_choice == "Troll":
        random_class_choice = random.choice(troll_classes)
        return random_class_choice
    elif race_choice == "Blood Elf":
        random_class_choice = random.choice(bloodelf_classes)
        return random_class_choice
    elif race_choice == "Goblin":
        random_class_choice = random.choice(goblin_classes)
        return random_class_choice

class_choice = random_class_choice()

#This function executes the random faction choice defined earlier (at end create a function that calls all of these functions in one go
def my_character_is():
    print("Welcome to World of Warcraft: ")
    print("You should play as a", random_faction, race_choice, class_choice)
    print("Your Journey Awaits!")
my_character_is()