# NCAA D3 NPI Website - Daily Update Automation Guide

## Overview
This guide explains how to set up automated daily updates at 7:00 AM PST for your NCAA Division III NPI rankings website.

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Daily Update Flow                     │
└─────────────────────────────────────────────────────────┘

1. Cron Job Triggers (7:00 AM PST)
   ↓
2. Python Script Fetches Data
   ↓
3. Calculate NPI Metrics
   ↓
4. Generate JSON Output
   ↓
5. Deploy to Website
   ↓
6. Website Auto-Refreshes
```

## Prerequisites

- Linux/Unix server (Ubuntu, Debian, CentOS, etc.) or macOS
- Python 3.8+
- Node.js 16+ (for React frontend)
- Web server (Apache, Nginx, or Node.js server)
- Root or sudo access for cron jobs

## Setup Instructions

### 1. Install Required Packages

```bash
# Python dependencies
pip install requests beautifulsoup4 pandas schedule

# Or use requirements.txt
pip install -r requirements.txt
```

### 2. Configure the Python Script

Edit `npi_calculator.py` and update the data source:

```python
def fetch_game_data(self, season_year: int = None):
    # Option 1: Web scraping
    # Implement scraping from d3hoops.com or NCAA.com
    
    # Option 2: CSV Import
    # Load from a CSV file you maintain
    
    # Option 3: API Integration
    # Connect to NCAA stats API if available
```

### 3. Set Up Directory Structure

```bash
# Create project directory
mkdir -p /var/www/ncaa-d3-npi
cd /var/www/ncaa-d3-npi

# Create subdirectories
mkdir -p data logs scripts public

# Place files
cp npi_calculator.py scripts/
cp ncaa-d3-npi-site.jsx public/
```

### 4. Create Automation Script

Create `/var/www/ncaa-d3-npi/scripts/daily_update.sh`:

```bash
#!/bin/bash

# NCAA D3 NPI Daily Update Script
# Runs at 7:00 AM PST daily

# Configuration
PROJECT_DIR="/var/www/ncaa-d3-npi"
LOG_DIR="$PROJECT_DIR/logs"
DATA_DIR="$PROJECT_DIR/data"
PYTHON_SCRIPT="$PROJECT_DIR/scripts/npi_calculator.py"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

# Create log file
LOG_FILE="$LOG_DIR/update_${TIMESTAMP}.log"

echo "========================================" | tee -a "$LOG_FILE"
echo "NCAA D3 NPI Daily Update" | tee -a "$LOG_FILE"
echo "Started: $(date)" | tee -a "$LOG_FILE"
echo "========================================" | tee -a "$LOG_FILE"

# Run Python script to calculate rankings
echo "Calculating NPI rankings..." | tee -a "$LOG_FILE"
cd "$PROJECT_DIR"
python3 "$PYTHON_SCRIPT" >> "$LOG_FILE" 2>&1

if [ $? -eq 0 ]; then
    echo "✓ Rankings calculated successfully" | tee -a "$LOG_FILE"
    
    # Move JSON to public data directory
    mv npi_rankings.json "$DATA_DIR/npi_rankings.json"
    
    # Optional: Create backup
    cp "$DATA_DIR/npi_rankings.json" "$DATA_DIR/backups/npi_rankings_${TIMESTAMP}.json"
    
    # Optional: Trigger website rebuild/refresh
    # If using static site generator:
    # npm run build
    
    # If using server with API:
    # curl -X POST http://localhost:3000/api/refresh
    
    echo "✓ Data published successfully" | tee -a "$LOG_FILE"
else
    echo "✗ Error calculating rankings" | tee -a "$LOG_FILE"
    # Send alert email
    echo "NPI calculation failed. Check logs at $LOG_FILE" | mail -s "NPI Update Failed" admin@yourdomain.com
fi

# Cleanup old logs (keep last 30 days)
find "$LOG_DIR" -name "update_*.log" -mtime +30 -delete

echo "========================================" | tee -a "$LOG_FILE"
echo "Completed: $(date)" | tee -a "$LOG_FILE"
echo "========================================" | tee -a "$LOG_FILE"
```

Make it executable:
```bash
chmod +x /var/www/ncaa-d3-npi/scripts/daily_update.sh
```

### 5. Set Up Cron Job for 7:00 AM PST

```bash
# Open crontab editor
crontab -e

# Add this line for 7:00 AM PST (Pacific Time)
# Note: Adjust for your server's timezone
0 7 * * * TZ='America/Los_Angeles' /var/www/ncaa-d3-npi/scripts/daily_update.sh

# Alternative: If your server is in UTC, calculate the offset
# PST is UTC-8, so 7 AM PST = 3 PM UTC (15:00)
# PDT is UTC-7, so 7 AM PDT = 2 PM UTC (14:00)

# For year-round 7 AM Pacific (handles DST automatically):
0 7 * * * TZ='America/Los_Angeles' /var/www/ncaa-d3-npi/scripts/daily_update.sh

# Verify cron job is scheduled
crontab -l
```

### 6. Frontend Integration

Update your React component to fetch from the JSON file:

```javascript
// In ncaa-d3-npi-site.jsx
useEffect(() => {
  const loadData = async () => {
    setLoading(true);
    try {
      const response = await fetch('/data/npi_rankings.json');
      const data = await response.json();
      setTeams(data.rankings);
      setFilteredTeams(data.rankings);
      setLastUpdated(new Date(data.last_updated));
    } catch (error) {
      console.error('Failed to load rankings:', error);
    } finally {
      setLoading(false);
    }
  };

  loadData();
}, []);
```

### 7. Web Server Configuration

#### Option A: Nginx Configuration

```nginx
server {
    listen 80;
    server_name ncaa-d3-npi.yourdomain.com;
    
    root /var/www/ncaa-d3-npi/public;
    index index.html;
    
    # Serve static files
    location / {
        try_files $uri $uri/ /index.html;
    }
    
    # API endpoint for JSON data
    location /data/ {
        alias /var/www/ncaa-d3-npi/data/;
        add_header Cache-Control "public, max-age=3600";
    }
    
    # Enable gzip compression
    gzip on;
    gzip_types application/json text/css text/javascript;
}
```

#### Option B: Simple Node.js Server

Create `server.js`:

```javascript
const express = require('express');
const path = require('path');
const fs = require('fs');

const app = express();
const PORT = 3000;

// Serve static files
app.use(express.static('public'));

// API endpoint for rankings
app.get('/api/rankings', (req, res) => {
    const dataPath = path.join(__dirname, 'data', 'npi_rankings.json');
    fs.readFile(dataPath, 'utf8', (err, data) => {
        if (err) {
            return res.status(500).json({ error: 'Failed to load rankings' });
        }
        res.json(JSON.parse(data));
    });
});

app.listen(PORT, () => {
    console.log(`Server running on http://localhost:${PORT}`);
});
```

Run with PM2 for production:
```bash
npm install -g pm2
pm2 start server.js --name ncaa-npi
pm2 startup
pm2 save
```

## Testing

### Test the Python Script
```bash
python3 /var/www/ncaa-d3-npi/scripts/npi_calculator.py
```

### Test the Update Script
```bash
/var/www/ncaa-d3-npi/scripts/daily_update.sh
```

### Test Cron Job Timing
```bash
# Run cron job manually
sudo run-parts --test /etc/cron.daily

# Check cron logs
grep CRON /var/log/syslog
```

## Monitoring

### 1. Set Up Email Alerts

Install mail utilities:
```bash
sudo apt-get install mailutils
```

Configure in `daily_update.sh`:
```bash
if [ $? -ne 0 ]; then
    echo "Update failed" | mail -s "NPI Update Alert" admin@yourdomain.com
fi
```

### 2. Log Monitoring

```bash
# View recent logs
tail -f /var/www/ncaa-d3-npi/logs/update_*.log

# Check for errors
grep ERROR /var/www/ncaa-d3-npi/logs/*.log
```

### 3. Uptime Monitoring

Use services like:
- UptimeRobot
- Pingdom
- StatusCake

Set up checks for:
- Website availability
- JSON data freshness
- API response time

## Backup Strategy

### Automated Backups

Create backup script `/var/www/ncaa-d3-npi/scripts/backup.sh`:

```bash
#!/bin/bash

BACKUP_DIR="/var/www/ncaa-d3-npi/backups"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

# Backup data
tar -czf "$BACKUP_DIR/backup_${TIMESTAMP}.tar.gz" \
    /var/www/ncaa-d3-npi/data \
    /var/www/ncaa-d3-npi/scripts

# Keep only last 30 days of backups
find "$BACKUP_DIR" -name "backup_*.tar.gz" -mtime +30 -delete
```

Add to crontab:
```bash
0 1 * * * /var/www/ncaa-d3-npi/scripts/backup.sh
```

## Troubleshooting

### Cron Job Not Running

1. Check cron service:
```bash
sudo systemctl status cron
```

2. Verify crontab syntax:
```bash
crontab -l
```

3. Check system logs:
```bash
tail -f /var/log/syslog | grep CRON
```

### Python Script Errors

1. Test manually:
```bash
cd /var/www/ncaa-d3-npi
python3 scripts/npi_calculator.py
```

2. Check Python version:
```bash
python3 --version
```

3. Verify dependencies:
```bash
pip list
```

### Timezone Issues

Verify server timezone:
```bash
timedatectl
```

Set timezone if needed:
```bash
sudo timedatectl set-timezone America/Los_Angeles
```

## Security Considerations

1. **File Permissions**
```bash
chmod 750 /var/www/ncaa-d3-npi/scripts/*.sh
chmod 640 /var/www/ncaa-d3-npi/data/*.json
```

2. **User Isolation**
Create dedicated user:
```bash
sudo useradd -r -s /bin/bash ncaa-npi
sudo chown -R ncaa-npi:ncaa-npi /var/www/ncaa-d3-npi
```

3. **HTTPS Setup**
Use Let's Encrypt for free SSL:
```bash
sudo apt-get install certbot python3-certbot-nginx
sudo certbot --nginx -d ncaa-d3-npi.yourdomain.com
```

## Scaling Considerations

### For High Traffic

1. **CDN Integration**
   - CloudFlare
   - AWS CloudFront
   - Netlify

2. **Caching Strategy**
   - Redis for API responses
   - Browser caching headers
   - Service workers for offline access

3. **Database Backend**
   - PostgreSQL for historical data
   - Time-series database for trends

## Additional Features

### Historical Tracking

Store daily snapshots:
```python
def save_historical_data(rankings):
    date_str = datetime.now().strftime('%Y%m%d')
    filepath = f'data/history/rankings_{date_str}.json'
    with open(filepath, 'w') as f:
        json.dump(rankings, f)
```

### Trend Analysis

Calculate week-over-week changes:
```python
def calculate_trends(current, previous):
    trends = {}
    for team in current:
        prev_rank = find_previous_rank(team['team'], previous)
        trends[team['team']] = team['rank'] - prev_rank
    return trends
```

## Support Resources

- Cron documentation: `man crontab`
- Python scheduling: https://schedule.readthedocs.io/
- Nginx docs: https://nginx.org/en/docs/
- PM2 docs: https://pm2.keymetrics.io/

## Summary

You now have:
✓ Python script to calculate NPI rankings
✓ React frontend to display rankings
✓ Automated daily updates at 7 AM PST
✓ Monitoring and logging
✓ Backup strategy
✓ Production-ready deployment

Next steps:
1. Configure your data source in `npi_calculator.py`
2. Deploy to your web server
3. Test the automation
4. Monitor for the first few days
5. Add additional features as needed
