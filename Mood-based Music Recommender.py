import tkinter as tk

from tkinter import messagebox

from sklearn.naive_bayes import GaussianNB

X=[[1,0],[0,1],[1,1],[0,0],[1,2]]

y=['Calm','Sad','Energetic','Sad','Calm']

model=GaussianNB()
model.fit(X,y)

def recommend_music():
    mood=int(mood_entry.get())
    weather=int(weather_entry.get())
    prediction=model.predict([[mood,weather]])[0]
    messagebox.showinfo("Recommendation",f"Recommended music type: {prediction}")

root=tk.Tk()
root.title("Mood-based Music Recommender")

tk.Label(root,text="Mood (1-Happy,0-Sad):").pack()
mood_entry=tk.Entry(root); mood_entry.pack()

tk.Label(root,text="Weather (0-Cold,1-Warm,2-Hot):").pack()
weather_entry=tk.Entry(root); weather_entry.pack()

tk.Button(root,text="Recommend",command=recommend_music).pack()
root.mainloop()
