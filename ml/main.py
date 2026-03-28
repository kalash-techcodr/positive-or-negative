#libs
import tkinter as tk
from mlfunc.ml_func import predict_sentiment
from tkinter import messagebox

#skeleton
root = tk.Tk()
root.geometry("500x200")
root.title("Machine learning model using gui")
#submit function
def submit():
    text_s = text.get()
    ans = predict_sentiment(text_s)
    messagebox.showinfo("Answer", ans)
#our gui
tk.Label(root, text = "").pack(padx = 10, pady = 10) 
text = tk.Entry(root, width = 50)
text.pack(padx = 10, pady =  10)
tk.Button(root, text = "SUBMIT", command=submit).pack(padx = 10, pady = 10)
#loop
root.mainloop()