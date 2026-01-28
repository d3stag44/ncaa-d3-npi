import React, { useState, useEffect } from 'react';
import { Search, TrendingUp, TrendingDown, Minus, Calendar, RefreshCw } from 'lucide-react';

const NCAAD3NPISite = () => {
  const [teams, setTeams] = useState([]);
  const [filteredTeams, setFilteredTeams] = useState([]);
  const [searchTerm, setSearchTerm] = useState('');
  const [sortConfig, setSortConfig] = useState({ key: 'npi', direction: 'desc' });
  const [loading, setLoading] = useState(true);
  const [lastUpdated, setLastUpdated] = useState(null);

  // Simulated data - replace with actual API call
  useEffect(() => {
    const loadData = async () => {
      setLoading(true);
      // In production, fetch from your backend API
      // const response = await fetch('/api/npi-metrics');
      // const data = await response.json();
      
      // Simulated data for demonstration
      const simulatedTeams = generateSimulatedData();
      setTeams(simulatedTeams);
      setFilteredTeams(simulatedTeams);
      setLastUpdated(new Date());
      setLoading(false);
    };

    loadData();
  }, []);

  const generateSimulatedData = () => {
    const conferences = ['NESCAC', 'SCIAC', 'CCIW', 'OAC', 'MIAC', 'WIAC', 'UAA', 'Centennial'];
    const teamNames = [
      'Amherst', 'Williams', 'MIT', 'Chicago', 'Johns Hopkins', 'Emory',
      'Washington U.', 'Carnegie Mellon', 'Tufts', 'Bowdoin', 'Middlebury',
      'Trinity', 'Hamilton', 'Wesleyan', 'Bates', 'Colby', 'Connecticut College',
      'Pomona-Pitzer', 'Claremont-Mudd-Scripps', 'Caltech', 'Whittier',
      'North Central', 'Wheaton (IL)', 'Augustana', 'Illinois Wesleyan',
      'Mount Union', 'John Carroll', 'Baldwin Wallace', 'Otterbein',
      'St. Thomas', 'St. John\'s', 'Bethel', 'Gustavus Adolphus',
      'Whitewater', 'Eau Claire', 'Oshkosh', 'La Crosse',
      'Case Western', 'Rochester', 'Brandeis', 'NYU'
    ];

    return teamNames.map((name, index) => ({
      rank: index + 1,
      team: name,
      conference: conferences[Math.floor(Math.random() * conferences.length)],
      npi: (95 - index * 1.8 + Math.random() * 3).toFixed(2),
      wins: Math.floor(18 + Math.random() * 8),
      losses: Math.floor(2 + Math.random() * 8),
      sos: (50 + Math.random() * 40).toFixed(1),
      trend: Math.random() > 0.5 ? 'up' : Math.random() > 0.5 ? 'down' : 'same',
      change: Math.floor(Math.random() * 5) - 2
    }));
  };

  useEffect(() => {
    let filtered = teams.filter(team => 
      team.team.toLowerCase().includes(searchTerm.toLowerCase()) ||
      team.conference.toLowerCase().includes(searchTerm.toLowerCase())
    );

    if (sortConfig.key) {
      filtered.sort((a, b) => {
        const aVal = a[sortConfig.key];
        const bVal = b[sortConfig.key];
        
        if (typeof aVal === 'string') {
          return sortConfig.direction === 'asc' 
            ? aVal.localeCompare(bVal)
            : bVal.localeCompare(aVal);
        }
        
        return sortConfig.direction === 'asc' 
          ? Number(aVal) - Number(bVal)
          : Number(bVal) - Number(aVal);
      });
    }

    setFilteredTeams(filtered);
  }, [searchTerm, teams, sortConfig]);

  const handleSort = (key) => {
    setSortConfig({
      key,
      direction: sortConfig.key === key && sortConfig.direction === 'desc' ? 'asc' : 'desc'
    });
  };

  const getTrendIcon = (trend) => {
    switch(trend) {
      case 'up': return <TrendingUp className="w-4 h-4 text-emerald-500" />;
      case 'down': return <TrendingDown className="w-4 h-4 text-red-500" />;
      default: return <Minus className="w-4 h-4 text-slate-400" />;
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-slate-950">
      {/* Background Pattern */}
      <div className="fixed inset-0 opacity-5">
        <div className="absolute inset-0" style={{
          backgroundImage: `repeating-linear-gradient(45deg, transparent, transparent 35px, rgba(255,255,255,.03) 35px, rgba(255,255,255,.03) 70px)`
        }}></div>
      </div>

      {/* Header */}
      <header className="relative border-b border-slate-800 bg-slate-950/80 backdrop-blur-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-6">
            <div>
              <h1 className="text-5xl font-black tracking-tight mb-2 bg-gradient-to-r from-amber-400 via-orange-500 to-red-500 bg-clip-text text-transparent">
                D3 NPI RANKINGS
              </h1>
              <p className="text-slate-400 text-lg font-medium tracking-wide">
                NCAA Division III Net Power Index
              </p>
            </div>
            
            {lastUpdated && (
              <div className="flex items-center gap-3 text-sm text-slate-400 bg-slate-900/50 px-4 py-3 rounded-lg border border-slate-800">
                <Calendar className="w-5 h-5 text-amber-500" />
                <div>
                  <div className="text-xs text-slate-500 uppercase tracking-wider">Last Updated</div>
                  <div className="text-slate-300 font-semibold">{lastUpdated.toLocaleDateString()} at 7:00 AM PST</div>
                </div>
              </div>
            )}
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Search Bar */}
        <div className="mb-8">
          <div className="relative">
            <Search className="absolute left-4 top-1/2 transform -translate-y-1/2 text-slate-500 w-5 h-5" />
            <input
              type="text"
              placeholder="Search teams or conferences..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="w-full pl-12 pr-4 py-4 bg-slate-900/50 border border-slate-800 rounded-xl text-slate-200 placeholder-slate-500 focus:outline-none focus:ring-2 focus:ring-amber-500/50 focus:border-amber-500 transition-all text-lg"
            />
          </div>
        </div>

        {/* Stats Overview */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8">
          <div className="bg-gradient-to-br from-slate-900 to-slate-900/50 border border-slate-800 rounded-xl p-6">
            <div className="text-slate-400 text-sm uppercase tracking-wider mb-2">Total Teams</div>
            <div className="text-4xl font-black text-white">{teams.length}</div>
          </div>
          <div className="bg-gradient-to-br from-slate-900 to-slate-900/50 border border-slate-800 rounded-xl p-6">
            <div className="text-slate-400 text-sm uppercase tracking-wider mb-2">Conferences</div>
            <div className="text-4xl font-black text-white">{new Set(teams.map(t => t.conference)).size}</div>
          </div>
          <div className="bg-gradient-to-br from-slate-900 to-slate-900/50 border border-slate-800 rounded-xl p-6">
            <div className="text-slate-400 text-sm uppercase tracking-wider mb-2">Top NPI</div>
            <div className="text-4xl font-black text-amber-500">{teams[0]?.npi || '--'}</div>
          </div>
        </div>

        {/* Rankings Table */}
        {loading ? (
          <div className="flex items-center justify-center py-20">
            <RefreshCw className="w-8 h-8 text-amber-500 animate-spin" />
            <span className="ml-3 text-slate-400 text-lg">Loading rankings...</span>
          </div>
        ) : (
          <div className="bg-slate-900/50 border border-slate-800 rounded-xl overflow-hidden">
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="border-b border-slate-800 bg-slate-950/50">
                    <th 
                      onClick={() => handleSort('rank')}
                      className="px-6 py-4 text-left text-xs font-bold text-amber-500 uppercase tracking-wider cursor-pointer hover:bg-slate-800/30 transition-colors"
                    >
                      Rank
                    </th>
                    <th 
                      onClick={() => handleSort('team')}
                      className="px-6 py-4 text-left text-xs font-bold text-amber-500 uppercase tracking-wider cursor-pointer hover:bg-slate-800/30 transition-colors"
                    >
                      Team
                    </th>
                    <th 
                      onClick={() => handleSort('conference')}
                      className="px-6 py-4 text-left text-xs font-bold text-amber-500 uppercase tracking-wider cursor-pointer hover:bg-slate-800/30 transition-colors"
                    >
                      Conference
                    </th>
                    <th 
                      onClick={() => handleSort('npi')}
                      className="px-6 py-4 text-left text-xs font-bold text-amber-500 uppercase tracking-wider cursor-pointer hover:bg-slate-800/30 transition-colors"
                    >
                      NPI Score
                    </th>
                    <th className="px-6 py-4 text-left text-xs font-bold text-amber-500 uppercase tracking-wider">
                      Record
                    </th>
                    <th 
                      onClick={() => handleSort('sos')}
                      className="px-6 py-4 text-left text-xs font-bold text-amber-500 uppercase tracking-wider cursor-pointer hover:bg-slate-800/30 transition-colors"
                    >
                      SOS
                    </th>
                    <th className="px-6 py-4 text-left text-xs font-bold text-amber-500 uppercase tracking-wider">
                      Trend
                    </th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-800">
                  {filteredTeams.map((team, index) => (
                    <tr 
                      key={team.team}
                      className="hover:bg-slate-800/30 transition-colors"
                    >
                      <td className="px-6 py-4 whitespace-nowrap">
                        <div className={`text-lg font-black ${
                          team.rank <= 3 ? 'text-amber-500' : 
                          team.rank <= 10 ? 'text-orange-400' : 
                          'text-slate-400'
                        }`}>
                          {team.rank}
                        </div>
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap">
                        <div className="text-slate-200 font-bold text-base">{team.team}</div>
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap">
                        <span className="text-slate-400 text-sm font-medium">{team.conference}</span>
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap">
                        <div className="text-white font-black text-lg">{team.npi}</div>
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap">
                        <span className="text-slate-300 font-semibold">{team.wins}-{team.losses}</span>
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap">
                        <span className="text-slate-400 font-medium">{team.sos}</span>
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap">
                        <div className="flex items-center gap-2">
                          {getTrendIcon(team.trend)}
                          {team.change !== 0 && (
                            <span className={`text-xs font-bold ${
                              team.change > 0 ? 'text-emerald-500' : 'text-red-500'
                            }`}>
                              {team.change > 0 ? '+' : ''}{team.change}
                            </span>
                          )}
                        </div>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {/* Methodology */}
        <div className="mt-12 bg-slate-900/30 border border-slate-800 rounded-xl p-8">
          <h2 className="text-2xl font-black text-amber-500 mb-4">Methodology</h2>
          <p className="text-slate-300 leading-relaxed mb-4">
            The Net Power Index (NPI) is a comprehensive rating system for NCAA Division III teams that considers:
          </p>
          <ul className="text-slate-400 space-y-2 ml-4">
            <li>• <span className="font-semibold text-slate-300">Win-Loss Record:</span> Overall performance weighted by game importance</li>
            <li>• <span className="font-semibold text-slate-300">Strength of Schedule (SOS):</span> Quality of opponents faced</li>
            <li>• <span className="font-semibold text-slate-300">Margin of Victory:</span> Point differential in wins and losses</li>
            <li>• <span className="font-semibold text-slate-300">Recent Performance:</span> Weighted emphasis on most recent games</li>
            <li>• <span className="font-semibold text-slate-300">Conference Strength:</span> Relative strength of conference competition</li>
          </ul>
          <p className="text-slate-500 text-sm mt-6 italic">
            Rankings updated daily at 7:00 AM PST using the latest game results and statistics.
          </p>
        </div>
      </main>

      {/* Footer */}
      <footer className="relative border-t border-slate-800 mt-16">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 text-center text-slate-500 text-sm">
          <p>© {new Date().getFullYear()} NCAA D3 NPI Rankings. All rights reserved.</p>
          <p className="mt-2">Data sourced from official NCAA statistics and verified game results.</p>
        </div>
      </footer>
    </div>
  );
};

export default NCAAD3NPISite;
