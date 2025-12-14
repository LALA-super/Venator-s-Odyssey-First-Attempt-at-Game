import random #importing random in order have acces to the probability and chance of the fucntion
class entity:   #creatign the parent class for all entities in the game (player, monsters, bosses etc)
    def __init__(self,name,HP,ATK,symbol): #the constructor for the for the class
        self.name = name
        self.HP = HP            #we then have to assign all the attributes properly, so that the data is stored wihtin the obkject how we want it to
        self.ATK = ATK          #basically it has the object remeber all the charactrsitics
        self.symbol = symbol    

    def alive(self): #this method is simply used to check if the entitiy ois alive
        return self.HP > 0 
    
    def dmg(self, amount): #here is how damage is applied to the entity depending on the situations, helps scale it.
        self.HP -= amount


#monster daughter classes:
class monster(entity):
    def __init__(self,name,HP,ATK,symbol):
        self.name = name
        self.HP = HP
        self.ATK = ATK
        self.symbol = symbol
    def alive(self):
        return self.HP > 0 
    def dmg(self, amount):
        self.HP -= amount
    def __attack__(self,target): #the mosnter will base attack the player with this code
        target.HP -= self.ATK

class elemental(monster): # an elemental, an enemy with a ATK that is boosted by their MANA 
    def __init__(self, name, HP, ATK, MANA, symbol):
        self.name = name
        self.HP = HP        #Redifining the inhertiance
        self.ATK = ATK
        self.MANA = MANA
        self.symbol = symbol
    
    '''
    def __sub__(self, other): #this method allows for attacks to occur on the player, 
       base_damage = self.ATK
       manabonus = 0
       if self.MANA >= 10:
          manabonus = int(self.ATK * 0.5)
          self.MANA -= 10
       if self.MANA < 0:
        self.MANA = 0
       totaldmg = base_damage + manabonus
       other.HP -= totaldmg
'''

    def attack(self,target): #the elemental will attack the player with this code
        base_damage = self.ATK #we first define the base damage, so we have avarible to add the bonus to
        manabonus = int(self.ATK * 0.5) if self.MANA >= 10 else 0 #this line makes sure that the bonus only is applied if the elemental has 10 or higher mana, otherwise it cant
        self.MANA = max(self.MANA - 10, 0) #
        total_damage = base_damage + manabonus #after defining the bonus, we add that tand the og dmg to make the final dmg the player will recive
        target.HP -= total_damage
        print(f"the {self.name} hits  for {self.ATK} damage")
    def __str__(self):
        return self.name
    
    

class draugr(entity): #draugr class, an enemy with high ATK yet constantly takes damage from itself
    def __init__(self, name, HP, ATK, CORR, symbol):
        self.name = name
        self.HP = HP
        self.ATK = ATK
        self.CORR = CORR
        self.symbol = symbol

    def __sub__(self, other):
        other.HP -= self.ATK
        self.energy -= 10
    
        self_damage = int(self.CORR * 0.1)
        self.HP -= self_damage
        self.CORR += 2
    
        if self.HP < 0:
            self.HP = 0
        if other.HP < 0:
            other.HP = 0

    def attack(self, target): #the draugr can now properly attack the polayer with its unique abilities
        target.HP -= self.ATK
        self.HP -= int(self.CORR * 0.1)
        self.CORR += 2
        print(f"the {self.name} hits  for {self.ATK} damage")
    def __str__(self):
        return self.name

class angel(entity):
    def __init__(self, name, HP, ATK, Faith, symbol):
        self.name = name
        self.HP = HP
        self.ATK = ATK
        self.Faith = Faith
        self.symbol = symbol

    
    def __add__(self, value):
        buff = value + int(self.Faith / 10)
        self.HP += buff
        if self.HP > 200:
            self.HP = 200

        chance = random.random(1, 100) #using the random function allows for a probability of chance for the angels faith, so if an angel plays smart, they can last for a long time in a battle, as there is chances that they get healed and stamina boosted

        #below are all the different effects that faith can provide,
        effect = None

        if chance <= self.Faith * 0.3: 
            effect = random.choice(["divine_light", "miracle"])
        
        if effect == "divine_light":
            self.ATK += 10
    
        elif effect == "miracle":
                print(f"{self.name}'s body shines, their HP is restored!")
                self.HP = 200
        else:
            return f"{self.name}'s faith is ignored."
        
    def attack(self, target): #this is how the angel will attack, after its buff or not
        target.HP -= self.ATK 
        print(f"the {self.name} hits  for {self.ATK} damage")

    def __str__(self):
        return self.name


#these next three create the rando attributes for the monsters

def random_elemental():
    return elemental(
        name="Elemental",
        HP=random.randint(20, 40),
        ATK=random.randint(5, 12),
        MANA=random.randint(10, 30),
        symbol="E"
    )

def random_draugr():
    return draugr(
        name="Draugr",
        HP=random.randint(30, 50),
        ATK=random.randint(6, 15),
        CORR=random.randint(5, 15),
        symbol="D"
    )

def random_angel():
    return angel(
        name="Angel",
        HP=random.randint(25, 45),
        ATK=random.randint(4, 10),
        Faith=random.randint(10, 25),
        symbol="A"
    )




#create the boss class
class boss(monster):
    def __init__(self, name, HP, ATK):
        self.name = name
        self.HP = HP
        self.ATK = ATK



#now we create the player class
class player(entity):
    def __init__(self, name, HP, ATK, stamina, range):
        self.name = name
        self.HP = HP
        self.ATK = ATK
        self.stamina = stamina
        self.range = range 

    def __sub__(self, other):
        other.stamina -= self.ATK
        if other.stamina < 0:
            other.stamina = 0

    def __add__(self, val):
        self.stamina += val
        other.stamina -= self.ATK



#create the weapon class
class Weapon:
    def __init__(self, name, symbol, damage_boost=0, range_boost=0):
        self.name = name
        self.damage_boost = damage_boost
        self.range_boost = range_boost
        self.symbol = symbol

class Scimitar(Weapon):
    def __init__(self):
        self.name = "Scimitar"
        self.damage_boost = 5
        self.range_boost = 0
        self.symbol = "Sc"

class Glaive(Weapon):
    def __init__(self):
        self.name = "Glaive"
        self.damage_boost = 0
        self.range_boost = 1
        self.symbol = "G"



#create the trap class
class Trap:
    def __init__(self, name, damage, symbol):
        self.name = name
        self.damage = damage
        self.symbol = symbol

    def active(self, player):
        player.HP -= self.damage


class Spiker(Trap):
    def __init__(self):
        self.name = "Spiker"
        self.damage = 10
        self.symbol = "S"


    def active(self, player):
        player.hp -= self.damage

class Holer(Trap):  
    def __init__(self):
        self.name = "Holer"
        self.damage = 5
        self.symbol = "H"


    def effect(self, player):
        input("fallen into pit, move to escape")
        
    def active(self, player):
        player.HP -= self.damage
        self.effect(player)
    
    
    
