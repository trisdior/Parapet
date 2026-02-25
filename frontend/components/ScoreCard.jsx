import React from 'react';

export const ScoreCard = ({ score, riskLevel, breakdown, factors, explanation }) => {
  const getRiskColor = (level) => {
    switch (level) {
      case 'Low':
        return '#10b981'; // green
      case 'Medium':
        return '#f59e0b'; // amber
      case 'High':
        return '#ef4444'; // red
      case 'Critical':
        return '#7f1d1d'; // dark red
      default:
        return '#6b7280'; // gray
    }
  };

  if (!score && score !== 0) {
    return <div className="p-6 text-center text-gray-500">No score data</div>;
  }

  return (
    <div className="border rounded-lg p-6 bg-white shadow-md">
      <div className="flex items-start justify-between mb-6">
        <div>
          <h2 className="text-2xl font-bold mb-2">Risk Score</h2>
          <div className="flex items-center gap-4">
            <div
              className="text-5xl font-bold"
              style={{ color: getRiskColor(riskLevel) }}
            >
              {score}
            </div>
            <div>
              <div
                className="text-xl font-semibold px-3 py-1 rounded text-white"
                style={{ backgroundColor: getRiskColor(riskLevel) }}
              >
                {riskLevel}
              </div>
            </div>
          </div>
        </div>
      </div>

      <div className="mb-6">
        <h3 className="text-lg font-semibold mb-4">Risk Breakdown</h3>
        <div className="grid grid-cols-2 gap-4">
          {breakdown &&
            Object.entries(breakdown).map(([key, value]) => (
              <div key={key} className="border-l-4 pl-3 border-gray-200">
                <div className="text-sm text-gray-600 capitalize">{key}</div>
                <div className="text-lg font-semibold">{value}/100</div>
                <div className="w-full bg-gray-200 rounded-full h-2">
                  <div
                    className="bg-blue-600 h-2 rounded-full"
                    style={{ width: `${value}%` }}
                  ></div>
                </div>
              </div>
            ))}
        </div>
      </div>

      {factors && factors.length > 0 && (
        <div className="mb-6">
          <h3 className="text-lg font-semibold mb-3">Risk Factors</h3>
          <ul className="space-y-2">
            {factors.map((factor, idx) => (
              <li key={idx} className="flex gap-2">
                <span className="text-red-500 font-bold">⚠</span>
                <span className="text-gray-700">{factor}</span>
              </li>
            ))}
          </ul>
        </div>
      )}

      {explanation && (
        <div className="border-t pt-4">
          <h3 className="text-lg font-semibold mb-3">Analysis</h3>
          <p className="text-gray-700 whitespace-pre-line text-sm leading-relaxed">
            {explanation}
          </p>
        </div>
      )}
    </div>
  );
};
