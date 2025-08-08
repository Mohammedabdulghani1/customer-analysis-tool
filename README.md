# مشروع تحليل بيانات العملاء

![Customer Analysis](output/customer_by_country.png)

أداة متكاملة لتحليل بيانات العملاء وتقديم رؤى استراتيجية للشركات.

## المميزات

- تحليل شرائح العملاء حسب القطاع ومستوى الاشتراك
- تتبع اتجاهات الإيراد الشهري
- التنبؤ بمخاطر فقدان العملاء
- تصورات بيانات تفاعلية
- تقارير شاملة بتنسيق Excel

## المتطلبات

- Python 3.8+
- المكتبات المدرجة في `requirements.txt`

## التنصيب

```bash
git clone https://github.com/yourusername/customer-analysis.git
cd customer-analysis
pip install -r requirements.txt
```

## الاستخدام

```bash
python main.py -i customers_data.csv -o output
```

## أمثلة النتائج

1. **تحليل الشرائح**:
   ```
   القطاع       | مستوى الاشتراك | عدد العملاء | متوسط الإيراد | إجمالي الإيراد | معدل الفقدان
   -------------|----------------|-------------|--------------|----------------|-------------
   Technology   | Enterprise     | 12          | $1,500       | $18,000        | 8.3%
   Healthcare   | Premium        | 8           | $850         | $6,800         | 12.5%
   ```

2. **خريطة الإيراد**:
   ![Revenue Map](output/revenue_map.png)

## المساهمة

المساهمات مرحب بها! يرجى فتح Issue أو Pull Request.

## الرخصة

هذا المشروع مرخص تحت رخصة [MIT](LICENSE).