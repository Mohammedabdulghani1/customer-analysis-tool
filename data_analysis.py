#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
وحدة التحليل الرئيسية - تحتوي على جميع دوال تحليل البيانات
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from datetime import datetime
from scipy import stats
import arabic_reshaper
from bidi.algorithm import get_display
import logging
import os

# إعدادات التسجيل
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# إعداد التنسيقات العربية
plt.rcParams['font.family'] = 'Arial'
plt.rcParams['axes.unicode_minus'] = False

def fix_arabic(text):
    """تصحيح النصوص العربية للعرض الصحيح"""
    try:
        reshaped_text = arabic_reshaper.reshape(str(text))
        return get_display(reshaped_text)
    except Exception as e:
        logger.error(f"Error in fixing Arabic text: {e}")
        return str(text)

def load_data(file_path):
    """تحميل البيانات من ملف CSV"""
    try:
        df = pd.read_csv(file_path, parse_dates=['SubscriptionDate', 'LastPurchaseDate'])
        logger.info("تم تحميل البيانات بنجاح")
        return df
    except Exception as e:
        logger.error(f"فشل في تحميل البيانات: {e}")
        return None

def clean_data(df):
    """تنظيف البيانات الأولية"""
    try:
        # معالجة القيم الناقصة
        df['Age'].fillna(df['Age'].median(), inplace=True)
        df['MonthlyRevenue'].fillna(df['MonthlyRevenue'].mean(), inplace=True)
        
        # تصحيح أنواع البيانات
        df['TotalSpending'] = pd.to_numeric(df['TotalSpending'], errors='coerce')
        df['AvgPurchaseValue'] = pd.to_numeric(df['AvgPurchaseValue'], errors='coerce')
        
        # إضافة عمود جديد: مدة الاشتراك بالأشهر
        df['SubscriptionMonths'] = ((datetime.now() - df['SubscriptionDate']).dt.days / 30).astype(int)
        
        logger.info("تم تنظيف البيانات بنجاح")
        return df
    except Exception as e:
        logger.error(f"فشل في تنظيف البيانات: {e}")
        return None

def analyze_customer_segments(df):
    """تحليل شرائح العملاء حسب القطاع ومستوى الاشتراك"""
    try:
        segment_analysis = df.groupby(['Industry', 'SubscriptionTier']).agg({
            'CustomerID': 'count',
            'MonthlyRevenue': 'mean',
            'TotalSpending': 'sum',
            'ChurnRisk': lambda x: (x == 'High').mean()
        }).rename(columns={
            'CustomerID': 'CustomerCount',
            'MonthlyRevenue': 'AvgMonthlyRevenue',
            'TotalSpending': 'TotalRevenue',
            'ChurnRisk': 'HighChurnRate'
        }).reset_index()
        
        segment_analysis['HighChurnRate'] = segment_analysis['HighChurnRate'].apply(lambda x: f"{x:.1%}")
        
        logger.info("تم تحليل شرائح العملاء بنجاح")
        return segment_analysis
    except Exception as e:
        logger.error(f"فشل في تحليل الشرائح: {e}")
        return None

def analyze_revenue_trends(df):
    """تحليل اتجاهات الإيراد الشهري"""
    try:
        # تحضير البيانات
        df['YearMonth'] = df['SubscriptionDate'].dt.to_period('M')
        revenue_trends = df.groupby('YearMonth').agg({
            'MonthlyRevenue': 'sum',
            'CustomerID': 'count'
        }).rename(columns={
            'MonthlyRevenue': 'TotalRevenue',
            'CustomerID': 'NewCustomers'
        }).reset_index()
        
        # حساب معدل النمو
        revenue_trends['GrowthRate'] = revenue_trends['TotalRevenue'].pct_change() * 100
        
        logger.info("تم تحليل اتجاهات الإيراد بنجاح")
        return revenue_trends
    except Exception as e:
        logger.error(f"فشل في تحليل اتجاهات الإيراد: {e}")
        return None

def predict_churn_risk(df):
    """تحليل تنبؤي لمخاطر فقدان العملاء"""
    try:
        # نموذج تنبؤي مبسط (يمكن استبداله بنموذج ML متقدم)
        conditions = [
            (df['SubscriptionTier'] == 'Basic') & (df['MonthlyRevenue'] < 300),
            (df['SubscriptionTier'] == 'Basic') & (df['MonthlyRevenue'] >= 300),
            (df['SubscriptionTier'] == 'Standard'),
            (df['SubscriptionTier'] == 'Premium'),
            (df['SubscriptionTier'] == 'Enterprise')
        ]
        
        choices = [0.8, 0.6, 0.4, 0.2, 0.1]
        
        df['PredictedChurnRisk'] = np.select(conditions, choices)
        
        # تعديل بناء على الشكاوى
        df['PredictedChurnRisk'] = df.apply(
            lambda row: min(row['PredictedChurnRisk'] + (row['ComplaintsLastYear'] * 0.1), 0.95),
            axis=1
        )
        
        logger.info("تم حساب مخاطر الفقدان بنجاح")
        return df[['CustomerID', 'Name', 'Company', 'PredictedChurnRisk']].sort_values('PredictedChurnRisk', ascending=False)
    except Exception as e:
        logger.error(f"فشل في حساب مخاطر الفقدان: {e}")
        return None

def generate_plots(df, output_dir='output'):
    """إنشاء الرسوم البيانية والتقارير المرئية"""
    try:
        os.makedirs(output_dir, exist_ok=True)
        
        # 1. توزيع العملاء حسب البلد
        plt.figure(figsize=(12, 8))
        country_dist = df['Country'].value_counts().head(10)
        country_dist.plot(kind='bar', color='teal')
        plt.title(fix_arabic('توزيع العملاء حسب الدولة (أعلى 10)'))
        plt.xlabel(fix_arabic('الدولة'))
        plt.ylabel(fix_arabic('عدد العملاء'))
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(f'{output_dir}/customer_by_country.png')
        plt.close()
        
        # 2. الإيراد حسب القطاع
        plt.figure(figsize=(12, 8))
        revenue_by_industry = df.groupby('Industry')['MonthlyRevenue'].sum().sort_values(ascending=False)
        revenue_by_industry.plot(kind='pie', autopct='%1.1f%%')
        plt.title(fix_arabic('توزيع الإيراد حسب القطاع'))
        plt.ylabel('')
        plt.tight_layout()
        plt.savefig(f'{output_dir}/revenue_by_industry.png')
        plt.close()
        
        # 3. خريطة الإيراد حسب الدولة (Plotly Interactive)
        country_revenue = df.groupby('Country')['MonthlyRevenue'].sum().reset_index()
        fig = px.choropleth(
            country_revenue,
            locations="Country",
            locationmode="country names",
            color="MonthlyRevenue",
            hover_name="Country",
            title="الإيراد الشهري حسب الدولة",
            color_continuous_scale=px.colors.sequential.Plasma
        )
        fig.write_html(f"{output_dir}/revenue_map.html")
        
        logger.info("تم إنشاء الرسوم البيانية بنجاح")
        return True
    except Exception as e:
        logger.error(f"فشل في إنشاء الرسوم البيانية: {e}")
        return False

def save_analysis_results(df, segment_analysis, revenue_trends, churn_risk, output_dir='output'):
    """حفظ نتائج التحليل في ملف Excel"""
    try:
        os.makedirs(output_dir, exist_ok=True)
        
        with pd.ExcelWriter(f'{output_dir}/analysis_results.xlsx') as writer:
            df.to_excel(writer, sheet_name='RawData', index=False)
            segment_analysis.to_excel(writer, sheet_name='CustomerSegments', index=False)
            revenue_trends.to_excel(writer, sheet_name='RevenueTrends', index=False)
            churn_risk.to_excel(writer, sheet_name='ChurnRisk', index=False)
        
        logger.info("تم حفظ نتائج التحليل في ملف Excel")
        return True
    except Exception as e:
        logger.error(f"فشل في حفظ النتائج: {e}")
        return False

if __name__ == '__main__':
    # تحميل البيانات
    df = load_data('customers_data.csv')
    
    if df is not None:
        # تنظيف البيانات
        df = clean_data(df)
        
        if df is not None:
            # التحليلات الأساسية
            segment_analysis = analyze_customer_segments(df)
            revenue_trends = analyze_revenue_trends(df)
            churn_risk = predict_churn_risk(df)
            
            # حفظ النتائج
            if segment_analysis is not None and revenue_trends is not None and churn_risk is not None:
                generate_plots(df)
                save_analysis_results(df, segment_analysis, revenue_trends, churn_risk)
                logger.info("تم الانتهاء من جميع التحليلات بنجاح!")