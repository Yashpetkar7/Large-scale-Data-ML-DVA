const API_BASE = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

// ============ Type Definitions ============

export interface SamplingResult {
  sampling_strategy: string;
  sample_size: number;
  training_samples: number;
  accuracy: number;
  precision: number;
  recall: number;
  f1_score: number;
  roc_auc: number;
  average_precision: number;
  training_time_seconds: number;
  false_negatives?: number;
  false_positives?: number;
  true_positives?: number;
  true_negatives?: number;
  false_negative_rate?: number;
  fraud_detection_rate?: number;
}

export interface ActiveLearningResult {
  iteration: number;
  training_samples: number;
  pool_remaining: number;
  sampling_method: string;
  f1_score: number;
  roc_auc: number;
  precision: number;
  recall: number;
  training_time: number;
  class_1_in_train: number;
  class_1_ratio: number;
  avg_entropy_selected?: number;
  false_negatives?: number;
  false_positives?: number;
  true_positives?: number;
  true_negatives?: number;
  false_negative_rate?: number;
  fraud_detection_rate?: number;
}

export interface ConfusionMatrixData {
  sample_size?: number;
  sampling_strategy?: string;
  model_name: string;
  iteration?: number;
  training_samples?: number;
  true_negatives: number;
  false_positives: number;
  false_negatives: number;
  true_positives: number;
  false_negative_rate: number;
  false_positive_rate: number;
  fraud_detection_rate: number;
  precision: number;
  recall: number;
  f1_score?: number;
  roc_auc?: number;
  threshold_used?: number;
}

export interface FeatureImportance {
  sample_size: number;
  sampling_strategy?: string;
  model_name: string;
  feature: string;
  feature_name: string;
  importance: number;
}

export interface ModelComparisonResult {
  model_name: string;
  sample_size: number;
  training_samples: number;
  test_samples: number;
  training_time_seconds: number;
  threshold_used: number;
  accuracy: number;
  precision: number;
  recall: number;
  f1_score: number;
  roc_auc: number;
  average_precision: number;
  true_negatives: number;
  false_positives: number;
  false_negatives: number;
  true_positives: number;
  false_negative_rate: number;
  false_positive_rate: number;
  fraud_detection_rate: number;
}

export interface BestModelScore {
  model: string;
  value: number;
}

export interface BestModels {
  best_recall: BestModelScore;
  best_f1: BestModelScore;
  lowest_false_negatives: BestModelScore;
}

export interface UncertaintyPoint {
  amount: number;
  entropy: number;
  iteration: number;
  is_high_risk_country: number;
  sender_account_age_days: number;
}

export interface DataStats {
  total_records: number;
  features: number;
  class_distribution: { [key: string]: number };
  fraud_rate: number;
  fraud_count: number;
  legitimate_count: number;
  amount_stats: {
    mean: number;
    median: number;
    max: number;
    min: number;
  };
  date_range: {
    start: string;
    end: string;
  };
}

// ============ Part 1: Sampling Comparison ============

export async function fetchPart1Summary(): Promise<SamplingResult[]> {
  const res = await fetch(`${API_BASE}/api/part1/summary`);
  if (!res.ok) throw new Error('Failed to fetch Part 1 summary');
  return res.json();
}

export async function fetchPart1ConfusionMatrices(): Promise<ConfusionMatrixData[]> {
  const res = await fetch(`${API_BASE}/api/part1/confusion-matrices`);
  if (!res.ok) throw new Error('Failed to fetch Part 1 confusion matrices');
  return res.json();
}

export async function fetchPart1FeatureImportance(): Promise<FeatureImportance[]> {
  const res = await fetch(`${API_BASE}/api/part1/feature-importance`);
  if (!res.ok) throw new Error('Failed to fetch Part 1 feature importance');
  return res.json();
}

// ============ Part 2: Active Learning ============

export async function fetchPart2Results(): Promise<ActiveLearningResult[]> {
  const res = await fetch(`${API_BASE}/api/part2/results`);
  if (!res.ok) throw new Error('Failed to fetch Part 2 results');
  return res.json();
}

export async function fetchPart2ConfusionMatrices(): Promise<ConfusionMatrixData[]> {
  const res = await fetch(`${API_BASE}/api/part2/confusion-matrices`);
  if (!res.ok) throw new Error('Failed to fetch Part 2 confusion matrices');
  return res.json();
}

export async function fetchUncertaintyData(iteration?: number): Promise<UncertaintyPoint[]> {
  const url = iteration !== undefined 
    ? `${API_BASE}/api/part2/uncertainty?iteration=${iteration}`
    : `${API_BASE}/api/part2/uncertainty`;
  const res = await fetch(url);
  if (!res.ok) throw new Error('Failed to fetch uncertainty data');
  return res.json();
}

// ============ Part 3: Multi-Model Comparison ============

export async function fetchModelComparison(): Promise<ModelComparisonResult[]> {
  const res = await fetch(`${API_BASE}/api/part3/model-comparison`);
  if (!res.ok) throw new Error('Failed to fetch model comparison');
  return res.json();
}

export async function fetchPart3ConfusionMatrices(): Promise<ConfusionMatrixData[]> {
  const res = await fetch(`${API_BASE}/api/part3/confusion-matrices`);
  if (!res.ok) throw new Error('Failed to fetch Part 3 confusion matrices');
  return res.json();
}

export async function fetchPart3FeatureImportance(): Promise<FeatureImportance[]> {
  const res = await fetch(`${API_BASE}/api/part3/feature-importance`);
  if (!res.ok) throw new Error('Failed to fetch Part 3 feature importance');
  return res.json();
}

export async function fetchBestModels(): Promise<BestModels> {
  const res = await fetch(`${API_BASE}/api/part3/best-models`);
  if (!res.ok) throw new Error('Failed to fetch best models');
  return res.json();
}

// ============ Data Stats ============

export async function fetchDataStats(): Promise<DataStats> {
  const res = await fetch(`${API_BASE}/api/data/stats`);
  if (!res.ok) throw new Error('Failed to fetch data stats');
  return res.json();
}
