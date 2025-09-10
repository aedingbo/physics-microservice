"""Defines the FastAPI application for the Physics Microservice.

This service provides an API endpoint to perform a basic CAE calculation
(safety factor) based on provided stress and material properties.
"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Physics Microservice",
    description="A service for performing simple physics-based calculations.",
    version="1.0.0",
)


# Pydantic models provide data validation and serialization.
class PhysicsInput(BaseModel):
    """Defines the expected input data structure for a calculation request."""
    stress_mpa: float
    yield_strength_mpa: float


class PhysicsOutput(BaseModel):
    """Defines the structure of the data returned by the endpoint."""
    input_stress_mpa: float
    safety_factor: float


@app.post("/calculate/safety-factor", response_model=PhysicsOutput)
async def calculate_safety_factor(input_data: PhysicsInput):
    """
    Calculates the safety factor from stress and material yield strength.

    Args:
        input_data: A `PhysicsInput` object containing stress and yield
                    strength values in MPa.

    Returns:
        A `PhysicsOutput` object containing the original input stress and the
        calculated safety factor.
    """
    # Avoid division-by-zero for negligible or zero stress values.
    if input_data.stress_mpa <= 1e-9:
        calculated_safety_factor = float('inf')
    else:
        calculated_safety_factor = (
            input_data.yield_strength_mpa / input_data.stress_mpa
        )

    return PhysicsOutput(
        input_stress_mpa=input_data.stress_mpa,
        safety_factor=calculated_safety_factor
    )


@app.get("/")
def read_root():
    """A simple root endpoint to confirm the API is running."""
    return {"status": "Physics Microservice is running"}

