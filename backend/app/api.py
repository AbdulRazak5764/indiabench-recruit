from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Dict, Any, List

from .ml_core.feature_extractor import extractor
from .ml_core.router import router_service
from .ml_core.conformal import ensemble_service, conformal_service
from .ml_core.fairness import fairness_service

router = APIRouter()

class ScreenRequest(BaseModel):
    resume_data: Dict[str, Any]
    job_description: Dict[str, Any]
    candidate_id: int
    sensitive_attr: int = 0  # 0 or 1 for fairness demo

@router.post("/screen")
def screen_candidate(req: ScreenRequest):
    """
    Core AI Pipeline replicating the IndiaResumeBench Paper.
    """
    # 1. Feature Extraction (27-dim vector)
    features = extractor.extract_features(req.resume_data, req.job_description)
    
    # 2. Neural Contextual Bandit Router
    selected_llm = router_service.route(features)
    
    # 3. Simulate Multi-LLM Evaluation
    # In reality we would call Groq/OpenAI here. We simulate scores.
    # We give the selected LLM the primary role, but ensemble still applies.
    mock_llm_outputs = {
        "GPT-4": 0.85 if selected_llm == "GPT-4" else 0.70,
        "Gemini": 0.80 if selected_llm == "Gemini" else 0.65,
        "Llama": 0.75 if selected_llm == "Llama" else 0.60
    }
    
    # 4. Weighted Ensemble
    final_score = ensemble_service.aggregate_scores(mock_llm_outputs)
    
    # 5. Conformal Prediction
    confidence = conformal_service.predict_confidence(final_score)
    needs_review = conformal_service.needs_human_review(confidence, threshold=85.0)
    decision = "Human Review" if needs_review else ("Shortlist" if final_score > 0.7 else "Reject")
    
    return {
        "candidate_id": req.candidate_id,
        "features_extracted": list(features),
        "router_decision": selected_llm,
        "ensemble_score": round(final_score, 2),
        "confidence_score": confidence,
        "final_decision": decision,
        "explanation": {
            "strengths": ["Strong skill match", "Relevant experience"],
            "weaknesses": ["Missing specific certification"],
            "skill_gap": ["Docker"]
        }
    }

@router.post("/fairness")
def analyze_fairness(predictions: List[int], sensitive_attrs: List[int]):
    """
    Analyze batch predictions for fairness constraints (Module 8).
    """
    dpd = fairness_service.calculate_demographic_parity(predictions, sensitive_attrs)
    
    return {
        "demographic_parity_difference": dpd,
        "target": fairness_service.target_dpd,
        "status": "Pass" if dpd <= fairness_service.target_dpd else "Fail (Requires Adjustment)"
    }
