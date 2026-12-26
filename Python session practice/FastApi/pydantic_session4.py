#Litral --> it workd like a dropdown the values we have provided we have to select them only
#In Pydantic, Literal (from Python's typing module) restricts a field to an exact set of allowed values, acting like a lightweight enum. If an input doesn't match one of the specified values, Pydantic raises a ValidationError.

from typing import Literal
from pydantic import BaseModel, ValidationError

class student(BaseModel):
    name: str
    mode: Literal["online", "offline"]

s1 = student(name = "Ram", mode = "online")
print(s1)    

try:
    student(name = "Ram", mode = "abc")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],"-->", err["msg"])
print("-"* 50)

#Enum --> In Python and Pydantic, an Enum (Enumeration) is a class used to define a fixed set of named constant values, ensuring a variable or field can only hold one of those predefined options.
from enum import StrEnum
from pydantic import BaseModel, ValidationError

class FeeStatus(StrEnum):
    PENDING = "pending"
    PAID = "paid"
    FAILED = "failed"

class StudBWT(BaseModel):
    name : str
    status : FeeStatus 

f1 = StudBWT(name = "Ram", status = FeeStatus.PAID)
print(f1) 

f1 = StudBWT(name = "Ram", status = "pending")
print(f1)
print(f1.status.value) 

try:
    StudBWT(name = "Ram", status = "abc")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],"-->", err["msg"])
print("-"* 50)

#UUID --> In Pydantic, type-hinting a field with UUID (from Python's built-in uuid module) automatically validates incoming UUID strings or UUID objects and converts valid strings into standard uuid.UUID instances.

from uuid import UUID
from pydantic import BaseModel, ValidationError

class User(BaseModel):
    id: UUID
    name: str

u = User(id = "d15782d9-3d8f-4624-a88b-c8e836569df8", name = "ram")
print(u)

try:
    User(id = "abc", name = "ram")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],"-->", err["msg"])
print("-"* 50)

#Date validation--> In Pydantic, type-hinting fields with Python's datetime.date or datetime.datetime automatically validates and parses ISO 8601 strings, Unix timestamps, or date objects into standard Python objects.
"""
Built-in Date Constraints (PastDate, FutureDate, AwareDatetime)

Pydantic provides specialized types to enforce common date rules without writing custom validators:

Type	Rule Enforced
PastDate  Must be a date strictly before today.
FutureDate  Must be a date strictly after today.
PastDatetime  Must be a timestamp strictly in the past.
FutureDatetime  Must be a timestamp strictly in the future.
AwareDatetime  Requires timezone info (e.g., +05:30 or Z).
NaiveDatetime  Rejects timezone info.
"""

from datetime import date
from pydantic import BaseModel, ValidationError, PastDate

class Person(BaseModel):
    name: str
    dob: PastDate #for future date there is FurureDate

p = Person(name = "Ram", dob = "1997-04-18")
print(p)    

try:
    Person(name = "Ram", dob = "2030-04-18")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],"-->", err["msg"])
print("-"* 50)

#Awaredatetime validation--> timezone is required
from pydantic import BaseModel, ValidationError, AwareDatetime

class LoginEvent(BaseModel):
    user: str
    login_time: AwareDatetime

l = LoginEvent(user = "Ram", login_time= "2026-11-12T18:00:00+05:30")    
print(l)

l = LoginEvent(user="Ram", login_time="2026-11-12T18:00:00Z")
print(l)

#Invalid Scenerio
try:
    LoginEvent(user = "Ram", login_time= "2026-11-12T18:00:00")
    print(l)

except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err["loc"], "-->", err["msg"])

print("-"* 50)

#secretstr-->to keep secret our password or api keys
"""In Pydantic, SecretStr is a specialized data type used to store sensitive strings (like API keys, passwords, or database tokens) so they are automatically masked in logs, tracebacks, and string representations.

Key Features in Pydantic

• Prevents Accidental Leaks: Printing the model, converting it to a string, or logging validation errors replaces the value with **********.
• Explicit Access: To use the actual string (for example, passing it into an HTTP header or database connection), you must intentionally call .get_secret_value().
• Length & Pattern Constraints: You can combine SecretStr with Field() to validate password rules (e.g., api_key: SecretStr = Field(min_length=16)).
• Safe JSON Export: Calling config.model_dump_json() outputs '{"service_name":"ml_tracker","api_key":"**********"}' by default, keeping secrets hidden when serializing models.
"""
from pydantic import BaseModel, ValidationError, SecretStr

class AppLogin(BaseModel):
    username: str
    password: SecretStr

a = AppLogin(username="abc", password="abc@123")
print(a)
print("-"*20)
print(a.model_dump())
print("-"*20)
print(a.password.get_secret_value())
print("-"* 50)

#HttpUrl
"""In Pydantic, HttpUrl is a specialized network type used to validate, parse, and decompose standard HTTP and HTTPS web addresses into structured URL objects.
HttpUrl is imported directly from pydantic. Rather than storing the URL as a plain str, Pydantic parses it into a pydantic_core.Url object.
• Allowed Schemes: Only http or https are accepted (ftp:// or ws:// will fail).
• Host & TLD Required: Must include both a host and a top-level domain (e.g., .com, .org). Local addresses without a TLD like http://localhost are rejected by HttpUrl (use AnyHttpUrl if you need to allow localhost).
• Maximum Length: The total URL length cannot exceed 2,083 characters.
• Automatic Trailing Slash: If no path is provided (e.g., "https://example.com"), Pydantic automatically normalizes it with a trailing slash ("https://example.com/") unless url_preserve_empty_path=True is set in model_config.
• International Domains (Punycode): Non-ASCII domain names are automatically converted to Punycode.
• Underscores: Permitted in subdomains and paths, but forbidden in the top-level domain (TLD).
"""
from pydantic import BaseModel, ValidationError, HttpUrl

class WebSite(BaseModel):
    name: str
    url: HttpUrl

w = WebSite(name="Ram",url="https://www.google.com")
print(w)

#invalid scenerio
try:
    WebSite(name="google", url="asldfjlaskjf")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])

# Invalid scenario
try:
    w = WebSite(name="google1", url="www.google.com")
    print(w)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])

# Invalid scenario
try:
    w = WebSite(name="google2", url="google.com")
    print(w)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])

# Invalid scenario
try:
    w = WebSite(name="google3", url="http://www.google.com")
    print(w)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])


print("-"*50)

#Emailstr-->
"""
• Definition: A specialized string type in Pydantic (powered by email-validator) that enforces valid email formatting and returns a normalized str.
• Uses: Validating user sign-up emails, contact forms, API payloads, and configuration notifications without writing regex.
• Rules: Requires pip install "pydantic[email]", must match RFC 5322 syntax (local@domain.tld), rejects missing TLDs (like user@localhost), and automatically lowercases the domain part while keeping the local username case intact.
"""

from pydantic import BaseModel, ValidationError, EmailStr

class Contact(BaseModel):
    name: str
    email: EmailStr

c = Contact(name="Ram", email="ram@gmail.com")
print(c)

# Invalid scenario
try:
    Contact(name="Ram", email="r@.com")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])

print("-"*50) 


#Filepath
"""
• Definition: A specialized pathlib.Path type in Pydantic that checks the local filesystem during validation and returns a Path object.
• Uses: Validating config file paths, dataset inputs, SSL certificates, or model weights in CLI tools and app settings before execution.
• Rules: The path must exist at validation time, must point to an actual file (not a directory), and accepts either a str or pathlib.Path input.
"""
from pydantic import BaseModel,ValidationError, FilePath

class DataLoader(BaseModel):
    file: FilePath

d = DataLoader(file=r'C:\Users\user\Desktop\Brainworks Data\AIML\VS code jupyter practice\Python session practice\FastApi\pydantic_session4.py')

print(d)

#Invalid scenerio
try:
    DataLoader(file=r'C:\Users\user\Desktop\Brainworks Data\AIML\VS code jupyter practice\Python session practice\FastApi\pydantic_session4')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])

print("-"*50)

#Invalid scenerio
try:
    DataLoader(file=r'C:\Users\user\Desktop\Brainworks Data\AIML\VS code jupyter practice\Python session practice\pydantic_session4.py')
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])

print("-"*50)

#Bytesize
"""
• Definition: A specialized int subclass in Pydantic that converts byte strings or numbers into exact byte counts and provides human-readable formatting methods.
• Uses: Configuring file upload limits, memory caps, cache sizes, and disk quotas in app settings or API schemas.
• Rules: Accepts integers, floats, or strings with decimal (KB, MB, GB) or binary (KiB, MiB, GiB) units, rejects negative values or unknown units, and provides .human_readable() to convert bytes back to readable strings.
"""
from pydantic import BaseModel, ValidationError , ByteSize 

class ServerConfig(BaseModel):
    ram: ByteSize 

s = ServerConfig(ram="5GB")
print(s)
print(s.ram.human_readable()) #1,000 is based on the human metric system (base 10), while 1,024 is based on computer binary memory (base 2).

#Invalid scenerio
try:
    ServerConfig(ram="abc")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'], " --> ", err['msg'])

print("-"*50)


#Json
"""
• Definition: A generic wrapper type in Pydantic (Json[T]) that deserializes a JSON string first and then validates the resulting data against the target type T.
• Uses: Parsing nested JSON strings stored inside database text columns, environment variables, message queue payloads, or multipart form fields.
• Rules: Input must be valid JSON-encoded str, bytes, or bytearray (already-parsed Python dict/list objects are rejected), and the decoded value must satisfy the inner type constraint (e.g., Json[dict[str, int]] or Json[MyModel]).
"""
from pydantic import BaseModel, ValidationError , Json

class Config(BaseModel):
    settings: Json[dict[str, int]]

val = '{"age":10, "class":12}'

c = Config(settings=val)
print(c)