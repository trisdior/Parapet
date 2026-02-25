import React, { useState } from 'react';
import axios from 'axios';
import { ScoreCard } from '../components/ScoreCard';
import { PortfolioTracker } from '../components/PortfolioTracker';

export const Dashboard = () => {
  const [address, setAddress] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [score, setScore] = useState(null);
  const [portfolio, setPortfolio] = useState([]);

  const handleScore = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      const response = await axios.post('http://localhost:8000/api/score', {
        protocol_address: address,
        age_days: 90,
      });

      const data = response.data;
      setScore(data);

      // Add to portfolio if not already there
      if (!portfolio.find((p) => p.address === address)) {
        setPortfolio([
          ...portfolio,
          {
            address: data.protocol_address,
            name: address.slice(0, 8) + '...',
            score: data.overall_score,
            riskLevel: data.risk_level,
          },
        ]);
      }
    } catch (err) {
      setError(
        err.response?.data?.detail ||
        'Error scoring protocol. Please check the address.'
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 to-slate-800 p-6">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-white mb-2">Parapet 🪂</h1>
          <p className="text-gray-400">
            AI-powered DeFi risk scoring for Solana protocols
          </p>
        </div>

        {/* Search Box */}
        <div className="mb-8">
          <form onSubmit={handleScore} className="flex gap-3">
            <input
              type="text"
              placeholder="Enter Solana protocol address..."
              value={address}
              onChange={(e) => setAddress(e.target.value)}
              className="flex-1 px-4 py-3 rounded-lg border border-gray-300 focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
            <button
              type="submit"
              disabled={loading}
              className="px-6 py-3 bg-blue-600 text-white rounded-lg font-medium hover:bg-blue-700 disabled:opacity-50"
            >
              {loading ? 'Scoring...' : 'Score Protocol'}
            </button>
          </form>
          {error && (
            <div className="mt-3 p-3 bg-red-50 text-red-700 rounded-lg">
              {error}
            </div>
          )}
        </div>

        {/* Main Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Score Card */}
          <div className="lg:col-span-2">
            {score ? (
              <ScoreCard
                score={score.overall_score}
                riskLevel={score.risk_level}
                breakdown={score.breakdown}
                factors={score.factors}
                explanation={score.explanation}
              />
            ) : (
              <div className="border rounded-lg p-6 bg-white shadow-md text-center text-gray-500">
                Enter a protocol address to get started
              </div>
            )}
          </div>

          {/* Portfolio */}
          <div>
            <PortfolioTracker protocols={portfolio} />
          </div>
        </div>
      </div>
    </div>
  );
};
