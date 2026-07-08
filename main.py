import random

name = ()
character_type = [ "cleric", "warrior", "wizard", "rouge"]
mob_type = [ "ogre", "troll", "human", "skeleton" ]
health = (0,1,2,3,4,5,6,7,8,9)
ac = (0,1,2,3,4,5,6,7,8,9)
damage = (0,1,2,3)




class character:
    def __init__(self, name, character_type, health, ac, damage):
        self.name = name             
        self.character_type = character_type
        self.health = health
        self.ac = ac
        self.damage = damage
    


class mob:
    def __init__(self):
        self.mob = mob_type
        self.health = health
        self.ac = ac
        self.damage = damage


bob = character( "bob", "warrior", health = 8, ac = 8, damge = 2)
mob1 = mob( "ogre", health = 6, ac = 6, damge = 3)

