'''
OOP--> Object Oriented Programming
An OOP is a machanisim or a proccess which revolves around creating objects
it consist of two important properties 
1. Attributes--(Variables )it is a function in a class which carrys the "data"
2. Methods--(Behaviour)it is function in a class which carry the "behaviour" 
Features of OOP--->Modularity, Scalability, Encapsulation(binding the data(attributes),features to the class)(objects)
Abstarction-->show only relevant info to the class(object)
Inheritance-->Acquring properties(attributes,methods)
single inheritence-->Fingerprint
multiple inheritence-->Parents(mother,father)-->child
multi-level-->(GrandParent-->parent-->child)
Polymorphism--->Method Overloading, Method Overriding,Operator Overriding.
'''
#Syntax for class creation:
'''
class Class_Name:
    """"Doc String"""
    attributes(characteristics or variables)
    ..............
    def func(self):(Behaviour)
        .............
        ............
    ......
obj = Class_Name()
'''
'''
#Student Class with basic details
class Student:
    """"Understanding the usage of oop"""
    name = 'Gayathri'
    id = 'CGH4025'
    gender = 'female'
    email_id = 'gayathribhavani945@gmail.com '
    #Methods (behaviour)
    def display(self):
        print(f'Student name is {self.name}')
        print(f'Student id is {self.id}')
        print(f'Student Mail_id is {self.email_id}')
u1 = Student()
print(u1)
#print(dir(u1))#dir(directory)-->returns all avaiable methods/attribute
u1.display()
u2 = Student()
u2.display()
--------
class Students:
    """"Understanding the usage of oop"""
    name = input("Enter the Name:")
    id = input("Enter the id:")
    gender = input("Enter the Gender:")
    email_id = input("Enter the Email id:")
    #Methods (behaviour)
    def display(self):
        print(f'Student name is {self.name}')
        print(f'Student id is {self.id}')
        print(f'Student Mail_id is {self.email_id}')
u1 = Students()
u1.display()
u2 = Students()
u2.display()
print(u1.__dict__) #it returns empty dictionary
print(u2.__dict__) #it returns empty dictionary
---------
#Students Details with multiple objects
class Students:
    """"Understanding the usage of oop"""
    def data(self,name,id,gender,email_id):
        self.name = name
        self.id =  id
        self.gender = gender 
        self.email_id = email_id
    #Methods (behaviour)
    def display(self):
        print(f'Student name is {self.name}')
        print(f'Student id is {self.id}')
        print(f'Student Mail_id is {self.email_id}')
u1 = Students()
u1.data("Gayathri","CGH4025","Female","gayathribhavani945@gmail.com")
u1.display()
print(u1.__dict__)
u2 = Students()
u2.data("manasa","CGH0367","Female","manasa945@gmail.com")
u2.display()
print(u2.__dict__)
'''
#Task: Create a class with Car Brand name,Price,color-->display()
class Cars:
    """"Understanding the usage of oop"""
    def data(self,Brand,Car_name,Price,color):
        self.Brand = Brand
        self.Car_name = Car_name
        self.Price =  Price
        self.Color = color 
    #Methods (behaviour)
    def display(self):
        print(f'Car Brand is {self.Brand}')
        print(f'Car Name is {self.Car_name}')
        print(f'Car Price  is {self.Price}')
        print(f'Car Color is {self.Color}')
c1 = Cars()
c1.data("Toyota","Fourtuner","40lakhs","White")
c1.display()
print(c1.__dict__)
c2 = Cars()
c2.data("Minicooper","CountryMan","85lakhs","Yellow")
c2.display()
print(c1.__dict__)
c3 = Cars()
c3.data("LandRover","Defender","1.3cores","Pink")
c3.display()
print(c3.__dict__)
c4 = Cars()
c4.data("RollsRoyce","Phantom","10.48cores","Maroon")
c4.display()
print(c4.__dict__)
c5 = Cars()
c5.data("porsche","Macan","90lakhs","Red")
c5.display()
print(c5.__dict__)