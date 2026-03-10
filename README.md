**AI-Driven Spam Detection & Filtering**

📌 Project Overview

The AI-Driven Spam Detection & Filtering project is a machine learning application designed to automatically classify emails as spam or ham (legitimate email).
The system uses Natural Language Processing (NLP) techniques and a Random Forest Machine Learning model to analyze email text and predict whether it is spam.

This project demonstrates how AI and data science can be used to improve email security by identifying unwanted or malicious messages.

🎯 Objectives

Detect spam emails automatically using machine learning.

Apply text preprocessing and feature extraction techniques.

Train a classification model to distinguish between spam and legitimate emails.

Provide a simple GUI interface for users to test email classification.

🛠 Technologies Used

Python

Tkinter – for Graphical User Interface

Pandas – data handling

NumPy – numerical operations

Scikit-learn – machine learning models

TF-IDF Vectorization – text feature extraction

Matplotlib – visualization

📂 Project Structure
AI-Driven-Spam-Detection/
│
├── Main.py          # Main application with GUI and ML model
├── dataset.txt      # Email dataset containing spam and ham messages
├── README.md        # Project documentation
📊 Dataset

The dataset contains email messages and their labels.

Email	Label
Make money fast! Click here	spam
Hello, how are you?	ham
Free trial offer! Sign up now	spam
Meeting invitation: Thursday at 2 PM	ham

Labels:

spam → unwanted or malicious email

ham → legitimate email

⚙️ System Workflow
1️⃣ Dataset Upload

The user uploads the email dataset through the GUI.

2️⃣ Data Preprocessing

The dataset undergoes preprocessing steps:

Convert text to lowercase

Remove special characters

Clean email content

3️⃣ Feature Extraction

The text data is converted into numerical form using TF-IDF Vectorization.

4️⃣ Model Training

The system trains a Random Forest Classifier on the dataset.

5️⃣ Prediction

Users can input new email text, and the system predicts whether it is:

Spam

Ham (Not Spam)

🧠 Machine Learning Model

Algorithm used:

Random Forest Classifier

Advantages:

High accuracy

Handles text features well

Reduces overfitting

Works well with TF-IDF vectors

🖥 GUI Features

The system includes an easy-to-use interface with the following options:

Upload Email Dataset

Preprocess Dataset

Train Spam Detection Model

Classify New Email

Exit Application

▶️ How to Run the Project
Step 1: Install Required Libraries
pip install pandas numpy scikit-learn matplotlib
Step 2: Run the Program
python Main.py
Step 3: Use the Interface

Upload the dataset

Preprocess the dataset

Train the model

Enter a new email to classify

📈 Output

The system displays:

Model accuracy

Classification report

Prediction result for new emails

Example output:

Email classified as: spam
🚀 Future Improvements

Use Deep Learning models (LSTM / BERT) for better accuracy.

Integrate with real email services.

Add larger datasets for improved training.

Implement real-time spam filtering.
