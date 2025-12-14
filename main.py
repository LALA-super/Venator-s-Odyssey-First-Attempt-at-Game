import random
from classes import monster, elemental, draugr, angel, player, random_elemental, random_angel, random_draugr, Spiker, Holer, Scimitar, Glaive
import json
def save_game(filename, player_obj, monster_objects, trap_objects, item_objects): #function that will save all the game data we have executed
    data = {}#this is the container for the data, this data will then be organized into a dictioanry adn into the json file 
    #player save information
    data["player"] = {
        "name": player_obj.name,
        "HP": player_obj.HP,
        "ATK": player_obj.ATK,
        "stamina": player_obj.stamina,
        "range": player_obj.range,
        "pos": [pos_i, pos_j]  #players position saved 
    }   
    #monstersave info
    data["monsters"] = []
    for pos, mon in monster_objects.items():
        data["monsters"].append({
            "type": type(mon).__name__,
            "name": mon.name,
            "HP": mon.HP,
            "ATK": mon.ATK,
            "pos": [pos[0], pos[1]] #monster position
        })
    #trap save data
    data["traps"] = []
    for pos, trap in trap_objects.items():
        data["traps"].append({
            "type": type(trap).__name__,
            "pos": [pos[0], pos[1]], #trap position
            "damage": trap.damage 
        })
    #items save inforamtion
    data["items"] = []
    for pos, item in item_objects.items():
        data["items"].append({
            "type": type(item).__name__,
            "name": item.name,
            "damage_boost": item.damage_boost,
            "range_boost": item.range_boost,
            "pos": [pos[0], pos[1]] #item positions
        })
    with open(filename, "w") as f: #these lines are used to convert the saved file from python to json, this way all the data is readble
        json.dump(data, f, indent=4)


def load_game(filename): #this is the function that will read all the data in the json file, and then convert it for the python file to be able to read it
    with open(filename, "r") as f:
        data = json.load(f) #these two lines will read thru the json file and actually convert said file
    #player load
    player_data = data["player"]
    player_obj = player(
        player_data["name"],
        player_data["HP"],
        player_data["ATK"],
        player_data["stamina"],
        player_data["range"]
    )
    global pos_i, pos_j
    pos_i, pos_j = player_data["pos"]
 #MONSTER SAVED DATA LOAD
    monster_objects = {}
    for mon_data in data["monsters"]:
        cls_name = mon_data["type"]
        cls = globals()[cls_name]  #thisll assume the classes be import
           #elemental load
    if cls_name == "elemental":
        MANA = mon_data.get("MANA", 10)
        mon = cls(
            mon_data["name"],
            mon_data["HP"],
            mon_data["ATK"],
            MANA,
            mon_data.get("symbol", "E")
        )
        #draugr load
    elif cls_name == "draugr":
        CORR = mon_data.get("CORR", 5)
        mon = cls(
            mon_data["name"],
            mon_data["HP"],
            mon_data["ATK"],
            CORR,
            mon_data.get("symbol", "D")
        )
        #angel LOAD
    elif cls_name == "angel":
        Faith = mon_data.get("Faith", 10)
        mon = cls(
            mon_data["name"],
            mon_data["HP"],
            mon_data["ATK"],
            Faith,
            mon_data.get("symbol", "A")
        )
        monster_objects[tuple(mon_data["pos"])] = mon
    #trap rebuild
    trap_objects = {}
    for trap_data in data["traps"]:
        cls_name = trap_data["type"]
        cls = globals()[cls_name]
        trap = cls()
        trap_objects[tuple(trap_data["pos"])] = trap
    #item reconstrcut
    item_objects = {}
    for item_data in data["items"]:
        cls_name = item_data["type"]
        cls = globals()[cls_name]
        item = cls()
        item.damage_boost = item_data["damage_boost"]
        item.range_boost = item_data["range_boost"]
        item.name = item_data["name"]
        item_objects[tuple(item_data["pos"])] = item
    return player_obj, monster_objects, trap_objects, item_objects #now that eveyrhting has been rebuilt, the game can continue
player_obj, monster_objects, trap_objects, item_objects = load_game("saves.json") #this will actually load the game, essentially restoring the world from where it was saved


monsters = []
monster_objects = {}
trap_objects = {}
item_objects = {}
#the variables above are the ones that will store all the objects that exist in the world, all the ones with _objects are for the positokns of said objects in the world

def find_positions(laby):
    pos_p = None
    monsters_in_laby =[] #these two lines store the player positon and the list of the monster positons
#this fucntion is to scan all the quadrants in the room(laby) to check for monsters and the player
    for i in range(len(laby)):
        for j in range(len(laby[i])):
            if laby[i][j] == "P":
                pos_p = (i, j)
            elif laby[i][j] == "M":
                    monsters_in_laby.append((i, j))
    return pos_p, monsters_in_laby
#^this loop goes through all columsn and rows of a matrix, so each quadrant/posiotn is scanned, so that way when the player or monsters are found, theeir positions are stored as row and columsn, i and j

def print_labyrinth(laby):
    for rows in laby:
        line = ""
        for element in rows:
            if element == 1:
                line += "1 " 
            elif element == "P":
                line +=  "P " 
            elif element == "M":
                line += "M "
            elif element == "->":
                line += "->"
            else:
                line += str(element) + " " #anything else is an empty string, such as floors or empty spaces
        print(line)
    print()
#^this loop will scan through each quadrant, where the element represnets a quadrant, giving each quadrant a specific visual



# prototype for starting room
laby = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, "H", 0, "M", 0, 0, 1],
    [1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 1, 1, 1, 1],
    [1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1],
    [1, 0, 0, 0, 1, 0, "S", 1, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1],
    [1, 1, 0, 1, 0, 0, 0, 1, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1],
    [1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 0, 0, "->", 1],
    [1, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1],#the use of symbols makes it easier to work with, instead of using objects directly
    [1, 1, 1, "G", 1, 0, 1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1],
    [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 1],
    [1, 1, 1, 0, 0, 0, "M", 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1],
    [1, 1, 1, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 1, 1],
    [1, 1, 0, 0, 1, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1],
    [1, 1, "P", 1, 1, 1, "H", 1, 1, 1, 1, 0, 0, 1, 0, 0, 0, 1],
    [1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, "S", 0, 1],
    [1, 1, "M", 0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]
#this actually creates the room and map space that the game will take place in, where each element is a quadrant and the world is closed
(pos_i, pos_j), monsters = find_positions(laby) #this function scans the whole map looking for where players and monsters are, using the function from before


monster_objects = {} #storage for the monster objects for later
monster_templates = [
{"class": elemental, "name": "wooned", "HP": 20, "ATK": 6, "MANA": 10, "symbol": "E"},
{"class": draugr, "name": "frenid", "HP": 35, "ATK": 5, "CORR": 5, "symbol": "D"},
{"class": angel, "name": "halon", "HP": 30, "ATK": 4, "Faith": 15, "symbol": "A"}
]
#these templates help the program to know which class to init when randomyl selected and with what given attributes
rows = len(laby)
columns = len(laby[0])
#simple map dimensions that will be used in the movement logic


for i in range(rows): #this loop will go through the quadrants and check what object is occupying that positon and what said object should do
    for j in range(columns):
        if laby[i][j] == "M":  #monster space is randomyl made into the specific monsters from class file
            enemy_type = random.choice([random_elemental, random_draugr, random_angel])
            enemy = enemy_type()  
            monster_objects[(i, j)] = enemy   #storing the monster
            monsters.append((i, j))   
            #monster spawn chance
            if random.random() < 0.05:  # 5% chance for a certain monster to spawn
                template = random.choice(monster_templates) #choosing a random monster from the templates
                group = template["class"]
                if group == elemental: #once the random monster has been chosen they are built with the code below
                    new_mon = group(
                        template["name"],
                        random.randint(15, 25),  
                        random.randint(4, 8),    
                        random.randint(5, 15),   
                        template["symbol"]
                )
                elif group == draugr:
                    new_mon = group(
                    template["name"],
                    random.randint(25, 40),  #
                    random.randint(4, 7),    
                    random.randint(3, 8),    
                    template["symbol"]
                )
                elif group == angel:
                    new_mon = group(
                    template["name"],
                    random.randint(20, 35),  
                    random.randint(3, 6),    
                    random.randint(10, 20),  
                    template["symbol"]
                )
                monster_objects[(i,j)] = new_mon #this replaces the original normal monster with the special named one from the templates
                laby[i][j] = new_mon.symbol
        

        cell = laby[i][j] #yet again we read through the labyrinth, with the variable cell, so no errors happen
        if cell == "S":       #spiker
            trap_objects[(i, j)] = Spiker() #when it detects and S it knows to create the spiker trap object

        elif cell == "H":     #Holer 
            trap_objects[(i, j)] = Holer()

        elif cell == "Sc":    #Scimitar 
            item_objects[(i, j)] = Scimitar()

        elif cell == "G":     #Glaive 
            item_objects[(i, j)] = Glaive()

turn = 0  #turn counter
moves = {
    "w": (-1, 0),
    "s": (1, 0),
    "a": (0, -1),
    "d": (0, 1)
}
#movement system, which reads the inputs and moves the player accordingly




#NOW THE CODE FOR THE ACTUAL GAME
playing = True #the condition for the loop to be working
load = input("do you wanna load saved game? (y/n): ") #this asks player to load game, whch if they choose to do should load their previous data
if load.lower() == "y":
    player_obj, laby, monster_objects, trap_objects, item_objects = load_game("saves.json") #player attributes from previous games that ahve been saved
else:
    player_obj = player("The Venator", 100, 10, 30, 1) #starting player attributes

print("Venator's Odyssey")
print_labyrinth(laby)
print(f"HP:{player_obj.HP} ")

event_messages = "" #empty variable that can be added to as the code and game progress, giving new texts
while playing == True:
    event_messages = "" #the variable is reset every turn, so only the text in concordance with the situation will appear
    print("\n" + "-" * 80 + "\n") #separates the turns, for visual clarity
    print(f" HP:{player_obj.HP} ") #HP is the only thing that is constantly shown
    mov = input("move with (w/a/s/d) or 'x'  to quit: \n") #telling the player how they can move and quit
    if mov.lower() == "save": #this will saveeverything needed to load a game, and then end the game
        save_game("saves.json", player_obj, laby, monster_objects, trap_objects, item_objects)
        print("Game saved")
        playing = False
    if mov == "x":
        event_messages += f"\n End of Game.\n"
        playing = False
    else: #now this is when the game is actually playing and working
        try:
            di, dj = moves[mov]
            valid_movement = True
        except KeyError: #if the input isnt in the dicitioanry we defined, then there will be an error, easy to scale with more controls
            event_messages += f"\n Invalid Move"
            valid_movement = False
        if valid_movement: #this calcultaes the new positon, WHEN movement inputs are valid
            ni = pos_i + di
            nj = pos_j + dj
            quadrant = laby[ni][nj]
        if quadrant == 1: #wall interaction, nothing is to happen
            pass
        elif quadrant == "->": #what will happen when player leaves room into the eventual DLC room
            laby[pos_i][pos_j] = 0
            laby[ni][nj] = "P"
            event_messages += f"\ngame ended"
            playing = False

        #COmbat for monster interaction
        elif quadrant == "M": #checking for monster in order to run the monster ineraction, damage etc.
            enemy = monster_objects[(ni,nj)] #definogn the enemy as monster objectt
            event_messages += f"\n Monster Encounter: {enemy.name}" #informign the player what monster they are fighting
            enemy.HP -= player_obj.ATK #for the players attack/turn
            event_messages += f"\n you attack the {enemy}, it now has {enemy.HP} HP left" #info
            if enemy.HP <= 0: #what happens when there is no more HP for monster
                event_messages += f"\n {enemy.name} defeated" #what ahppens when the monster dies
                #when the monster dies the player will take its place in the quadrant it previously was
                monster_objects.pop((ni, nj)) #thsi removes/ deletes (POP goes the weasel) the monster from the dictionary, so no error
                laby[pos_i][pos_j] = 0   #elimaiting the previous posiotn
                laby[ni][nj] = "P"  #player takes monster postion
                pos_i, pos_j = ni, nj #updatess player coords
            else:
                event_messages += f"\n The {enemy.name} hits you"  # now it is the monster’s turn to attack you
                enemy.attack(player_obj) #how player takes damage
                event_messages += f"\n you have {player_obj.HP} HP left"
            if player_obj.HP <= 0: #what happens when player dies
                event_messages += f"\n you died.\n"
                playing = False #ending the game
        elif quadrant in ("S", "H"): #player interaction for traps
            trap = trap_objects[(ni, nj)]
            event_messages += f"\n you triggered a {trap.name}!"
            trap.active(player_obj) #running the trap fucntion for the specici trap
            event_messages += f"\nYou take {trap.damage} damage, HP: {player_obj.HP}"
            if trap.name == "Holer":
                input("\n Stuck! move to escape") #special text when the player falls into a holer
            #this next will move the player onto trap when activated
            laby[pos_i][pos_j] = 0 #once a trap is passed the player knows where it is and can avoid it, so it disappears
            laby[ni][nj] = "P" #repalces cell with player
            pos_i, pos_j = ni, nj








        #FINALLY ITEM PICKUP
        elif quadrant in ("Sc", "G"): #checkign if the quadrants are any of the items we have defined
            item = item_objects[(ni, nj)]  #defingin a new variable as the item objects from the dictioanry
            event_messages += f"\nfound a {item.name}!" #info
            #each weapon has its own effect that needs to be applied
            player_obj.ATK += item.damage_boost #increase player dmg attribute
            player_obj.range += item.range_boost  #increase player range attribute
            event_messages += f"\n new weapon acquired {item.name}"
            #this mves the player and removes item
            laby[pos_i][pos_j] = 0
            laby[ni][nj] = "P"
            pos_i, pos_j = ni, nj
            item_objects.pop((ni, nj))
        else:
            laby[pos_i][pos_j] = 0
            laby[ni][nj] = "P"
            pos_i, pos_j = ni, nj

    #monster movement/monster mashing
    new_monsters = []     #creates the new monsetr variable, so no overloop happens 
    for (mon_i, mon_j) in monsters: #we loop thru all the monsters and checks
            if (mon_i, mon_j) in monster_objects:   #if the monster died in this turn (combat), this line skips it, so no ghost movement
                enemy = monster_objects[(mon_i, mon_j)] #gettign the mosnter object
                #omni directional monsters (ODM)
                directions = list(moves.values()) #calling back the directison from before
                possible = []
                for d in directions: # this for finds possible valid movement options for M
                     mi = mon_i + d[0]
                     mj = mon_j + d[1]
                     if laby[mi][mj] == 0: # monstesr should only be able to move in empty positions
                        possible.append((mi, mj))
                if possible: #making sure thath monster movement can be random if possible
                    new_i, new_j = random.choice(possible)
                    monster_objects[(new_i, new_j)] = enemy
                    del monster_objects[(mon_i, mon_j)] # this will delete the previosu monster after it moves to the new positions
                    laby[mon_i][mon_j] = 0
                    laby[new_i][new_j] = "M" #updates the monster positon
                    new_monsters.append((new_i, new_j)) #keeps monster list updated
                else:
                    new_monsters.append((mon_i, mon_j)) #monster remaisn statioanry and info dont change
                    monsters = new_monsters #replaces monster list so now it runs on the list with the new positions of the monsters
    print_labyrinth(laby) #this will print the new laby after movement
    if event_messages != "":
        print(event_messages) #finally any messsages that needed to be dispalyed are aftre all code is run

