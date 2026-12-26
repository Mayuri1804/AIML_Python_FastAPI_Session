"""
Serialization converts an in-memory object into a flat format (text or bytes) for storage or transfer, while deserialization reconstructs that flat format back into a live object in memory.
(This repeats the exact serialization/deserialization notes from just now—here's a slightly tighter, exam-ready version.)

Definition

• Serialization: Live object → flat bytes/string (aliases: marshalling, pickling).
• Deserialization: Flat bytes/string → live object (aliases: unmarshalling, unpickling).
"""

#Importing data
from datetime import date 
from uuid import UUID
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    id: UUID
    dob: date
    gpa: float

#Input as a Dictionary

raw_dict = {
    "id": "d15782d9-3d8f-4624-a88b-c8e836569df8",
    "name" : "Ram",
    "dob" : "1997-04-18",
    "gpa" : "3.8"
}
print(raw_dict)
s1 = Student.model_validate(raw_dict)
print(s1)
print('-'*30)

#INput as a JSon

raw_json = '{"id":"d15782d9-3d8f-4624-a88b-c8e836569df8","name":"Ram","dob": "2000-10-12","gpa": "3.8"}'

s2 = Student.model_validate_json(raw_json)
print(s2)
print('-'*30)

#Exporting data from LLM
py_dict = s1.model_dump()
print(py_dict)
print(type(py_dict))
print(py_dict["dob"])
print(type(py_dict["dob"]))

print('-'*30)

json_safe_dict = s1.model_dump(mode="json")
print(json_safe_dict)
print(type(json_safe_dict))
print(type(json_safe_dict["dob"]))
print('-'*30)

json_text = s1.model_dump_json()
print(json_text)
print('-'*30)

json_text = s1.model_dump_json(indent=2)
print(json_text)
print('-'*50)

#While exporting if we want that some detailes should not appear
#Filtering exports
class UserProfile(BaseModel):
    username: str
    email: str
    role: str = "Student"
    bio: str | None = None
    phone: str | None = None

u = UserProfile(
    username = "Ram",
    email = "ram@gmail.com"
)

print(u)
print(u.model_dump()) # conevrts all values into dict
print(u.model_dump(include={"username", "role"}))
print(u.model_dump(exclude={"email"}))
print(u.model_dump(exclude_defaults=True))
print(u.model_dump(exclude_none=True))
print(u.model_dump(exclude_unset=True))
print('-'*50)

#Reading json file
from datetime import date
from pydantic import BaseModel, TypeAdapter
from uuid import UUID
from pathlib import Path

class StudentRecord(BaseModel):
    id: UUID
    name: str
    date_of_birth: date
    GPA: float
    course: str | None = None
    department: str
    fees_paid: bool

#reading data file
r_json = Path(r"C:\Users\user\Desktop\Brainworks Data\AIML\VS code jupyter practice\Python session practice\FastApi\Data\students_v1.json").read_text()
print(r_json)

# Adapter creation
stud_adapter = TypeAdapter(list[StudentRecord])
students = stud_adapter.validate_json(r_json)

print(students)

#to print any value from list 
for s in students:
    print(f"name:{s.name}, course:{s.course}")
print("-"*50)


# Nested Model
from pydantic import BaseModel

class Address(BaseModel):
    city: str
    pincode: str

class Student(BaseModel):
    name: str
    address: Address

s = Student(name = "ram", address ={"city" : "Pune", "pincode" : "400097"})
print(s)    
print(s.model_dump())
print(s.model_dump(exclude= {"address":{"pincode"}}))

print("-"*50)

#How to handle list of dict

class OrderItem(BaseModel):
    name: str
    price: float
    internal_cost: float


class Order(BaseModel):
    customer: str
    items: list[OrderItem]


o = Order(customer = "Ram", items= [
    {"name":"Book", "price":500, "internal_cost":200},
    {"name":"Pen", "price":100, "internal_cost":50}
])

print(o)
print(o.model_dump())

print(o.model_dump(exclude={"items":{"__all__":{"internal_cost"}}}))