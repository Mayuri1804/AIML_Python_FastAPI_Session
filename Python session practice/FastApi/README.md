Pydantic in Python
Pydantic is a Python library used for data validation and data parsing. It checks whether the data we provide matches the rules and data types we define.

In simple words: Pydantic ensures that the data we receive is valid before using it.
1. Why do we need Pydantic?
Suppose a user registers on a website and provides:
- Name: Ram
- Age: 25
- Email: ram@gmail.com
We want to ensure:
- Name must be a string.
- Age must be an integer.
- Email must be valid.
Pydantic helps us validate these values.
2. Basic Pydantic example
First, install Pydantic:
pip install pydantic
Code:
from pydantic import BaseModelclass Employee(BaseModel):    name: str    age: int    email: stremp = Employee(    name="Ram",    age=25,    email="ram@gmail.com")print(emp)print(emp.name)
Output:
name='Ram' age=25 email='ram@gmail.com'
Ram
3. What happens if we provide incorrect data?
emp = Employee(    name="Ram",    age="twenty",    email="ram@gmail.com")
ValidationError
Pydantic raises a validation error because "twenty" cannot be converted into an integer.
4. Important Pydantic concepts
Concept	Use
BaseModel	Creates a data validation model
Type hints	Define expected data types
Field()	Add validation rules
ValidationError	Handles invalid data errors
model_dump()	Converts model into dictionary
model_validate()	Validates Python data
model_validate_json()	Validates JSON data
model_dump_json()	Converts model into JSON
5. Real-time applications
1. API development: Validate incoming API requests.
2. User registration: Validate name, age and email.
3. Database operations: Ensure data follows expected types and rules.
4. AI/ML applications: Validate input and output data.
5. LLM applications: Ensure AI-generated responses follow a defined structure.
6. Pydantic vs normal Python class
Normal Python class	Pydantic model
Stores data	Stores and validates data
No automatic type validation	Validates data types
Manual validation required	Built-in validation
Uses __init__()	Uses BaseModel
Remember for your notes:

Pydantic is a Python data validation library that uses type hints to validate, parse and structure data.

Next, we can learn Pydantic from basic to advanced with practical coding examples, including BaseModel, Field, validators, nested models and JSON validation.

scenerio in pydentic optional and non nullable means
In Pydantic, Optional and Non-nullable describe whether a field can accept None (null) and whether it must be provided.

Let's understand with examples.
1. Optional and Non-nullable
from pydantic import BaseModelclass Employee(BaseModel):    name: str    age: int | Noneemp = Employee(name="Ram", age=25)print(emp)
Here:
- name: str → Required and cannot be None.
- age: int | None → Required, but can accept None.
For example:
emp = Employee(name="Ram", age=None)  # Valid
But:
emp = Employee(name="Ram")  # Error: age is missing
2. Optional with a default value
class Employee(BaseModel):    name: str    age: int | None = None
Now:
- name → Required and cannot be None.
- age → Not required and can be None.
Both are valid:
Employee(name="Ram", age=25)Employee(name="Ram")
3. Four important scenarios
Scenario	Definition	Required?	Accepts None?
name: str	Required, non-nullable	Yes	No
age: int \| None	Required, nullable	Yes	Yes
age: int = 18	Optional, non-nullable	No	No
age: int \| None = None	Optional, nullable	No	Yes
4. Understand with a real-time example
Suppose we have an employee registration form:
from pydantic import BaseModelclass Employee(BaseModel):    name: str    email: str    age: int | None = None    phone: str | None = None
- name → Must be provided.
- email → Must be provided.
- age → Can be skipped or set to None.
- phone → Can be skipped or set to None.
Important difference:
- Optional = Field may be omitted.
- Nullable = Field can contain None.
- Non-nullable = Field cannot contain None.
Interview point
In Pydantic v2, Optional[str] (or str | None) does not automatically mean the field has a default value. You must use = None if you want the field to be optional to provide.

from pydantic import BaseModel, ValidationError 

class Product(BaseModel):
    product_id: int
    name: str = "Ram"

# Optional and non-nullable 
# what happens when value is not provided in dict 
value = {
    "product_id" : "50"
}

try:
    p1 = Product(**value)
    print(p1)
except ValidationError as e:
    print(f"Total number of error: {e.error_count()}")
    for err in e.errors():
        print(f"Fields : {err['loc']}  , Type : {err['type']} ,  Message: {err['msg']}")
explain
Let's understand your code step by step. This example demonstrates default values, optional fields, non-nullable fields, and type conversion in Pydantic.
1. Your code
from pydantic import BaseModel, ValidationError class Product(BaseModel):    product_id: int    name: str = "Ram"value = {    "product_id": "50"}try:    p1 = Product(**value)    print(p1)except ValidationError as e:    print(f"Total number of error: {e.error_count()}")    for err in e.errors():        print(f"Fields : {err['loc']}  , Type : {err['type']} ,  Message: {err['msg']}")
2. Understand the Product class
class Product(BaseModel):    product_id: int    name: str = "Ram"
Field	Meaning	Required?	Nullable?
product_id: int	Integer value	Yes	No
name: str = "Ram"	Default value is Ram	No	No
Why is name optional and non-nullable?
- Optional because it has a default value "Ram".
- Non-nullable because its type is str, not str | None.
3. Understand the dictionary
value = {    "product_id": "50"}
Here:
- product_id is provided as a string "50".
- name is not provided.
What will Pydantic do?

Step 1: It checks product_id.

Expected type is int, but received "50" (string).

Pydantic v2 normally converts "50" into integer 50 because it is a valid conversion.

Step 2: It checks name.

The value is missing, so Pydantic uses the default value "Ram".
4. Output
No validation error
product_id=50 name='Ram'
Notice:
- "50" becomes 50.
- Missing name gets the default value "Ram".
- No exception occurs, so the except block does not execute.
5. What if we provide None?
Try:
value = {    "product_id": "50",    "name": None}
Now Pydantic raises a ValidationError because name is non-nullable.

The except block executes and displays the error details.
6. Four scenarios to remember
Definition	Value provided?	Result
name: str	Missing	Error
name: str	None	Error
name: str = "Ram"	Missing	Uses "Ram"
name: str = "Ram"	None	Error
name: str \| None	Missing	Error
name: str \| None = None	Missing	Uses None
7. Main takeaway for your notes
- Optional + Non-nullable: Field can be skipped, but cannot accept None.
- Required + Non-nullable: Field must be provided and cannot accept None.
- Required + Nullable: Field must be provided but can accept None.
- Optional + Nullable: Field can be skipped and can accept None.
Remember: A default value makes a field optional to provide; None in the type annotation makes it nullable.

rules in pydentic
Important rules in Pydantic (V2)
Pydantic follows rules to validate data based on type hints, default values and validation constraints.
1. Required and Optional rules
Field definition	Required?	Accepts None?
name: str	Yes	No
name: str = "Ram"	No	No
name: str \| None	Yes	Yes
name: str \| None = None	No	Yes
Rule to remember:
- Default value (= value) → Field is not required.
- | None → Field accepts None.
- No default value → Field is required.
2. Type validation rules
Expected type	Input	Result
age: int	25	Valid
age: int	"25"	Converts to 25
age: int	"Ram"	Error
name: str	"Ram"	Valid
name: str	None	Error
price: float	100	Converts to 100.0
Pydantic V2 uses lax validation by default, so it converts compatible values when possible.
3. Default value rules
from pydantic import BaseModelclass Employee(BaseModel):    name: str    age: int = 25    city: str | None = None
- name → Must be provided.
- age → If missing, defaults to 25.
- city → If missing, defaults to None.
4. Extra fields rules
By default, Pydantic ignores extra fields.
from pydantic import BaseModelclass Employee(BaseModel):    name: stremp = Employee(name="Ram", age=25)print(emp)
Output:
name='Ram'
Here, age is ignored because it is not defined in the model.

You can change this behavior:
Configuration	Meaning
extra='ignore'	Ignore extra fields (default)
extra='forbid'	Raise error for extra fields
extra='allow'	Store extra fields
5. Field validation rules
Use Field() to apply additional restrictions.
from pydantic import BaseModel, Fieldclass Product(BaseModel):    price: float = Field(gt=0)    quantity: int = Field(ge=1)
Constraint	Meaning
gt=0	Greater than 0
ge=0	Greater than or equal to 0
lt=100	Less than 100
le=100	Less than or equal to 100
min_length=3	Minimum 3 characters
max_length=20	Maximum 20 characters
6. Error handling rules
from pydantic import BaseModel, ValidationErrorclass Employee(BaseModel):    age: inttry:    emp = Employee(age="Ram")except ValidationError as e:    print(e.error_count())    print(e.errors())
Important methods:
Method	Use
e.error_count()	Returns total validation errors
e.errors()	Returns detailed error information
str(e)	Displays readable error messages
7. Important Pydantic methods
Method	Purpose
model_dump()	Convert model into dictionary
model_dump_json()	Convert model into JSON
model_validate()	Validate Python data
model_validate_json()	Validate JSON data
model_fields_set	Shows explicitly provided fields
model_copy()	Creates a copy of the model
Quick revision: Pydantic rules
1. Every field without a default value is required.
2. | None allows null values.
3. Default values make fields optional to provide.
4. Pydantic validates types and converts compatible values.
5. Invalid values generate ValidationError.
6. Extra fields are ignored by default.
7. Field() adds validation constraints.
8. BaseModel is the foundation of Pydantic models.
Test your understanding
Pydantic mini quiz
4/4 answered
Q1. What happens if `name: str` is not provided?
Uses None
Validation error
Uses empty string
Correct! No default value means the field is required.
Q2. What does `age: int | None` mean?
Optional and non-nullable
Required and nullable
Optional and nullable
Correct! It accepts None, but without a default it is still required.
Q3. What happens if `name: str = 'Ram'` is not provided?
Validation error
Uses None
Uses Ram
Correct! The default value is used when the field is missing.
Q4. What is the default behavior for extra fields?
Ignore
Forbid
Always allow
Correct! Pydantic V2 ignores extra fields by default.
Check answersYour score: 4/4
Try again

oveall rules of pydanetic
Overall rules of Pydantic (V2) – Complete Notes
Pydantic is a Python library used to validate, parse, convert and structure data using Python type hints.

Here are the important rules to remember while working with Pydantic.
1. Required, optional and nullable rules
Field definition	Required?	Nullable?
name: str	Yes	No
name: str = "Ram"	No	No
name: str \| None	Yes	Yes
name: str \| None = None	No	Yes
- No default value → Required.
- Default value → Not required.
- | None → Accepts None.
- = None → Default value is None.
2. Data type validation rules
Expected type	Input	Result
age: int	25	Valid
age: int	"25"	Converts to 25
age: int	"Ram"	Error
price: float	100	Converts to 100.0
name: str	None	Error
active: bool	1	Converts to True
Pydantic V2 performs compatible type conversions by default (lax mode).
3. Default value rules
class Employee(BaseModel):    name: str    age: int = 25    city: str | None = None
- Missing name → Error.
- Missing age → Uses 25.
- Missing city → Uses None.
4. Extra field rules
By default, extra fields are ignored.
Configuration	Behaviour
extra='ignore'	Ignores extra fields (default)
extra='forbid'	Raises error for extra fields
extra='allow'	Allows and stores extra fields
Example:
from pydantic import BaseModel, ConfigDictclass Employee(BaseModel):    model_config = ConfigDict(extra='forbid')    name: str
Now, providing an undefined field such as age raises a validation error.
5. Field validation rules
Use Field() to apply additional restrictions.
from pydantic import BaseModel, Fieldclass Product(BaseModel):    price: float = Field(gt=0)    quantity: int = Field(ge=1)    name: str = Field(min_length=3, max_length=20)
Constraint	Meaning
gt	Greater than
ge	Greater than or equal
lt	Less than
le	Less than or equal
min_length	Minimum length
max_length	Maximum length
pattern	Regular expression validation
6. Strict validation rules
By default, Pydantic converts compatible values. Strict mode prevents many automatic conversions.
from pydantic import BaseModel, ConfigDictclass Employee(BaseModel):    model_config = ConfigDict(strict=True)    age: int
- age=25 → Valid.
- age="25" → Validation error.
7. Mutable default value rules
For mutable fields such as lists and dictionaries, use default_factory.
from pydantic import BaseModel, Fieldclass Student(BaseModel):    subjects: list[str] = Field(default_factory=list)
Each Student object gets its own list.
8. Validation error rules
Pydantic raises ValidationError when data does not satisfy the model.
from pydantic import BaseModel, ValidationErrorclass Employee(BaseModel):    age: inttry:    emp = Employee(age="Ram")except ValidationError as e:    print(e.error_count())    print(e.errors())
Method	Use
error_count()	Total number of errors
errors()	Detailed error information
str(e)	Readable error message
9. Model validation rules
Method	Use
model_validate()	Validates Python dictionary or object data
model_validate_json()	Validates JSON string data
model_dump()	Converts model into dictionary
model_dump_json()	Converts model into JSON string
model_copy()	Creates a model copy
model_fields_set	Shows explicitly provided fields
10. Nested model rules
One Pydantic model can contain another Pydantic model.
from pydantic import BaseModelclass Address(BaseModel):    city: str    pincode: intclass Employee(BaseModel):    name: str    address: Addressemp = Employee(    name="Ram",    address={        "city": "Pune",        "pincode": 411001    })print(emp.address.city)
Output:
Pune
Pydantic validates nested data using the Address model.
11. Custom validator rules
Use validators when built-in validation is not sufficient.
- @field_validator → Validates an individual field.
- @model_validator → Validates the complete model.
Example:
from pydantic import BaseModel, field_validatorclass Employee(BaseModel):    name: str    @field_validator('name')    @classmethod    def check_name(cls, value):        if len(value) < 3:            raise ValueError("Name must have at least 3 characters")        return value
12. Alias rules
Aliases allow you to use a different input field name from the Python model attribute.
from pydantic import BaseModel, Fieldclass Employee(BaseModel):    employee_name: str = Field(alias="name")emp = Employee(name="Ram")print(emp.employee_name)
Output:
Ram
Complete Pydantic revision table
No.	Concept	Main purpose
1	BaseModel	Create data models
2	Type hints	Define expected data types
3	Required fields	Make fields mandatory
4	Optional fields	Allow fields to be omitted
5	Nullable fields	Allow None values
6	Default values	Provide fallback values
7	Field()	Add validation constraints
8	ConfigDict	Configure model behaviour
9	Strict mode	Prevent many automatic conversions
10	Extra fields	Handle undefined fields
11	ValidationError	Handle invalid data
12	Field validator	Validate individual fields
13	Model validator	Validate multiple fields together
14	Nested models	Structure complex data
15	Alias	Map different field names
16	default_factory	Generate default mutable values
17	Serialization	Convert model into dict or JSON
18	Model copying	Create copies of models