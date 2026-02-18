🛡️ Phishing Website Blocker (Chrome Extension + FastAPI + ML)
📌 Project Overview

This project is a Machine Learning-based Phishing Website Detection System integrated with a Chrome Extension.

It works as follows:

User opens a website.

Chrome Extension captures the URL.

URL is sent to a FastAPI backend.

Backend extracts features from the URL.

A trained Random Forest model predicts whether the URL is:

✅ Legitimate

🚨 Phishing

If phishing is detected → the website is automatically blocked and redirected to a warning page.

⚙️ Technologies Used
🔹 Backend

FastAPI

Scikit-learn

NumPy

Pandas

Pickle

🔹 Machine Learning

Random Forest Classifier

14 URL-based features

🔹 Frontend

Chrome Extension (Manifest V3)

JavaScript

HTML

CSS

🧠 Machine Learning Model
Model Type

Random Forest Classifier

Selected Features (14)

length_url

length_hostname

nb_dots

nb_hyphens

nb_qm

nb_at

nb_slash

nb_www

nb_com

https_token

ratio_digits_url

ratio_digits_host

abnormal_subdomain

nb_subdomains

Model Performance

🎯 Accuracy: ~85.7%

Balanced Precision & Recall

To run this project properly, follow these steps:
Step 1: First, install the required Python libraries by opening your terminal and running pip install fastapi uvicorn scikit-learn numpy pandas.
Step 2: Navigate to the models folder in your project directory and start the FastAPI backend server using the command uvicorn main:app --reload; once it starts, it will run at http://127.0.0.1:8000. 
Step 3: Open Google Chrome and go to chrome://extensions/, then enable Developer Mode from the top-right corner. 
Step 4: Click on Load Unpacked and select the chrome_extension folder from your project directory to load the extension.
Step 5: Now browse any website normally; the extension will automatically send the URL to the backend API for prediction, and if the model detects the site as phishing, it will instantly redirect you to the blocked warning page.

🛠️ Future Improvements

Add more features (HTML-based features)

Deep Learning model (LSTM / Transformer)

Deploy backend on cloud (AWS / Render)

Add confidence score in response

Maintain block history

Add extension popup dashboard
