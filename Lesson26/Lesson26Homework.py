class Pet:
    def __init__(self, name, species, age, color):
        self.name = name
        self.species = species
        self.age = age
        self.color = color

    def display_profile(self):
        print("Pet Profile")
        print("Name:", self.name)
        print("Species:", self.species)
        print("Age:", self.age)
        print("Color:", self.color)



pet1 = Pet("Max", "Dog", 3, "Brown")
pet2 = Pet("Luna", "Cat", 2, "White")

pet1.display_profile()
print()
pet2.display_profile()