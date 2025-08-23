import React from 'react';

const Dashboard = () => {
    return (
        <div className="dashboard">
            <h1>AI SOC Simulation Dashboard</h1>
            <div className="metrics">
                <h2>Key Metrics</h2>
                {/* Placeholder for key metrics */}
                <div className="metric-item">
                    <h3>Total Incidents</h3>
                    <p>0</p>
                </div>
                <div className="metric-item">
                    <h3>Active Simulations</h3>
                    <p>0</p>
                </div>
                <div className="metric-item">
                    <h3>Threat Alerts</h3>
                    <p>0</p>
                </div>
            </div>
        </div>
    );
};

export default Dashboard;