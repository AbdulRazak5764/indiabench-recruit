import numpy as np

class FeatureExtractor:
    def __init__(self):
        self.feature_dim = 27
        
    def extract_features(self, resume_data: dict, job_description: dict) -> np.ndarray:
        """
        Extract a 27-dimensional feature vector comparing the Resume to the Job Description
        (Module 2 from the IndiaResumeBench paper).
        """
        # In a real implementation, this would use NLP techniques (Spacy/Transformers)
        # to calculate cosine similarities between skills, experience match, etc.
        # We will mock the 27 features based on the paper's description for the simulation.
        
        # 1. Skill Match (Intersection over Union of skills)
        resume_skills = set([s.lower() for s in resume_data.get("skills", [])])
        job_skills = set([s.lower() for s in job_description.get("required_skills", [])])
        
        if len(job_skills) > 0:
            skill_match = len(resume_skills.intersection(job_skills)) / len(job_skills)
        else:
            skill_match = 0.5
            
        # 2. Experience Match
        req_exp = job_description.get("experience_required", 0)
        res_exp = resume_data.get("experience", 0)
        exp_match = min(1.0, res_exp / max(req_exp, 1.0)) if req_exp > 0 else 1.0
        
        # ... Other 25 features would be computed here ...
        # e.g., degree_match, certification_match, project_relevance, cgpa_score, keyword_density
        
        features = np.zeros(self.feature_dim)
        features[0] = skill_match
        features[1] = exp_match
        
        # Mocking the rest with random noise between 0 and 1 for the simulation
        features[2:] = np.random.uniform(0.1, 0.9, size=25)
        
        return features

extractor = FeatureExtractor()
