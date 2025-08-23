import React from 'react';
import { BrowserRouter as Router, Route, Switch, Link } from 'react-router-dom';
import Dashboard from './components/Dashboard';
import SimulationControls from './components/SimulationControls';
import ThreatFeed from './components/ThreatFeed';
import './styles/dashboard.css';

const App = () => {
    return (
        <Router>
            <div>
                {/* Sidebar */}
                <div className="soc-sidebar">
                    <h2>SOC Analyst</h2>
                    <nav>
                        <Link to="/">Dashboard</Link>
                        <Link to="/simulation">Simulation Controls</Link>
                        <Link to="/threat-feed">Threat Feed</Link>
                    </nav>
                    <div style={{margin: 'auto 0 16px 0', fontSize: '0.8rem', textAlign: 'center', color: '#b0b3c6'}}>
                        &copy; {new Date().getFullYear()} Orange Hackathon
                    </div>
                </div>
                {/* Main Content */}
                <div className="soc-main">
                    <div className="soc-header">AI SOC Simulation</div>
                    <div className="soc-content">
                        <Switch>
                            <Route path="/" exact component={Dashboard} />
                            <Route path="/simulation" component={SimulationControls} />
                            <Route path="/threat-feed" component={ThreatFeed} />
                        </Switch>
                    </div>
                </div>
            </div>
        </Router>
    );
};

export default App;