'''
OOP-->Class,object,methods(__init__())
Encapsulation--->Public,Protected,Private
Inheritance-->It is one of the key feature of OOP where we inherit the properties(attributes/methods)from one class to 
another class(base class(Parent class)-->dervied class (child class))
Example: Whatsapp--> Personal User, Business User (Catalog),Community Add
Features -->Code Reusability, Avoiding Code Duplication,Code Maintainability,Polymorphism(Method Overriding(super()),
Method Overloadng,Operator Overloading(__add__,__str__)
 Types: 
1. Single inheritance(EX:Fingerprint)
--->One child class inheriting properties from one parent class
2. Multiple Inheritance(Mother,Father--->Child)
---> One child class inheriting properties from two parent classes
3. Multi-level Inhertiance(GarndParent-->Parent-->Child)
--->Level by level
4. Hierarchical Inheritance
--->Multiple child Classes Inheriting properties from single parent
5. Hybrid Inheritance
---> It can carry one or more type of inheritances
Syntax :

Single Inheritance:

class baseclass:
    statement(s)...
    ...........
class Derivedclass(baseclass):
    ..........
    .........
'''
#WhatsApp Scenario---> Personal User,Business user
'''
class User:
    """ Single Inheritance usage"""
    def send_message(self):
        print('Sending Message')
    def voice_call(self):
        print('Making Voice Calls')
    def video_call(self):
        print("Making Video Calls")
class BusinessUser(User):
    #pass
    def create_catalog(self):
        print("Displaying Products Catalog")
u1 = BusinessUser()
print(dir(u1))
u1.send_message()
u1.video_call()
u1.voice_call()
u1.create_catalog()
------
#Social Media Login Senario--->users--->update_users
class User:
    """"Single Inheritance Usage with Attributes"""
    company = "Codegnan" #class attribute
    def __init__(self,fname,lname):
        self.fname = fname
        self.lname = lname   #public attributes
    def full_name(self):
        return self.fname + self.lname
#u1 = User("Gayathri","Muniganti")
#print(u1.full_name())
#print(u1.company)
class Update_users(User):
    def update_name(self):
        return self.fname.title()+" "+self.lname.title().strip()
u1 = Update_users("Gayathri","Muniganti")
print(u1.company)
print(u1.full_name())
print(u1.update_name())
u2 = User("Manasa","Madugam")
print(u2.full_name())
print(u2.company)

#what if we have constructor in child class also....
#Father--->Kid (Property)

class Father:
    """"Usage of Constructor in Single Inheritance"""
    def __init__(self):
        self.Property = 1000000
    def father_property(self):
        print(f'Father Property is {self.Property}')
#class Kid(Father):
  #  pass
class Kid(Father):
    """Now childclass will habe Consturctor"""
    def __init__(self):
        self.Property = 200000
    def kid_property(self):
        print(f'Kid Porperty is {self.money}')
obj = Kid()
obj.father_property()
obj.kid_property()'''
#In above case it is giving same value for father also as 2 lakhs.. when we gave property as same attribute in both class
#In this example parent class and child class is having same constructor that where we are having constructor overriding 
#to avoid constructor overriding we use super()
#super() __init()
#super()__init__(args)
#super().method()--->Method Overriding
#Constructor Overriding --->super()usage
class Father:
    """"Usage of Constructor in Single Inheritance"""
    def __init__(self):
        self.Property = 1000000
    def father_property(self):
        print(f'Father Property is {self.Property}')

class Kid(Father):
    """Now childclass will habe Consturctor"""
    def __init__(self):
        super().__init__()  #calling superclass contructor
        self.cash = 200000
    def kid_property(self):
        print(f'Kid Porperty is {self.cash}')
        print(f'Kid Final Property is {self.cash + self.Property}')
obj = Kid()
obj.father_property()
obj.kid_property()