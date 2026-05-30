from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime, Float, Text, JSON, Enum
from sqlalchemy.orm import relationship
from .database import Base
from datetime import datetime, timezone
import enum

class RoleEnum(str, enum.Enum):
    ADMIN = "admin"
    RECRUITER = "recruiter"
    CANDIDATE = "candidate"

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    role = Column(Enum(RoleEnum), default=RoleEnum.CANDIDATE)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now(timezone.utc))

class Company(Base):
    __tablename__ = "companies"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    website = Column(String)
    created_at = Column(DateTime, default=datetime.now(timezone.utc))

class Recruiter(Base):
    __tablename__ = "recruiters"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    company_id = Column(Integer, ForeignKey("companies.id"))
    department = Column(String)
    
    user = relationship("User")
    company = relationship("Company")

class Candidate(Base):
    __tablename__ = "candidates"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    first_name = Column(String)
    last_name = Column(String)
    phone = Column(String)
    city = Column(String)
    gender = Column(String)  # For fairness tracking
    
    user = relationship("User")
    resumes = relationship("Resume", back_populates="candidate")

class Resume(Base):
    __tablename__ = "resumes"
    id = Column(Integer, primary_key=True, index=True)
    candidate_id = Column(Integer, ForeignKey("candidates.id"))
    file_url = Column(String)
    parsed_data = Column(JSON)  # Extracted structured info
    created_at = Column(DateTime, default=datetime.now(timezone.utc))
    
    candidate = relationship("Candidate", back_populates="resumes")

class Job(Base):
    __tablename__ = "jobs"
    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id"))
    title = Column(String)
    description = Column(Text)
    sector = Column(String)
    city = Column(String)
    experience_required = Column(Float)
    structured_profile = Column(JSON) # JD Engine output
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now(timezone.utc))

class Application(Base):
    __tablename__ = "applications"
    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id"))
    candidate_id = Column(Integer, ForeignKey("candidates.id"))
    resume_id = Column(Integer, ForeignKey("resumes.id"))
    status = Column(String, default="pending")  # pending, shortlisted, rejected, human_review
    created_at = Column(DateTime, default=datetime.now(timezone.utc))

class ModelPrediction(Base):
    __tablename__ = "model_predictions"
    id = Column(Integer, primary_key=True, index=True)
    application_id = Column(Integer, ForeignKey("applications.id"))
    model_used = Column(String) # Llama, Gemini, GPT
    raw_score = Column(Float)
    confidence_score = Column(Float)
    decision = Column(String)
    explanation = Column(JSON)
    created_at = Column(DateTime, default=datetime.now(timezone.utc))

class FairnessMetric(Base):
    __tablename__ = "fairness_metrics"
    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id"))
    demographic_parity_diff = Column(Float)
    equal_opportunity_diff = Column(Float)
    selection_rate = Column(Float)
    timestamp = Column(DateTime, default=datetime.now(timezone.utc))
