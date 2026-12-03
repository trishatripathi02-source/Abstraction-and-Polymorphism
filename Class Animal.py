from abc import ABC, abstractmethod

class Animal(ABC):

    def move(self):
        pass

class Human(Animal):

    def move(self):
        print("I can walk and talk.")

class Cat(Animal):

    def move(self):
        print("I can sleep upto 16 hours a day.")

class Snake(Animal):

    def move(self):
        print("I can slither and hear vibrations.")

class Jellyfish(Animal):

    def move(self):
        print("I am a bioluminiscent creature.")

H = Human()
H.move()

C = Cat()
C.move()

S = Snake()
S.move()

JF = Jellyfish()
JF.move()