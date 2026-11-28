class Animal:
    def sound(self):
        print("Animal can speak!")
    
class Dog(Animal):
    def sound(self):
        print("Dog barks!")


class Cat(Animal):
    def sound(self):
        print("cat mewoss!")

def call_fun(obj):
    obj.sound()

animal=Animal()
dog=Dog()
cat=Cat()

call_fun(animal)
call_fun(dog)
call_fun(cat)