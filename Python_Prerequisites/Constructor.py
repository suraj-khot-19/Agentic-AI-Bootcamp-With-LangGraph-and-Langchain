class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def sound(self):
        print(f"{self.name} is saying mauuuu")

mau = Animal("Mau",25)
print(mau.name, mau.age)
mau.sound()
