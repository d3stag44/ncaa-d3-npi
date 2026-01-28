# NCAA Division 3 NPI Rankings Website

A comprehensive website that publishes NCAA Division III Net Power Index (NPI) metrics for all teams, automatically updated daily at 7:00 AM PST.

## Features

- 📊 **Real-time NPI Rankings** - Comprehensive power index calculations
- 🔄 **Daily Updates** - Automated data refresh every morning at 7 AM PST
- 🔍 **Search & Filter** - Find teams by name or conference
- 📈 **Trend Analysis** - Track team performance over time
- 📱 **Responsive Design** - Works seamlessly on all devices
- ⚡ **Fast Performance** - Optimized for quick loading

## What is NPI?

The Net Power Index (NPI) is a comprehensive rating system that evaluates NCAA Division III teams based on:

- **Win-Loss Record** (40%) - Overall performance weighted by game importance
- **Strength of Schedule** (25%) - Quality of opponents faced
- **Margin of Victory** (20%) - Point differential in wins and losses
- **Recent Performance** (15%) - Weighted emphasis on most recent games

## Project Structure

```
ncaa-d3-npi/
├── public/
│   ├── ncaa-d3-npi-site.jsx    # React frontend component
│   └── index.html               # HTML entry point
├── scripts/
│   ├── npi_calculator.py        # NPI calculation engine
│   ├── daily_update.sh          # Automation script
│   └── backup.sh                # Backup script
├── data/
│   ├── npi_rankings.json        # Current rankings data
│   └── backups/                 # Historical backups
├── logs/                        # Update logs
├── requirements.txt             # Python dependencies
├── package.json                 # Node.js dependencies
└── SETUP_GUIDE.md              # Detailed setup instructions
```

## Quick Start

### Prerequisites

- Python 3.8+
- Node.js 16+
- Linux/Unix server or macOS

### Installation

1. **Clone or download the project files**

2. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

3. **Install Node.js dependencies:**
```bash
npm install
```

4. **Configure data source:**
   - Edit `scripts/npi_calculator.py`
   - Update the `fetch_game_data()` method with your data source
   - Options: NCAA API, web scraping, CSV import

5. **Test the calculator:**
```bash
python3 scripts/npi_calculator.py
```

6. **Set up automation:**
```bash
# Make scripts executable
chmod +x scripts/daily_update.sh

# Add to crontab (7 AM PST daily)
crontab -e
# Add: 0 7 * * * TZ='America/Los_Angeles' /path/to/scripts/daily_update.sh
```

7. **Start the web server:**
```bash
npm start
```

8. **Access the website:**
   - Open browser to `http://localhost:3000`

## Data Sources

You'll need to configure a data source for game results. Options include:

1. **Web Scraping**
   - d3hoops.com
   - NCAA.com official statistics
   - Conference websites

2. **Manual CSV Import**
   - Maintain a CSV file with game results
   - Update regularly

3. **API Integration**
   - NCAA Statistics API (if available)
   - Sports data providers

See `SETUP_GUIDE.md` for detailed instructions on each method.

## Configuration

### Update Schedule

Default: 7:00 AM PST daily

To change the schedule, modify the cron job:
```bash
crontab -e

# Change to your preferred time (example: 6 AM)
0 6 * * * TZ='America/Los_Angeles' /path/to/scripts/daily_update.sh
```

### NPI Formula Weights

To adjust the NPI calculation weights, edit `npi_calculator.py`:

```python
def calculate_npi(self, team, team_stats, all_teams):
    npi = (
        win_pct * 0.40 +      # Win percentage weight
        sos * 0.25 +          # Strength of schedule weight
        margin_score * 0.20 + # Margin of victory weight
        recent_score * 0.15   # Recent performance weight
    )
```

## Deployment

### Production Deployment Options

1. **Traditional Server**
   - Deploy to VPS (DigitalOcean, Linode, AWS EC2)
   - Use Nginx or Apache as reverse proxy
   - Set up SSL with Let's Encrypt

2. **Static Hosting + API**
   - Frontend: Netlify, Vercel, GitHub Pages
   - Backend: AWS Lambda, Google Cloud Functions
   - Data: S3 bucket or Firebase

3. **Container Deployment**
   - Docker container
   - Deploy to Kubernetes or Docker Swarm
   - Use container orchestration

See `SETUP_GUIDE.md` for detailed deployment instructions.

## Monitoring

### Logs

View update logs:
```bash
tail -f logs/update_*.log
```

### Alerts

Configure email alerts in `scripts/daily_update.sh`:
```bash
# Set your email
ADMIN_EMAIL="admin@yourdomain.com"
```

### Uptime Monitoring

Use external services:
- UptimeRobot
- Pingdom
- StatusCake

## Customization

### Design

The frontend uses Tailwind CSS. Customize colors in `ncaa-d3-npi-site.jsx`:

```javascript
// Change color scheme
const primaryColor = "amber"; // Change to your preferred color
```

### Add Features

Common additions:
- Historical trend charts
- Conference standings
- Team comparison tool
- Playoff predictions
- Mobile app

## Troubleshooting

### Cron Job Not Running
```bash
# Check cron service
sudo systemctl status cron

# View cron logs
grep CRON /var/log/syslog
```

### Python Script Errors
```bash
# Test manually
python3 scripts/npi_calculator.py

# Check dependencies
pip list
```

### Data Not Updating
```bash
# Check last update
cat data/npi_rankings.json | grep last_updated

# Run update manually
./scripts/daily_update.sh
```

See `SETUP_GUIDE.md` for comprehensive troubleshooting.

## API Endpoints

If using the Node.js server:

- `GET /api/rankings` - Get current rankings
- `GET /data/npi_rankings.json` - Raw JSON data

## Contributing

To add features or improvements:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

MIT License - feel free to use for your own projects

## Support

For issues or questions:
- Check `SETUP_GUIDE.md` for detailed documentation
- Review logs in `logs/` directory
- Test components individually

## Roadmap

Future enhancements:
- [ ] Historical performance tracking
- [ ] Interactive charts and visualizations
- [ ] Team comparison tool
- [ ] Playoff probability calculator
- [ ] Mobile app
- [ ] Email/SMS alerts for rank changes
- [ ] Integration with betting odds
- [ ] Advanced analytics dashboard

## Credits

Built with:
- React for frontend
- Python for calculations
- Tailwind CSS for styling
- Lucide React for icons

## Version History

- **1.0.0** - Initial release
  - Core NPI calculation engine
  - Daily automated updates
  - Responsive web interface
  - Search and filtering

---

Made with ❤️ for NCAA Division III basketball fans
