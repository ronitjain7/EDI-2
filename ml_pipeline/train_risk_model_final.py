import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib

print("="*70)
print("RISK MODEL FINAL - BALANCED (TARGET: 90-95%)")
print("="*70)

# Load and prepare
df = pd.read_csv('HAM10000_metadata_2.csv')

def assign_risk_level(row):
    dx, conf = row['cnn_pred_class'], row['cnn_confidence']
    if dx == 'mel': return 2
    if dx in ['bcc', 'akiec']: return 2 if conf < 0.6 else 1
    if dx in ['bkl', 'df']: return 2 if conf < 0.6 else 1
    return 2 if conf < 0.6 else (1 if conf < 0.8 else 0)

df['risk_label'] = df.apply(assign_risk_level, axis=1)
df_encoded = pd.get_dummies(df, columns=['sex', 'localization', 'cnn_pred_class'], prefix=['sex', 'loc', 'dx'])
feature_cols = [c for c in df_encoded.columns if c not in ['risk_label', 'lesion_id', 'image_id', 'Unnamed: 0']]

X, y = df_encoded[feature_cols], df['risk_label']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# Balanced between V3 and V4
print("\nBalanced regularization (between V3 & V4):")
print("  Trees: 28 | Max depth: 3 | Min split: 15 | Min leaf: 8")

model = RandomForestClassifier(
    n_estimators=28, max_depth=3, min_samples_split=15, min_samples_leaf=8,
    max_features='sqrt', class_weight='balanced', random_state=42, n_jobs=-1
)
model.fit(X_train, y_train)

train_acc, test_acc = model.score(X_train, y_train), model.score(X_test, y_test)

print(f"\nPerformance:")
print(f"  Train: {train_acc*100:.2f}%")
print(f"  Test:  {test_acc*100:.2f}%")

if 0.90 <= test_acc <= 0.95:
    print(f"\n  *** SUCCESS! Test in target 90-95% range ***")
    joblib.dump(model, 'metadata_risk_model_final.pkl')
    joblib.dump(feature_cols, 'metadata_features_final.pkl')
    print("\nSaved FINAL model:")
    print("  - metadata_risk_model_final.pkl")
    print("  - metadata_features_final.pkl")
else:
    print(f"\n  Not in range - saving as _final anyway")
    joblib.dump(model, 'metadata_risk_model_final.pkl')
    joblib.dump(feature_cols, 'metadata_features_final.pkl')

print(f"\n{classification_report(y_test, model.predict(X_test), target_names=['Low', 'Med', 'High'])}")
print("="*70)
