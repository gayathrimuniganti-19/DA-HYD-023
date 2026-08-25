'''
Consttucotor--->Instance methods-->Public Attributes
Encupsulation
Constructor-->it is a special method(__init__())
which will automatically initialize the attributes and the method to the object in the class
------
class Cars:
    """"Understanding the usage of Constuctor in OOP"""
    def __init__(self,Brand,Car_name,Price,color): 
        self.Brand = Brand #Public Attributes(they are defined inside the class and modifed outside of the class)
        self.Car_name = Car_name
        self.Price =  Price
        self.Color = color 
    #Methods (behaviour)
    def display(self): #Insatance Method
        print(f'Car Brand is {self.Brand}')
        print(f'Car Name is {self.Car_name}')
        print(f'Car Price  is {self.Price}')
        print(f'Car Color is {self.Color}')
u1 = Cars("TATA","Nexon","9lakhs","white")
u1.display()
---------
class Cars:
    """"Understanding the usage of Constuctor in OOP"""
    def __init__(self): 
        self.Brand = "BMW"
        self.Car_name = "Sedans"
        self.Price =  "50lakhs"
        self.Color = "White" 
    #Methods (behaviour)
    def display(self):
        print(f'Car Brand is {self.Brand}')
        print(f'Car Name is {self.Car_name}')
        print(f'Car Price  is {self.Price}')
        print(f'Car Color is {self.Color}')
u1 = Cars()
print(u1.Brand,u1.Car_name,u1.Price,u1.Color)

Encapsulation-->It is one of the main feature of OOP
it binds(bundles) the data(attributes) and the methods(behaviours) into a single unit(class)-->multiple objects
Attributes-->Public,Protected,Private
#Public attributes-->Attributes defined inside the class(constructor)and can be modified outside the class
--------
class CodegnanPortal:
    """Codegnan Portal with Users"""
    def __init__(self,username):
        self.user = username #Public attribute
    #To access student details
    def display(self):
        print(f'Student Username is {self.user}')
u1 = CodegnanPortal("GayathriMuniganti")
u1.display()
u1.user = "Gayathri"
u1.display()
print(u1.__dict__) #Returns the key-value pairs for attributes
u2 = CodegnanPortal("Manasa")
u2.display()
print(u2.__dict__)
---------
#Protected attributes--> we use single underscore before an attribute moreover 
#it can be modified also outside the class and even accessible in subclasses
class CodegnanPortal:
    """Codegnan Portal with Users"""
    def __init__(self,username,_otp):
        self.user = username #Public attribute
        self._otp = _otp #Protected attribute
    #To access student details
    def display(self):
        print(f'Student Username is {self.user}')
        print(f'Student has received OTP as {self._otp}')
u1 = CodegnanPortal("Gayathri",2346)
u1.display()
u1._otp = 5467
u1.display()
--------
#Private Attributes---> we use special notation as doubleunderscore such as __password
#accessible only inside the class and cannot be directly modify
class CodegnanPortal:
    """Codegnan Portal with Users"""
    def __init__(self,username,_otp,password):
        self.user = username #Public attribute
        self._otp = _otp #Protected attribute
        self.__password = password #private attribute
    #To access student details
    def display(self):
        print(f'Student Username is {self.user}')
        print(f'Student has received OTP as {self._otp}')
        print(f'Student password is {self.__password}')
u1 = CodegnanPortal("Gayathri",2346,"admin1234")
#print(u1.password)-->AttributeError as password is private 
print(u1.__dict__)
print(u1._CodegnanPortal__password) #NameMangling
'''
#In above 
class CodegnanPortal:
    """Codegnan Portal with Users"""
    def __init__(self,username,_otp,password):
        self.user = username #Public attribute
        self._otp = _otp #Protected attribute
        self.__password = password #private attribute
    #Usage of getter() method
    def get_password(self):
        return "******"
    #to modify the password we use setter() method
    def set_password(self,new_password):
        if len(new_password) <= 6:
            print("Wrong Password not satisfied 6 characters")
        else:
            self.__password = new_password
            print("Now password is updated")
u1 = CodegnanPortal("Gayathri", 14578,"admin1234")
print(u1.get_password())
u1.set_password("123456")
u1.set_password("Gayathri@1214")#compulsory morethan 6 chars
print(u1.get_password())

