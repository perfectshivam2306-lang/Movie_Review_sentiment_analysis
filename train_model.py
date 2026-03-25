import pandas as pd
import pickle
import os

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# -------------------------------
# 1. Load Dataset
# -------------------------------
file_path = "IMDB Dataset.csv"   # make sure file is in same folder

if not os.path.exists(file_path):
    print("❌ Dataset file not found. Check file name and location.")
    exit()

df = pd.read_csv(file_path)

print("✅ Dataset Loaded Successfully!")
print(df.head())

# -------------------------------
# 2. Preprocessing
# -------------------------------
# Convert sentiment to numeric
df['sentiment'] = df['sentiment'].map({'positive': 1, 'negative': 0})

# Check null values
df.dropna(inplace=True)

# -------------------------------
# 3. Train-Test Split
# -------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    df['review'],
    df['sentiment'],
    test_size=0.2,
    random_state=42
)

# -------------------------------
# 4. Text Vectorization (TF-IDF)
# -------------------------------
vectorizer = TfidfVectorizer(
    stop_words='english',
    max_features=5000
)

X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# -------------------------------
# 5. Model Training
# -------------------------------
model = LogisticRegression()
model.fit(X_train_vec, y_train)

# -------------------------------
# 6. Evaluation
# -------------------------------
y_pred = model.predict(X_test_vec)

print("\n🎯 Accuracy:", accuracy_score(y_test, y_pred))
print("\n📊 Classification Report:\n")
print(classification_report(y_test, y_pred))

# -------------------------------
# 7. Save Model & Vectorizer
# -------------------------------
os.makedirs("backend", exist_ok=True)

pickle.dump(model, open("backend/model.pkl", "wb"))
pickle.dump(vectorizer, open("backend/vectorizer.pkl", "wb"))

print("\n✅ Model and Vectorizer saved in 'backend/' folder")