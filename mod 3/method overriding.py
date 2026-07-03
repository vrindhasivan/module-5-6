class Animal:
    def sound(self):#sound inherit as method
        print("Animal makes a sound")
class Dog(Animal):
    def barks(self):
        print("dog barks")
d = Dog()
d.sound()
d.barks()