from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from analytics import get_neighborhoods, compare_neighborhoods
from ai_analysis import generate_analysis

# Initialize the FastAPI application
app = FastAPI(
    title="NYC Neighborhood Reality Check",
    description="AI-powered neighborhood intelligence assistant",
    version="1.0.0"
)


# Define the request format
class ComparisonRequest(BaseModel):
    zip1: str
    zip2: str


# Check API status
@app.get("/")
def home():
    return {
        "project": "NYC Neighborhood Reality Check",
        "status": "running"
    }


# Return available neighborhoods
@app.get("/neighborhoods")
def neighborhoods():
    return get_neighborhoods()


# Return statistical comparison
@app.post("/compare")
def compare(request: ComparisonRequest):

    try:
        return compare_neighborhoods(
            request.zip1,
            request.zip2
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


# Generate an AI-powered analysis
@app.post("/analyze")
def analyze(request: ComparisonRequest):

    try:
        return generate_analysis(
            request.zip1,
            request.zip2
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="AI analysis failed. Please try again."
        )
