import random

from core.orc import *
from core.player import *
from core.goblin import *
class Game:
    def start(self):
        self.show_menu()

    def show_menu(self):
        choise = input("if you wamt to play enter battle\n")
        if choise == "battle":
            player = self.player()
            monster = self.choose_random_monster()
            self.battle(player,monster)
        print("by by")
    @staticmethod
    def choose_random_monster():
        monsters = [Orc,Goblin]
        wapens = ["knife","sword","axe"]
        monster = monsters[random.randint(0,len(monsters)-1)]
        if monster is Orc:
            monster = monster("bob",50,"orc",random.randint(0,5),random.randint(10,15),random.randint(2,8),wapens[random.randint(0,len(wapens)-1)])
        else:
            monster = monster("bob",20,"goblin",random.randint(5,10),random.randint(5,10),1,wapens[random.randint(0,len(wapens)-1)])
        return monster

    @staticmethod
    def player():
        typs = ["healing","warrior"]
        type = typs[random.randint(0,len(typs)-1)]
        if type == "warrior":
            player = Player("avi",50,random.randint(5,10),random.randint(5,10)+2,random.randint(5,15),type)
        else:
            player = Player("avi", 60, random.randint(5, 10), random.randint(5, 10) , random.randint(5, 15), type)
        return player

    def battle(self,player,monster):
        player.speed += self.roll_dice(6)
        monster.speed += self.roll_dice(6)
        tupl = self.who_high(player, monster)
        attacker = tupl[0]
        attacked = tupl[1]
        while True:
            print(attacker.name,"is attacker")
            speed = attacker.speed+self.roll_dice(20)
            print("the speed is",speed)
            print("the armor is",attacked.armor_rating)
            if speed > attacked.armor_rating:
              print("have cows")
              damage = attacker.power+self.roll_dice(6)
              try:
                if attacker.type == "orc" or attacker.type == "goblin":
                    if attacker.weapon == "knife":
                        damage = damage*0.5
                    elif attacker.weapon =="axe":
                        damage = damage*1.5
              except:
                  pass
              attacked.hp-=damage
              print(attacked.name,"you have",attacked.hp)
            else:
                print("not cows")
            if attacked.hp <= 0:
                print(attacker.name,"is won")
                break
            else:
                attacker,attacked = attacked,attacker



    @staticmethod
    def roll_dice(sides):
        return random.randint(1,sides)

    @staticmethod
    def who_high(player,monster):
        if monster.speed > player.speed:
            return monster,player
        return player,monster





s = Game()
