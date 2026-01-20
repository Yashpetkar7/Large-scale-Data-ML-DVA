# ML Visualization Workshop

## Large-Scale Data Visualization for AI Engineers
### Predicting Money Laundered Transactions — Sampling, Aggregation & Model Monitoring

---

## 🎯 Overview

An end-to-end AI engineering workflow demonstrating how sampling and aggregation strategies affect machine learning model performance when working with large-scale imbalanced datasets.

### What's Included

1. **Synthetic Data Generator** — Python script to create 1M+ money laundering transaction records
2. **ML Experimentation Pipeline** — Compare sampling strategies and their impact on model performance
3. **Active Learning Module** — Uncertainty-based intelligent sampling
4. **Real-time Monitoring Dashboard** — Next.js + Tailwind CSS dashboard to visualize results

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Data Generation | Python, NumPy, Pandas |
| ML Pipeline | Scikit-learn, XGBoost |
| Backend API | FastAPI (Python) |
| Frontend Dashboard | Next.js 14, Tailwind CSS, Recharts |
| Containerization | Docker, Docker Compose |

---

## 📁 Project Structure

```
ml-visualization-workshop/
├── docker-compose.yml
├── README.md
│
├── data-generator/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── generate_data.py
│   └── data/
│
├── ml-pipeline/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── src/
│   │   ├── __init__.py
│   │   ├── sampling_strategies.py
│   │   ├── model_training.py
│   │   ├── active_learning.py
│   │   └── utils.py
│   ├── experiments/
│   │   └── run_experiments.py
│   └── results/
│
├── api/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── main.py
│
└── dashboard/
    ├── Dockerfile
    ├── package.json
    ├── tailwind.config.js
    ├── next.config.js
    ├── tsconfig.json
    ├── app/
    │   ├── layout.tsx
    │   ├── page.tsx
    │   ├── globals.css
    │   └── components/
    │       ├── SamplingComparison.tsx
    │       ├── UncertaintyHeatmap.tsx
    │       ├── ModelPerformanceChart.tsx
    │       ├── ConfidenceDistribution.tsx
    │       └── ActiveLearningProgress.tsx
    └── lib/
        └── api.ts
```

---

## 🚀 Quick Start

### Prerequisites

- Docker and Docker Compose installed
- At least 8GB RAM available for containers
- Ports 3000 and 8000 available

### Run Everything

```bash
# Navigate to project directory
cd ml-visualization-workshop

# Build and run all services
docker-compose up --build

# Or run in detached mode
docker-compose up -d --build
```

### Access Points

| Service | URL | Description |
|---------|-----|-------------|
| Dashboard | http://localhost:3000 | Main visualization interface |
| API Docs | http://localhost:8000/docs | FastAPI Swagger documentation |
| API Health | http://localhost:8000 | Health check endpoint |

---

## 📊 Dataset

### Money Laundering Transaction Data

| Feature | Type | Description |
|---------|------|-------------|
| `transaction_id` | string | Unique identifier |
| `timestamp` | datetime | Transaction time (span 1 year) |
| `amount` | float | Transaction amount (USD) |
| `sender_account_age_days` | int | Age of sender's account |
| `receiver_account_age_days` | int | Age of receiver's account |
| `sender_transaction_count_30d` | int | Sender's transactions in last 30 days |
| `is_international` | bool | Cross-border transaction |
| `is_high_risk_country` | bool | Receiver in high-risk jurisdiction |
| `is_laundered` | int | **TARGET** — 1 if money laundering, 0 otherwise |

### Imbalance Ratio

- **Total Records:** 1,000,000 transactions
- **Positive Class (is_laundered=1):** ~1.5% (15,000 records)
- **Negative Class (is_laundered=0):** ~98.5% (985,000 records)

---

## 🧪 Experiments

### Part 1: Sampling Strategy Comparison

Compare how different sampling strategies affect model performance on imbalanced data:

- **Random Sampling**: Naïve approach
- **Stratified Sampling**: Preserve class distribution
- **Cluster-based Sampling**: Ensure feature space coverage

### Part 2: Active Learning with Uncertainty Sampling

Implement uncertainty-based sampling where the model guides data selection:

1. Train baseline model on small sample
2. Identify points where model is most uncertain (high entropy)
3. Add uncertain points to training set
4. Measure performance improvement

---

## 🖥️ Step-by-Step Execution

```bash
# Step 1: Generate data only
docker-compose up data-generator

# Step 2: Run ML experiments
docker-compose up ml-pipeline

# Step 3: Start API and Dashboard
docker-compose up api dashboard
```

---

## 🔧 Management Commands

```bash
# View logs
docker-compose logs -f

# View specific service logs
docker-compose logs -f ml-pipeline

# Stop all services
docker-compose down

# Reset (remove volumes)
docker-compose down -v

# Rebuild specific service
docker-compose build ml-pipeline
```

---

## 📈 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Health check |
| `/api/part1/summary` | GET | Sampling comparison results |
| `/api/part1/detailed/{sample_size}` | GET | Detailed results for sample size |
| `/api/part2/results` | GET | Active learning results |
| `/api/part2/uncertainty` | GET | Uncertainty visualization data |
| `/api/data/stats` | GET | Dataset statistics |
| `/api/data/sample` | GET | Sample transactions |

---

## 📚 Key Takeaways

### Part 1 Insights
- **Random sampling** on imbalanced data leads to poor minority class detection
- **Stratified sampling** preserves class distribution but may miss edge cases
- **Cluster-based sampling** ensures coverage but may oversample dense regions

### Part 2 Insights
- **Active learning** reduces labeling costs by selecting most informative samples
- **Uncertainty sampling** focuses on decision boundaries where the model struggles
- Performance gains diminish after model "saturates" on available information

---

## 🎓 Workshop Information

**Workshop:** Large-Scale Data Visualization for AI Engineers  
**Institution:** SP Jain School of Global Management  
**Program:** MAIB Students

---

## 📝 License

This project is for educational purposes.
