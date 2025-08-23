# AI SOC Simulation Backend

## Overview
This project is an AI-driven Security Operations Center (SOC) simulation designed to help organizations understand and respond to cyber threats effectively. The backend is built using FastAPI, providing a robust and scalable API for managing simulations, alerts, and incidents.

## Project Structure
- **src/**: Contains the main application code.
  - **app.py**: Entry point of the FastAPI application.
  - **api/**: Defines the API endpoints.
    - **routes.py**: Handles requests related to alerts, incidents, and metrics.
  - **models/**: Contains data models for the simulation.
    - **simulation.py**: Defines classes for Alert, Incident, Plan, EvidenceBundle, Decision, Response, Feedback, and Report.
  - **pipeline/**: Implements the data pipeline logic.
    - **data_pipeline.py**: Handles scenario loading, event-time replaying, and data normalization.
  - **utils/**: Includes utility functions.
    - **helpers.py**: Assists with various tasks such as data formatting and logging.

## Setup Instructions
1. Clone the repository:
   ```
   git clone <repository-url>
   cd ai-soc-simulation/backend
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Run the application:
   ```
   uvicorn src.app:app --reload
   ```

## Usage Guidelines
- The API is accessible at `http://localhost:8000`.
- Use tools like Postman or curl to interact with the API endpoints defined in `src/api/routes.py`.
- Refer to the documentation in the respective files for detailed information on the data models and pipeline logic.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.