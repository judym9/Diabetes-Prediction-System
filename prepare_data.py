import pandas as pd

# قراءة الملف الأصلي
data = pd.read_csv('data/diabetes.csv')

# اختيار الأعمدة المطلوبة فقط
data = data[['Glucose','BloodPressure','BMI','Age','Outcome']]

# حفظ الملف المعدّل
data.to_csv('data/diabetes_filtered.csv', index=False)

print("Done !")
