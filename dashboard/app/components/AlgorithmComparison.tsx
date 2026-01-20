'use client';

import { ModelComparisonResult, BestModels } from '@/lib/api';

interface Props {
  data: ModelComparisonResult[];
  bestModels?: BestModels;
  title?: string;
}

export function AlgorithmComparison({ data, bestModels, title = "Algorithm Comparison" }: Props) {
  // Sort by recall (most important for fraud detection)
  const sortedData = [...data].sort((a, b) => b.recall - a.recall);

  const getScoreColor = (score: number) => {
    if (score >= 0.95) return 'text-green-600 bg-green-50';
    if (score >= 0.90) return 'text-green-500 bg-green-50';
    if (score >= 0.80) return 'text-yellow-600 bg-yellow-50';
    if (score >= 0.70) return 'text-orange-600 bg-orange-50';
    return 'text-red-600 bg-red-50';
  };

  const getRankBadge = (index: number) => {
    if (index === 0) return <span className="inline-flex items-center px-2 py-0.5 rounded-full text-xs font-medium bg-yellow-100 text-yellow-800">🥇 Best</span>;
    if (index === 1) return <span className="inline-flex items-center px-2 py-0.5 rounded-full text-xs font-medium bg-gray-100 text-gray-800">🥈 2nd</span>;
    if (index === 2) return <span className="inline-flex items-center px-2 py-0.5 rounded-full text-xs font-medium bg-amber-100 text-amber-800">🥉 3rd</span>;
    return null;
  };

  const formatModelName = (name: string) => {
    return name
      .replace(/_/g, ' ')
      .replace(/\b\w/g, l => l.toUpperCase());
  };

  return (
    <div className="card">
      <div className="card-header">{title}</div>

      {/* Best Models Summary */}
      {bestModels && (
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
          <div className="p-4 bg-gradient-to-br from-green-50 to-green-100 rounded-lg border border-green-200">
            <div className="flex items-center gap-2 mb-2">
              <span className="text-2xl">🎯</span>
              <span className="text-sm font-medium text-green-800">Best Recall</span>
            </div>
            <div className="text-lg font-bold text-green-700">{formatModelName(bestModels.best_recall.model)}</div>
            <div className="text-2xl font-black text-green-600">{(bestModels.best_recall.value * 100).toFixed(1)}%</div>
            <div className="text-xs text-green-600 mt-1">Catches the most fraud</div>
          </div>
          
          <div className="p-4 bg-gradient-to-br from-blue-50 to-blue-100 rounded-lg border border-blue-200">
            <div className="flex items-center gap-2 mb-2">
              <span className="text-2xl">⚖️</span>
              <span className="text-sm font-medium text-blue-800">Best F1 Score</span>
            </div>
            <div className="text-lg font-bold text-blue-700">{formatModelName(bestModels.best_f1.model)}</div>
            <div className="text-2xl font-black text-blue-600">{(bestModels.best_f1.value * 100).toFixed(1)}%</div>
            <div className="text-xs text-blue-600 mt-1">Best balanced performance</div>
          </div>
          
          <div className="p-4 bg-gradient-to-br from-red-50 to-red-100 rounded-lg border border-red-200">
            <div className="flex items-center gap-2 mb-2">
              <span className="text-2xl">✅</span>
              <span className="text-sm font-medium text-red-800">Least Missed Fraud</span>
            </div>
            <div className="text-lg font-bold text-red-700">{formatModelName(bestModels.lowest_false_negatives.model)}</div>
            <div className="text-2xl font-black text-red-600">{bestModels.lowest_false_negatives.value}</div>
            <div className="text-xs text-red-600 mt-1">False negatives</div>
          </div>
        </div>
      )}

      {/* Comparison Table */}
      <div className="overflow-x-auto">
        <table className="min-w-full">
          <thead>
            <tr className="bg-gray-50">
              <th className="px-4 py-3 text-left text-xs font-semibold text-gray-600 uppercase tracking-wider">Rank</th>
              <th className="px-4 py-3 text-left text-xs font-semibold text-gray-600 uppercase tracking-wider">Algorithm</th>
              <th className="px-4 py-3 text-center text-xs font-semibold text-green-600 uppercase tracking-wider">Recall ↑</th>
              <th className="px-4 py-3 text-center text-xs font-semibold text-blue-600 uppercase tracking-wider">Precision</th>
              <th className="px-4 py-3 text-center text-xs font-semibold text-purple-600 uppercase tracking-wider">F1 Score</th>
              <th className="px-4 py-3 text-center text-xs font-semibold text-red-600 uppercase tracking-wider">False Neg ↓</th>
              <th className="px-4 py-3 text-center text-xs font-semibold text-orange-600 uppercase tracking-wider">False Pos</th>
              <th className="px-4 py-3 text-center text-xs font-semibold text-gray-600 uppercase tracking-wider">Accuracy</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-200">
            {sortedData.map((model, index) => (
              <tr 
                key={model.model_name} 
                className={`hover:bg-gray-50 transition-colors ${index === 0 ? 'bg-green-50' : ''}`}
              >
                <td className="px-4 py-3 whitespace-nowrap">
                  {getRankBadge(index)}
                </td>
                <td className="px-4 py-3 whitespace-nowrap">
                  <span className="font-medium text-gray-900">{formatModelName(model.model_name)}</span>
                </td>
                <td className="px-4 py-3 whitespace-nowrap text-center">
                  <span className={`inline-flex px-2 py-1 rounded-md font-bold ${getScoreColor(model.recall)}`}>
                    {(model.recall * 100).toFixed(1)}%
                  </span>
                </td>
                <td className="px-4 py-3 whitespace-nowrap text-center">
                  <span className={`inline-flex px-2 py-1 rounded-md ${getScoreColor(model.precision)}`}>
                    {(model.precision * 100).toFixed(1)}%
                  </span>
                </td>
                <td className="px-4 py-3 whitespace-nowrap text-center">
                  <span className={`inline-flex px-2 py-1 rounded-md ${getScoreColor(model.f1_score)}`}>
                    {(model.f1_score * 100).toFixed(1)}%
                  </span>
                </td>
                <td className="px-4 py-3 whitespace-nowrap text-center">
                  <span className={`inline-flex px-2 py-1 rounded-md font-bold ${
                    model.false_negatives === 0 ? 'text-green-600 bg-green-50' :
                    model.false_negatives < 10 ? 'text-yellow-600 bg-yellow-50' :
                    'text-red-600 bg-red-50'
                  }`}>
                    {model.false_negatives}
                  </span>
                </td>
                <td className="px-4 py-3 whitespace-nowrap text-center">
                  <span className="text-gray-600">{model.false_positives}</span>
                </td>
                <td className="px-4 py-3 whitespace-nowrap text-center">
                  <span className={`inline-flex px-2 py-1 rounded-md ${getScoreColor(model.accuracy)}`}>
                    {(model.accuracy * 100).toFixed(1)}%
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {/* Legend */}
      <div className="mt-4 p-3 bg-gray-50 rounded-lg">
        <div className="flex flex-wrap items-center gap-4 text-xs">
          <span className="font-medium text-gray-600">Score Legend:</span>
          <span className="px-2 py-1 rounded bg-green-50 text-green-600">≥95% Excellent</span>
          <span className="px-2 py-1 rounded bg-yellow-50 text-yellow-600">80-94% Good</span>
          <span className="px-2 py-1 rounded bg-orange-50 text-orange-600">70-79% Fair</span>
          <span className="px-2 py-1 rounded bg-red-50 text-red-600">&lt;70% Needs Improvement</span>
        </div>
        <p className="mt-2 text-xs text-gray-500">
          <strong>Note:</strong> Models are ranked by Recall (fraud detection rate). For fraud detection, 
          minimizing False Negatives is critical - these represent undetected fraudulent transactions.
        </p>
      </div>
    </div>
  );
}
