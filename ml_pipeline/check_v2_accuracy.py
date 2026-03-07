import joblib
import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

print("="*70)
print("V2 MODEL ACCURACY CHECK")
print("="*70)

# Load V2 model
print("\nLoading V2 model...")
model_v2 = joblib.load('metadata_risk_model_v2.pkl')
features_v2 = joblib.load('metadata_features_v2.pkl')

# Load data
df = pd.read_csv('HAM10000_metadata_2.csv')

# Create labels
def assign_risk_level(row):
    dx = row['cnn_pred_class']
    conf = row['cnn_confidence']
    
    if dx == 'mel':
        return 2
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

X = df_encoded[features_v2]
y = df['risk_label']

# Split same way as training
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Evaluate
train_acc = model_v2.score(X_train, y_train)
test_acc = model_v2.score(X_test, y_test)

print(f"\nModel V2 Performance:")
print(f"  Train Accuracy: {train_acc*100:.2f}%")
print(f"  Test Accuracy:  {test_acc*100:.2f}%")
print(f"  Gap: {(train_acc - test_acc)*100:.2f}%")

if test_acc >= 0.90 and test_acc <= 0.95:
    print(f"\n  STATUS: GOOD - In target range (90-95%)")
elif test_acc > 0.95:
    print(f"\n  STATUS: Still overfitting (>{.95*100:.0f}%)")
    print(f"  Recommendation: Increase regularization further")
else:
    print(f"\n  STATUS: Underfitting (<90%)")

print("\n" + "="*70)
