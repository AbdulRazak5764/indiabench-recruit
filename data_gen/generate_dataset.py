import pandas as pd
import numpy as np
import random
import json
import os

# IndiaResumeBench Parameters
CITIES = ["Bengaluru", "Hyderabad", "Mumbai", "Delhi", "Chennai", "Pune"]
SECTORS = ["IT", "Finance", "Healthcare", "Education", "Manufacturing", "Retail", 
           "Construction", "Media", "Logistics", "Telecommunications", "Real Estate", "Consulting"]
EXPERIENCE_LEVELS = ["Entry", "Mid", "Senior", "Executive"]

SKILL_DB = {
    "IT": ["Python", "AWS", "React", "Docker", "Kubernetes", "Node.js", "Java", "SQL"],
    "Finance": ["Financial Modeling", "Excel", "Accounting", "Valuation", "Risk Management", "Bloomberg"],
    "Healthcare": ["Patient Care", "EMR", "Clinical Research", "HIPAA", "Phlebotomy"],
    "Education": ["Curriculum Design", "Special Education", "Public Speaking", "Instructional Design"],
    "Manufacturing": ["Six Sigma", "Lean", "Supply Chain", "Quality Control", "AutoCAD"],
    "Retail": ["Inventory Management", "Merchandising", "Customer Service", "POS Systems"],
    "Construction": ["Project Management", "OSHA", "Blueprint Reading", "Estimating"],
    "Media": ["Video Editing", "Content Writing", "SEO", "Adobe Premiere", "Copywriting"],
    "Logistics": ["Warehouse Management", "Freight Forwarding", "Logistics Planning", "SAP"],
    "Telecommunications": ["Network Engineering", "Cisco", "VoIP", "Wireless Protocols"],
    "Real Estate": ["Property Management", "Real Estate Law", "Sales", "Negotiation"],
    "Consulting": ["Strategy", "Data Analysis", "Management Consulting", "Market Research"]
}

DEGREES = ["B.Tech", "M.Tech", "MBA", "B.Sc", "M.Sc", "B.Com", "M.Com", "BA", "MA"]

def generate_resume_id(sector, city, i):
    return f"IND_{city[:3].upper()}_{sector[:3].upper()}_{str(i).zfill(4)}"

def generate_dataset(num_samples=5000):
    data = []
    
    for i in range(1, num_samples + 1):
        city = random.choice(CITIES)
        sector = random.choice(SECTORS)
        
        # Experience
        exp_level = random.choice(EXPERIENCE_LEVELS)
        if exp_level == "Entry": exp_years = round(random.uniform(0, 2), 1)
        elif exp_level == "Mid": exp_years = round(random.uniform(3, 5), 1)
        elif exp_level == "Senior": exp_years = round(random.uniform(6, 10), 1)
        else: exp_years = round(random.uniform(11, 25), 1)
        
        # Skills
        sector_skills = SKILL_DB[sector]
        num_skills = random.randint(2, min(5, len(sector_skills)))
        skills = random.sample(sector_skills, num_skills)
        
        # Education
        education = random.choice(DEGREES)
        if sector == "IT" and education not in ["B.Tech", "M.Tech", "B.Sc", "M.Sc"]:
            education = random.choice(["B.Tech", "M.Tech", "B.Sc", "M.Sc"])
            
        # Quality Score (Synthetic truth for training)
        quality_score = round(random.uniform(0.3, 0.99), 2)
        
        resume_id = generate_resume_id(sector, city, i)
        
        record = {
            "resume_id": resume_id,
            "city": city,
            "sector": sector,
            "experience": exp_years,
            "education": education,
            "skills": skills,
            "quality_score": quality_score
        }
        data.append(record)
        
    df = pd.DataFrame(data)
    
    # Save to CSV
    os.makedirs("data_gen/output", exist_ok=True)
    df.to_csv("data_gen/output/india_resume_bench.csv", index=False)
    
    # Save to JSON
    with open("data_gen/output/india_resume_bench.json", "w") as f:
        json.dump(data, f, indent=4)
        
    print(f"Generated {num_samples} resumes in data_gen/output/")

if __name__ == "__main__":
    generate_dataset(5247) # Exact number from the paper
