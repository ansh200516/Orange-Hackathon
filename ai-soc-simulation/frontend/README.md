# AI SOC Simulation Frontend

This project is a React-based frontend for the AI SOC Simulation application. It provides a user interface for interacting with the backend services and visualizing simulation data.

## Project Structure

- **src/**: Contains the source code for the React application.
  - **components/**: Contains reusable React components.
    - **Dashboard.jsx**: Displays key metrics and KPIs for the simulation.
    - **SimulationControls.jsx**: Allows users to start and control the simulation scenarios.
    - **ThreatFeed.jsx**: Displays real-time alerts and threat intelligence data.
  - **App.jsx**: The main application component that renders the overall UI and includes routing for different views.
  - **index.js**: The entry point for the React application, rendering the App component into the DOM.
  - **styles/**: Contains the main styles for the frontend application.
    - **main.css**: Styles for layout and components.
- **public/**: Contains static files.
  - **index.html**: The main HTML file for the React application.

## Setup Instructions

1. **Clone the repository**:
   ```
   git clone <repository-url>
   cd ai-soc-simulation/frontend
   ```

2. **Install dependencies**:
   ```
   npm install
   ```

3. **Run the application**:
   ```
   npm start
   ```

The application will be available at `http://localhost:3000`.

## Usage

Once the application is running, you can navigate through the different components to control simulations, view dashboards, and monitor threat feeds. Ensure that the backend service is also running to fetch and display data correctly.