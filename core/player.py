from core.father import *
class Player(Father_player):
   def __init__(self,name,hp,speed,power,armor_rating,profession):
       super().__init__(name,hp,speed,power,armor_rating)

       self.profession = profession

