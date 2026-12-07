import ttkbootstrap as tb
from ttkbootstrap.constants import *

def click(value):
    entry.insert(END, value)

def clear():
    entry.delete(0, END)

def calculator():
    try:
        result = eval(entry.get())
        entry.delete(0, END)
        entry.insert(END, str(result))
    except:
        entry.delete(0, END)
        entry.insert(0, "ERROR")

root = tb.Window(themename="darkly")
root.title("Calculator")
root.geometry("350x500")
root.resizable(False,False)
entry = tb.Entry(
    root,
    font=("Arial", 20),
    justify="right"
)
entry.pack(fill=X, padx=15 , pady=15,ipady=10)

buttons=[
    ["7","8","9","/"],
    ["4","5","6","*"],
    ["1","2","3","-"],
    ["C","0","=","+"]
]
frame = tb.Frame(root)
frame.pack(pady=10)

for r, row in enumerate(buttons):
    for c, text in enumerate(row):

        if text == "=":
            cmd = calculator
            style = SUCCESS
        elif text == "C":
            cmd = clear
            style = DANGER
        else:
            cmd = lambda t=text: click(t)
            style = PRIMARY
        tb.Button(
            frame,
            text=text,
            command=cmd,
            bootstyle=style,
            width=6
        ).grid(row=r,column=c,padx=8,pady=8)

root.mainloop()





