#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
وحدة التقرير - تحتوي على دوال لإنشاء تقارير PDF
"""

from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.pdfmetrics import registerFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_RIGHT, TA_CENTER
import os
import logging
from typing import List, Optional
from arabic_reshaper import reshape
from bidi.algorithm import get_display

# إعدادات التسجيل
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def setup_arabic_font():
    """إعداد الخط العربي للتقرير"""
    try:
        registerFont(TTFont('ArabicFont', 'arial.ttf'))
        return True
    except Exception as e:
        logger.error(f"فشل في تحميل الخط العربي: {e}")
        return False

def create_arabic_style():
    """إنشاء أنماط نصية للغة العربية"""
    styles = getSampleStyleSheet()
    
    arabic_style = ParagraphStyle(
        name='Arabic',
        parent=styles['Normal'],
        fontName='ArabicFont',
        fontSize=12,
        alignment=TA_RIGHT,
        leading=14,
        spaceAfter=6
    )
    
    arabic_title_style = ParagraphStyle(
        name='ArabicTitle',
        parent=styles['Heading1'],
        fontName='ArabicFont',
        fontSize=16,
        alignment=TA_CENTER,
        leading=18,
        spaceAfter=12,
        textColor=colors.darkblue
    )
    
    return arabic_style, arabic_title_style

def fix_arabic(text: str) -> str:
    """تعديل النص العربي للعرض الصحيح"""
    try:
        reshaped_text = reshape(text)
        return get_display(reshaped_text)
    except Exception as e:
        logger.error(f"خطأ في تعديل النص العربي: {e}")
        return text

def generate_report(chart_paths: List[str], output_path: str = 'customer_analysis_report.pdf') -> bool:
    """
    إنشاء تقرير PDF يحتوي على المخططات والتحليلات
    
    Args:
        chart_paths (List[str]): قائمة بمسارات ملفات الصور
        output_path (str): مسار ملف PDF الناتج
        
    Returns:
        bool: True إذا تم إنشاء التقرير بنجاح، False إذا فشل
    """
    try:
        if not setup_arabic_font():
            return False
            
        arabic_style, arabic_title_style = create_arabic_style()
        
        canvas = Canvas(output_path, pagesize=A4)
        canvas.setTitle('تقرير تحليل العملاء')
        
        y_position = 780
        page_num = 1
        
        # صفحة العنوان
        canvas.setFont('ArabicFont', 18)
        canvas.drawCentredString(300, y_position, fix_arabic('تقرير تحليل بيانات العملاء'))
        y_position -= 30
        
        canvas.setFont('ArabicFont', 14)
        canvas.drawCentredString(300, y_position, fix_arabic('تحليل شامل لقاعدة بيانات العملاء'))
        y_position -= 50
        
        # إضافة التاريخ
        from datetime import datetime
        date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        canvas.setFont('ArabicFont', 10)
        canvas.drawRightString(550, y_position, fix_arabic(f"تاريخ التقرير: {date_str}"))
        y_position -= 100
        
        # إضافة المخططات
        for path in chart_paths:
            if path and os.path.exists(path):
                title = ""
                description = ""
                
                if 'countries' in path:
                    title = fix_arabic('توزيع العملاء حسب البلد')
                    description = fix_arabic('يوضح هذا المخطط توزيع العملاء حسب الدول المختلفة.')
                elif 'companies' in path:
                    title = fix_arabic('توزيع العملاء حسب الشركة')
                    description = fix_arabic('يوضح هذا المخطط الشركات التي لديها أكبر عدد من العملاء.')
                elif 'subscriptions' in path:
                    title = fix_arabic('اتجاهات الاشتراكات الشهرية')
                    description = fix_arabic('يوضح هذا المخطط نمو قاعدة العملاء بمرور الوقت.')
                elif 'cities' in path:
                    title = fix_arabic('توزيع العملاء حسب المدينة')
                    description = fix_arabic('يوضح هذا المخطط المدن التي يأتي منها معظم العملاء.')
                
                if y_position < 300:  # بدء صفحة جديدة
                    canvas.showPage()
                    y_position = 780
                    page_num += 1
                
                # إضافة العنوان
                canvas.setFont('ArabicFont', 16)
                canvas.drawString(40, y_position, title)
                y_position -= 20
                
                # إضافة الوصف
                canvas.setFont('ArabicFont', 12)
                canvas.drawString(40, y_position, description)
                y_position -= 30
                
                # إضافة الصورة
                canvas.drawImage(path, 50, y_position - 250, width=500, height=250)
                y_position -= 280
                
                # إضافة رقم الصفحة
                canvas.setFont('ArabicFont', 10)
                canvas.drawRightString(550, 30, fix_arabic(f"الصفحة {page_num}"))
        
        canvas.save()
        logger.info(f"تم إنشاء التقرير بنجاح في: {output_path}")
        return True
        
    except Exception as e:
        logger.error(f"حدث خطأ أثناء إنشاء التقرير: {e}")
        return False