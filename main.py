from enum import Enum
import random

mob_type = [ "ogre", "troll", "human", "skeleton" ]

class CharacterTypes(Enum):
    CLERIC = "Cleric"
    WARRIOR = "Warrior"
    WIZARD = "Wizard"
    ROGUE = "Rogue"
    OPTEACHER = "OP Teacher"

class Character:

    MAX_HEALTH: int = 9
    MAX_AC: int = 9
    MAX_DAMAGE: int = 3
    # The defaults are a list in this order: [cur_health, cur_ac, damage]
    TYPE_DEFAULTS = {
        CharacterTypes.CLERIC: [6, 7, 1],
        CharacterTypes.WARRIOR: [9, 6, 3],
        CharacterTypes.WIZARD: [5, 5, 2],
        CharacterTypes.ROGUE: [9, 4, 1],
        CharacterTypes.OPTEACHER: [MAX_HEALTH, MAX_AC, MAX_DAMAGE]
    }

    def __init__(self, name: str, character_type: CharacterTypes):
        self.name = name             
        self.character_type = character_type
        self.cur_health = self.TYPE_DEFAULTS[character_type][0]
        self.cur_ac = self.TYPE_DEFAULTS[character_type][1]
        self.damage = self.TYPE_DEFAULTS[character_type][2]


class MobType(Enum):
    OGRE = "Ogre"
    TROLL = "Troll"
    SKELETON = "Skeleton"
    HUMAN = "Human"
    GNOLL = "Gnoll"

class Mob:
     MAX_HEALTH: int = 5
     MAX_AC: int = 6
     MAX_DAMAGE: int = 5
     MOBTYPE_DEFAULTS = {
         MobType.OGRE: [5, 4, 4],
         MobType.TROLL: [4, 5, 5],
         MobType.SKELETON: [2, 6, 3],
         MobType.HUMAN: [4, 4, 4],
         MobType.GNOLL: [3, 5, 3]
     }
     def __init__(self, mob_type: MobType):
        self.Mobtype = mob_type
        self.cur_health = self.TYPE_DEFAULTS[character_type][0]
        self.cur_ac = self.TYPE_DEFAULTS[character_type][1]
        self.damage = self.TYPE_DEFAULTS[character_type][2]

player_name = input("What is your name? ")
print(f"Welcome to the game, {player_name}!")
print()

for character_type in CharacterTypes:
    print(f"    {character_type.value}")
print()
player_type = ""
while player_type not in [ctype.value for ctype in CharacterTypes]:
    player_type = input("Please select a character type from the list above: ")
print(f"{player_name}, you are now a {player_type}!")


#wizard_character = Character( name = player_name, character_type = CharacterTypes.WIZARD, cur_health = 8, cur_ac = 8, damage = 2)
#cleric_character = Character( name = player_name, character_type = CharacterTypes.CLERIC, cur_health = 9, cur_ac = 9, damage = 1)





#my_character = Character( name = player_name, character_type = CharacterTypes(player_type).name, cur_health = 8, cur_ac = 8, damage = 2)
#mob1 = Mob( "ogre", health = 6, ac = 6, damage = 3)

