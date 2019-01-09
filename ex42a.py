### Animal is-a object (yes, sort of confusing) look at the extra credit
class Animal(object):
    pass

## Dog is-a instance of an Animal class
class Dog(Animal):

    def __init__(self, name):
        ## Dog has a __init__ that takes self and name parameters
        self.name = name

## Cat is-a instance of an Animal class
class Cat(Animal):

    def __init__(self, name):
        ## Cat has a __init__ that takes self and name parameters
        self.name = name

## Person is-a object
class Person(object):

    def __init__(self, name):
        ## Person has a __init__ that takes self and name parameters
        self.name = name

        ## Person has-a pet of some kind
        self.pet = None

## Employee is-a instance of a Person class
class Employee(Person):

    def __init__(self, name, salary):
        ## Employee has a __init__ that takes self, name, and salary parameters
        super(Employee, self).__init__(name)
        ## Employee has-a salary of some kind
        self.salary = salary

## Fish is-a object
class Fish(object):
    pass

## Salmon is-a instance of a Fish class
class Salmon(Fish):
    pass

## Halibut is-a instance of a Fish class
class Halibut(Fish):
    pass


## rover is-a Dog
rover = Dog("Rover")

## satan is-a Cat
satan = Cat("Satan")

## mary is-a Person
mary = Person("Mary")

## From mary get the pet attribute, and set it to satan
mary.pet = satan

## Set frank to an instance of Employee that takes "Frank" and 12000 parameters
frank = Employee("Frank", 120000)

## From frank get the pet attribute, and set it to rover
frank.pet = rover

## Set flipper to an instance of class Fish
flipper = Fish()

## Set crouse to an instance of class Salmon
crouse = Salmon()

## Set harry to an instance of class Halibut
harry = Halibut()