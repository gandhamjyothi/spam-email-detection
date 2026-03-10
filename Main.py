from tkinter import messagebox
from tkinter import *
from tkinter import simpledialog
import tkinter
import matplotlib.pyplot as plt
import numpy as np
from tkinter import ttk
from tkinter import filedialog
import pandas as pd
import re
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report

main = Tk()
main.title("AI-Driven Spam Detection & Filtering")
main.geometry("1300x1200")
main.config(bg="lightgreen")

global filename
global dataset
global pipeline

def loadDataset():    
    global filename
    global dataset
    outputarea.delete('1.0', END)
    filename = filedialog.askopenfilename(initialdir="Dataset")
    outputarea.insert(END, filename + " loaded\n\n")
    dataset = pd.read_csv(filename)
    outputarea.insert(END, str(dataset.head()))

def preprocessDataset():
    global dataset
    outputarea.delete('1.0', END)
    dataset['email'] = dataset['email'].str.lower()
    dataset['email'] = dataset['email'].str.replace(r'[^a-zA-Z\s]', '', regex=True)
    outputarea.insert(END, "Dataset preprocessed successfully.\n")

def trainModel():
    global dataset
    global pipeline
    outputarea.delete('1.0', END)
    X = dataset['email']
    Y = dataset['label']
    X_train, X_test, y_train, y_test = train_test_split(X, Y, test_size=0.2, random_state=42)
    
    pipeline = Pipeline([
        ('tfidf', TfidfVectorizer()),
        ('classifier', RandomForestClassifier(n_estimators=100, random_state=42))
    ])
    
    pipeline.fit(X_train, y_train)
    y_pred = pipeline.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred) * 100
    outputarea.insert(END, "Model trained successfully. Accuracy: " + str(accuracy) + "%\n")
    outputarea.insert(END, classification_report(y_test, y_pred))

def classifyEmail():
    global pipeline
    email_text = simpledialog.askstring("Input", "Enter email text:")
    processed_text = email_text.lower()
    processed_text = re.sub(r'[^a-zA-Z\s]', '', processed_text)
    prediction = pipeline.predict([processed_text])
    messagebox.showinfo("Prediction Result", f"Email classified as: {prediction[0]}")

def close():
    main.destroy()

font = ('times', 15, 'bold')
title = Label(main, text='AI-Driven Spam Detection & Filtering')
title.config(font=font)
title.config(height=3, width=120)
title.place(x=0,y=5)

font1 = ('times', 13, 'bold')
ff = ('times', 12, 'bold')

uploadButton = Button(main, text="Upload Email Dataset", command=loadDataset)
uploadButton.place(x=20,y=100)
uploadButton.config(font=ff)

processButton = Button(main, text="Preprocess Dataset", command=preprocessDataset)
processButton.place(x=20,y=150)
processButton.config(font=ff)

trainButton = Button(main, text="Train Spam Detection Model", command=trainModel)
trainButton.place(x=20,y=200)
trainButton.config(font=ff)

predictButton = Button(main, text="Classify New Email", command=classifyEmail)
predictButton.place(x=20,y=250)
predictButton.config(font=ff)

exitButton = Button(main, text="Exit", command=close)
exitButton.place(x=20,y=300)
exitButton.config(font=ff)

font1 = ('times', 12, 'bold')
outputarea = Text(main, height=30, width=85)
scroll = Scrollbar(outputarea)
outputarea.configure(yscrollcommand=scroll.set)
outputarea.place(x=400,y=100)
outputarea.config(font=font1)

main.config()
main.mainloop()
