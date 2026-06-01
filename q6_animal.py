class Animal:
    def sound(self):
        print("Some animal sound")

class Cat(Animal):
    def sound(self):
        print("Meow")

a1 = Animal()
a1.sound()

c1 = Cat()
c1.sound()