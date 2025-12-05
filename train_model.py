import pandas as pd #للتعامل مع البيانات (CSV، جداول، تصفية الأعمدة…).
from sklearn.model_selection import train_test_split #تقسيم الداتا إلى جزئين: بيانات تدريب (Train) وبيانات اختبار (Test)، لتقييم دقة النموذج.
from sklearn.linear_model import LogisticRegression #خوارزمية الانحدار اللوجستي (Logistic Regression) لتصنيف النتائج
from sklearn.metrics import accuracy_score #لحساب نسبة دقة النموذج على البيانات الاختبارية.
import joblib #لحفظ وتحميل النماذج المدربة في ملف (model.pkl)

# 1. تحميل الداتا سيت
data = pd.read_csv('data/diabetes_filtered.csv')

# 2. فصل المدخلات والمخرجات
X = data[['Glucose','BloodPressure','BMI','Age']]
y = data['Outcome']

# 3. تقسيم البيانات للتدريب والاختبار
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
#رقم ثابت يستخدم للتحكم في العشوائية عند تقسيم البيانات 42  
# 4. تدريب النموذج
model = LogisticRegression(max_iter=200) #الحد الأقصى لعدد التكرارات أثناء تدريب النموذج
model.fit(X_train, y_train)  #يدرب النموذج على بيانات التدريب

# 5. اختبار الدقة
y_pred = model.predict(X_test) #  يستخدم بيانات الاختبار (X_test) للتنبؤ بالنتائج، ويحفظها في y_pred.
print("Accuracy:", accuracy_score(y_test, y_pred)) # نسبة التوقعات الصحيحة مقارنة بالنتيجة الحقيقية.

# 6. حفظ النموذج لتستخدمه لاحقًا في الباك أند
joblib.dump(model, 'model.pkl')
print("Model saved as model.pkl")
    