class Father:
    def showFather(self):
        print("I am the Father")

class Mother:
    def showMother(self):
        print("I am the Mother")

class Child(Father, Mother):
    def showChild(self):
        print("I am the Child")

c1 = Child()
c1.showFather()
c1.showMother()
c1.showChild()