from pydantic import BaseModel, EmailStr
from typing import List, Optional, Any, Dict
from datetime import datetime
from .models import RoleEnum

# Users
class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str
    role: RoleEnum = RoleEnum.CANDIDATE

class UserResponse(UserBase):
    id: int
    role: RoleEnum
    is_active: bool
    created_at: datetime
    class Config:
        from_attributes = True

# Token
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

# Resumes
class ResumeBase(BaseModel):
    file_url: str
    parsed_data: Dict[str, Any]

class ResumeCreate(ResumeBase):
    candidate_id: int

class ResumeResponse(ResumeBase):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

# Jobs
class JobBase(BaseModel):
    title: str
    description: str
    sector: str
    city: str
    experience_required: float

class JobCreate(JobBase):
    company_id: int

class JobResponse(JobBase):
    id: int
    structured_profile: Optional[Dict[str, Any]]
    is_active: bool
    created_at: datetime
    class Config:
        from_attributes = True

# Applications
class ApplicationBase(BaseModel):
    job_id: int
    candidate_id: int
    resume_id: int

class ApplicationResponse(ApplicationBase):
    id: int
    status: str
    created_at: datetime
    class Config:
        from_attributes = True
