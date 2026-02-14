class Animal:
    species="Dog"

    def __init__(self,name,age):
        self.name=name
        self.age=age

Pomerian=Animal("pomerian",10)
Sheperd=Animal("sheperd",15)

print("Pomerian is a", Animal.species)
print("Sheperd is a", Animal.species)

print(Pomerian.name, "is",Pomerian.age,"months old")
print(Sheperd.name, "is",Sheperd.age,"months old")