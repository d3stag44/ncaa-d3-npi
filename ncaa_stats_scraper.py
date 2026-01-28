#!/usr/bin/env python3
"""
NCAA.org D3 Basketball Data Scraper
Comprehensive scraper for stats.ncaa.org Division 3 basketball data

IMPORTANT NOTES:
- stats.ncaa.org has dynamic content that requires browser automation
- Always respect rate limits and robots.txt
- Add delays between requests
- This is for personal/educational use
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime, timedelta
import time
import json
import re
from typing import List, Dict, Optional
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriver, Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.chrome.options import Options
import logging

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class NCAAStatsScraper:
    """
    Scraper for NCAA.org Division 3 Basketball Statistics
    
    Note: stats.ncaa.org uses dynamic JavaScript loading, so we need Selenium
    """
    
    def __init__(self, headless=True, delay=2):
        """
        Initialize the scraper
        
        Args:
            headless: Run browser in headless mode (no UI)
            delay: Delay in seconds between requests (respect rate limits)
        """
        self.base_url = "https://stats.ncaa.org"
        self.delay = delay
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
        # Set up Selenium WebDriver
        chrome_options = Options()
        if headless:
            chrome_options.add_argument('--headless')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        
        try:
            self.driver = webdriver.Chrome(options=chrome_options)
            logger.info("Chrome WebDriver initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize Chrome WebDriver: {e}")
            logger.info("Trying to use Firefox instead...")
            try:
                self.driver = webdriver.Firefox()
            except Exception as e:
                logger.error(f"Failed to initialize any WebDriver: {e}")
                raise
    
    def __del__(self):
        """Clean up WebDriver on deletion"""
        if hasattr(self, 'driver'):
            self.driver.quit()
    
    def _wait_and_load(self, url: str, wait_element: str = None) -> bool:
        """
        Load a page and wait for it to render
        
        Args:
            url: URL to load
            wait_element: CSS selector to wait for (optional)
            
        Returns:
            True if page loaded successfully
        """
        try:
            logger.info(f"Loading: {url}")
            self.driver.get(url)
            
            if wait_element:
                WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, wait_element))
                )
            else:
                time.sleep(3)  # Default wait for dynamic content
            
            time.sleep(self.delay)  # Rate limiting
            return True
            
        except TimeoutException:
            logger.error(f"Timeout waiting for page: {url}")
            return False
        except Exception as e:
            logger.error(f"Error loading page {url}: {e}")
            return False
    
    # ========================================================================
    # CORE DATA FETCHING METHODS
    # ========================================================================
    
    def get_division3_teams(self, season_year: int = None) -> List[Dict]:
        """
        Get list of all Division 3 basketball teams
        
        Args:
            season_year: Academic year (e.g., 2025 for 2024-25 season)
            
        Returns:
            List of team dictionaries with id, name, conference
        """
        if season_year is None:
            season_year = datetime.now().year
        
        # Get sport_year_ctl_id (changes each season)
        sport_year_id = self._get_sport_year_id(season_year)
        
        url = f"{self.base_url}/team/inst_team_list?sport_code=MBB&division=3&sport_year_ctl_id={sport_year_id}"
        
        if not self._wait_and_load(url, "table"):
            return []
        
        teams = []
        try:
            soup = BeautifulSoup(self.driver.page_source, 'html.parser')
            
            # Find the teams table
            tables = soup.find_all('table')
            for table in tables:
                rows = table.find_all('tr')[1:]  # Skip header
                
                for row in rows:
                    cols = row.find_all('td')
                    if len(cols) >= 2:
                        team_link = row.find('a')
                        if team_link:
                            # Extract team ID from URL
                            href = team_link.get('href', '')
                            team_id_match = re.search(r'org_id=(\d+)', href)
                            team_id = team_id_match.group(1) if team_id_match else None
                            
                            teams.append({
                                'team_id': team_id,
                                'team_name': team_link.text.strip(),
                                'conference': cols[1].text.strip() if len(cols) > 1 else ''
                            })
            
            logger.info(f"Found {len(teams)} Division 3 teams")
            return teams
            
        except Exception as e:
            logger.error(f"Error parsing teams: {e}")
            return []
    
    def get_team_schedule(self, team_id: str, season_year: int = None) -> List[Dict]:
        """
        Get schedule for a specific team
        
        Args:
            team_id: NCAA team ID
            season_year: Academic year
            
        Returns:
            List of game dictionaries
        """
        if season_year is None:
            season_year = datetime.now().year
        
        sport_year_id = self._get_sport_year_id(season_year)
        url = f"{self.base_url}/team/{team_id}?sport_year_ctl_id={sport_year_id}"
        
        if not self._wait_and_load(url, "table"):
            return []
        
        games = []
        try:
            soup = BeautifulSoup(self.driver.page_source, 'html.parser')
            
            # Find schedule table
            tables = soup.find_all('table')
            for table in tables:
                if 'Schedule' in str(table):
                    rows = table.find_all('tr')[1:]  # Skip header
                    
                    for row in rows:
                        cols = row.find_all('td')
                        if len(cols) >= 3:
                            # Extract game info
                            date = cols[0].text.strip()
                            opponent_link = row.find('a')
                            
                            if opponent_link:
                                opponent = opponent_link.text.strip()
                                
                                # Extract game ID if available
                                game_link = row.find('a', href=re.compile(r'game'))
                                game_id = None
                                if game_link:
                                    game_id_match = re.search(r'game/index/(\d+)', game_link.get('href', ''))
                                    game_id = game_id_match.group(1) if game_id_match else None
                                
                                # Parse result if game has been played
                                result_col = cols[2] if len(cols) > 2 else None
                                result = result_col.text.strip() if result_col else ''
                                
                                games.append({
                                    'date': date,
                                    'opponent': opponent,
                                    'result': result,
                                    'game_id': game_id
                                })
            
            logger.info(f"Found {len(games)} games for team {team_id}")
            return games
            
        except Exception as e:
            logger.error(f"Error getting team schedule: {e}")
            return []
    
    def get_game_boxscore(self, game_id: str) -> Dict:
        """
        Get detailed box score for a specific game
        
        Args:
            game_id: NCAA game ID
            
        Returns:
            Dictionary with game details and box scores
        """
        url = f"{self.base_url}/game/box_score/{game_id}"
        
        if not self._wait_and_load(url, "table"):
            return {}
        
        try:
            soup = BeautifulSoup(self.driver.page_source, 'html.parser')
            
            game_data = {
                'game_id': game_id,
                'teams': {},
                'stats': {}
            }
            
            # Extract team names and scores
            team_elements = soup.find_all('td', {'class': 'smtext'})
            if len(team_elements) >= 2:
                game_data['teams']['away'] = team_elements[0].text.strip()
                game_data['teams']['home'] = team_elements[1].text.strip()
            
            # Extract box score tables
            tables = soup.find_all('table')
            
            # Process box score data
            for table in tables:
                # Look for stat tables
                headers = table.find_all('th')
                if any('FG' in str(h) or 'Pts' in str(h) for h in headers):
                    # This is a stats table
                    rows = table.find_all('tr')[1:]  # Skip header
                    
                    for row in rows:
                        cols = row.find_all('td')
                        if len(cols) > 5:
                            player_data = {
                                'player': cols[0].text.strip(),
                                'min': cols[1].text.strip() if len(cols) > 1 else '',
                                'fgm_fga': cols[2].text.strip() if len(cols) > 2 else '',
                                '3pm_3pa': cols[3].text.strip() if len(cols) > 3 else '',
                                'ftm_fta': cols[4].text.strip() if len(cols) > 4 else '',
                                'reb': cols[5].text.strip() if len(cols) > 5 else '',
                                'ast': cols[6].text.strip() if len(cols) > 6 else '',
                                'pts': cols[7].text.strip() if len(cols) > 7 else ''
                            }
                            
                            # Store in appropriate team
                            if 'away_players' not in game_data['stats']:
                                game_data['stats']['away_players'] = []
                            game_data['stats']['away_players'].append(player_data)
            
            return game_data
            
        except Exception as e:
            logger.error(f"Error getting box score for game {game_id}: {e}")
            return {}
    
    def get_team_stats(self, team_id: str, season_year: int = None) -> Dict:
        """
        Get season statistics for a team
        
        Args:
            team_id: NCAA team ID
            season_year: Academic year
            
        Returns:
            Dictionary with team stats
        """
        if season_year is None:
            season_year = datetime.now().year
        
        sport_year_id = self._get_sport_year_id(season_year)
        url = f"{self.base_url}/team/stats?org_id={team_id}&sport_year_ctl_id={sport_year_id}"
        
        if not self._wait_and_load(url, "table"):
            return {}
        
        try:
            soup = BeautifulSoup(self.driver.page_source, 'html.parser')
            
            stats = {
                'team_id': team_id,
                'season': season_year,
                'totals': {},
                'averages': {}
            }
            
            # Find stats tables
            tables = soup.find_all('table')
            
            for table in tables:
                rows = table.find_all('tr')
                
                for row in rows:
                    cols = row.find_all('td')
                    if len(cols) >= 2:
                        stat_name = cols[0].text.strip()
                        stat_value = cols[1].text.strip()
                        
                        stats['totals'][stat_name] = stat_value
            
            return stats
            
        except Exception as e:
            logger.error(f"Error getting team stats: {e}")
            return {}
    
    def get_rankings(self, stat_category: str = "points", season_year: int = None) -> List[Dict]:
        """
        Get D3 rankings for a specific stat category
        
        Args:
            stat_category: Stat to rank by (points, rebounds, assists, etc.)
            season_year: Academic year
            
        Returns:
            List of ranked teams
        """
        if season_year is None:
            season_year = datetime.now().year
        
        # Common stat category codes
        stat_codes = {
            'points': '1',
            'rebounds': '13',
            'assists': '21',
            'field_goal_pct': '3',
            'scoring_margin': '28'
        }
        
        stat_code = stat_codes.get(stat_category, '1')
        
        url = f"{self.base_url}/rankings?sport_code=MBB&division=3&stat_seq={stat_code}"
        
        if not self._wait_and_load(url, "table"):
            return []
        
        try:
            soup = BeautifulSoup(self.driver.page_source, 'html.parser')
            
            rankings = []
            tables = soup.find_all('table')
            
            for table in tables:
                rows = table.find_all('tr')[1:]  # Skip header
                
                for row in rows:
                    cols = row.find_all('td')
                    if len(cols) >= 3:
                        rankings.append({
                            'rank': cols[0].text.strip(),
                            'team': cols[1].text.strip(),
                            'value': cols[2].text.strip()
                        })
            
            logger.info(f"Found {len(rankings)} teams in rankings")
            return rankings
            
        except Exception as e:
            logger.error(f"Error getting rankings: {e}")
            return []
    
    # ========================================================================
    # HELPER METHODS
    # ========================================================================
    
    def _get_sport_year_id(self, season_year: int) -> str:
        """
        Get the sport_year_ctl_id for a given season
        This ID changes each year and is required for many queries
        
        Note: This is a simplified version. In production, you'd need to
        scrape this dynamically or maintain a lookup table.
        """
        # This is approximate - you'll need to update this each season
        # or implement dynamic detection
        base_id = 15960  # 2024-25 season base ID
        return str(base_id + (season_year - 2025))
    
    def calculate_possessions(self, fga: int, fta: int, orb: int, tov: int) -> float:
        """
        Calculate possessions using standard formula
        
        Possessions = FGA + 0.475*FTA - ORB + TOV
        """
        try:
            return fga + (0.475 * fta) - orb + tov
        except:
            return 0.0
    
    def calculate_efficiency(self, points: int, possessions: float) -> float:
        """
        Calculate offensive/defensive efficiency
        
        Efficiency = (Points / Possessions) * 100
        """
        if possessions == 0:
            return 0.0
        return (points / possessions) * 100
    
    # ========================================================================
    # HIGH-LEVEL DATA COLLECTION
    # ========================================================================
    
    def collect_season_data(self, season_year: int = None) -> Dict:
        """
        Collect comprehensive season data for all D3 teams
        
        Args:
            season_year: Academic year
            
        Returns:
            Dictionary with all collected data
        """
        logger.info("=" * 60)
        logger.info("Starting comprehensive D3 data collection")
        logger.info("=" * 60)
        
        # Get all teams
        logger.info("\n[1/4] Fetching team list...")
        teams = self.get_division3_teams(season_year)
        
        all_data = {
            'season': season_year or datetime.now().year,
            'collected_at': datetime.now().isoformat(),
            'teams': teams,
            'schedules': {},
            'games': [],
            'team_stats': {}
        }
        
        # Get schedules for each team (sample first 5 for demo)
        logger.info("\n[2/4] Fetching team schedules...")
        for i, team in enumerate(teams[:5], 1):  # Limit for demo
            logger.info(f"  [{i}/5] {team['team_name']}")
            schedule = self.get_team_schedule(team['team_id'], season_year)
            all_data['schedules'][team['team_id']] = schedule
            time.sleep(self.delay)
        
        # Get team stats (sample)
        logger.info("\n[3/4] Fetching team statistics...")
        for i, team in enumerate(teams[:5], 1):
            logger.info(f"  [{i}/5] {team['team_name']}")
            stats = self.get_team_stats(team['team_id'], season_year)
            all_data['team_stats'][team['team_id']] = stats
            time.sleep(self.delay)
        
        # Get rankings
        logger.info("\n[4/4] Fetching rankings...")
        all_data['rankings'] = self.get_rankings('points', season_year)
        
        logger.info("\n" + "=" * 60)
        logger.info("Data collection complete!")
        logger.info(f"Teams: {len(teams)}")
        logger.info(f"Schedules: {len(all_data['schedules'])}")
        logger.info(f"Rankings: {len(all_data['rankings'])}")
        logger.info("=" * 60)
        
        return all_data
    
    def save_to_json(self, data: Dict, filename: str = 'ncaa_d3_data.json'):
        """Save collected data to JSON file"""
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        logger.info(f"Data saved to {filename}")


def main():
    """
    Main execution function
    """
    print("NCAA D3 Basketball Data Scraper")
    print("=" * 60)
    print("IMPORTANT:")
    print("- This scraper respects rate limits (2 second delay)")
    print("- Requires Chrome or Firefox installed")
    print("- For educational/personal use only")
    print("=" * 60)
    
    try:
        # Initialize scraper
        scraper = NCAAStatsScraper(headless=True, delay=2)
        
        # Collect current season data
        data = scraper.collect_season_data()
        
        # Save to JSON
        scraper.save_to_json(data)
        
        print("\n✓ Scraping completed successfully!")
        print(f"✓ Data saved to ncaa_d3_data.json")
        
    except Exception as e:
        logger.error(f"Scraping failed: {e}")
        print(f"\n✗ Error: {e}")
    
    finally:
        # Cleanup
        if 'scraper' in locals():
            del scraper


if __name__ == "__main__":
    main()
