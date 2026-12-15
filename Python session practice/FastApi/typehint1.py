# Type Hinting does not enforce the data type. It only tells Python developers what type of value is expected.
a = "Mayuri"
print(type(a))

b = "90"
print(type(b))

c = 90
print(type(c))

"""
Basic syntax
variable: data_type = value 
"""

text: str = "MAYURI"
text1: str = "MAYURI"

print(type(text))
print(type(text1))

text2: str = 10
print(type(text2))
print("-"*20)

def fun(param):
    param.reverse()
    return param

print(fun(['1','2']))    

def fun1(param: list[str]) -> list[str]:
    param.reverse()
    return param
print(fun(['1','2']))


def fun1(param: list[str]) -> list[int]:
    param.reverse()
    return param
print(fun(['1','2']))

print("-"*20)

def fullname(first, last):
    return first.title()+" "+last.title()

print(fullname("ram", "patil"))

def fullname(first: str, last: str)-> str:
    return first.title()+" "+last.title()

print(fullname("ram", "patil"))

print("-"*20)

"""
Types in type Hint --> str, int, bool, bytes, float
Data type	Syntax	Example
Integer--	int--	age: int = 25
String--	str--	name: str = "Ram"
Float--	float--	price: float = 99.5
Boolean--	bool--	active: bool = True
List--	list[int]--	marks: list[int] = [80, 90]
Tuple--	tuple[int, str]--	data: tuple[int, str] = (1, "Ram")
Set--	set[int]--	numbers: set[int] = {1, 2, 3}
Dictionary--	dict[str, int]--	scores: dict[str, int] = {"Ram": 90}

"""

def get_items(a:str, b:int, c:bool, d:bytes, e:float):
    return a,b,c,d,e

print(get_items("Mayuri", 18, True, b'a', 18.4))
print("-"*20)

"""
Special datatypes --> 
Any--	Accepts any data type
Optional--	Allows a value or None
Union--	Allows multiple possible types
Literal--	Allows only specified values
Callable--	Represents a function type
TypeAlias--	Creates an alternative name for a type
TypedDict--	Defines the expected structure of a dictionary
Final--	Indicates a value should not be reassigned
ClassVar--	Identifies a class-level variable
"""

from typing import Any

def random_func (data: Any):
    return data

print(random_func("Ram"))
print(random_func(12.3))

print('-'*20)

"""
Generic type
list[str] -- any no.of str values we can have
tuple[int,int,int]-- 3 int values exactly
set[bytes]
dict[str,str]
"""

def process_list(items: list[str]):
    for item in items:
        print(item)
process_list(['1','2', '3'])        

def process_tuple_and_set(item_t: tuple[int, int, str], item_s: set[bytes]):
    return item_t, item_s

print(process_tuple_and_set((1,2,'a'),{b'a'}))

def process_dict(prices: dict[str, int]):
    for item_name, item_price in prices.items():
        print(item_name, '->', item_price)  

process_dict({"chair": 100, "table": 200})

print("-"*20)

"""
Union--> you can declare variables accepting multiple types using pipeseperater '|' 
"""

def process_id(item: str | int):
    print("id : ", item, "of type : ",type(item))

process_id(100)
process_id("Ram")

def bwt_hi(name: str | None = None):
    if name is not None:
        print("Hello ",name)
    else:
        print("Hello bwt class....")   

bwt_hi("Mayuri")
bwt_hi()       

print("-"*20)

"""Iterable--When we don't know the datatype """

from collections.abc import Iterable

def reverse_array(items: Iterable[str]) -> list[str]:
    return list(items)[::-1]

print(reverse_array(['1','2']))  

print("-"*20)

class Person:
    def __init__(self, name: str):
        self.name = name

def get_person_name(one_person: Person)-> str:
    return one_person.name

p = Person("Ram")

print(get_person_name(p))

print("-"*20)

#Litral in typehint--gives oupput from given values 
from typing import Literal

def set_access(name: str, role: Literal['admin','editor','viewer']) -> str:
    return f"{name} has a {role} permission"

print(set_access("Ram", "admin"))
print(set_access("Sham", "viewer"))
print(set_access("Ram", "xyz")) #xyz is not in given value still giving output becoz typehint does not emforce it just tell us the expected value


#Enum in typehint--> it is having its seperate library and enum class use for gives us the reusable the code 
from enum import Enum
class Role(Enum):
    ADMIN = "admin"
    EDITOR = "editor"
    VIEWER = "viewer"

def assign_role(user: str, role: Role) -> str:
    return f"{user} has a role name = {role.name}, role value = {role.value}"

print(assign_role("Ram", Role.ADMIN))