# Parkinson’s Disease Basal Ganglia – UPDRS Dataset

## Overview
This dataset was created to support research on Parkinson’s disease (PD) severity assessment.  
It combines **Basal Ganglia (BG) size measurements** extracted from segmented PET images with the **Unified Parkinson’s Disease Rating Scale (UPDRS)** scores from the Parkinson’s Progression Markers Initiative (PPMI) database.

## About the PPMI Database
The **Parkinson’s Progression Markers Initiative (PPMI) database** is a large, longitudinal, and multimodal dataset including both PD patients and healthy controls. It integrates multiple data types such as clinical assessments, cognitive evaluations, and various imaging modalities (PET, MRI, SPECT, and CT). PPMI aims to identify biomarkers that accurately track PD progression and provides comprehensive information including patient demographics, medical history, and both motor and non-motor assessments. This collaborative effort among PD researchers offers a rich resource for studying disease severity and improving PD diagnosis.  
More information: [PPMI database](https://www.ppmi-info.org/)

## Dataset Construction
The dataset was generated following these steps:

1. **Segmentation of Basal Ganglia**  
   PET images from PPMI were segmented to extract the BG region.

2. **Calculation of BG Size**  
   For each patient, the size of the BG region was calculated using a custom algorithm.

3. **Extraction of UPDRS Scores**  
   UPDRS scores were retrieved from the PPMI database.

4. **Merge of Data**  
   The BG sizes and UPDRS scores were merged to create the final dataset.

## Files
- `data/PD_BG_UPDRS.csv` : final dataset  
- `notebooks/bg_size_calculation.py` : Python script with the code used for BG segmentation, size calculation, and merging with UPDRS  
- `LICENSE` : dataset license




### Example Usage
```python
import pandas as pd
df = pd.read_csv('data/PD_BG_UPDRS.csv')
print(df.head())
```

---

### License

This dataset is shared under **Creative Commons Attribution 4.0 International (CC BY 4.0)**.

---

### Associated Publication

Maalej, Z., Rejab, F. B., & Nouira, K. (2023, June). *Deep Learning for Parkinson’s Disease Severity Stage Prediction Using a New Dataset.* In **International Work-Conference on Bioinformatics and Biomedical Engineering** (pp. 110–123). Springer Nature Switzerland.

🔗 [Link to the publication](https://link.springer.com/chapter/10.1007/978-3-031-34960-7_8)

