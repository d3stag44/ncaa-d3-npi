#!/usr/bin/env python3
"""
NCAA Division III NPI Metrics Calculator
Fetches game data, calculates Net Power Index metrics, and generates JSON output
"""

import json
import requests
from datetime import datetime, timedelta
from typing import List, Dict, Tuple
import statistics
from collections import defaultdict

class NCAAD3NPICalculator:
    """Calculate Net Power Index for NCAA Division III teams"""
    
    def __init__(self):
        self.teams = {}
        self.games = []
        self.conferences = {}
        
    def fetch_game_data(self, season_year: int = None) -> List[Dict]:
        """
        Fetch game data from NCAA statistics API or web scraping
        
        NOTE: You'll need to replace this with actual data source.
        Options include:
        - NCAA official statistics API (if available)
        - Web scraping from d3hoops.com, ncaa.com, or conference websites
        - Manual data entry or CSV import
        
        Args:
            season_year: The season year (default: current year)
        
        Returns:
            List of game dictionaries with results
        """
        
        # PLACEHOLDER: Replace with actual data fetching
        # Example structure of what you need:
        """
        games = [
            {
                'date': '2024-11-15',
                'home_team': 'Amherst',
                'away_team': 'Williams',
                'home_score': 78,
                'away_score': 72,
                'home_conference': 'NESCAC',
                'away_conference': 'NESCAC',
                'neutral_site': False
            },
            ...
        ]
        """
        
        # For demonstration, this would fetch from your data source
        print("Fetching game data...")
        
        # Option 1: Scrape from d3hoops.com
        # games = self._scrape_d3hoops()
        
        # Option 2: Use NCAA stats API (if available)
        # games = self._fetch_from_ncaa_api(season_year)
        
        # Option 3: Load from CSV file
        # games = self._load_from_csv('games_data.csv')
        
        # Placeholder return
        return []
    
    def calculate_team_stats(self, games: List[Dict]) -> Dict[str, Dict]:
        """
        Calculate basic statistics for each team
        
        Args:
            games: List of game results
            
        Returns:
            Dictionary of team statistics
        """
        team_stats = defaultdict(lambda: {
            'wins': 0,
            'losses': 0,
            'points_for': [],
            'points_against': [],
            'opponents': [],
            'margins': [],
            'conference': '',
            'game_dates': []
        })
        
        for game in games:
            home_team = game['home_team']
            away_team = game['away_team']
            home_score = game['home_score']
            away_score = game['away_score']
            game_date = datetime.strptime(game['date'], '%Y-%m-%d')
            
            # Update home team stats
            team_stats[home_team]['points_for'].append(home_score)
            team_stats[home_team]['points_against'].append(away_score)
            team_stats[home_team]['opponents'].append(away_team)
            team_stats[home_team]['margins'].append(home_score - away_score)
            team_stats[home_team]['conference'] = game['home_conference']
            team_stats[home_team]['game_dates'].append(game_date)
            
            # Update away team stats
            team_stats[away_team]['points_for'].append(away_score)
            team_stats[away_team]['points_against'].append(home_score)
            team_stats[away_team]['opponents'].append(home_team)
            team_stats[away_team]['margins'].append(away_score - home_score)
            team_stats[away_team]['conference'] = game['away_conference']
            team_stats[away_team]['game_dates'].append(game_date)
            
            # Record wins/losses
            if home_score > away_score:
                team_stats[home_team]['wins'] += 1
                team_stats[away_team]['losses'] += 1
            else:
                team_stats[away_team]['wins'] += 1
                team_stats[home_team]['losses'] += 1
        
        return dict(team_stats)
    
    def calculate_strength_of_schedule(self, team: str, team_stats: Dict) -> float:
        """
        Calculate Strength of Schedule (SOS) for a team
        
        Args:
            team: Team name
            team_stats: Dictionary of all team statistics
            
        Returns:
            SOS rating (0-100 scale)
        """
        opponents = team_stats[team]['opponents']
        
        if not opponents:
            return 50.0
        
        opponent_win_pcts = []
        for opponent in opponents:
            if opponent in team_stats:
                total_games = team_stats[opponent]['wins'] + team_stats[opponent]['losses']
                if total_games > 0:
                    win_pct = team_stats[opponent]['wins'] / total_games
                    opponent_win_pcts.append(win_pct)
        
        if not opponent_win_pcts:
            return 50.0
        
        avg_opponent_win_pct = statistics.mean(opponent_win_pcts)
        # Scale to 0-100
        return round(avg_opponent_win_pct * 100, 1)
    
    def calculate_recent_performance_weight(self, team: str, team_stats: Dict) -> float:
        """
        Calculate weighted recent performance (more weight to recent games)
        
        Args:
            team: Team name
            team_stats: Dictionary of all team statistics
            
        Returns:
            Weighted performance score
        """
        margins = team_stats[team]['margins']
        dates = team_stats[team]['game_dates']
        
        if not margins or not dates:
            return 0.0
        
        # Sort by date
        game_results = sorted(zip(dates, margins), key=lambda x: x[0])
        
        # Apply exponential weighting (more recent = higher weight)
        total_weight = 0
        weighted_sum = 0
        
        for i, (date, margin) in enumerate(game_results):
            weight = 1.1 ** i  # Exponential increase
            weighted_sum += margin * weight
            total_weight += weight
        
        return weighted_sum / total_weight if total_weight > 0 else 0.0
    
    def calculate_npi(self, team: str, team_stats: Dict, all_teams: List[str]) -> float:
        """
        Calculate Net Power Index (NPI) for a team
        
        NPI Formula Components:
        - Win percentage (40%)
        - Strength of schedule (25%)
        - Average margin of victory (20%)
        - Recent performance trend (15%)
        
        Args:
            team: Team name
            team_stats: Dictionary of all team statistics
            all_teams: List of all teams for normalization
            
        Returns:
            NPI score (0-100 scale)
        """
        stats = team_stats[team]
        
        # Win percentage component (0-100)
        total_games = stats['wins'] + stats['losses']
        win_pct = (stats['wins'] / total_games * 100) if total_games > 0 else 0
        
        # Strength of schedule component (0-100)
        sos = self.calculate_strength_of_schedule(team, team_stats)
        
        # Average margin component (-50 to +50, normalized to 0-100)
        avg_margin = statistics.mean(stats['margins']) if stats['margins'] else 0
        # Cap margins at ±30 to prevent blowouts from dominating
        capped_margin = max(-30, min(30, avg_margin))
        margin_score = (capped_margin + 30) / 60 * 100
        
        # Recent performance component
        recent_perf = self.calculate_recent_performance_weight(team, team_stats)
        recent_score = (recent_perf + 30) / 60 * 100
        
        # Weighted combination
        npi = (
            win_pct * 0.40 +
            sos * 0.25 +
            margin_score * 0.20 +
            recent_score * 0.15
        )
        
        return round(npi, 2)
    
    def calculate_rankings(self) -> List[Dict]:
        """
        Calculate complete rankings with NPI scores
        
        Returns:
            List of team rankings with all metrics
        """
        games = self.fetch_game_data()
        
        if not games:
            print("Warning: No game data available. Using sample data.")
            return self._generate_sample_rankings()
        
        team_stats = self.calculate_team_stats(games)
        all_teams = list(team_stats.keys())
        
        rankings = []
        for team in all_teams:
            npi = self.calculate_npi(team, team_stats, all_teams)
            sos = self.calculate_strength_of_schedule(team, team_stats)
            
            rankings.append({
                'team': team,
                'conference': team_stats[team]['conference'],
                'wins': team_stats[team]['wins'],
                'losses': team_stats[team]['losses'],
                'npi': npi,
                'sos': sos,
                'avg_margin': round(statistics.mean(team_stats[team]['margins']), 1) 
                    if team_stats[team]['margins'] else 0.0
            })
        
        # Sort by NPI (descending)
        rankings.sort(key=lambda x: x['npi'], reverse=True)
        
        # Add ranks
        for i, team_data in enumerate(rankings, 1):
            team_data['rank'] = i
        
        return rankings
    
    def _generate_sample_rankings(self) -> List[Dict]:
        """Generate sample rankings for demonstration"""
        conferences = ['NESCAC', 'SCIAC', 'CCIW', 'OAC', 'MIAC', 'WIAC', 'UAA', 'Centennial']
        teams = [
            'Amherst', 'Williams', 'MIT', 'Chicago', 'Johns Hopkins', 'Emory',
            'Washington U.', 'Carnegie Mellon', 'Tufts', 'Bowdoin', 'Middlebury',
            'Trinity', 'Hamilton', 'Wesleyan', 'Bates', 'Colby'
        ]
        
        import random
        random.seed(42)
        
        rankings = []
        for i, team in enumerate(teams):
            rankings.append({
                'rank': i + 1,
                'team': team,
                'conference': random.choice(conferences),
                'wins': random.randint(15, 25),
                'losses': random.randint(1, 8),
                'npi': round(95 - i * 2.5 + random.uniform(-1, 1), 2),
                'sos': round(50 + random.uniform(-10, 40), 1),
                'avg_margin': round(random.uniform(-2, 15), 1)
            })
        
        return rankings
    
    def save_to_json(self, rankings: List[Dict], filepath: str = 'npi_rankings.json'):
        """
        Save rankings to JSON file
        
        Args:
            rankings: List of team rankings
            filepath: Output file path
        """
        output = {
            'last_updated': datetime.now().isoformat(),
            'season': datetime.now().year,
            'total_teams': len(rankings),
            'rankings': rankings
        }
        
        with open(filepath, 'w') as f:
            json.dump(output, f, indent=2)
        
        print(f"Rankings saved to {filepath}")
    
    def generate_html_report(self, rankings: List[Dict], filepath: str = 'rankings.html'):
        """
        Generate a simple HTML report of rankings
        
        Args:
            rankings: List of team rankings
            filepath: Output HTML file path
        """
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>NCAA D3 NPI Rankings</title>
            <meta charset="UTF-8">
        </head>
        <body>
            <h1>NCAA Division III NPI Rankings</h1>
            <p>Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            <table border="1" cellpadding="5">
                <tr>
                    <th>Rank</th>
                    <th>Team</th>
                    <th>Conference</th>
                    <th>Record</th>
                    <th>NPI</th>
                    <th>SOS</th>
                    <th>Avg Margin</th>
                </tr>
        """
        
        for team in rankings:
            html += f"""
                <tr>
                    <td>{team['rank']}</td>
                    <td>{team['team']}</td>
                    <td>{team['conference']}</td>
                    <td>{team['wins']}-{team['losses']}</td>
                    <td>{team['npi']}</td>
                    <td>{team['sos']}</td>
                    <td>{team['avg_margin']}</td>
                </tr>
            """
        
        html += """
            </table>
        </body>
        </html>
        """
        
        with open(filepath, 'w') as f:
            f.write(html)
        
        print(f"HTML report saved to {filepath}")


def main():
    """Main execution function"""
    calculator = NCAAD3NPICalculator()
    
    print("Calculating NCAA D3 NPI Rankings...")
    rankings = calculator.calculate_rankings()
    
    print(f"\nGenerated rankings for {len(rankings)} teams")
    print("\nTop 10 Teams:")
    for team in rankings[:10]:
        print(f"{team['rank']}. {team['team']} ({team['conference']}) - NPI: {team['npi']}")
    
    # Save outputs
    calculator.save_to_json(rankings)
    calculator.generate_html_report(rankings)
    
    print("\n✓ Rankings generated successfully!")
    print("Files created: npi_rankings.json, rankings.html")


if __name__ == "__main__":
    main()
