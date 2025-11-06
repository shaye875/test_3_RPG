class Father_player:
    def __init__(self,name,hp,speed,power,armor_rating):
        self.name = name
        self.hp = hp
        self.speed = speed
        self.power = power
        self.armor_rating = armor_rating

    def speak(self):
        print("the name is",self.name)

    def attack(self):
        pass