import torch
import torch.nn as nn
import numpy as np

class ContextualBanditRouter(nn.Module):
    def __init__(self, feature_dim=27, num_actions=3):
        super(ContextualBanditRouter, self).__init__()
        # Actions: 0=Llama, 1=Gemini, 2=GPT-4
        
        self.fc1 = nn.Linear(feature_dim, 64)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(64, 32)
        self.output = nn.Linear(32, num_actions)
        self.softmax = nn.Softmax(dim=-1)
        
    def forward(self, x):
        x = self.relu(self.fc1(x))
        x = self.relu(self.fc2(x))
        return self.softmax(self.output(x))

class MultiLLMRouter:
    def __init__(self):
        self.router_model = ContextualBanditRouter()
        # In a real scenario, we'd load pre-trained weights here
        
    def route(self, feature_vector: np.ndarray) -> str:
        """
        Decides which LLM to query based on resume complexity.
        Returns: "Llama", "Gemini", or "GPT-4"
        """
        tensor_features = torch.FloatTensor(feature_vector).unsqueeze(0)
        with torch.no_grad():
            probabilities = self.router_model(tensor_features)
            
        action_idx = torch.argmax(probabilities, dim=-1).item()
        
        models = {
            0: "Llama",
            1: "Gemini",
            2: "GPT-4"
        }
        return models[action_idx]

router_service = MultiLLMRouter()
