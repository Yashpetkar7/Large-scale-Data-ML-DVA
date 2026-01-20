'use client';

import { useState } from 'react';
import { ConfusionMatrixData } from '@/lib/api';

interface Props {
  data: ConfusionMatrixData[];
  title?: string;
  showIterations?: boolean;
}

export function ConfusionMatrixChart({ data, title = "Confusion Matrix", showIterations = false }: Props) {
  const [selectedModel, setSelectedModel] = useState<string>(data[0]?.model_name || '');
  const [selectedIteration, setSelectedIteration] = useState<number>(0);
  
  const models = Array.from(new Set(data.map(d => d.model_name)));
  const iterations = showIterations ? Array.from(new Set(data.map(d => d.iteration || 0))).sort((a, b) => a - b) : [];
  
  const selectedData = data.find(d => 
    d.model_name === selectedModel && 
    (!showIterations || d.iteration === selectedIteration)
  );

  if (!selectedData) return null;

  const total = selectedData.true_positives + selectedData.true_negatives + 
                selectedData.false_positives + selectedData.false_negatives;

  // Colors based on values
  const getColor = (value: number, isCorrect: boolean) => {
    if (isCorrect) {
      return value > 0.9 ? 'bg-green-500' : value > 0.7 ? 'bg-green-400' : 'bg-green-300';
    }
    return value > 0.1 ? 'bg-red-500' : value > 0.05 ? 'bg-red-400' : 'bg-red-300';
  };

  return (
    <div className="card">
      <div className="flex items-center justify-between mb-4">
        <div className="card-header mb-0">{title}</div>
        
        <div className="flex gap-3">
          <select 
            value={selectedModel}
            onChange={(e) => setSelectedModel(e.target.value)}
            className="px-3 py-1.5 border border-gray-200 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-primary-500"
          >
            {models.map(m => (
              <option key={m} value={m}>{m.replace(/_/g, ' ')}</option>
            ))}
          </select>
          
          {showIterations && iterations.length > 0 && (
            <select 
              value={selectedIteration}
              onChange={(e) => setSelectedIteration(Number(e.target.value))}
              className="px-3 py-1.5 border border-gray-200 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-primary-500"
            >
              {iterations.map(i => (
                <option key={i} value={i}>Iteration {i}</option>
              ))}
            </select>
          )}
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Confusion Matrix Visual */}
        <div className="flex flex-col items-center">
          <div className="text-sm text-gray-600 mb-2">Predicted</div>
          <div className="flex">
            <div className="flex flex-col justify-center mr-2">
              <div className="text-sm text-gray-600 transform -rotate-90 origin-center whitespace-nowrap mb-16">Actual</div>
            </div>
            <div className="flex flex-col">
              <div className="flex mb-1">
                <div className="w-24 text-center text-xs text-gray-500">Legitimate (0)</div>
                <div className="w-24 text-center text-xs text-gray-500">Fraud (1)</div>
              </div>
              
              {/* Row 0: Actual Legitimate */}
              <div className="flex mb-1">
                <div className="w-24 h-20 bg-green-100 border-2 border-green-500 rounded-lg flex flex-col items-center justify-center m-0.5 hover:scale-105 transition-transform">
                  <span className="text-lg font-bold text-green-700">{selectedData.true_negatives.toLocaleString()}</span>
                  <span className="text-xs text-green-600">True Neg</span>
                  <span className="text-xs text-green-500">({((selectedData.true_negatives / total) * 100).toFixed(1)}%)</span>
                </div>
                <div className="w-24 h-20 bg-orange-100 border-2 border-orange-500 rounded-lg flex flex-col items-center justify-center m-0.5 hover:scale-105 transition-transform">
                  <span className="text-lg font-bold text-orange-700">{selectedData.false_positives.toLocaleString()}</span>
                  <span className="text-xs text-orange-600">False Pos</span>
                  <span className="text-xs text-orange-500">({((selectedData.false_positives / total) * 100).toFixed(2)}%)</span>
                </div>
              </div>
              
              {/* Row 1: Actual Fraud */}
              <div className="flex">
                <div className="w-24 h-20 bg-red-100 border-2 border-red-500 rounded-lg flex flex-col items-center justify-center m-0.5 hover:scale-105 transition-transform">
                  <span className="text-lg font-bold text-red-700">{selectedData.false_negatives.toLocaleString()}</span>
                  <span className="text-xs text-red-600">False Neg ⚠️</span>
                  <span className="text-xs text-red-500">({((selectedData.false_negatives / total) * 100).toFixed(2)}%)</span>
                </div>
                <div className="w-24 h-20 bg-blue-100 border-2 border-blue-500 rounded-lg flex flex-col items-center justify-center m-0.5 hover:scale-105 transition-transform">
                  <span className="text-lg font-bold text-blue-700">{selectedData.true_positives.toLocaleString()}</span>
                  <span className="text-xs text-blue-600">True Pos ✓</span>
                  <span className="text-xs text-blue-500">({((selectedData.true_positives / total) * 100).toFixed(2)}%)</span>
                </div>
              </div>
              
              {/* Labels */}
              <div className="flex mt-1">
                <div className="w-24 text-center text-xs text-gray-500">Actual: 0</div>
                <div className="w-24 text-center text-xs text-gray-500">Actual: 1</div>
              </div>
            </div>
          </div>
        </div>

        {/* Key Metrics */}
        <div className="space-y-4">
          {/* Critical: False Negatives */}
          <div className="p-4 bg-red-50 rounded-lg border border-red-200">
            <div className="flex justify-between items-center">
              <span className="text-sm font-medium text-red-800">❌ Missed Fraud (False Negatives)</span>
              <span className="text-2xl font-bold text-red-600">{selectedData.false_negatives}</span>
            </div>
            <div className="mt-1 text-xs text-red-600">
              {(selectedData.false_negative_rate * 100).toFixed(2)}% of fraud cases missed
            </div>
            <div className="mt-2 h-2 bg-red-200 rounded-full overflow-hidden">
              <div 
                className="h-full bg-red-500 transition-all duration-500"
                style={{ width: `${selectedData.false_negative_rate * 100}%` }}
              />
            </div>
          </div>

          {/* Fraud Detection Rate */}
          <div className="p-4 bg-green-50 rounded-lg border border-green-200">
            <div className="flex justify-between items-center">
              <span className="text-sm font-medium text-green-800">✅ Fraud Detection Rate (Recall)</span>
              <span className="text-2xl font-bold text-green-600">{(selectedData.recall * 100).toFixed(1)}%</span>
            </div>
            <div className="mt-1 text-xs text-green-600">
              {selectedData.true_positives} of {selectedData.true_positives + selectedData.false_negatives} fraud cases detected
            </div>
            <div className="mt-2 h-2 bg-green-200 rounded-full overflow-hidden">
              <div 
                className="h-full bg-green-500 transition-all duration-500"
                style={{ width: `${selectedData.recall * 100}%` }}
              />
            </div>
          </div>

          {/* Precision */}
          <div className="p-4 bg-blue-50 rounded-lg border border-blue-200">
            <div className="flex justify-between items-center">
              <span className="text-sm font-medium text-blue-800">🎯 Precision</span>
              <span className="text-2xl font-bold text-blue-600">{(selectedData.precision * 100).toFixed(1)}%</span>
            </div>
            <div className="mt-1 text-xs text-blue-600">
              Of predicted fraud, {(selectedData.precision * 100).toFixed(1)}% were actual fraud
            </div>
          </div>

          {/* F1 Score if available */}
          {selectedData.f1_score && (
            <div className="p-4 bg-purple-50 rounded-lg border border-purple-200">
              <div className="flex justify-between items-center">
                <span className="text-sm font-medium text-purple-800">⚖️ F1 Score</span>
                <span className="text-2xl font-bold text-purple-600">{(selectedData.f1_score * 100).toFixed(1)}%</span>
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Alert for High False Negatives */}
      {selectedData.false_negative_rate > 0.05 && (
        <div className="mt-4 p-4 bg-yellow-50 border border-yellow-300 rounded-lg">
          <p className="text-sm text-yellow-800">
            <strong>⚠️ Warning:</strong> {(selectedData.false_negative_rate * 100).toFixed(1)}% of fraudulent transactions are being missed!
            Consider lowering the classification threshold or using a model optimized for recall.
          </p>
        </div>
      )}
    </div>
  );
}
