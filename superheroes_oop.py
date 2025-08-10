# Assignment 1: Superhero classes with inheritance

class Superhero:
    def __init__(self, name, power_level):
        self.name = name
        self.power_level = power_level
    
    def use_power(self):
        print(f"{self.name} uses their power!")

    def show_power_level(self):
        print(f"{self.name}'s power level is {self.power_level}.")

class FlyingHero(Superhero):
    def use_power(self):
        print(f"{self.name} is flying high!")

class StrongHero(Superhero):
    def use_power(self):
        print(f"{self.name} shows super strength!")

class SpeedyHero(Superhero):
    def use_power(self):
        print(f"{self.name} runs super fast!")

print("=== Assignment 1: Superheroes ===")
hero1 = FlyingHero("Hana Abebe", 85)
hero2 = StrongHero("Bereket Sudeka", 95)
hero3 = SpeedyHero("Hiwet Kebede", 90)

hero1.use_power()
hero1.show_power_level()

hero2.use_power()
hero2.show_power_level()

hero3.use_power()
hero3.show_power_level()


print("\n")

# Assignment 2: Polymorphism Challenge

class SuperheroBase:
    def move(self):
        print("The superhero moves.")

class FlyingHeroMove(SuperheroBase):
    def move(self):
        print("Flying through the sky!")

class StrongHeroMove(SuperheroBase):
    def move(self):
        print("Breaking obstacles with strength!")

class SpeedyHeroMove(SuperheroBase):
    def move(self):
        print("Running faster than light!")

print("=== Assignment 2: Superheroes Moving ===")
heroes = [FlyingHeroMove(), StrongHeroMove(), SpeedyHeroMove()]

for hero in heroes:
    hero.move()