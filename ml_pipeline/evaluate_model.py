import pandas as pd
import joblib
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

print("="*70)
print("RISK PREDICTION MODEL - ACCURACY REPORT")
print("="*70)

# Load the trained model and data
print("\n1. Loading model and data...")
model = joblib.load('metadata_risk_model.pkl')
feature_cols = joblib.load('metadata_features.pkl')

# Load and prepare test data
df = pd.read_csv('HAM10000_metadata_2.csv')

# Apply same risk labeling
def assign_risk_level(row):
    dx = row['cnn_pred_class']
    conf = row['cnn_confidence']
    
    if dx == 'mel':
        return 2  # HIGH
    elif dx in ['bcc', 'akiec']:
        return 2 if conf < 0.6 else 1
    elif dx in ['bkl', 'df']:
        return 2 if conf < 0.6 else 1
    else:
        if conf < 0.6:
            return 2
        elif conf < 0.8:
            return 1
        else:
            return 0

df['risk_label'] = df.apply(assign_risk_level, axis=1)

# Prepare features
df_encoded = pd.get_dummies(df, columns=['sex', 'localization', 'cnn_pred_class'], 
                             prefix=['sex', 'loc', 'dx'])

X = df_encoded[feature_cols]
y = df['risk_label']

# Make predictions
y_pred = model.predict(X)

# Calculate metrics
accuracy = accuracy_score(y, y_pred)

print(f"\n2. Overall Accuracy: {accuracy*100:.2f}%")

print("\n3. Detailed Classification Report:")
print(classification_report(y, y_pred, target_names=['Low', 'Medium', 'High']))

print("\n4. Confusion Matrix:")
cm = confusion_matrix(y, y_pred)
print("\n              Predicted")
print("              Low  Med  High")
print(f"Actual Low    {cm[0][0]:4d} {cm[0][1]:4d} {cm[0][2]:4d}")
print(f"       Med    {cm[1][0]:4d} {cm[1][1]:4d} {cm[1][2]:4d}")
print(f"       High   {cm[2][0]:4d} {cm[2][1]:4d} {cm[2][2]:4d}")

print("\n5. Class-wise Accuracy:")
for i, label in enumerate(['Low', 'Medium', 'High']):
    class_total = (y == i).sum()
    class_correct = ((y == i) & (y_pred == i)).sum()
    class_acc = class_correct / class_total * 100 if class_total > 0 else 0
    print(f"   {label:8s}: {class_acc:.1f}% ({class_correct}/{class_total})")

print("\n" + "="*70)
