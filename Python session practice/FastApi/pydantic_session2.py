#3. Optional and non nullable
#Optional --> What happens if the value is not provided in dict
from pydantic import BaseModel, ValidationError

class Product(BaseModel):
    product_id : int
    name :  str = "Ram" # the name value is optional or default which is "Ram" and should be non none

value = {
    "product_id" : "40" # Here we are not providing value of name then in output default value of name will get display that is Ram
}

try:
    p = Product(**value)
    print(p)

except ValidationError as e:
    print(f"Total no. of errors: {e.error_count()}")
    for err in e.errors():
        print(f"Fields : {err['loc']}, type : {err['type']}, Message : {err['msg']}")

print("-"*20)


#Non-nullable - what happen if value is none
class Product(BaseModel):
    product_id : int
    name :  str = "Ram"

value = {
    "product_id" : "40", # Here we are not providing value of name then in output default value of name will get display that is Ram
    "name" : None
}

try:
    p = Product(**value)
    print(p)

except ValidationError as e:
    print(f"Total no. of errors: {e.error_count()}")
    for err in e.errors():
        print(f"Fields : {err['loc']}, type : {err['type']}, Message : {err['msg']}")

print("-"*20)

#4. Optional and nullable
# optional --> What happen when value is not passed but given one default value

from pydantic import BaseModel, ValidationError 

class Product(BaseModel):
    product_id: int
    name: str | None = None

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
    
print("-"*20)

#Nullable --> when value is none

from pydantic import BaseModel, ValidationError 

class Product(BaseModel):
    product_id: int
    name: str | None = None

value = {
    "product_id" : "50",
    "name" : None
}

try:
    p1 = Product(**value)
    print(p1)
except ValidationError as e:
    print(f"Total number of error: {e.error_count()}")
    for err in e.errors():
        print(f"Fields : {err['loc']}  , Type : {err['type']} ,  Message: {err['msg']}")
    
print("-"*20)

# Pydantic does not validate default value by itself

class Product (BaseModel):
    product_id : int = "abc"  # id should be in int but without validation it printed abc in output which is str

p = Product()
print(p)    

print("-"*20)

#Bad example
from datetime import datetime, UTC
import time
class BadExample(BaseModel):
    created_id : datetime = datetime.now(UTC)

b1 = BadExample()
b2 = BadExample()

print(b1)
time.sleep(2)
print(b2)

print(b1.created_id == b2.created_id) # True becoz pydantic creates same id for diff instances
print("-"*20) 

#Correct Example --> to avaoid above problem

from uuid import UUID, uuid4 # uuid for unique ids
from pydantic import BaseModel, Field
import time

class GoodExample(BaseModel):
    request_id : UUID = Field(default_factory=uuid4)
    created_id : datetime = Field(default_factory=lambda: datetime.now(UTC))

g1 = GoodExample()
time.sleep(2)
g2 = GoodExample()

print(g1)
time.sleep(2)
print(g2)

print(g1.created_id == g2.created_id) # Now the id values are not same
print("-"*20) 

# LLM chat request prompt
from pydantic import BaseModel, Field
from datetime import datetime, UTC
from uuid import UUID, uuid4

class LLMChatRequest(BaseModel):
    #Required
    prompt: str

    #optional with sensible production defaults
    model: str = "gpt-40-mini"
    temprature: float = 0.7
    max_token: int | None = None  # None = let provider use model default
    system_prompt: str | None = None       # Optional system instruction
    stop_sequences: list[str] = Field(default_factory=list)
    
    # Auto-generated metadata per request
    trace_id: UUID = Field(default_factory=uuid4)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

req = LLMChatRequest(prompt="Explain RAG in 2 sentences.")
print(req)

req.stop_sequences.append("hello stop")

print(req)

print("-"* 50 )

class Prompt(BaseModel):
    text: str = Field(description="User text value")
    user_id: str = Field(...,description="Caller user id")
    value: str | None = Field(default=None, description="randome value")

print(Prompt(text="abc",user_id="pqr",value=None))

print("-"*50)

# As we seen above Pydantic does not validate default value by itself so how to validate default value
class ValidateVal(BaseModel):
    product_id : int = Field(Default= 'xyz', validate_default = True)

try:
    ValidateVal()
except ValidationError as e:
    print(e.errors()[0]['msg'])

print("-"*50)

#Dynamic data assign
class ModelDate(BaseModel):
    model_name: str
    version: int = 1
    attribute_val: str = Field(
        default_factory=lambda data:f"{data['model_name']}:{data['version']}"
    )

a = ModelDate(model_name = 'gpt')
print(a)

print("-"*50)


# Question for students 
"""
Create an ExperimentRun(BaseModel) for an ML training tracker with:

experiment_name: str (required, non-nullable)
parent_run_id: str | None (required key, can be None)
learning_rate: float = 0.001 (optional, non-nullable)
run_id: UUID (auto-generated fresh UUID per instance via default_factory)
metrics: dict[str, float] (defaults to a fresh empty dict {} via default_factory)

Test creating 2 separate runs and verify run1.run_id != run2.run_id!
"""

import time
from uuid import UUID, uuid4
from pydantic import BaseModel, Field

class ExperimentRun(BaseModel):
    experiment_name: str  # (required, non-nullable)
    parent_run_id: str | None  # (required key, can be None)
    learning_rate: float = 0.001  # (optional, non-nullable)
    run_id: UUID = Field(default_factory=uuid4)  # (auto-generated fresh UUID per instance)
    metrics: dict[str, float] = Field(default_factory=dict)  # (defaults to fresh empty dict)

# Provide the required fields when creating instances
run1 = ExperimentRun(experiment_name="baseline_v1", parent_run_id=None)
time.sleep(2)
run2 = ExperimentRun(experiment_name="baseline_v2", parent_run_id=str(run1.run_id))

print(run1.run_id != run2.run_id)  # Output: True
