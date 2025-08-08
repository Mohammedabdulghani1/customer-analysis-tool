#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
البرنامج الرئيسي لواجهة المستخدم
"""

import argparse
from data_analysis import (
    load_data,
    clean_data,
    analyze_customer_segments,
    analyze_revenue_trends,
    predict_churn_risk,
    generate_plots,
    save_analysis_results
)
import logging

def main():
    """الدالة الرئيسية للبرنامج"""
    parser = argparse.ArgumentParser(description='أداة تحليل بيانات العملاء')
    parser.add_argument('-i', '--input', required=True, help='مسار ملف بيانات العملاء (CSV)')
    parser.add_argument('-o', '--output', default='output', help='مسار مجلد المخرجات')
    args = parser.parse_args()
    
    # تحميل البيانات
    df = load_data(args.input)
    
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
                generate_plots(df, args.output)
                save_analysis_results(df, segment_analysis, revenue_trends, churn_risk, args.output)
                print(f"تم الانتهاء من التحليل! يمكنك العثور على النتائج في مجلد: {args.output}")

if __name__ == '__main__':
    main()