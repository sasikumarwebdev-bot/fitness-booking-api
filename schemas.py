from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional, List

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class ClassCreate(BaseModel):
    name: str
    dateTime: datetime
    instructor: str
    availableSlots: int

class ClassResponse(BaseModel):
    id: int
    name: str
    dateTime: datetime = Field(validation_alias="date_time") 
    instructor: str
    availableSlots: int = Field(validation_alias="available_slots") 

    class Config:
        from_attributes = True

class BookingCreate(BaseModel):
    class_id: int
    client_name: str
    client_email: EmailStr

class BookingResponse(BaseModel):
    id: int
    user_id: int
    class_id: int
    class_details: ClassResponse 

    class Config:
        from_attributes = True