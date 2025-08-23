import React, { useState } from 'react';

const SimulationControls = () => {
    const [isRunning, setIsRunning] = useState(false);

    const handleStart = () => {
        setIsRunning(true);
        // Logic to start the simulation
    };

    const handleStop = () => {
        setIsRunning(false);
        // Logic to stop the simulation
    };

    return (
        <div className="simulation-controls">
            <h2>Simulation Controls</h2>
            <button onClick={handleStart} disabled={isRunning}>
                Start Simulation
            </button>
            <button onClick={handleStop} disabled={!isRunning}>
                Stop Simulation
            </button>
        </div>
    );
};

export default SimulationControls;