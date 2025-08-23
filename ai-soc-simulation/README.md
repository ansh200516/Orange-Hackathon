# AI SOC Simulation Project

## Overview
The AI SOC Simulation project is designed to simulate a Security Operations Center (SOC) environment using AI-driven methodologies. The project consists of a Python backend powered by FastAPI and a React frontend, providing a comprehensive interface for monitoring and managing cybersecurity threats.

## Project Structure
The project is organized into the following main directories:

- **backend**: Contains the FastAPI application and all related components.
  - **src**: Source code for the backend application.
    - **app.py**: Entry point for the FastAPI application.
    - **api**: Contains the API routes for handling requests.
    - **models**: Data models for the simulation.
    - **pipeline**: Logic for data processing and normalization.
    - **utils**: Utility functions for various tasks.
  - **requirements.txt**: Lists the dependencies required for the backend.
  - **README.md**: Documentation for the backend setup and usage.

- **frontend**: Contains the React application for the user interface.
  - **src**: Source code for the frontend application.
    - **components**: React components for different parts of the UI.
    - **App.jsx**: Main application component.
    - **index.js**: Entry point for the React application.
    - **styles**: CSS styles for the frontend.
  - **public**: Public assets for the React application.
    - **index.html**: Main HTML file for the React app.
  - **package.json**: Configuration file for npm dependencies and scripts.
  - **README.md**: Documentation for the frontend setup and usage.

- **data**: Contains data files used for the simulation.
  - **threat_intelligence.csv**: CSV file with threat intelligence data.

## Setup Instructions

### Backend
1. Navigate to the `backend` directory.
2. Install the required dependencies using:
   ```
   pip install -r requirements.txt
   ```
3. Run the FastAPI application:
   ```
   uvicorn src.app:app --reload
   ```

### Frontend
1. Navigate to the `frontend` directory.
2. Install the required dependencies using:
   ```
   npm install
   ```
3. Start the React application:
   ```
   npm start
   ```

## Usage
- Access the backend API at `http://localhost:8000`.
- Access the frontend application at `http://localhost:3000`.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.