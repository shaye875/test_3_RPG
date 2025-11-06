from core.father import *
class Orc(Father_player):
    def __init__(self,name,hp,type,speed,power,armor_rating,weapon):
        super().__init__(name,hp,speed,power,armor_rating)
        self.type = type
        self.weapon = weapon

    def speak(self):
        super().speak(),print("the type is",self.type)
