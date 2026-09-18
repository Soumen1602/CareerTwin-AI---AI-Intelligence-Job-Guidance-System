# -*- coding: utf-8 -*-
"""
Train Salary Model Script - CareerTwinAI
Trains a real XGBoost Regressor on jobs.csv dataset features to predict salary midpoints.
Saves serialized model and feature encoders to database/salary_model.pkl.
"""

import re
import pickle
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, r2_score
import xgboost as xgb

PREMIUM_SKILLS_LIST = [
    "pytorch", "tensorflow", "kubernetes", "deep learning",
    "machine learning", "apache spark", "large language models",
    "generative ai", "langchain", "transformers",
    "computer vision", "natural language processing",
    "mlops", "docker", "amazon web services",
    "google cloud platform", "microsoft azure",
    "system design", "microservices", "terraform"
]

EXP_LEVEL_MAP = {
    "Junior": 1.0,
    "Mid": 3.5,
    "Senior": 7.0,
    "Lead": 10.0
}


def parse_salary_range(salary_str):
    """Extract midpoint salary from range string like '$95000-$145000'."""
    numbers = [int(n) for n in re.findall(r'\d+', str(salary_str))]
    if len(numbers) >= 2:
        return (numbers[0] + numbers[1]) / 2.0
    elif len(numbers) == 1:
        return float(numbers[0])
    return 100000.0


def extract_features(df, category_encoder=None, is_training=True):
    """Build feature matrix for XGBoost model."""
    feature_rows = []

    if is_training:
        category_encoder = LabelEncoder()
        categories_encoded = category_encoder.fit_transform(df['category'])
    else:
        # For inference
        known_cats = set(category_encoder.classes_)
        cat_series = df['category'].apply(lambda c: c if c in known_cats else category_encoder.classes_[0])
        categories_encoded = category_encoder.transform(cat_series)

    for i, row in df.iterrows():
        skills_str = str(row.get('skills', '')).lower()
        skills_list = [s.strip() for s in skills_str.split(',') if s.strip()]

        exp_level = row.get('experience_level', 'Mid')
        exp_years = float(row.get('experience_years', EXP_LEVEL_MAP.get(exp_level, 3.5)))

        features = {
            'experience_years': exp_years,
            'category_encoded': float(categories_encoded[i]),
            'skill_count': float(len(skills_list)),
        }

        # Add binary flags for premium skills
        for skill in PREMIUM_SKILLS_LIST:
            features[f'skill_{skill}'] = 1.0 if skill in skills_str else 0.0

        feature_rows.append(features)

    feature_df = pd.DataFrame(feature_rows)
    return feature_df, category_encoder


def main():
    print("=" * 60)
    print("  CareerTwinAI - XGBoost Salary Predictor Model Trainer")
    print("=" * 60)

    print("\nLoading dataset from database/jobs.csv...")
    jobs = pd.read_csv("database/jobs.csv")
    print(f"  Found {len(jobs)} job records.")

    # Target variable: salary midpoint
    jobs['salary_midpoint'] = jobs['salary_range'].apply(parse_salary_range)

    # Build feature matrix
    X, category_encoder = extract_features(jobs, is_training=True)
    y = jobs['salary_midpoint']

    print(f"\nExtracted Feature Matrix shape: {X.shape}")
    print(f"Features: {list(X.columns[:5])}... ({len(X.columns)} total features)")

    # Train XGBoost Regressor Model
    print("\nTraining XGBoost Regressor model...")
    model = xgb.XGBRegressor(
        n_estimators=120,
        max_depth=4,
        learning_rate=0.08,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42
    )
    model.fit(X, y)

    # Evaluate Model
    y_pred = model.predict(X)
    r2 = r2_score(y, y_pred)
    mae = mean_absolute_error(y, y_pred)

    print(f"\nModel Training Performance:")
    print(f"  R^2 Score: {r2:.4f}")
    print(f"  Mean Absolute Error (MAE): ${mae:,.2f}")

    # Top Feature Importances
    importances = model.feature_importances_
    sorted_idx = np.argsort(importances)[::-1]
    print("\nTop Feature Importances:")
    for idx in sorted_idx[:5]:
        print(f"  - {X.columns[idx]}: {importances[idx]*100:.1f}%")

    # Serialize trained model artifact
    output_path = "database/salary_model.pkl"
    artifact = {
        "model": model,
        "feature_names": list(X.columns),
        "category_encoder": category_encoder,
        "premium_skills_list": PREMIUM_SKILLS_LIST,
        "exp_level_map": EXP_LEVEL_MAP,
        "r2_score": float(r2),
        "mae": float(mae),
    }

    with open(output_path, "wb") as f:
        pickle.dump(artifact, f)

    print(f"\nSuccessfully saved trained model artifact to {output_path}!")
    print("=" * 60)


if __name__ == "__main__":
    main()
