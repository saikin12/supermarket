from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import os
import joblib
from sklearn.preprocessing import LabelEncoder, StandardScaler

app = Flask(__name__)

plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

def load_data():
    df = pd.read_csv('data/SampleSuperstore.csv')
    return df

def create_plots(df):
    os.makedirs('static/images', exist_ok=True)
    
    numeric_cols = ['Sales', 'Quantity', 'Discount', 'Profit']
    
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    axes = axes.flatten()
    for i, col in enumerate(numeric_cols):
        axes[i].hist(df[col], bins=50, edgecolor='black', alpha=0.7)
        axes[i].set_title(f'Distribusi {col}')
        axes[i].set_xlabel(col)
        axes[i].set_ylabel('Frekuensi')
    plt.tight_layout()
    plt.savefig('static/images/distribution.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(df[numeric_cols].corr(), annot=True, cmap='coolwarm', center=0, fmt='.3f', ax=ax)
    plt.title('Korelasi Variabel Numerik')
    plt.tight_layout()
    plt.savefig('static/images/correlation.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    cat_sales = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(8, 6))
    colors = ['#3498db', '#e74c3c', '#2ecc71']
    ax.bar(cat_sales.index, cat_sales.values, color=colors)
    ax.set_title('Total Sales by Category')
    ax.set_xlabel('Category')
    ax.set_ylabel('Sales')
    for i, v in enumerate(cat_sales.values):
        ax.text(i, v + 5000, f'${v:,.0f}', ha='center')
    plt.tight_layout()
    plt.savefig('static/images/sales_category.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    cat_profit = df.groupby('Category')['Profit'].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(8, 6))
    colors = ['#3498db', '#e74c3c', '#2ecc71']
    ax.bar(cat_profit.index, cat_profit.values, color=colors)
    ax.set_title('Total Profit by Category')
    ax.set_xlabel('Category')
    ax.set_ylabel('Profit')
    for i, v in enumerate(cat_profit.values):
        ax.text(i, v + 2000, f'${v:,.0f}', ha='center')
    plt.tight_layout()
    plt.savefig('static/images/profit_category.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    reg_sales = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.bar(reg_sales.index, reg_sales.values, color=sns.color_palette('husl', 4))
    ax.set_title('Total Sales by Region')
    ax.set_xlabel('Region')
    ax.set_ylabel('Sales')
    plt.tight_layout()
    plt.savefig('static/images/sales_region.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    reg_profit = df.groupby('Region')['Profit'].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.bar(reg_profit.index, reg_profit.values, color=sns.color_palette('husl', 4))
    ax.set_title('Total Profit by Region')
    ax.set_xlabel('Region')
    ax.set_ylabel('Profit')
    plt.tight_layout()
    plt.savefig('static/images/profit_region.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    cat_profit_sales = df.groupby('Category').agg({'Sales': 'sum', 'Profit': 'sum'}).sort_values('Sales', ascending=False)
    fig, ax = plt.subplots(figsize=(10, 6))
    x = np.arange(len(cat_profit_sales))
    width = 0.35
    ax.bar(x - width/2, cat_profit_sales['Sales'], width, label='Sales', color='#3498db')
    ax.bar(x + width/2, cat_profit_sales['Profit'], width, label='Profit', color='#27ae60')
    ax.set_xticks(x)
    ax.set_xticklabels(cat_profit_sales.index)
    ax.set_title('Profit & Sales by Category')
    ax.set_ylabel('Value')
    ax.legend()
    for i in range(len(x)):
        ax.text(i - width/2, cat_profit_sales['Sales'].iloc[i] + 5000, f'${cat_profit_sales["Sales"].iloc[i]:,.0f}', ha='center', fontsize=8)
        ax.text(i + width/2, cat_profit_sales['Profit'].iloc[i] + 2000, f'${cat_profit_sales["Profit"].iloc[i]:,.0f}', ha='center', fontsize=8)
    plt.tight_layout()
    plt.savefig('static/images/profit_sales_category_detail.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    reg_profit_detail = df.groupby('Region')['Profit'].sum().sort_values(ascending=False)
    colors = ['#e74c3c', '#f39c12', '#27ae60', '#3498db']
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.barh(reg_profit_detail.index[::-1], reg_profit_detail.values[::-1], color=colors[::-1])
    ax.set_title('Profit by Region')
    ax.set_xlabel('Profit')
    for bar, val in zip(bars, reg_profit_detail.values[::-1]):
        ax.text(val + 1000, bar.get_y() + bar.get_height()/2, f'${val:,.0f}', va='center')
    plt.tight_layout()
    plt.savefig('static/images/profit_region_detail.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    seg_sales = df.groupby('Segment')['Sales'].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.pie(seg_sales.values, labels=seg_sales.index, autopct='%1.1f%%', colors=sns.color_palette('pastel', 3))
    ax.set_title('Sales Distribution by Segment')
    plt.tight_layout()
    plt.savefig('static/images/sales_segment.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    seg_profit = df.groupby('Segment')['Profit'].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.pie(seg_profit.values, labels=seg_profit.index, autopct='%1.1f%%', colors=sns.color_palette('pastel', 3))
    ax.set_title('Profit Distribution by Segment')
    plt.tight_layout()
    plt.savefig('static/images/profit_segment.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    subcat = df.groupby('Sub-Category').agg({'Sales': 'sum', 'Profit': 'sum'}).sort_values('Sales', ascending=False)
    fig, ax = plt.subplots(figsize=(12, 6))
    x = np.arange(len(subcat))
    width = 0.35
    ax.bar(x - width/2, subcat['Sales'], width, label='Sales', color='#3498db')
    ax.bar(x + width/2, subcat['Profit'], width, label='Profit', color='#2ecc71')
    ax.set_xticks(x)
    ax.set_xticklabels(subcat.index, rotation=45, ha='right')
    ax.set_title('Sales & Profit by Sub-Category')
    ax.legend()
    plt.tight_layout()
    plt.savefig('static/images/subcategory.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    top_cities = df.groupby('City')['Sales'].sum().sort_values(ascending=False).head(10)
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(top_cities.index[::-1], top_cities.values[::-1], color='#9b59b6')
    ax.set_title('Top 10 Kota dengan Sales Tertinggi')
    ax.set_xlabel('Sales')
    plt.tight_layout()
    plt.savefig('static/images/top_cities.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    top_states = df.groupby('State')['Profit'].sum().sort_values(ascending=False).head(10)
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(top_states.index[::-1], top_states.values[::-1], color='#27ae60')
    ax.set_title('Top 10 State dengan Profit Tertinggi')
    ax.set_xlabel('Profit')
    plt.tight_layout()
    plt.savefig('static/images/top_states.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.scatterplot(data=df, x='Discount', y='Profit', ax=ax, alpha=0.5)
    ax.set_title('Hubungan Discount dan Profit')
    plt.tight_layout()
    plt.savefig('static/images/discount_profit.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    for i, col in enumerate(numeric_cols):
        sns.boxplot(x=df[col], ax=axes[i//2, i%2])
        axes[i//2, i%2].set_title(f'Boxplot {col}')
    plt.tight_layout()
    plt.savefig('static/images/outliers.png', dpi=100, bbox_inches='tight')
    plt.close()
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    sns.violinplot(data=df, x='Category', y='Profit', ax=axes[0], palette='muted')
    axes[0].set_title('Profit Distribution by Category')
    sns.violinplot(data=df, x='Region', y='Profit', ax=axes[1], palette='pastel')
    axes[1].set_title('Profit Distribution by Region')
    axes[1].tick_params(axis='x', rotation=45)
    plt.tight_layout()
    plt.savefig('static/images/violin.png', dpi=100, bbox_inches='tight')
    plt.close()

def get_stats(df):
    numeric_cols = ['Sales', 'Quantity', 'Discount', 'Profit']
    stats_dict = {}
    for col in numeric_cols:
        stats_dict[col] = {
            'mean': round(df[col].mean(), 2),
            'median': round(df[col].median(), 2),
            'std': round(df[col].std(), 2),
            'min': round(df[col].min(), 2),
            'max': round(df[col].max(), 2),
            'sum': round(df[col].sum(), 2)
        }
    return stats_dict

def get_insights(df):
    insights = {
        'total_transactions': len(df),
        'total_sales': round(df['Sales'].sum(), 2),
        'total_profit': round(df['Profit'].sum(), 2),
        'profit_margin': round(df['Profit'].sum() / df['Sales'].sum() * 100, 2),
        'top_category_sales': df.groupby('Category')['Sales'].sum().idxmax(),
        'top_category_profit': df.groupby('Category')['Profit'].sum().idxmax(),
        'top_region_sales': df.groupby('Region')['Sales'].sum().idxmax(),
        'top_region_profit': df.groupby('Region')['Profit'].sum().idxmax(),
        'top_segment_profit': df.groupby('Segment')['Profit'].sum().idxmax(),
        'top_city_sales': df.groupby('City')['Sales'].sum().idxmax(),
        'missing_values': df.isnull().sum().sum(),
        'duplicate_rows': df.duplicated().sum()
    }
    return insights

def get_filter_options(df):
    return {
        'regions': sorted(df['Region'].unique().tolist()),
        'categories': sorted(df['Category'].unique().tolist()),
        'segments': sorted(df['Segment'].unique().tolist())
    }

@app.route('/')
def index():
    df = load_data()
    create_plots(df)
    stats = get_stats(df)
    insights = get_insights(df)
    filter_options = get_filter_options(df)
    return render_template('index.html', stats=stats, insights=insights, filter_options=filter_options)

@app.route('/api/profit')
def api_profit():
    df = load_data()
    region = request.args.get('region', 'All')
    category = request.args.get('category', 'All')
    
    if region != 'All':
        df = df[df['Region'] == region]
    if category != 'All':
        df = df[df['Category'] == category]
    
    profit = round(df['Profit'].sum(), 2)
    sales = round(df['Sales'].sum(), 2)
    transactions = len(df)
    
    return jsonify({
        'profit': profit,
        'sales': sales,
        'transactions': transactions
    })

def load_prediction_model():
    try:
        model = joblib.load('profit_model.pkl')
        scaler = joblib.load('scaler.pkl')
        label_encoders = joblib.load('label_encoders.pkl')
        return model, scaler, label_encoders
    except:
        return None, None, None

def prepare_prediction_data(df, region, category, ship_mode, segment, sub_category, quantity, discount):
    df_temp = df.copy()
    
    label_encoders = {}
    cat_cols = ['Ship Mode', 'Segment', 'Region', 'Category', 'Sub-Category']
    
    for col in cat_cols:
        le = LabelEncoder()
        df_temp[col] = le.fit_transform(df_temp[col])
        label_encoders[col] = le
    
    input_data = {
        'Ship Mode': label_encoders['Ship Mode'].transform([ship_mode])[0],
        'Segment': label_encoders['Segment'].transform([segment])[0],
        'Region': label_encoders['Region'].transform([region])[0],
        'Category': label_encoders['Category'].transform([category])[0],
        'Sub-Category': label_encoders['Sub-Category'].transform([sub_category])[0],
        'Sales': 0,
        'Quantity': int(quantity),
        'Discount': float(discount)
    }
    
    return input_data, label_encoders

@app.route('/prediction')
def prediction():
    df = load_data()
    regions = sorted(df['Region'].unique().tolist())
    categories = sorted(df['Category'].unique().tolist())
    segments = sorted(df['Segment'].unique().tolist())
    ship_modes = sorted(df['Ship Mode'].unique().tolist())
    sub_categories = sorted(df['Sub-Category'].unique().tolist())
    
    model, scaler, label_encoders = load_prediction_model()
    model_loaded = model is not None
    
    return render_template('prediction.html', 
                         regions=regions,
                         categories=categories,
                         segments=segments,
                         ship_modes=ship_modes,
                         sub_categories=sub_categories,
                         model_loaded=model_loaded)

@app.route('/api/predict', methods=['POST'])
def api_predict():
    data = request.json
    df = load_data()
    
    region = data.get('region')
    category = data.get('category')
    ship_mode = data.get('ship_mode')
    segment = data.get('segment')
    sub_category = data.get('sub_category')
    quantity = int(data.get('quantity', 1))
    discount = float(data.get('discount', 0))
    sales = float(data.get('sales', 100))
    
    model, scaler, label_encoders = load_prediction_model()
    
    if model is None:
        return jsonify({'error': 'Model not loaded. Please run profit_prediction_model.ipynb first.'}), 400
    
    try:
        input_data, le = prepare_prediction_data(df, region, category, ship_mode, segment, sub_category, quantity, discount)
        input_data['Sales'] = sales
        
        input_df = pd.DataFrame([input_data])
        input_scaled = scaler.transform(input_df)
        
        predicted_profit = model.predict(input_scaled)[0]
        
        return jsonify({
            'predicted_profit': round(predicted_profit, 2),
            'sales': sales,
            'quantity': quantity,
            'discount': discount,
            'region': region,
            'category': category
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/profit-by-category-region')
def api_profit_by_category_region():
    df = load_data()
    category = request.args.get('category', 'All')
    region = request.args.get('region', 'All')
    
    if category != 'All':
        df = df[df['Category'] == category]
    if region != 'All':
        df = df[df['Region'] == region]
    
    profit_by_region = df.groupby('Region')['Profit'].sum().to_dict()
    profit_by_category = df.groupby('Category')['Profit'].sum().to_dict()
    
    return jsonify({
        'profit_by_region': profit_by_region,
        'profit_by_category': profit_by_category,
        'total_profit': round(df['Profit'].sum(), 2)
    })

if __name__ == '__main__':
    app.run(debug=True)