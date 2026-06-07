from math import ceil
import random

def main():
    print("hello world")
def recruit_unit():
    pass
def see_settlements():
    pass
currency=10000
main()
class Unit_base():
   def __init__(self,name,typename,size,health,basemeleedamage,armor,melee_skill,morale,cost,traits):
      self.name=name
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
   def when_attacked(self):
      pass
   def to_attack(self, target, attacktype=None):
      if attacktype is None:
         attacktype = self.basemeleedamage
      total_wounds=0
      if target.melee_skill>self.melee_skill:
         for q in range(self.size):
           if random.randint(1,7)>= 3:
            total_wounds+=1
         target.totalstrength-=total_wounds*attacktype
         target.size=ceil(target.totalstrength//target.health)
      elif(target.melee_skill==self.melee_skill):
               total_wounds=0   
      if target.melee_skill>self.melee_skill:
         for q in range(self.size):
           if random.randint(1,7)>= 5:
            total_wounds+=1
         target.totalstrength-=total_wounds*attacktype
         target.size=ceil(target.totalstrength//target.health)
      elif(target.melee_skill==self.melee_skill):
              total_wounds=0
      if target.melee_skill>self.melee_skill:
         for q in range(self.size):
           if random.randint(1,7)>= 4:
            total_wounds+=1
         target.totalstrength-=(total_wounds*attacktype)
         target.size=ceil(target.totalstrength//target.health)
class conscript(Unit_base):
   def __init__(self):
      super().__init__(name="conscript",typename="troop",size=24,health=6,basemeleedamage=4,armor=2,melee_skill=2,morale=2,cost=6)
class Tenebrae(Unit_base):
   def __init__(self):
        super().__init__(name="Tenebrae",typename="troop",size=7,health=19,basemeleedamage=7,armor=5,melee_skill=4,morale=10,cost=97)

class Army():
  def __init__(self,ood):
    self.order_of_battle=ood


