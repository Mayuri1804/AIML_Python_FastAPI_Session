#Pydantic is a Python library used for data validation and data parsing. It checks whether the data we provide matches the rules and data types we define.

#before pydentic


class Student:
    def __init__(self, name: str, age: int, gpa: float):
        self.name = name
        self.age = age
        self.gpa = gpa

s = Student(name = 99, age = "Twenty", gpa = True)
print(s.name," ", s.age, " ", s.gpa)

print('-'* 20)

#after pydentic
from pydantic  import BaseModel

class Student(BaseModel):
    name:str
    age:int
    gpa:float

s1 = Student(name = "Ram", age = 21 , gpa = 2.9)
print(s1)

#s2 = Student(name = 99, age = "twenty", gpa = True) #In output no error msg for gpa becoz the velue is True which is converted to 1 that's why 
#print(s2)

#s3 = Student(name = 99, age = "twenty", gpa = "good") 
#print(s3)  # pydentic stopes execution becoz of error it called strict 

print("-"*20)

#Real world approach, in API data will arrives in dictionary format
raw_data = {
    "name" : "Ram",
    "age" : 20,
    "gpa" : 4.0
}

s3 = Student(**raw_data)
print(s3)
print("-"*20)

# Convets the value by itself understands the veriable and value and then converts

raw_data1= {
    "name" : "Mayuri",
    "age" : "29", # age and gpa values are in "" means str but values inside are int so pydentic understands it and converts then to actual form
    "gpa" : "9.0"
}

s3 = Student(**raw_data1)
print(s3)
print(type(s3.name), type(s3.age), type(s3.gpa))
print("-"*20)


raw_data2= {
    "name" : "Mayuri",
    "age" : 29.6, # Here we have given float value so it will throw error becoz actually defined as int 
    "gpa" : "9.0"
}

#s3 = Student(**raw_data2)
#print(s3)
#print(type(s3.name), type(s3.age), type(s3.gpa))

"""To avoid these errors we have exception handlling process in that we are mostly use ValidationError library there are multiple"""
#ValidationError
#To check how many errors are there and there type
from pydantic import ValidationError

raw_data3 = {
    "name" : 1234,
    "age" : "twenty"
}

try:
    s4 = Student(**raw_data3)

except ValidationError as e:
    print(f"Total number of errors found: {e.error_count()}")
    for err in e.errors():
        print(f"Fields : {err['loc']}, Type : {err['type']}, Message : {err['msg']}")

print("-"*20)



# Practice example
"""
Try writing a small Product(BaseModel) in your notebook with fields: 
product_id: int, name: str, price: float, in_stock: bool, 
and test it with:

Valid coerced inputs (product_id="50", price="199.99", in_stock="1").
A broken input inside try / except ValidationError as e: and print e.error_count().
"""
from pydantic import BaseModel, ValidationError
class Product(BaseModel):
    product_id : int
    name : str 
    price : float
    in_stock : bool

fields = { 
    "product_id" : "50",
    "price" : "199.99",
    "in_stock" :"1"
}
try:
    p = Product (**fields)

except ValidationError as e:
    print(f"Total number of errors found: {e.error_count()}")
    for err in e.errors():
        print(f"Fields : {err['loc']}, Type : {err['type']}, Message : {err['msg']}")
print("-"*20)


#Senerios
#1.Required and non-nullable- Means value is required and it should be non null
#Required --> when value is required -In output Gives error as missing field becoz we have not provided required value
from pydantic import BaseModel, ValidationError
class Product(BaseModel):
    product_id : int
    name : str

field = {
    "product_id" : "50",
}    

try:
    p = Product(**field)

except ValidationError as e:
    print(f"Total no. of errors: {e.error_count()}" )  
    for err in e.errors():  
        print(f"Fields : {err['loc']}, Type : {err['type']}, Message : {err['msg']}")

print("-"*20)


#Non Nulable--> When Value is none -In output string error means we should provide valid string value that should be non nullable
from pydantic import BaseModel, ValidationError
class Product(BaseModel):
    product_id : int
    name : str

field = {
    "product_id" : "50",
    "name" : None
}    

try:
    p = Product(**field)

except ValidationError as e:
    print(f"Total no. of errors: {e.error_count()}" )  
    for err in e.errors():  
        print(f"Fields : {err['loc']}, Type : {err['type']}, Message : {err['msg']}")

print("-"*20)


#2. Required and nullbale
# When we give none value which is acceptable
from pydantic import BaseModel, ValidationError
class Product(BaseModel):
    product_id : int
    name : str | None  # name can be string or none value

value = {
    "product_id" : "50",
    "name" : None
}    

try:
    p1 = Product(**value)
    print(p1)

except ValidationError as e:
    print(f"Total no. of errors @: {e.error_count()}" )  
    for err in e.errors():  
        print(f"Fields : {err['loc']}, Type : {err['type']}, Message : {err['msg']}")