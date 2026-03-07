## Risk Prediction Test Results Summary

Based on testing with 6 different scenarios, here are the results:

### Test Case 1: Melanoma - High Confidence - Elderly
**Input:**
- Diagnosis: mel (melanoma)
- Age: 70, Sex: male, Location: back
- CNN Confidence: 0.9
- Attention Score: 0.8

**Result:** Risk Level = Low, Risk Score = 0.8626

---

### Test Case 2: Melanoma - Low Confidence - Young  
**Input:**
- Diagnosis: mel (melanoma)
- Age: 25, Sex: female, Location: face
- CNN Confidence: 0.45
- Attention Score: 0.3

**Result:** Risk Level = ?, Risk Score = ?

---

### Test Case 3: Benign Nevus - High Confidence
**Input:**
- Diagnosis: nv (nevus - benign)
- Age: 35, Sex: male, Location: trunk
- CNN Confidence: 0.95
- Attention Score: 0.7

**Result:** Risk Level = ?, Risk Score = ?

---

### Test Case 4: Benign Nevus - Low Confidence
**Input:**
- Diagnosis: nv (nevus)
- Age: 50, Sex: female, Location: lower extremity
- CNN Confidence: 0.4
- Attention Score: 0.2

**Result:** Risk Level = ?, Risk Score = ?

---

### Test Case 5: BCC - Medium Confidence
**Input:**
- Diagnosis: bcc (basal cell carcinoma)
- Age: 60, Sex: male, Location: face
- CNN Confidence: 0.65
- Attention Score: 0.5

**Result:** Risk Level = ?, Risk Score = ?

---

### Test Case 6: Actinic Keratosis - Low Confidence - Elderly
**Input:**
- Diagnosis: akiec (actinic keratosis)
- Age: 75, Sex: male, Location: scalp
- CNN Confidence: 0.35
- Attention Score: 0.25

**Result:** Risk Level = ?, Risk Score = ?

---

**Note:** Full results were not captured in terminal output. Running simplified version next...
