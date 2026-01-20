'use client';

import { useState } from 'react';
import { FeatureImportance } from '@/lib/api';

interface Props {
  data: FeatureImportance[];
  title?: string;
  maxFeatures?: number;
}

export function FeatureImportanceChart({ data, title = "Feature Importance", maxFeatures = 15 }: Props) {
  const models = Array.from(new Set(data.map(d => d.model_name)));
  const [selectedModel, setSelectedModel] = useState<string>(models[0] || '');

  const modelData = data
    .filter(d => d.model_name === selectedModel)
    .sort((a, b) => b.importance - a.importance)
    .slice(0, maxFeatures);

  const maxImportance = Math.max(...modelData.map(d => d.importance));

  const getBarColor = (index: number) => {
    if (index === 0) return 'bg-gradient-to-r from-blue-600 to-blue-500';
    if (index === 1) return 'bg-gradient-to-r from-blue-500 to-blue-400';
    if (index === 2) return 'bg-gradient-to-r from-blue-400 to-blue-300';
    if (index < 5) return 'bg-gradient-to-r from-indigo-400 to-indigo-300';
    return 'bg-gradient-to-r from-gray-400 to-gray-300';
  };

  const getMedal = (index: number) => {
    if (index === 0) return '🥇';
    if (index === 1) return '🥈';
    if (index === 2) return '🥉';
    return '';
  };

  return (
    <div className="card">
      <div className="flex items-center justify-between mb-4">
        <div className="card-header mb-0">{title}</div>
        
        <select 
          value={selectedModel}
          onChange={(e) => setSelectedModel(e.target.value)}
          className="px-3 py-1.5 border border-gray-200 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-primary-500"
        >
          {models.map(m => (
            <option key={m} value={m}>{m.replace(/_/g, ' ')}</option>
          ))}
        </select>
      </div>

      <div className="space-y-3">
        {modelData.map((feature, index) => (
          <div key={feature.feature || feature.feature_name || index} className="group">
            <div className="flex items-center justify-between mb-1">
              <span className="text-sm font-medium text-gray-700 flex items-center gap-2">
                {getMedal(index)}
                {(feature.feature || feature.feature_name || '').replace(/_/g, ' ')}
              </span>
              <span className="text-sm font-semibold text-gray-900">
                {(feature.importance * 100).toFixed(2)}%
              </span>
            </div>
            <div className="h-6 bg-gray-100 rounded-full overflow-hidden shadow-inner">
              <div 
                className={`h-full ${getBarColor(index)} rounded-full transition-all duration-500 group-hover:opacity-80`}
                style={{ width: `${(feature.importance / maxImportance) * 100}%` }}
              >
                <div className="h-full flex items-center justify-end pr-2">
                  {feature.importance / maxImportance > 0.3 && (
                    <span className="text-xs text-white font-medium">
                      {(feature.importance * 100).toFixed(1)}%
                    </span>
                  )}
                </div>
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Summary Stats */}
      <div className="mt-6 pt-4 border-t border-gray-100">
        <div className="grid grid-cols-3 gap-4">
          <div className="text-center p-3 bg-blue-50 rounded-lg">
            <div className="text-xs text-blue-600 font-medium">Top Feature</div>
            <div className="text-sm font-bold text-blue-800 truncate">
              {(modelData[0]?.feature || modelData[0]?.feature_name || '-').replace(/_/g, ' ')}
            </div>
          </div>
          <div className="text-center p-3 bg-indigo-50 rounded-lg">
            <div className="text-xs text-indigo-600 font-medium">Top 3 Combined</div>
            <div className="text-sm font-bold text-indigo-800">
              {(modelData.slice(0, 3).reduce((acc, d) => acc + d.importance, 0) * 100).toFixed(1)}%
            </div>
          </div>
          <div className="text-center p-3 bg-gray-50 rounded-lg">
            <div className="text-xs text-gray-600 font-medium">Total Features</div>
            <div className="text-sm font-bold text-gray-800">
              {data.filter(d => d.model_name === selectedModel).length}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
