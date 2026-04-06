from pydantic import BaseModel, Field, model_validator


class UserResponse(BaseModel):
    name: str
    email: str
    phoneNo: str 


class UserCreate(BaseModel):
    password: str
    name: str = Field(..., example="John Doe")
    email: str = Field(..., example="johndoe@me.com")
    phoneNo: str = Field(..., max_digits=10, min_digits=10, example="1234567890")
    rePassword: str

    @model_validator(mode='after')
    def check_password_match(cls, values):
        if values['password'] != values['rePassword']:
            raise ValueError('Passwords do not match')
        return values


class UserUpdate(BaseModel):
    name: str = Field(..., example="John Doe")
    phoneNo: str = Field(..., example="1234567890")

