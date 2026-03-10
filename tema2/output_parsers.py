from pydantic import BaseModel

class User(BaseModel):
  id: int
  name: str
  active: bool = True

data = {"id": "123", "name" : "Ana"}

user = User(**data)

print(user)