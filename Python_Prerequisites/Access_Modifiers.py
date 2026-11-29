class Animal:
    def __init__(self, name, age, gender):
        self.name = name #public variable
        self.__age = age  #private variable
        self._gender = gender #protected variable

animal = Animal("Dog", 12, "Male")
print(animal.name)
print(animal.age) #AttributeError: 'Animal' object has no attribute 'age'
print(animal.gender) #AttributeError: 'Animal' object has no attribute 'gender'
