import tkinter as tk 
root = tk.Tk()
root.title('MY FriSt GUI')
label = tk.Label(root , text='welcome to ansh world')
label.pack
root.geometry('300x200')
def clicked():
    print("Button clicked!")
btn = tk.Button(root, text="Click Me", command=clicked)
btn.pack()
def show():
    name = entry.get()
    label.config(text='hello' + name)
entry = tk.Entry(root)
entry.pack()
btn = tk.Button(root , text='submit' , command=show)
btn.pack()
label = tk.Label(root , text='')
label.pack()
    
root.mainloop()

