from pydantic import BaseModel

class CreateUser(BaseModel):
    name : str
    course : str
    age : str


class StudentCreate(BaseModel):
    pass

class StudentResponse(BaseModel):
    id : int

    class Config:
        orm_mode = True

