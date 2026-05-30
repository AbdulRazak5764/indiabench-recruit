import numpy as np
from typing import Dict, Any

class WeightedEnsemble:
    def __init__(self):
        # Weightage from paper: GPT (0.6), Gemini (0.2), Llama (0.2)
        self.weights = {
            "GPT-4": 0.6,
            "Gemini": 0.2,
            "Llama": 0.2
        }
        
    def aggregate_scores(self, llm_outputs: Dict[str, float]) -> float:
        """
        Aggregates scores from multiple LLMs using the paper's weighted ensemble.
        If all LLMs are not called (e.g., due to router), we normalize the weights.
        """
        total_score = 0.0
        total_weight = 0.0
        
        for model, score in llm_outputs.items():
            if model in self.weights:
                total_score += score * self.weights[model]
                total_weight += self.weights[model]
                
        if total_weight == 0:
            return 0.0
            
        # Normalize if some LLMs were skipped
        final_score = total_score / total_weight
        return final_score

ensemble_service = WeightedEnsemble()

class ConformalPredictor:
    def __init__(self):
        # Pre-calibrated thresholds based on dataset
        self.calibration_scores = []
        
    def predict_confidence(self, ensemble_score: float) -> float:
        """
        Implements Conformal Prediction: s(x,y) = 1 - p^(y|x).
        For this mock implementation, we compute confidence based on how decisive the score is.
        Scores close to 0.5 have low confidence. Scores close to 0 or 1 have high confidence.
        """
        # Distance from the decision boundary (0.5)
        distance = abs(ensemble_score - 0.5)
        
        # Map distance [0, 0.5] to confidence [0, 100]
        confidence = (distance / 0.5) * 100.0
        
        # Add slight non-linearity to simulate conformal prediction behavior
        confidence = min(99.9, max(1.0, confidence ** 1.1))
        
        return round(confidence, 2)
        
    def needs_human_review(self, confidence: float, threshold: float = 90.0) -> bool:
        """
        Returns True if the confidence is below the threshold, routing to Human Review Queue.
        """
        return confidence < threshold

conformal_service = ConformalPredictor()
