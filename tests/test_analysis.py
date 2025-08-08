#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
اختبارات وحدة التحليل
"""

import pytest
import pandas as pd
import os
from analysis import (
    analyze_countries,
    analyze_companies,
    analyze_subscriptions,
    analyze_cities,
    validate_dataframe
)

@pytest.fixture
def sample_data():
    """بيانات اختبار عينة"""
    data = {
        'Customer Id': ['C1', 'C2', 'C3', 'C4', 'C5'],
        'Country': ['USA', 'KSA', 'USA', 'Egypt', 'KSA'],
        'Company': ['A', 'B', 'A', 'C', 'B'],
        'City': ['NY', 'Riyadh', 'LA', 'Cairo', 'Jeddah'],
        'Subscription Date': ['2020-01-01', '2020-02-01', '2020-01-15', '2020-03-01', '2020-02-15']
    }
    return pd.DataFrame(data)

def test_validate_dataframe(sample_data):
    """اختبار التحقق من صحة DataFrame"""
    assert validate_dataframe(sample_data, ['Country']) == True
    assert validate_dataframe(sample_data, ['InvalidColumn']) == False

def test_analyze_countries(sample_data):
    """اختبار تحليل الدول"""
    output_path = analyze_countries(sample_data, top_n=2)
    assert output_path is not None
    assert os.path.exists(output_path)
    os.remove(output_path)

def test_analyze_companies(sample_data):
    """اختبار تحليل الشركات"""
    output_path = analyze_companies(sample_data, top_n=2)
    assert output_path is not None
    assert os.path.exists(output_path)
    os.remove(output_path)

def test_analyze_subscriptions(sample_data):
    """اختبار تحليل الاشتراكات"""
    output_path = analyze_subscriptions(sample_data)
    assert output_path is not None
    assert os.path.exists(output_path)
    os.remove(output_path)

def test_analyze_cities(sample_data):
    """اختبار تحليل المدن"""
    output_path = analyze_cities(sample_data, top_n=2)
    assert output_path is not None
    assert os.path.exists(output_path)
    os.remove(output_path)

def test_missing_columns(sample_data):
    """اختبار البيانات المفقودة"""
    # حذف عمود Country
    test_data = sample_data.drop('Country', axis=1)
    assert analyze_countries(test_data) is None