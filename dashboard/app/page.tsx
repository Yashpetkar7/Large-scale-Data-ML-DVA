'use client';

import { useState, useEffect } from 'react';
import { SamplingComparison } from './components/SamplingComparison';
import { ActiveLearningProgress } from './components/ActiveLearningProgress';
import { UncertaintyHeatmap } from './components/UncertaintyHeatmap';
import { ConfidenceDistribution } from './components/ConfidenceDistribution';
import { ModelPerformanceChart } from './components/ModelPerformanceChart';
import { ConfusionMatrixChart } from './components/ConfusionMatrixChart';
import { FeatureImportanceChart } from './components/FeatureImportanceChart';
import { AlgorithmComparison } from './components/AlgorithmComparison';
import { 
  fetchPart1Summary, 
  fetchPart2Results, 
  fetchUncertaintyData,
  fetchDataStats,
  fetchPart1ConfusionMatrices,
  fetchPart1FeatureImportance,
  fetchPart2ConfusionMatrices,
  fetchModelComparison,
  fetchPart3ConfusionMatrices,
  fetchPart3FeatureImportance,
  fetchBestModels,
  SamplingResult,
  ActiveLearningResult,
  UncertaintyPoint,
  DataStats,
  ConfusionMatrixData,
  FeatureImportance,
  ModelComparisonResult,
  BestModels
} from '@/lib/api';
import { Database, Brain, Target, TrendingUp, BarChart3, AlertTriangle, CheckCircle } from 'lucide-react';

export default function Home() {
  const [activeTab, setActiveTab] = useState<'part1' | 'part2' | 'part3'>('part1');
  const [part1Data, setPart1Data] = useState<SamplingResult[]>([]);
  const [part2Data, setPart2Data] = useState<ActiveLearningResult[]>([]);
  const [uncertaintyData, setUncertaintyData] = useState<UncertaintyPoint[]>([]);
  const [dataStats, setDataStats] = useState<DataStats | null>(null);
  
  // New state for confusion matrices and feature importance
  const [part1ConfusionMatrices, setPart1ConfusionMatrices] = useState<ConfusionMatrixData[]>([]);
  const [part1FeatureImportance, setPart1FeatureImportance] = useState<FeatureImportance[]>([]);
  const [part2ConfusionMatrices, setPart2ConfusionMatrices] = useState<ConfusionMatrixData[]>([]);
  const [modelComparison, setModelComparison] = useState<ModelComparisonResult[]>([]);
  const [part3ConfusionMatrices, setPart3ConfusionMatrices] = useState<ConfusionMatrixData[]>([]);
  const [part3FeatureImportance, setPart3FeatureImportance] = useState<FeatureImportance[]>([]);
  const [bestModels, setBestModels] = useState<BestModels | null>(null);
  
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    async function loadData() {
      try {
        setLoading(true);
        
        // Load basic data first
        const [stats, p1, p2, uncertainty] = await Promise.all([
          fetchDataStats(),
          fetchPart1Summary(),
          fetchPart2Results(),
          fetchUncertaintyData()
        ]);
        
        setDataStats(stats);
        setPart1Data(p1);
        setPart2Data(p2);
        setUncertaintyData(uncertainty);
        
        // Load additional data (don't fail if not available)
        try {
          const [p1cm, p1fi, p2cm, modelComp, p3cm, p3fi, best] = await Promise.all([
            fetchPart1ConfusionMatrices().catch(() => []),
            fetchPart1FeatureImportance().catch(() => []),
            fetchPart2ConfusionMatrices().catch(() => []),
            fetchModelComparison().catch(() => []),
            fetchPart3ConfusionMatrices().catch(() => []),
            fetchPart3FeatureImportance().catch(() => []),
            fetchBestModels().catch(() => null)
          ]);
          
          setPart1ConfusionMatrices(p1cm);
          setPart1FeatureImportance(p1fi);
          setPart2ConfusionMatrices(p2cm);
          setModelComparison(modelComp);
          setPart3ConfusionMatrices(p3cm);
          setPart3FeatureImportance(p3fi);
          setBestModels(best);
        } catch (e) {
          console.warn('Some additional data not available:', e);
        }
        
        setError(null);
      } catch (err) {
        setError('Failed to load data. Make sure experiments have been run.');
        console.error(err);
      } finally {
        setLoading(false);
      }
    }
    loadData();
  }, []);

  // Calculate summary stats
  const totalFraudCaught = modelComparison.length > 0 
    ? Math.max(...modelComparison.map(m => m.true_positives || 0))
    : 0;
  const lowestMissedFraud = modelComparison.length > 0 
    ? Math.min(...modelComparison.map(m => m.false_negatives))
    : 0;
  const bestRecall = modelComparison.length > 0 
    ? Math.max(...modelComparison.map(m => m.recall))
    : 0;

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-gray-50 to-gray-100">
        <div className="text-center">
          <div className="relative">
            <div className="animate-spin rounded-full h-16 w-16 border-4 border-primary-200 border-t-primary-600 mx-auto"></div>
            <div className="absolute inset-0 flex items-center justify-center">
              <Brain className="h-6 w-6 text-primary-600" />
            </div>
          </div>
          <p className="mt-4 text-gray-600 font-medium">Loading ML experiments...</p>
          <p className="text-sm text-gray-400 mt-1">Analyzing fraud detection models</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-gray-50 to-gray-100">
        <div className="card max-w-md text-center">
          <div className="text-red-500 mb-4">
            <AlertTriangle className="h-12 w-12 mx-auto" />
          </div>
          <h2 className="text-xl font-semibold text-gray-800 mb-2">Data Not Available</h2>
          <p className="text-gray-600">{error}</p>
          <p className="text-sm text-gray-500 mt-4">
            Run the experiments first using: <code className="bg-gray-100 px-2 py-1 rounded">docker-compose up</code>
          </p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-2xl font-bold bg-gradient-to-r from-primary-600 to-indigo-600 bg-clip-text text-transparent">
                🔍 Fraud Detection ML Dashboard
              </h1>
              <p className="text-sm text-gray-500 mt-1">
                Comparing {modelComparison.length || 8} Classification Algorithms for Money Laundering Detection
              </p>
            </div>
            
            {/* Stats Pills */}
            <div className="flex gap-3">
              {dataStats && (
                <>
                  <div className="flex items-center gap-2 bg-gray-100 px-3 py-1.5 rounded-full">
                    <Database className="h-4 w-4 text-gray-500" />
                    <span className="text-sm font-medium">{(dataStats.total_records / 1000000).toFixed(1)}M records</span>
                  </div>
                  <div className="flex items-center gap-2 bg-red-50 px-3 py-1.5 rounded-full">
                    <AlertTriangle className="h-4 w-4 text-red-500" />
                    <span className="text-sm font-medium text-red-700">{dataStats.fraud_rate}% fraud rate</span>
                  </div>
                </>
              )}
              {bestRecall > 0 && (
                <div className="flex items-center gap-2 bg-green-50 px-3 py-1.5 rounded-full">
                  <CheckCircle className="h-4 w-4 text-green-500" />
                  <span className="text-sm font-medium text-green-700">{(bestRecall * 100).toFixed(1)}% best recall</span>
                </div>
              )}
            </div>
          </div>
        </div>
      </header>

      {/* Tab Navigation */}
      <div className="bg-white border-b border-gray-200 sticky top-0 z-10 shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <nav className="flex gap-8">
            <button
              onClick={() => setActiveTab('part1')}
              className={`py-4 px-1 border-b-2 font-medium text-sm transition-colors ${
                activeTab === 'part1'
                  ? 'border-primary-500 text-primary-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              <Brain className="h-4 w-4 inline mr-2" />
              Part 1: Sampling Strategies
            </button>
            <button
              onClick={() => setActiveTab('part2')}
              className={`py-4 px-1 border-b-2 font-medium text-sm transition-colors ${
                activeTab === 'part2'
                  ? 'border-primary-500 text-primary-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              <TrendingUp className="h-4 w-4 inline mr-2" />
              Part 2: Active Learning
            </button>
            <button
              onClick={() => setActiveTab('part3')}
              className={`py-4 px-1 border-b-2 font-medium text-sm transition-colors ${
                activeTab === 'part3'
                  ? 'border-primary-500 text-primary-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              <BarChart3 className="h-4 w-4 inline mr-2" />
              Part 3: Model Comparison
            </button>
          </nav>
        </div>
      </div>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {activeTab === 'part1' && (
          <div className="space-y-8">
            {/* Part 1 Content */}
            <section>
              <h2 className="text-xl font-semibold text-gray-800 mb-4">
                📊 Sampling Strategy Comparison
              </h2>
              <p className="text-gray-600 mb-6">
                Compare how random, stratified, and cluster-based sampling affect model performance on imbalanced data.
              </p>
              <SamplingComparison data={part1Data} />
            </section>

            <section>
              <h2 className="text-xl font-semibold text-gray-800 mb-4">
                📈 Performance Metrics by Sample Size
              </h2>
              <ModelPerformanceChart data={part1Data} />
            </section>

            {/* Confusion Matrix for Part 1 */}
            {part1ConfusionMatrices.length > 0 && (
              <section>
                <h2 className="text-xl font-semibold text-gray-800 mb-4">
                  🎯 Confusion Matrix Analysis
                </h2>
                <p className="text-gray-600 mb-6">
                  Detailed breakdown of predictions: True/False Positives and Negatives. 
                  <span className="text-red-600 font-medium"> Red cells show missed fraud cases (False Negatives).</span>
                </p>
                <ConfusionMatrixChart data={part1ConfusionMatrices} title="Confusion Matrix by Sampling Strategy" />
              </section>
            )}

            {/* Feature Importance for Part 1 */}
            {part1FeatureImportance.length > 0 && (
              <section>
                <h2 className="text-xl font-semibold text-gray-800 mb-4">
                  🏆 Feature Importance
                </h2>
                <p className="text-gray-600 mb-6">
                  Which features contribute most to fraud detection? Understanding feature importance helps explain model decisions.
                </p>
                <FeatureImportanceChart data={part1FeatureImportance} title="Feature Importance Ranking" />
              </section>
            )}
          </div>
        )}

        {activeTab === 'part2' && (
          <div className="space-y-8">
            {/* Part 2 Content */}
            <section>
              <h2 className="text-xl font-semibold text-gray-800 mb-4">
                🤖 Active Learning Progress
              </h2>
              <p className="text-gray-600 mb-6">
                See how uncertainty-based sampling improves model performance compared to random sampling.
              </p>
              <ActiveLearningProgress data={part2Data} />
            </section>

            <section>
              <h2 className="text-xl font-semibold text-gray-800 mb-4">
                🌡️ Uncertainty Distribution
              </h2>
              <p className="text-gray-600 mb-6">
                Visualize where the model is most uncertain — high entropy regions indicate decision boundaries.
              </p>
              <UncertaintyHeatmap data={uncertaintyData} />
            </section>

            <section>
              <h2 className="text-xl font-semibold text-gray-800 mb-4">
                📉 Confidence Distribution Over Iterations
              </h2>
              <ConfidenceDistribution data={part2Data} />
            </section>

            {/* Confusion Matrix for Part 2 - Per Iteration */}
            {part2ConfusionMatrices.length > 0 && (
              <section>
                <h2 className="text-xl font-semibold text-gray-800 mb-4">
                  🎯 Confusion Matrix by Iteration
                </h2>
                <p className="text-gray-600 mb-6">
                  Track how the confusion matrix changes as active learning progresses. 
                  Watch False Negatives decrease as the model learns from uncertain samples.
                </p>
                <ConfusionMatrixChart 
                  data={part2ConfusionMatrices} 
                  title="Active Learning Confusion Matrix" 
                  showIterations={true}
                />
              </section>
            )}
          </div>
        )}

        {activeTab === 'part3' && (
          <div className="space-y-8">
            {/* Part 3: Model Comparison */}
            
            {/* Hero Stats */}
            <section className="grid grid-cols-1 md:grid-cols-3 gap-6">
              <div className="card bg-gradient-to-br from-green-50 to-green-100 border-green-200">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-green-600 font-medium">Best Fraud Detection Rate</p>
                    <p className="text-3xl font-bold text-green-700">{(bestRecall * 100).toFixed(1)}%</p>
                  </div>
                  <CheckCircle className="h-12 w-12 text-green-500 opacity-50" />
                </div>
              </div>
              
              <div className="card bg-gradient-to-br from-red-50 to-red-100 border-red-200">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-red-600 font-medium">Lowest Missed Fraud</p>
                    <p className="text-3xl font-bold text-red-700">{lowestMissedFraud}</p>
                    <p className="text-xs text-red-500">False Negatives</p>
                  </div>
                  <AlertTriangle className="h-12 w-12 text-red-500 opacity-50" />
                </div>
              </div>
              
              <div className="card bg-gradient-to-br from-blue-50 to-blue-100 border-blue-200">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-blue-600 font-medium">Models Compared</p>
                    <p className="text-3xl font-bold text-blue-700">{modelComparison.length || 8}</p>
                    <p className="text-xs text-blue-500">Algorithms</p>
                  </div>
                  <BarChart3 className="h-12 w-12 text-blue-500 opacity-50" />
                </div>
              </div>
            </section>

            {/* Algorithm Comparison Table */}
            {modelComparison.length > 0 && (
              <section>
                <h2 className="text-xl font-semibold text-gray-800 mb-4">
                  🏆 Algorithm Comparison
                </h2>
                <p className="text-gray-600 mb-6">
                  Compare 8 classification algorithms ranked by recall (fraud detection rate). 
                  For fraud detection, <span className="text-red-600 font-medium">minimizing False Negatives</span> is critical.
                </p>
                <AlgorithmComparison 
                  data={modelComparison} 
                  bestModels={bestModels || undefined}
                  title="8 Algorithms - Fraud Detection Performance" 
                />
              </section>
            )}

            {/* Confusion Matrix for Part 3 */}
            {part3ConfusionMatrices.length > 0 && (
              <section>
                <h2 className="text-xl font-semibold text-gray-800 mb-4">
                  🎯 Confusion Matrix Comparison
                </h2>
                <p className="text-gray-600 mb-6">
                  Compare confusion matrices across all algorithms. Select different models to see how they classify fraud.
                </p>
                <ConfusionMatrixChart 
                  data={part3ConfusionMatrices} 
                  title="Confusion Matrix by Algorithm" 
                />
              </section>
            )}

            {/* Feature Importance for Part 3 */}
            {part3FeatureImportance.length > 0 && (
              <section>
                <h2 className="text-xl font-semibold text-gray-800 mb-4">
                  📊 Feature Importance by Model
                </h2>
                <p className="text-gray-600 mb-6">
                  Compare which features each algorithm considers most important for fraud detection.
                </p>
                <FeatureImportanceChart 
                  data={part3FeatureImportance} 
                  title="Feature Importance Comparison"
                  maxFeatures={12}
                />
              </section>
            )}

            {/* Recommendations */}
            <section className="card bg-gradient-to-br from-indigo-50 to-purple-50 border-indigo-200">
              <h3 className="text-lg font-semibold text-indigo-800 mb-4">
                💡 Recommendations for Production
              </h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div>
                  <h4 className="font-medium text-indigo-700 mb-2">For Maximum Fraud Detection:</h4>
                  <ul className="text-sm text-indigo-600 space-y-1">
                    <li>• Use the model with highest recall</li>
                    <li>• Lower classification threshold (e.g., 0.3 instead of 0.5)</li>
                    <li>• Accept more false positives to catch all fraud</li>
                    <li>• Implement manual review for flagged transactions</li>
                  </ul>
                </div>
                <div>
                  <h4 className="font-medium text-indigo-700 mb-2">For Balanced Performance:</h4>
                  <ul className="text-sm text-indigo-600 space-y-1">
                    <li>• Use the model with highest F1 score</li>
                    <li>• Balance between precision and recall</li>
                    <li>• Use ensemble methods for robustness</li>
                    <li>• Regularly retrain with new fraud patterns</li>
                  </ul>
                </div>
              </div>
            </section>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-gray-200 mt-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <p className="text-sm text-gray-500 text-center">
            🎓 Workshop: Large-Scale Data Visualization for AI Engineers | SP Jain School of Global Management
          </p>
        </div>
      </footer>
    </div>
  );
}
