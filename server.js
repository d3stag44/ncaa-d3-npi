const express = require('express');
const path = require('path');
const fs = require('fs');
const cors = require('cors');

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(cors());
app.use(express.json());

// Serve static files from public directory
app.use(express.static(path.join(__dirname, 'public')));

// API endpoint to get current rankings
app.get('/api/rankings', (req, res) => {
    const dataPath = path.join(__dirname, 'data', 'npi_rankings.json');
    
    fs.readFile(dataPath, 'utf8', (err, data) => {
        if (err) {
            console.error('Error reading rankings data:', err);
            return res.status(500).json({ 
                error: 'Failed to load rankings data',
                message: 'The rankings data file could not be read. Please try again later.'
            });
        }
        
        try {
            const rankings = JSON.parse(data);
            res.json(rankings);
        } catch (parseErr) {
            console.error('Error parsing rankings data:', parseErr);
            return res.status(500).json({ 
                error: 'Invalid data format',
                message: 'The rankings data is corrupted. Please contact support.'
            });
        }
    });
});

// API endpoint to get team details
app.get('/api/team/:teamName', (req, res) => {
    const teamName = req.params.teamName;
    const dataPath = path.join(__dirname, 'data', 'npi_rankings.json');
    
    fs.readFile(dataPath, 'utf8', (err, data) => {
        if (err) {
            return res.status(500).json({ error: 'Failed to load data' });
        }
        
        try {
            const rankings = JSON.parse(data);
            const team = rankings.rankings.find(t => 
                t.team.toLowerCase() === teamName.toLowerCase()
            );
            
            if (team) {
                res.json(team);
            } else {
                res.status(404).json({ 
                    error: 'Team not found',
                    message: `No team found with name: ${teamName}`
                });
            }
        } catch (parseErr) {
            res.status(500).json({ error: 'Invalid data format' });
        }
    });
});

// API endpoint to get conference standings
app.get('/api/conference/:conferenceName', (req, res) => {
    const conferenceName = req.params.conferenceName;
    const dataPath = path.join(__dirname, 'data', 'npi_rankings.json');
    
    fs.readFile(dataPath, 'utf8', (err, data) => {
        if (err) {
            return res.status(500).json({ error: 'Failed to load data' });
        }
        
        try {
            const rankings = JSON.parse(data);
            const conferenceTeams = rankings.rankings.filter(t => 
                t.conference.toLowerCase() === conferenceName.toLowerCase()
            );
            
            if (conferenceTeams.length > 0) {
                res.json({
                    conference: conferenceName,
                    teams: conferenceTeams,
                    count: conferenceTeams.length
                });
            } else {
                res.status(404).json({ 
                    error: 'Conference not found',
                    message: `No teams found in conference: ${conferenceName}`
                });
            }
        } catch (parseErr) {
            res.status(500).json({ error: 'Invalid data format' });
        }
    });
});

// Health check endpoint
app.get('/api/health', (req, res) => {
    const dataPath = path.join(__dirname, 'data', 'npi_rankings.json');
    
    fs.access(dataPath, fs.constants.R_OK, (err) => {
        if (err) {
            return res.status(503).json({ 
                status: 'unhealthy',
                message: 'Rankings data file is not accessible'
            });
        }
        
        fs.stat(dataPath, (err, stats) => {
            if (err) {
                return res.status(503).json({ 
                    status: 'unhealthy',
                    message: 'Cannot read rankings data file stats'
                });
            }
            
            res.json({
                status: 'healthy',
                lastModified: stats.mtime,
                fileSize: stats.size
            });
        });
    });
});

// Catch-all route - serve index.html for any other routes
app.get('*', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

// Error handling middleware
app.use((err, req, res, next) => {
    console.error('Server error:', err);
    res.status(500).json({ 
        error: 'Internal server error',
        message: 'An unexpected error occurred. Please try again later.'
    });
});

// Start server
app.listen(PORT, () => {
    console.log(`🏀 NCAA D3 NPI Rankings Server`);
    console.log(`📊 Server running on http://localhost:${PORT}`);
    console.log(`🔄 Data updates daily at 7:00 AM PST`);
    console.log(`\n📡 API Endpoints:`);
    console.log(`   GET /api/rankings - Get all rankings`);
    console.log(`   GET /api/team/:teamName - Get specific team`);
    console.log(`   GET /api/conference/:conferenceName - Get conference standings`);
    console.log(`   GET /api/health - Health check\n`);
});

// Graceful shutdown
process.on('SIGTERM', () => {
    console.log('SIGTERM signal received: closing HTTP server');
    server.close(() => {
        console.log('HTTP server closed');
    });
});
