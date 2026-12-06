# NYC Neighborhood Reality Check

## Project Overview

NYC Neighborhood Reality Check is an AI-powered neighborhood intelligence assistant that helps users compare neighborhoods using NYC 311 complaint data.

The application combines statistical analysis with generative AI to provide clear, data-grounded neighborhood reports.

## Team Members

- Shicong Li
- Guyi Jia
- Luyao Wang

## Data Source

The project uses NYC 311 Service Requests data from November 2026.

Source: https://data.cityofnewyork.us/

Five ZIP codes are included:

- 11101: Long Island City
- 10021: Upper East Side
- 11211: Williamsburg
- 10451: South Bronx
- 10301: St. George

Complaints are grouped into four categories:

- Noise
- Sanitation
- Street Conditions
- Other

## Main Features

- Neighborhood selection
- Complaint count and percentage comparison
- Percentage point difference calculation
- AI-generated neighborhood reports
- REST API built with FastAPI
- Model performance evaluation

## Generative AI Model

The application uses Gemini 3.5 Flash Lite.

Instead of asking the model to generate general neighborhood information, we provide structured statistical data through a customized prompt.

The generated report includes:

1. Neighborhood Overview
2. Key Differences
3. Practical Considerations
4. Data Limitations

This approach helps reduce unsupported claims and improves numerical consistency.

## Project Structure

| File | Description |
|---|---|
| data_analysis.ipynb | Data cleaning and analysis |
| erm2-nwe9.csv | Raw NYC 311 data |
| neighborhood_data.csv | Processed neighborhood data |
| neighborhood_comparison.png | Data visualization |
| analytics.py | Statistical comparison functions |
| ai_analysis.py | Gemini integration and prompt engineering |
| main.py | FastAPI application |
| evaluation.py | AI evaluation script |
| evaluation_results.csv | Evaluation results |
| requirements.txt | Python dependencies |
| .env.example | API key configuration example |
| .gitignore | Git ignore rules |

## Installation

Python 3.11 is recommended.

Install the required packages:

```bash
pip install -r requirements.txt
```

Create a local environment configuration file:

```bash
cp .env.example .env
```

Add your own Gemini API key to the `.env` file:

```text
GEMINI_API_KEY=your_api_key_here
```

Never upload your actual API key to GitHub.

## Running the API

Start the FastAPI server:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

Open the interactive API documentation:

http://localhost:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Check API status |
| GET | /neighborhoods | List available neighborhoods |
| POST | /compare | Compare neighborhood statistics |
| POST | /analyze | Generate an AI analysis report |

Example request for `/compare` or `/analyze`:

```json
{
    "zip1": "11101",
    "zip2": "10021"
}
```

## Model Evaluation

Five neighborhood comparison cases were used to evaluate the AI model.

| Metric | Result |
|---|---|
| Total test cases | 5 |
| Successful generations | 5 |
| Generation success rate | 100% |
| Average response time | 1.98 seconds |

All five reports included the four required sections.

Manual review identified a minor issue involving ambiguous language when comparing complaint counts and percentages.

To reproduce the evaluation:

```bash
python evaluation.py
```

The results are saved to `evaluation_results.csv`.

## Data Limitations

- Complaint counts do not represent crime rates.
- Population size and reporting behavior may differ.
- The dataset covers only one month.
- Selected ZIP codes do not represent entire boroughs.
- Complaint categories use custom classification rules.
- AI-generated reports may contain ambiguous interpretations.

## Project Value

The project combines real-world data, statistical analysis, prompt engineering, and generative AI in one application.

Users can receive understandable neighborhood comparisons without manually analyzing large complaint datasets.

## Course

Applied Generative AI

Columbia University

Fall 2026

## Interactive Dashboard

The project includes an interactive Streamlit dashboard that allows users to compare five NYC neighborhoods using NYC 311 complaint data.

Users can:

- Select two neighborhoods for comparison.
- View total complaint counts.
- Compare complaint category percentages.
- Explore detailed complaint data.
- Generate AI-powered neighborhood analysis.

## Run with Docker

### Prerequisites

- Docker Desktop
- A valid Gemini API key

### Setup

Clone the repository:

```bash
git clone https://github.com/gj2406-oracle/nyc-neighborhood-ai.git
cd nyc-neighborhood-ai
```

Create an environment file:

```bash
cp .env.example .env
```

Add your Gemini API key to the `.env` file.

Build and start the application:

```bash
docker compose up --build -d
```

### Access the Application

- Streamlit Dashboard: http://localhost:8501
- FastAPI Documentation: http://localhost:8000/docs

### Stop the Application

```bash
docker compose down
```

## System Architecture

The application consists of four main components:

1. Data processing using Pandas.
2. Backend API using FastAPI.
3. AI-generated analysis using Gemini.
4. Interactive frontend using Streamlit and Plotly.

Docker Compose manages the frontend and backend services, allowing the entire application to run in a consistent environment.

## Docker Testing

The frontend and backend were successfully launched using Docker Compose. The dashboard displayed complaint statistics and charts, and the Gemini API successfully generated structured neighborhood analysis inside the Docker environment.
