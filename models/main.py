from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
import pickle
from urllib.parse import urlparse
from fastapi.middleware.cors import CORSMiddleware




# =======================
# FastAPI App
# =======================
app = FastAPI(title="Phishing URL Detection API")

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    allow_origins=["*"],
    


)


# =======================
# Request Schema
# =======================
class URLRequest(BaseModel):
    url: str

# =======================
# Feature Extraction Helpers
# =======================

def normalize_url(url: str) -> str:
    # Ensure scheme exists (important for urlparse)
    if not url.startswith(("http://", "https://")):
        url = "http://" + url
    return url


def length_url(url: str) -> int:
    return len(url)


def length_hostname(url: str) -> int:
    hostname = urlparse(url).hostname or ""
    return len(hostname)


def count_char(text: str, char: str) -> int:
    return text.count(char)


def count_www(url: str) -> int:
    return url.lower().count("www")


def count_com(url: str) -> int:
    return url.lower().count(".com")


def https_token(url: str) -> int:
    # Detect fake https token in URL
    temp = url.lower().replace("https://", "")
    return 1 if "https" in temp else 0


def ratio_digits(text: str) -> float:
    if not text:
        return 0.0
    return sum(c.isdigit() for c in text) / len(text)


def abnormal_subdomain(url: str) -> int:
    hostname = urlparse(url).hostname or ""
    return 1 if hostname.count('.') > 3 else 0


def nb_subdomains(url: str) -> int:
    hostname = urlparse(url).hostname or ""
    return max(0, hostname.count('.') - 1)

# =======================
# Feature Vector
# MUST MATCH TRAINING ORDER EXACTLY
# =======================
def extract_features(url: str) -> np.ndarray:
    url = normalize_url(url)
    parsed = urlparse(url)
    hostname = parsed.hostname or ""

    features = [
        length_url(url),              # length_url
        length_hostname(url),         # length_hostname
        count_char(url, '.'),         # nb_dots
        count_char(url, '-'),         # nb_hyphens
        count_char(url, '?'),         # nb_qm
        count_char(url, '@'),         # nb_at
        count_char(url, '/'),         # nb_slash
        count_www(url),               # nb_www
        count_com(url),               # nb_com
        https_token(url),             # https_token
        ratio_digits(url),            # ratio_digits_url
        ratio_digits(hostname),       # ratio_digits_host
        abnormal_subdomain(url),      # abnormal_subdomain
        nb_subdomains(url),           # nb_subdomains
       
    ]

    return np.array(features).reshape(1, -1)

# =======================
# Load Trained Model
# =======================
with open("rf_model.pkl", "rb") as f:
    model = pickle.load(f)

# =======================
# Prediction Endpoint
# =======================
@app.post("/predict")
def predict_url(request: URLRequest):
    X = extract_features(request.url)

    prediction = int(model.predict(X)[0])  # FIXED

    return {
        "url": request.url,
        "prediction": "Phishing" if prediction == 1 else "Legitimate"
    }

