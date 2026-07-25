from math import ceil
import random
import time
import PIL 
import tkinter as tk
root = tk.Tk()
root.title("Basecode")
def main():
    print("")

def see_settlements():
    pass
currency=10000
class Unit_base():
   def __init__(self,typename,size,health,basemeleedamage,armor,melee_skill,morale,cost,traits=[]):
      self.size=size
      self.health=health
      self.typename=typename
      self.basemeleedamage=basemeleedamage
      self.armor=armor
      self.melee_skill=melee_skill
      self.cost=cost
      self.morale=morale
      self.totalstrength=health*size
      self.traits=traits
   def when_attacked(self,damagetaken):
      print(f"{self.name} has taken {damagetaken} damage.")
      if self.totalstrength <= 0:
        print(f"{self.name} has been defeated.")
      
   def to_attack(self, target, attacktype=None):

    if attacktype is None:
        attacktype = self.basemeleedamage
    total_wounds = 0
    if self.melee_skill > target.melee_skill:
        for _ in range(self.size):
            if random.randint(1, 7) >= 3:
                total_wounds += 1
        total_wounds = total_wounds * (100 - random.randint(target.armor * 5, target.armor * 10)) // 100
        target.totalstrength -= total_wounds * attacktype
        target.size = max(0, target.totalstrength // target.health)       
        target.when_attacked(total_wounds * attacktype)

    elif self.melee_skill < target.melee_skill:
        for _ in range(self.size):
            if random.randint(1, 7) >= 5:
                total_wounds += 1
        total_wounds = total_wounds * (100 - random.randint(target.armor * 5, target.armor * 10)) // 100
        target.totalstrength -= total_wounds * attacktype
        target.size = max(0, target.totalstrength // target.health)
        target.when_attacked(total_wounds * attacktype)
    elif self.melee_skill == target.melee_skill:
        for _ in range(self.size):
            if random.randint(1, 7) >= 4:
                total_wounds += 1
        total_wounds = total_wounds * (100 - random.randint(target.armor * 5, target.armor * 10)) // 100
        target.totalstrength -= total_wounds * attacktype
        target.size = max(0, target.totalstrength // target.health)
        target.when_attacked(total_wounds * attacktype)
   def when_recruited(self):
      global currency
      if currency < self.cost:
         print(f"Not enough currency to recruit {self.name}.")
         return False
      else:
         currency -= self.cost
      print(f"{self.name} has been recruited.")
class conscript(Unit_base):
   def __init__(self,name=None):
      self.name=name
      super().__init__(typename="conscript",size=40,health=6,basemeleedamage=3,armor=2,melee_skill=2,morale=2,cost=6)
class Tenebrae(Unit_base):
   def __init__(self,name=None):
      self.name=name
      super().__init__(typename="Tenebrae",size=20,health=10,basemeleedamage=8,armor=6,melee_skill=4,morale=10,cost=47)
class Army():
  def __init__(self,ood):
    self.order_of_battle=ood


testconscriptone=conscript(name="conscript one")
testconscripttwo=conscript(name="conscript two")
testtenebrae=Tenebrae(name="Tenebrae")
attacker=testconscriptone
defender=testtenebrae
while attacker.totalstrength > 0 and defender.totalstrength > 0: 
  attacker.to_attack(defender)
  time.sleep(0.5)
  defender.to_attack(attacker)
  time.sleep(0.5)
  if attacker.totalstrength <= 0 or defender.totalstrength <= 0:
     print(f"{defender.name} has {defender.totalstrength} strength left.")
     print(f"{attacker.name} has {attacker.totalstrength} strength left.")
     print(f"{defender.name} has {defender.size} size left.")
     print(f"{attacker.name} has {attacker.size} size left.")

# root.mainloop()