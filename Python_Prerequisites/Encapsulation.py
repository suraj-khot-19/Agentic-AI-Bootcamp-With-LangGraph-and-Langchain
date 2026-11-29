class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    # getter
    def getName(self):
        return self.__name

    def getAge(self):
        return self.__age
    
    # setter
    def setName(self, name):
        self.__name = name

    def setAge(self, age):
        self.__age= age

person = Person("Suraj",25)
print(person.getAge())
print(person.getName())

person.setAge(30)
person.setName("Mohit")
print(person.getAge())
print(person.getName())
# print(person.__name) #AttributeError: 'Person' object has no attribute '__name'