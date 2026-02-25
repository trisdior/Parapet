import React from 'react';

export const PortfolioTracker = ({ protocols = [] }) => {
  const avgRisk = protocols.length > 0
    ? Math.round(protocols.reduce((sum, p) => sum + p.score, 0) / protocols.length)
    : 0;

  return (
    <div className="border rounded-lg p-6 bg-white shadow-md">
      <h2 className="text-2xl font-bold mb-4">Portfolio Risk</h2>

      {protocols.length === 0 ? (
        <p className="text-gray-500">Add protocols to track your portfolio risk</p>
      ) : (
        <>
          <div className="mb-6 p-4 bg-gray-50 rounded-lg">
            <div className="text-sm text-gray-600">Average Risk Score</div>
            <div className="text-3xl font-bold">{avgRisk}/100</div>
          </div>

          <h3 className="text-lg font-semibold mb-3">Protocols</h3>
          <div className="space-y-3">
            {protocols.map((protocol, idx) => (
              <div
                key={idx}
                className="flex items-center justify-between p-3 border rounded-lg"
              >
                <div className="flex-1">
                  <div className="font-medium">{protocol.name}</div>
                  <div className="text-xs text-gray-500">{protocol.address}</div>
                </div>
                <div className="text-right">
                  <div className="font-bold text-lg">{protocol.score}</div>
                  <div className="text-xs text-gray-600">{protocol.riskLevel}</div>
                </div>
              </div>
            ))}
          </div>
        </>
      )}
    </div>
  );
};
