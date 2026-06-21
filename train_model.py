import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer, TfidfTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import joblib

print("Loading dataset...")

# Load the dataset safely
try:
    df = pd.read_csv('train.csv', encoding='latin-1', on_bad_lines='skip')
except Exception as e:
    print(f"🚨 Error reading file: {e}")
    exit()

# CHECK 1: Is the file empty?
if len(df) == 0:
    print("🚨 CRITICAL ERROR: Your 'train.csv' file is completely empty!")
    print("FIX: Please delete 'train.csv' and copy your original data file back into this folder.")
    exit()

# CHECK 2: Does the file have the correct columns?
if len(df.columns) < 2:
    print("🚨 CRITICAL ERROR: Your 'train.csv' is corrupted or was accidentally overwritten.")
    print("\nHere is what Python currently sees inside your 'train.csv' file right now:")
    with open('train.csv', 'r') as f:
        print("\n--- START OF FILE ---")
        print(f.read(300))
        print("--- END OF FILE ---\n")
    print("FIX: Please delete 'train.csv' and copy your original dataset back into this folder!")
    exit()

# If the data is safe, force the columns to be correct
df = df.iloc[:, :2]
df.columns = ['sms', 'label']

# Safely convert labels (handles 'spam', 'ham', '0', and '1')
def clean_label(val):
    val = str(val).strip().lower()
    if val in ['spam', '1']: return 1
    return 0

df['label'] = df['label'].apply(clean_label)
df = df.dropna(subset=['sms'])

print(f"✅ Successfully loaded {len(df)} text messages!")
print("Building and training the NLP pipeline...")

X = df['sms'].astype(str)
y = df['label'].astype(int)

# Train the model
pipeline = Pipeline([
    ('vect', CountVectorizer()),
    ('tfidf', TfidfTransformer()),
    ('model', LogisticRegression())
])
pipeline.fit(X, y)

print("Saving model to 'spam_model.pkl'...")
joblib.dump(pipeline, 'spam_model.pkl')

print("✅ Training Complete! You can now launch your web app.")