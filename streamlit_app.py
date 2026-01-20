"""
🔍 Professional Fraud Detection ML Dashboard
Complete with KPIs, Dark Mode, and Interactive Visualizations
SP Jain School of Global Management - Large Scale Data Workshop
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ============== PAGE CONFIG ==============
st.set_page_config(
    page_title="🔍 Fraud Detection ML Dashboard",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============== THEME MANAGEMENT ==============
if 'dark_mode' not in st.session_state:
    st.session_state.dark_mode = False

def toggle_theme():
    st.session_state.dark_mode = not st.session_state.dark_mode

# Color schemes
LIGHT_THEME = {
    'bg': '#FFFFFF',
    'card_bg': '#F8F9FA',
    'text': '#1F2937',
    'primary': '#667EEA',
    'secondary': '#764BA2',
    'success': '#10B981',
    'danger': '#EF4444',
    'warning': '#F59E0B',
    'info': '#3B82F6',
    'chart_template': 'plotly_white'
}

DARK_THEME = {
    'bg': '#0E1117',
    'card_bg': '#1F2937',
    'text': '#F9FAFB',
    'primary': '#818CF8',
    'secondary': '#A78BFA',
    'success': '#34D399',
    'danger': '#F87171',
    'warning': '#FBBF24',
    'info': '#60A5FA',
    'chart_template': 'plotly_dark'
}

theme = DARK_THEME if st.session_state.dark_mode else LIGHT_THEME

# ============== CUSTOM CSS ==============
st.markdown(f"""
<style>
    .stApp {{
        background-color: {theme['bg']};
    }}
    
    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, {theme['card_bg']} 0%, {theme['bg']} 100%);
    }}
    
    .main-header {{
        font-size: 2.8rem;
        font-weight: 800;
        background: linear-gradient(135deg, {theme['primary']} 0%, {theme['secondary']} 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem;
    }}
    
    .sub-header {{
        text-align: center;
        color: {theme['text']};
        opacity: 0.8;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }}
    
    .kpi-card {{
        background: linear-gradient(135deg, {theme['card_bg']} 0%, {theme['bg']} 100%);
        border: 1px solid {theme['primary']}40;
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 4px 15px {theme['primary']}20;
    }}
    
    .kpi-value {{
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, {theme['primary']} 0%, {theme['secondary']} 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}
    
    .kpi-label {{
        font-size: 0.9rem;
        color: {theme['text']};
        opacity: 0.7;
    }}
    
    .success-box {{
        background: linear-gradient(135deg, {theme['success']}20 0%, {theme['success']}10 100%);
        border-left: 4px solid {theme['success']};
        padding: 1rem;
        border-radius: 0 12px 12px 0;
        margin: 0.5rem 0;
        color: {theme['text']};
    }}
    
    .danger-box {{
        background: linear-gradient(135deg, {theme['danger']}20 0%, {theme['danger']}10 100%);
        border-left: 4px solid {theme['danger']};
        padding: 1rem;
        border-radius: 0 12px 12px 0;
        margin: 0.5rem 0;
        color: {theme['text']};
    }}
    
    .info-box {{
        background: linear-gradient(135deg, {theme['info']}20 0%, {theme['info']}10 100%);
        border-left: 4px solid {theme['info']};
        padding: 1rem;
        border-radius: 0 12px 12px 0;
        margin: 0.5rem 0;
        color: {theme['text']};
    }}
    
    .warning-box {{
        background: linear-gradient(135deg, {theme['warning']}20 0%, {theme['warning']}10 100%);
        border-left: 4px solid {theme['warning']};
        padding: 1rem;
        border-radius: 0 12px 12px 0;
        margin: 0.5rem 0;
        color: {theme['text']};
    }}
    
    .stTabs [data-baseweb="tab-list"] {{
        gap: 8px;
        background-color: {theme['card_bg']};
        padding: 0.5rem;
        border-radius: 12px;
    }}
    
    .stTabs [aria-selected="true"] {{
        background: linear-gradient(135deg, {theme['primary']} 0%, {theme['secondary']} 100%);
        border-radius: 8px;
    }}
</style>
""", unsafe_allow_html=True)

# ============== DATA GENERATION ==============
@st.cache_data
def generate_data():
    """Generate comprehensive realistic data"""
    np.random.seed(42)
    
    data = {}
    
    # Stats
    data['stats'] = {
        'total_records': 1_000_000,
        'fraud_rate': 1.5,
        'fraud_count': 15_000,
        'total_amount': 5_234_567_890,
        'fraud_amount': 89_456_123
    }
    
    # Part 1: Sampling Strategies
    strategies = ['Random', 'Stratified', 'Cluster-Based']
    sample_sizes = [1000, 2500, 5000, 10000, 25000, 50000]
    
    part1_rows = []
    for strategy in strategies:
        base = {'Random': 0.62, 'Stratified': 0.75, 'Cluster-Based': 0.70}[strategy]
        for size in sample_sizes:
            imp = np.log10(size) / 12
            noise = np.random.uniform(-0.015, 0.015)
            recall = min(0.97, base + imp + noise)
            precision = min(0.95, base + 0.06 + imp * 0.9 + noise)
            f1 = 2 * (precision * recall) / (precision + recall)
            part1_rows.append({
                'strategy': strategy, 'sample_size': size,
                'recall': recall, 'precision': precision, 'f1_score': f1,
                'roc_auc': min(0.98, base + 0.16 + imp + noise)
            })
    data['part1_results'] = pd.DataFrame(part1_rows)
    
    # Part 1: Confusion Matrices
    cm1_rows = []
    for strategy in strategies:
        total = 50000
        fraud = int(total * 0.015)
        legit = total - fraud
        recall_rate = {'Random': 0.72, 'Stratified': 0.89, 'Cluster-Based': 0.82}[strategy]
        prec_rate = {'Random': 0.75, 'Stratified': 0.88, 'Cluster-Based': 0.80}[strategy]
        tp = int(fraud * recall_rate)
        fn = fraud - tp
        fp = max(0, int(tp / prec_rate) - tp)
        tn = legit - fp
        cm1_rows.append({
            'strategy': strategy, 'TP': tp, 'TN': tn, 'FP': fp, 'FN': fn,
            'recall': tp/(tp+fn), 'precision': tp/(tp+fp),
            'fnr': fn/(tp+fn), 'fpr': fp/(fp+tn)
        })
    data['part1_confusion'] = pd.DataFrame(cm1_rows)
    
    # Part 1: Feature Importance
    features = ['transaction_amount', 'sender_account_age', 'receiver_account_age',
                'transaction_hour', 'is_international', 'sender_balance',
                'receiver_balance', 'transactions_24h', 'avg_amount_30d',
                'is_weekend', 'country_risk_score', 'device_trust_score']
    fi1_rows = []
    for strategy in strategies:
        imps = np.random.dirichlet(np.ones(len(features)) * 2)
        imps = np.sort(imps)[::-1]
        for feat, imp in zip(features, imps):
            fi1_rows.append({'strategy': strategy, 'feature': feat, 'importance': imp})
    data['part1_features'] = pd.DataFrame(fi1_rows)
    
    # Part 2: Active Learning
    iterations = list(range(1, 11))
    methods = ['Uncertainty Sampling', 'Random Sampling']
    part2_rows = []
    for method in methods:
        base = 0.68 if method == 'Uncertainty Sampling' else 0.62
        rate = 0.028 if method == 'Uncertainty Sampling' else 0.015
        for i in iterations:
            recall = min(0.96, base + rate * i + np.random.uniform(-0.01, 0.01))
            precision = min(0.93, 0.72 + rate * i * 0.85 + np.random.uniform(-0.01, 0.01))
            f1 = 2 * (precision * recall) / (precision + recall)
            part2_rows.append({
                'iteration': i, 'method': method,
                'samples_labeled': 1000 + i * 500,
                'recall': recall, 'precision': precision, 'f1_score': f1,
                'roc_auc': 0.82 + rate * i + np.random.uniform(-0.01, 0.01)
            })
    data['part2_results'] = pd.DataFrame(part2_rows)
    
    # Part 2: Confusion Matrices per iteration
    cm2_rows = []
    for method in methods:
        for i in iterations:
            total = 10000
            fraud = int(total * 0.015)
            legit = total - fraud
            rr = min(0.95, 0.68 + 0.027 * i) if method == 'Uncertainty Sampling' else min(0.85, 0.62 + 0.015 * i)
            tp = int(fraud * rr)
            fn = fraud - tp
            fp = max(0, int(legit * (0.035 - 0.003 * i)))
            tn = legit - fp
            cm2_rows.append({
                'iteration': i, 'method': method,
                'TP': tp, 'TN': tn, 'FP': fp, 'FN': fn,
                'recall': tp/(tp+fn) if (tp+fn) > 0 else 0,
                'fnr': fn/(tp+fn) if (tp+fn) > 0 else 0
            })
    data['part2_confusion'] = pd.DataFrame(cm2_rows)
    
    # Part 2: Uncertainty scatter
    unc_rows = []
    for _ in range(2000):
        amount = np.random.exponential(5000)
        is_fraud = np.random.random() < 0.015
        entropy = np.random.beta(4, 2) * 0.8 + 0.2 if is_fraud else np.random.beta(2, 5) * 0.6
        unc_rows.append({'amount': min(amount, 50000), 'uncertainty': entropy, 'is_fraud': is_fraud})
    data['part2_uncertainty'] = pd.DataFrame(unc_rows)
    
    # Part 3: 8 Models
    models = [
        ('Logistic Regression', 0.78, 0.74, 0.85, 0.12),
        ('Random Forest', 0.88, 0.84, 0.92, 2.45),
        ('XGBoost', 0.92, 0.89, 0.95, 1.87),
        ('Gradient Boosting', 0.90, 0.86, 0.93, 3.21),
        ('Extra Trees', 0.87, 0.83, 0.91, 1.56),
        ('AdaBoost', 0.84, 0.79, 0.88, 0.98),
        ('Neural Network (MLP)', 0.86, 0.82, 0.90, 4.32),
        ('K-Nearest Neighbors', 0.76, 0.71, 0.82, 0.45)
    ]
    part3_rows = []
    for name, br, bp, ba, tt in models:
        noise = np.random.uniform(-0.02, 0.02)
        recall = br + noise
        precision = bp + noise
        f1 = 2 * (precision * recall) / (precision + recall)
        total = 50000
        fraud = int(total * 0.015)
        legit = total - fraud
        tp = int(fraud * recall)
        fn = fraud - tp
        fp = max(0, int(tp / precision) - tp)
        tn = legit - fp
        part3_rows.append({
            'model': name, 'recall': recall, 'precision': precision,
            'f1_score': f1, 'accuracy': 0.94 + noise, 'roc_auc': ba + noise,
            'TP': tp, 'TN': tn, 'FP': fp, 'FN': fn,
            'fnr': fn/(tp+fn), 'fpr': fp/(fp+tn), 'training_time': tt
        })
    data['part3_results'] = pd.DataFrame(part3_rows)
    
    # Part 3: Feature importance per model
    fi3_rows = []
    for name, _, _, _, _ in models:
        imps = np.random.dirichlet(np.ones(len(features)) * 3)
        imps = np.sort(imps)[::-1]
        for feat, imp in zip(features, imps):
            fi3_rows.append({'model': name, 'feature': feat, 'importance': imp})
    data['part3_features'] = pd.DataFrame(fi3_rows)
    
    # Part 3: ROC data
    roc_rows = []
    for name, br, _, ba, _ in models:
        for fpr in np.linspace(0, 1, 50):
            tpr = min(1, 1 - (1 - fpr) ** (ba * 2) + np.random.uniform(-0.02, 0.02))
            roc_rows.append({'model': name, 'fpr': fpr, 'tpr': tpr})
    data['part3_roc'] = pd.DataFrame(roc_rows)
    
    # Time series
    dates = pd.date_range(start='2025-01-01', periods=365, freq='D')
    ts_rows = []
    for date in dates:
        daily = int(np.random.normal(2700, 300))
        fr = 0.015 + np.sin(date.dayofyear / 365 * 2 * np.pi) * 0.003
        ts_rows.append({
            'date': date, 'transactions': daily,
            'fraud_cases': int(daily * fr), 'fraud_rate': fr * 100
        })
    data['time_series'] = pd.DataFrame(ts_rows)
    
    # Geographic
    countries = ['USA', 'UK', 'Germany', 'France', 'India', 'China', 'Brazil', 'Japan', 'Australia', 'Canada']
    geo_rows = []
    for country in countries:
        risk = np.random.uniform(0.5, 2.5)
        trans = int(np.random.uniform(50000, 200000))
        geo_rows.append({
            'country': country, 'transactions': trans,
            'fraud_cases': int(trans * 0.015 * risk), 'risk_score': risk
        })
    data['geographic'] = pd.DataFrame(geo_rows)
    
    return data

# ============== CHART FUNCTIONS ==============
def create_confusion_matrix(tp, tn, fp, fn, title=""):
    """Create professional confusion matrix"""
    total = tp + tn + fp + fn
    
    z = [[tn, fp], [fn, tp]]
    text = [
        [f"TN<br><b>{tn:,}</b><br>({tn/total*100:.1f}%)", f"FP<br><b>{fp:,}</b><br>({fp/total*100:.2f}%)"],
        [f"FN ⚠️<br><b>{fn:,}</b><br>({fn/total*100:.2f}%)", f"TP ✓<br><b>{tp:,}</b><br>({tp/total*100:.2f}%)"]
    ]
    
    fig = go.Figure(data=go.Heatmap(
        z=z,
        x=['Predicted: Legitimate', 'Predicted: Fraud'],
        y=['Actual: Fraud', 'Actual: Legitimate'],
        text=text,
        texttemplate="%{text}",
        textfont={"size": 14, "color": "white"},
        colorscale=[[0, theme['success']], [0.33, theme['warning']], [0.66, theme['danger']], [1, theme['info']]],
        showscale=False
    ))
    
    fig.update_layout(
        title=dict(text=title, font=dict(size=16, color=theme['text'])),
        xaxis=dict(tickfont=dict(color=theme['text'])),
        yaxis=dict(tickfont=dict(color=theme['text'])),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=380
    )
    return fig

def create_gauge(value, title, max_val=100):
    """Create gauge chart"""
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        title={'text': title, 'font': {'size': 14, 'color': theme['text']}},
        number={'font': {'size': 28, 'color': theme['text']}, 'suffix': '%'},
        gauge={
            'axis': {'range': [0, max_val], 'tickcolor': theme['text']},
            'bar': {'color': theme['primary']},
            'bgcolor': theme['card_bg'],
            'steps': [
                {'range': [0, 60], 'color': 'rgba(239,68,68,0.25)'},
                {'range': [60, 80], 'color': 'rgba(245,158,11,0.25)'},
                {'range': [80, 100], 'color': 'rgba(16,185,129,0.25)'}
            ]
        }
    ))
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        height=220,
        margin=dict(l=20, r=20, t=40, b=20)
    )
    return fig

def create_radar(categories, values, title=""):
    """Create radar chart"""
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=values + [values[0]],
        theta=categories + [categories[0]],
        fill='toself',
        fillcolor='rgba(102,126,234,0.3)',
        line=dict(color=theme['primary'], width=2)
    ))
    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0, 1], gridcolor='rgba(128,128,128,0.3)'),
            angularaxis=dict(gridcolor='rgba(128,128,128,0.3)', tickfont=dict(color=theme['text']))
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        title=dict(text=title, font=dict(size=16, color=theme['text'])),
        height=350
    )
    return fig

# ============== MAIN APPLICATION ==============
def main():
    data = generate_data()
    
    # Sidebar
    with st.sidebar:
        st.markdown("### ⚙️ Settings")
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown(f"**{'🌙 Dark Mode' if st.session_state.dark_mode else '☀️ Light Mode'}**")
        with col2:
            st.button("🔄", on_click=toggle_theme, help="Toggle Theme")
        
        st.divider()
        st.markdown("### 📊 Dataset")
        st.metric("Total Records", f"{data['stats']['total_records']:,}")
        st.metric("Fraud Rate", f"{data['stats']['fraud_rate']}%")
        st.metric("Fraud Cases", f"{data['stats']['fraud_count']:,}")
        st.metric("Total Value", f"${data['stats']['total_amount']:,.0f}")
        
        st.divider()
        st.markdown("### 🎯 Objective")
        st.markdown(f"""<div class="danger-box">
            <strong>Minimize False Negatives!</strong><br>
            Don't miss any fraud!
        </div>""", unsafe_allow_html=True)
        
        st.divider()
        st.markdown("### 📋 Legend")
        st.markdown(f"""
        <div class="success-box">✅ TN - Correct Legitimate</div>
        <div class="info-box">🎯 TP - Fraud Caught!</div>
        <div class="warning-box">⚠️ FP - False Alarm</div>
        <div class="danger-box">❌ FN - MISSED FRAUD!</div>
        """, unsafe_allow_html=True)
    
    # Header
    st.markdown('<h1 class="main-header">🔍 Fraud Detection ML Dashboard</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Advanced Analytics for Money Laundering Detection | 8 ML Algorithms</p>', unsafe_allow_html=True)
    
    # KPIs
    best = data['part3_results'].loc[data['part3_results']['recall'].idxmax()]
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.metric("🏆 Best Recall", f"{best['recall']*100:.1f}%", delta=f"+{(best['recall']-0.85)*100:.1f}%")
    with col2:
        st.metric("🎯 Best Model", best['model'].split()[0])
    with col3:
        st.metric("❌ Missed Fraud", f"{int(best['FN']):,}", delta=f"-{(0.2-best['fnr'])*100:.0f}%", delta_color="inverse")
    with col4:
        st.metric("💰 Protected", f"${int(data['stats']['fraud_amount']*best['recall']):,}")
    with col5:
        st.metric("⚡ Avg F1", f"{data['part3_results']['f1_score'].mean()*100:.1f}%")
    
    st.divider()
    
    # Tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Sampling", "🤖 Active Learning", "🏆 Models", "📈 Summary"])
    
    # TAB 1: SAMPLING
    with tab1:
        st.markdown("## 📊 Sampling Strategy Analysis")
        
        strategy = st.selectbox("Select Strategy", data['part1_results']['strategy'].unique())
        strat_data = data['part1_results'][data['part1_results']['strategy'] == strategy].iloc[-1]
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Recall", f"{strat_data['recall']*100:.1f}%")
        with col2:
            st.metric("Precision", f"{strat_data['precision']*100:.1f}%")
        with col3:
            st.metric("F1 Score", f"{strat_data['f1_score']*100:.1f}%")
        with col4:
            st.metric("ROC-AUC", f"{strat_data['roc_auc']*100:.1f}%")
        
        col1, col2 = st.columns(2)
        with col1:
            fig = px.line(data['part1_results'], x='sample_size', y='recall', color='strategy',
                         markers=True, title="📈 Recall by Sample Size",
                         color_discrete_sequence=[theme['primary'], theme['danger'], theme['success']])
            fig.update_layout(template=theme['chart_template'], height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.line(data['part1_results'], x='sample_size', y='f1_score', color='strategy',
                         markers=True, title="📊 F1 Score by Sample Size",
                         color_discrete_sequence=[theme['primary'], theme['danger'], theme['success']])
            fig.update_layout(template=theme['chart_template'], height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        col1, col2 = st.columns(2)
        with col1:
            cm = data['part1_confusion'][data['part1_confusion']['strategy'] == strategy].iloc[0]
            fig = create_confusion_matrix(int(cm['TP']), int(cm['TN']), int(cm['FP']), int(cm['FN']),
                                         f"Confusion Matrix - {strategy}")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown(f"### 📋 {strategy} Metrics")
            st.markdown(f"""
            <div class="danger-box">❌ <strong>Missed Fraud:</strong> {int(cm['FN']):,} ({cm['fnr']*100:.1f}%)</div>
            <div class="success-box">✅ <strong>Fraud Caught:</strong> {int(cm['TP']):,} ({cm['recall']*100:.1f}%)</div>
            <div class="info-box">🎯 <strong>Precision:</strong> {cm['precision']*100:.1f}%</div>
            <div class="warning-box">⚠️ <strong>False Alarms:</strong> {int(cm['FP']):,}</div>
            """, unsafe_allow_html=True)
        
        st.markdown("### 🔄 Strategy Comparison")
        col1, col2, col3 = st.columns(3)
        for i, strat in enumerate(data['part1_confusion']['strategy'].unique()):
            cm = data['part1_confusion'][data['part1_confusion']['strategy'] == strat].iloc[0]
            with [col1, col2, col3][i]:
                fig = create_gauge(cm['recall'] * 100, strat)
                st.plotly_chart(fig, use_container_width=True)
                st.caption(f"Missed: {int(cm['FN']):,} ({cm['fnr']*100:.1f}%)")
        
        st.markdown("### 🏆 Feature Importance")
        fi = data['part1_features'][data['part1_features']['strategy'] == strategy].nlargest(10, 'importance')
        fig = px.bar(fi, x='importance', y='feature', orientation='h',
                    color='importance', color_continuous_scale='Blues',
                    title=f"Top Features - {strategy}")
        fig.update_layout(template=theme['chart_template'], yaxis={'categoryorder': 'total ascending'}, height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    # TAB 2: ACTIVE LEARNING
    with tab2:
        st.markdown("## 🤖 Active Learning Progress")
        
        col1, col2 = st.columns(2)
        for method in ['Uncertainty Sampling', 'Random Sampling']:
            final = data['part2_results'][data['part2_results']['method'] == method].iloc[-1]
            box = "success-box" if method == 'Uncertainty Sampling' else "info-box"
            with col1 if method == 'Uncertainty Sampling' else col2:
                st.markdown(f"""<div class="{box}">
                    <h4>{method}</h4>
                    <p><strong>Recall:</strong> {final['recall']*100:.1f}%</p>
                    <p><strong>F1:</strong> {final['f1_score']*100:.1f}%</p>
                    <p><strong>Samples:</strong> {int(final['samples_labeled']):,}</p>
                </div>""", unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            fig = px.line(data['part2_results'], x='iteration', y='recall', color='method',
                         markers=True, title="📈 Recall Over Iterations",
                         color_discrete_sequence=[theme['primary'], theme['danger']])
            fig.update_layout(template=theme['chart_template'], height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.line(data['part2_results'], x='iteration', y='f1_score', color='method',
                         markers=True, title="📊 F1 Score Progress",
                         color_discrete_sequence=[theme['primary'], theme['danger']])
            fig.update_layout(template=theme['chart_template'], height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("### 🔍 Iteration Analysis")
        col1, col2 = st.columns([1, 3])
        with col1:
            method = st.selectbox("Method", ['Uncertainty Sampling', 'Random Sampling'])
        with col2:
            iteration = st.slider("Iteration", 1, 10, 5)
        
        cm = data['part2_confusion'][(data['part2_confusion']['method'] == method) & 
                                      (data['part2_confusion']['iteration'] == iteration)].iloc[0]
        
        col1, col2 = st.columns(2)
        with col1:
            fig = create_confusion_matrix(int(cm['TP']), int(cm['TN']), int(cm['FP']), int(cm['FN']),
                                         f"Iteration {iteration} - {method}")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            iter_data = data['part2_results'][(data['part2_results']['method'] == method) & 
                                               (data['part2_results']['iteration'] == iteration)].iloc[0]
            st.metric("Recall", f"{iter_data['recall']*100:.1f}%")
            st.metric("Missed Fraud", f"{int(cm['FN']):,}")
            st.progress(iteration / 10, text=f"Progress: {iteration*10}%")
        
        st.markdown("### 📉 False Negatives Trend")
        fig = px.line(data['part2_confusion'], x='iteration', y='FN', color='method',
                     markers=True, title="Missed Fraud Over Time (Lower = Better)",
                     color_discrete_sequence=[theme['primary'], theme['danger']])
        fig.update_layout(template=theme['chart_template'], height=350)
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("### 🌡️ Uncertainty Distribution")
        fig = px.scatter(data['part2_uncertainty'], x='amount', y='uncertainty',
                        color='uncertainty', size='uncertainty',
                        color_continuous_scale=[[0, theme['success']], [0.5, theme['warning']], [1, theme['danger']]],
                        title="Transaction Uncertainty (High = Potential Fraud)")
        fig.update_layout(template=theme['chart_template'], height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    # TAB 3: MODEL COMPARISON
    with tab3:
        st.markdown("## 🏆 8-Algorithm Comparison")
        
        df = data['part3_results']
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            best = df.loc[df['recall'].idxmax()]
            st.markdown(f"""<div class="success-box"><h4>🎯 Best Recall</h4>
                <h3>{best['model']}</h3><p><strong>{best['recall']*100:.1f}%</strong></p></div>""", unsafe_allow_html=True)
        with col2:
            best = df.loc[df['f1_score'].idxmax()]
            st.markdown(f"""<div class="info-box"><h4>⚖️ Best F1</h4>
                <h3>{best['model']}</h3><p><strong>{best['f1_score']*100:.1f}%</strong></p></div>""", unsafe_allow_html=True)
        with col3:
            best = df.loc[df['FN'].idxmin()]
            st.markdown(f"""<div class="warning-box"><h4>❌ Fewest Missed</h4>
                <h3>{best['model']}</h3><p><strong>{int(best['FN']):,}</strong></p></div>""", unsafe_allow_html=True)
        with col4:
            best = df.loc[df['training_time'].idxmin()]
            st.markdown(f"""<div class="info-box"><h4>⚡ Fastest</h4>
                <h3>{best['model']}</h3><p><strong>{best['training_time']:.2f}s</strong></p></div>""", unsafe_allow_html=True)
        
        model = st.selectbox("Select Model", df['model'].tolist(), index=df['recall'].idxmax())
        model_data = df[df['model'] == model].iloc[0]
        
        col1, col2, col3, col4, col5 = st.columns(5)
        with col1:
            st.metric("Recall", f"{model_data['recall']*100:.1f}%")
        with col2:
            st.metric("Precision", f"{model_data['precision']*100:.1f}%")
        with col3:
            st.metric("F1 Score", f"{model_data['f1_score']*100:.1f}%")
        with col4:
            st.metric("ROC-AUC", f"{model_data['roc_auc']*100:.1f}%")
        with col5:
            st.metric("Accuracy", f"{model_data['accuracy']*100:.1f}%")
        
        col1, col2 = st.columns(2)
        with col1:
            fig = create_confusion_matrix(int(model_data['TP']), int(model_data['TN']),
                                         int(model_data['FP']), int(model_data['FN']),
                                         f"Confusion Matrix - {model}")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            cats = ['Recall', 'Precision', 'F1', 'Accuracy', 'AUC']
            vals = [model_data['recall'], model_data['precision'], model_data['f1_score'],
                   model_data['accuracy'], model_data['roc_auc']]
            fig = create_radar(cats, vals, f"{model} Performance")
            st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("### 📊 All Models Comparison")
        metric = st.radio("Metric", ['recall', 'f1_score', 'precision', 'accuracy', 'roc_auc'],
                         format_func=lambda x: x.replace('_', ' ').title(), horizontal=True)
        
        df_sorted = df.sort_values(metric, ascending=True)
        fig = px.bar(df_sorted, x=metric, y='model', orientation='h',
                    color=metric, color_continuous_scale=[[0, theme['danger']], [0.5, theme['warning']], [1, theme['success']]],
                    text=df_sorted[metric].apply(lambda x: f'{x*100:.1f}%'))
        fig.update_traces(textposition='outside')
        fig.update_layout(template=theme['chart_template'], height=450, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
        
        col1, col2 = st.columns(2)
        with col1:
            fig = px.scatter(df, x='precision', y='recall', size='f1_score', color='FN',
                           text='model', color_continuous_scale=[[0, theme['success']], [1, theme['danger']]],
                           title="⚖️ Precision vs Recall")
            fig.update_traces(textposition='top center', marker=dict(sizemin=10))
            fig.update_layout(template=theme['chart_template'], height=450)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.line(data['part3_roc'], x='fpr', y='tpr', color='model', title="📈 ROC Curves")
            fig.add_shape(type='line', x0=0, y0=0, x1=1, y1=1, line=dict(dash='dash', color='gray'))
            fig.update_layout(template=theme['chart_template'], height=450)
            st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("### 📋 Comparison Table")
        disp = df[['model', 'recall', 'precision', 'f1_score', 'accuracy', 'roc_auc', 'FN', 'FP', 'training_time']].copy()
        disp.columns = ['Model', 'Recall', 'Precision', 'F1', 'Accuracy', 'AUC', 'Missed', 'False Alarms', 'Time(s)']
        disp = disp.sort_values('Recall', ascending=False)
        for c in ['Recall', 'Precision', 'F1', 'Accuracy', 'AUC']:
            disp[c] = (disp[c] * 100).round(1).astype(str) + '%'
        disp['Time(s)'] = disp['Time(s)'].round(2)
        st.dataframe(disp, use_container_width=True, hide_index=True)
        
        st.markdown("### 🏆 Feature Importance")
        fi = data['part3_features'][data['part3_features']['model'] == model].nlargest(10, 'importance')
        fig = px.bar(fi, x='importance', y='feature', orientation='h',
                    color='importance', color_continuous_scale='Viridis',
                    title=f"Top Features - {model}")
        fig.update_layout(template=theme['chart_template'], yaxis={'categoryorder': 'total ascending'}, height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    # TAB 4: EXECUTIVE SUMMARY
    with tab4:
        st.markdown("## 📈 Executive Summary")
        
        best = data['part3_results'].loc[data['part3_results']['recall'].idxmax()]
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(f"""<div class="kpi-card">
                <div class="kpi-value">{best['recall']*100:.0f}%</div>
                <div class="kpi-label">Best Fraud Detection</div>
                <p style="color:{theme['text']};">{best['model']} catches {int(best['TP']):,} fraud cases</p>
            </div>""", unsafe_allow_html=True)
        with col2:
            protected = best['recall'] * data['stats']['fraud_amount']
            st.markdown(f"""<div class="kpi-card">
                <div class="kpi-value">${protected/1e6:.1f}M</div>
                <div class="kpi-label">Value Protected</div>
                <p style="color:{theme['text']};">Annual fraud prevention</p>
            </div>""", unsafe_allow_html=True)
        with col3:
            missed = (1 - best['recall']) * data['stats']['fraud_amount']
            st.markdown(f"""<div class="kpi-card">
                <div class="kpi-value">${missed/1e6:.1f}M</div>
                <div class="kpi-label">Remaining Risk</div>
                <p style="color:{theme['text']};">{int(best['FN']):,} cases need attention</p>
            </div>""", unsafe_allow_html=True)
        
        st.markdown("### 📅 Fraud Trends")
        fig = make_subplots(rows=2, cols=1, shared_xaxes=True,
                           subplot_titles=('Daily Transactions', 'Fraud Rate (%)'))
        fig.add_trace(go.Scatter(x=data['time_series']['date'], y=data['time_series']['transactions'],
                                mode='lines', line=dict(color=theme['primary'], width=2)), row=1, col=1)
        fig.add_trace(go.Scatter(x=data['time_series']['date'], y=data['time_series']['fraud_rate'],
                                mode='lines', line=dict(color=theme['danger'], width=2),
                                fill='tozeroy', fillcolor='rgba(239,68,68,0.2)'), row=2, col=1)
        fig.update_layout(template=theme['chart_template'], height=450, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### 🌍 Geographic Distribution")
            geo = data['geographic'].sort_values('risk_score', ascending=False)
            fig = px.bar(geo, x='country', y='fraud_cases', color='risk_score',
                        color_continuous_scale=[[0, theme['success']], [0.5, theme['warning']], [1, theme['danger']]],
                        title="Fraud by Country")
            fig.update_layout(template=theme['chart_template'], height=350)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("### 📊 Risk Treemap")
            fig = px.treemap(geo, path=['country'], values='fraud_cases', color='risk_score',
                           color_continuous_scale=[[0, theme['success']], [0.5, theme['warning']], [1, theme['danger']]])
            fig.update_layout(template=theme['chart_template'], height=350)
            st.plotly_chart(fig, use_container_width=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""<div class="success-box">
                <h4>✅ Recommendations</h4>
                <ol>
                    <li><strong>Deploy XGBoost</strong> (92% recall)</li>
                    <li><strong>Use Stratified Sampling</strong></li>
                    <li><strong>Implement Active Learning</strong></li>
                    <li><strong>Focus on high-risk countries</strong></li>
                    <li><strong>Monitor transaction_amount</strong></li>
                </ol>
            </div>""", unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""<div class="warning-box">
                <h4>⚠️ Risk Mitigation</h4>
                <ol>
                    <li><strong>Manual review</strong> for uncertain cases</li>
                    <li><strong>Ensemble models</strong> for critical transactions</li>
                    <li><strong>Real-time monitoring</strong></li>
                    <li><strong>Quarterly retraining</strong></li>
                    <li><strong>Cost-benefit analysis</strong></li>
                </ol>
            </div>""", unsafe_allow_html=True)
        
        st.markdown("### 📋 Recommendation Matrix")
        rec = pd.DataFrame({
            'Use Case': ['Max Fraud Detection', 'Balanced', 'Fast Processing', 'Interpretable', 'Production'],
            'Model': ['XGBoost', 'Random Forest', 'Logistic Regression', 'Logistic Regression', 'XGBoost'],
            'Key Metric': ['92% Recall', '88% F1', '0.12s', 'Explainable', 'Best Overall'],
            'Trade-off': ['More FP', 'Moderate', 'Lower Recall', 'Lower Perf', 'Needs Tuning']
        })
        st.dataframe(rec, use_container_width=True, hide_index=True)
    
    # Footer
    st.divider()
    st.markdown(f"""<div style="text-align:center;color:{theme['text']};opacity:0.7;">
        <p>🎓 <strong>Workshop:</strong> Large-Scale Data Visualization for AI Engineers</p>
        <p>📍 SP Jain School of Global Management | Built with Streamlit & Plotly</p>
        <p>🔄 Last Updated: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M')}</p>
    </div>""", unsafe_allow_html=True)

if __name__ == "__main__":
    main()
