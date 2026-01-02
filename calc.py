import tkinter as tk

def press(v):
    entry.insert(tk.END, v)
    '''Called when a number or operator button is clicked
    Inserts the pressed value at the end of the widget'''

def clear():
    entry.delete(0, tk.END)

# def back():
#     current = entry.get()
#     entry.delete(0, tk.END)
#     entry.insert(0, current[:-1])
def back():
    current=entry.get()
    if current:
        entry.delete(len(current)-1, tk.END)
def calc():
    try:
        result=eval(entry.get())
        '''entry.get() retrives the expression 
        eval() evaluates the string as py expression'''

        entry.delete(0,tk.END)
        entry.insert(0, result)

    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Invalis expression")
        '''handles invalid expressions 
        display appropriate message instead of crashing'''

#Main window creation 
root=tk.Tk()
root.title("calculator")
root.configure(bg="#1e1e1e")
root.resizable(False,False)

#entry Widget (display screen)
entry=tk.Entry(
    root,
    font=("Times new roman", 20),
    bg="#2d2d2d",
    fg="white",
    bd=0,
    justify="right"
)
'''Text input field
Acts as calculator display
Right-aligned for better calculator look'''

entry.grid(row=0, column=0, columnspan=4, padx=12, pady=12, ipady=10)

#Button Lables
buttons=[
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+",
]
'''calculator buttons'''

#dynamic button creation 
r=1
c=0
'''rows and cols counters for grid layout'''

for b in buttons:
    cmd=calc if b=="=" else lambda x=b:press(x)
    '''lambda x=b prevents late binding issues'''

    tk.Button(
        root,
        text=b,
        command=cmd,
        font=("Calibri", 14),
        width=5,
        height=2,
        bg="#ff9500" if b in "+-*/" else "#3a3a3a",
        fg="white",
        bd=0
    ).grid(row=r, column=c, padx=6, pady=6)
    c+=1
    if c==4:
        r+=1
        c=0
    
tk.Button(
    root,
    text="C",
    command=clear,
    font=("calibri", 14),
    bg="#ff3b3b",
    fg="white",
    bd=0,
    width=10,
    height=2
).grid(row=r, column=0, columnspan=3, padx=3, pady=8)

tk.Button(
    root,
    text="⌫",
    command=back,
    font=("calibri", 14),
    bg="#5c5c5c",
    fg="white",
    bd=0,
    width=10,
    height=2
).grid(row=r, column=2, columnspan=2, padx=6, pady=8)


root.mainloop()
