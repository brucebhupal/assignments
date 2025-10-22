class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

class Cow:
    def speak(self):
        return "Moo!"


def animal_sound(animal):
    print(animal.speak())


dog = Dog()
cat = Cat()
cow = Cow()

animal_sound(dog)   
animal_sound(cat)   
animal_sound(cow)   
