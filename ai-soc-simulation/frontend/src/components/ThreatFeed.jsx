import React, { useEffect, useState } from 'react';

const ThreatFeed = () => {
    const [threats, setThreats] = useState([]);

    useEffect(() => {
        const fetchThreats = async () => {
            try {
                const response = await fetch('/api/threats');
                const data = await response.json();
                setThreats(data);
            } catch (error) {
                console.error('Error fetching threat data:', error);
            }
        };

        fetchThreats();
    }, []);

    return (
        <div className="threat-feed">
            <h2>Threat Feed</h2>
            <ul>
                {threats.map((threat, index) => (
                    <li key={index}>
                        <strong>IOC:</strong> {threat.IOC} | 
                        <strong> Threat Type:</strong> {threat.ThreatType} | 
                        <strong> Severity:</strong> {threat.Severity}
                    </li>
                ))}
            </ul>
        </div>
    );
};

export default ThreatFeed;