import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
import joblib
import os

print("="*70)
print("RISK PREDICTION MODEL TRAINING")
print("="*70)

# Load metadata
print("\n1. Loading data...")
df = pd.read_csv('HAM10000_metadata_2.csv')
print(f"   Loaded {len(df)} records")
print(f"   Columns: {list(df.columns)}")
print(f"\n   Sample data:")
print(df.head())

# Check diagnosis distribution
print(f"\n2. Diagnosis distribution:")
print(df['cnn_pred_class'].value_counts())

# Define risk levels based on diagnosis severity and confidence
print("\n3. Creating risk labels...")

def assign_risk_level(row):
    """
    Assign risk level based on diagnosis, confidence, age
    
    Updated Risk Logic:
    - HIGH: Melanoma (mel) ALWAYS, OR other malignant with low confidence
    - MEDIUM: Other cancers (bcc, akiec) OR semi-benign OR low confidence
    - LOW: Benign (nv, vasc) with high confidence
    """
    dx = row['cnn_pred_class']
    conf = row['cnn_confidence']
    
    # MELANOMA = ALWAYS HIGH RISK (most dangerous)
    if dx == 'mel':
        return 2  # HIGH
    
    # Other malignant (bcc, akiec)
    elif dx in ['bcc', 'akiec']:
        if conf < 0.6:
            return 2  # High risk - malignant + low confidence
        else:
            return 1  # Medium risk - malignant but confident
    
    # Semi-benign (bkl, df)
    elif dx in ['bkl', 'df']:
        if conf < 0.6:
            return 2  # High risk - uncertain
        else:
            return 1  # Medium risk
    
    # Benign (nv, vasc)
    else:
        if conf < 0.6:
            return 2  # High risk - low confidence even on benign
        elif conf < 0.8:
            return 1  # Medium risk
        else:
            return 0  # Low risk - benign + high confidence

df['risk_label'] = df.apply(assign_risk_level, axis=1)

print("   Risk distribution:")
risk_counts = df['risk_label'].value_counts().sort_index()
risk_names = {0: 'Low', 1: 'Medium', 2: 'High'}
for level, count in risk_counts.items():
    print(f"   {risk_names[level]}: {count} ({count/len(df)*100:.1f}%)")

# Prepare features
print("\n4. Preparing features...")
# One-hot encode categorical variables
df_encoded = pd.get_dummies(df, columns=['sex', 'localization', 'cnn_pred_class'], 
                             prefix=['sex', 'loc', 'dx'])

# Features: all columns except risk_label and any image IDs
feature_cols = [col for col in df_encoded.columns 
                if col not in ['risk_label', 'lesion_id', 'image_id', 'Unnamed: 0']]

X = df_encoded[feature_cols]
y = df['risk_label']

print(f"   Features ({len(feature_cols)}): {feature_cols}")

# Split data
print("\n5. Splitting data...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print(f"   Train: {len(X_train)}, Test: {len(X_test)}")

# Train model with class weights to handle imbalance
print("\n6. Training Random Forest model...")
model = RandomForestClassifier(
    n_estimators=100,
    max_depth=10,
    class_weight='balanced',  # Handle class imbalance
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)
print("   Model trained successfully!")

# Evaluate
print("\n7. Evaluating model...")
train_score = model.score(X_train, y_train)
test_score = model.score(X_test, y_test)
print(f"   Train accuracy: {train_score:.4f}")
print(f"   Test accuracy: {test_score:.4f}")

y_pred = model.predict(X_test)
print("\n   Classification Report:")
print(classification_report(y_test, y_pred, target_names=['Low', 'Medium', 'High']))

print("\n   Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Save model and features
print("\n8. Saving model files...")
joblib.dump(model, 'metadata_risk_model.pkl')
joblib.dump(feature_cols, 'metadata_features.pkl')
print("   ✓ Saved metadata_risk_model.pkl")
print("   ✓ Saved metadata_features.pkl")

print("\n" + "="*70)
print("TRAINING COMPLETE!")
print("="*70)
