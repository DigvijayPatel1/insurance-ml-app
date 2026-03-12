from pydantic import BaseModel, Field
from typing import Dict

class PredictionResponse(BaseModel):
    predict_category: str = Field(
        ..., 
        description="Predicted category of insurance premium",
        example="High"
    )

    confidence: float = Field(
        ...,
        description="Confidence score of the prediction",
        example=0.85
    )

    class_probabilities: Dict[str, float] = Field(
        ...,
        description="Probabilities for each insurance premium category",
        example={"Low": 0.1, "Medium": 0.05, "High": 0.85}
    )