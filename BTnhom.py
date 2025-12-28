import nltk

nltk.download('stopwords')
nltk.download('punkt')
nltk.download('punkt_tab')   # 🔥 THIS IS THE MISSING PIECE

import dmarc
import email
msg = email.message_from_string(
    "From: sender@example.com\n"
    "To: receiver@example.com\n"
    "Subject: Test DMARC\n\n"
    "This is a test message."
)
res_spf = dmarc.SPF(domain=msg['From'], result=dmarc.SPF_PASS)
res_dkim = dmarc.DKIM(
    domain=msg['From'].split('@')[-1],
    result=dmarc.DKIM_PASS
)
dmarc_obj = dmarc.DMARC()
policy = dmarc_obj.parse_record(
    record='v=DMARC1; p=reject;',
    domain='example.com'
)
res = dmarc_obj.get_result(policy, spf=res_spf, dkim=res_dkim)
print("DMARC Pass:", res.result == dmarc.POLICY_PASS)
print(res.as_dict())
import re
def is_phishing_email(email_addr):
    match = re.search(r'[\w\.-]+@[\w\.-]+', email_addr)
    if not match:
       return False
    suspicious_domains = [
        'paypal-scam.com',
        'bank-fraud.com',
        'phishing.org'
    ]
    for domain in suspicious_domains:
        if domain in email_addr:
            return True
    return False
email_test = "support@paypal-scam.com"
if is_phishing_email(email_test):
    print("Warning: Phishing email detected!")
else:
    print("Safe email")
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
sns.set_style("whitegrid")
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
df = pd.read_csv('/content/spam_ham_dataset.csv')
if 'Unnamed: 0' in df.columns:
    df.drop(columns=['Unnamed: 0'], inplace=True)
df.columns = ['label', 'text', 'class']
print(df.head())
print(df.isna().sum())
plt.figure(figsize=(14, 8))
sns.countplot(data=df, x='label')
plt.show()
nltk.download('stopwords')
nltk.download('punkt')
stop_words = set(stopwords.words('english'))
df['text'] = df['text'].apply(
    lambda x: ' '.join(
        word for word in word_tokenize(x)
        if word.lower() not in stop_words
    )
)
print(df.sample(5))
X = df['text']
Y = df['class']
X_train, X_test, y_train, y_test = train_test_split(
    X, Y, test_size=0.20, random_state=99
)
print("Train Shape:", X_train.shape)
print("Test Shape:", X_test.shape)
cVect = CountVectorizer()
cVect.fit(X_train)
dtv = cVect.transform(X_train).toarray()
lr = LogisticRegression(verbose=1)
grid = {
    "C": [1.0, 2.0],
    "penalty": ["l2"],
    "solver": ["lbfgs", "liblinear"]
}
logreg_cv = GridSearchCV(lr, grid, cv=4)
logreg_cv.fit(dtv, y_train)
lr = LogisticRegression(solver='liblinear', penalty='l2', C=1.0)
lr.fit(dtv, y_train)
test_dtv = cVect.transform(X_test).toarray()
pred = lr.predict(test_dtv)
print("Accuracy:", accuracy_score(y_test, pred) * 100)
print("\nClassification Report:\n")
print(classification_report(y_test, pred))
print("Confusion Matrix:\n")
print(confusion_matrix(y_test, pred))