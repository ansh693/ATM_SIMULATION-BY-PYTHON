import tkinter as tk
from tkinter import messagebox, scrolledtext
from datetime import datetime
import os

# --- Backend Logic ---
class BankAccount():
    def __init__(self, name, balance, pin):
        self.__balance = balance
        self.__pin = pin
        self.name = name  
        
    def verify_pin(self, entry_pin):
        # Convert both to string to ensure they match even if one is an int
        return str(entry_pin) == str(self.__pin)
    
    def get_balance(self):
        self.log_transaction('Checked Balance')
        return self.__balance 
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount 
            self.log_transaction(f'Deposited ₹{amount}')
            return True
        return False
            
    def withdrawl(self, amount):
        if amount > self.__balance:
            return "Insufficient funds"
        elif amount <= 0:
            return "Invalid amount"
        else:
            self.__balance -= amount 
            self.log_transaction(f'Withdrew ₹{amount}')
            return True
            
    def log_transaction(self, action):
        time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        filename = f'transaction_{self.name}.txt'
        # UTF-8 encoding prevents the import tkinter as tk
        with open(filename, 'a', encoding='utf-8') as f:
            f.write(f'  {self.name} |[{time}] {action} | Balance: ₹{self.__balance}\n')



# --- Database Setup ---
acc = {
    1001: BankAccount('ansh', 5000, 2001),
    1002: BankAccount('rahul', 7000, 2002),
    1003: BankAccount('sankeet', 5000, 2003)
}

current_user = {'account': None}

# --- GUI Functions ---
def login():
    try:
        acc_no = int(acc_entry.get())
        pin = int(pin_entry.get())

        if acc_no in acc and acc[acc_no].verify_pin(pin):
            current_user["account"] = acc[acc_no]
            messagebox.showinfo("Success", f"Welcome {acc[acc_no].name}")
            open_atm()
        else:
            messagebox.showerror("Error", "Invalid account or PIN")
    except ValueError:
        messagebox.showerror("Error", "Please enter numbers only")

def open_atm():
    root.withdraw() # Hide login window
    atm = tk.Toplevel()
    atm.title("ATM Dashboard")
    atm.geometry("350x450")
    
    user = current_user["account"]

    def check_balance():
        bal = user.get_balance()
        messagebox.showinfo("Balance", f"Current Balance: ₹{bal}")

    def deposit_money():
        try:
            amt = int(amount_entry.get())
            if user.deposit(amt):
                messagebox.showinfo("Success", f"₹{amt} Deposited")
                amount_entry.delete(0, tk.END)
            else:
                messagebox.showerror("Error", "Enter a positive amount")
        except ValueError:
            messagebox.showerror("Error", "Enter a valid number")

    def withdraw_money():
        try:
            amt = int(amount_entry.get())
            result = user.withdrawl(amt)
            if result == True:
                messagebox.showinfo("Success", f"₹{amt} Withdrawn")
                amount_entry.delete(0, tk.END)
            else:
                messagebox.showerror("Error", result)
        except ValueError:
            messagebox.showerror("Error", "Enter a valid number")

    def view_history():
        history_win = tk.Toplevel()
        history_win.title(f"History - {user.name}")
        history_win.geometry("400x300")
        
        filename = f'transaction_{user.name}.txt'
        txt_area = scrolledtext.ScrolledText(history_win, width=45, height=15)
        txt_area.pack(pady=10, padx=10)
        
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
                txt_area.insert(tk.INSERT, content)
        else:
            txt_area.insert(tk.INSERT, "No history found.")
        txt_area.configure(state='disabled')

    # ATM UI Elements
    tk.Label(atm, text=f"WELCOME {user.name.upper()}", font=('Arial', 14, 'bold')).pack(pady=15)
    tk.Label(atm, text="Enter Amount:").pack()
    amount_entry = tk.Entry(atm, font=('Arial', 12))
    amount_entry.pack(pady=5)

    tk.Button(atm, text="Check Balance", width=25, command=check_balance).pack(pady=5)
    tk.Button(atm, text="Deposit Money", width=25, command=deposit_money).pack(pady=5)
    tk.Button(atm, text="Withdraw Money", width=25, command=withdraw_money).pack(pady=5)
    tk.Button(atm, text="Transaction History", width=25, bg="#3498db", fg="white", command=view_history).pack(pady=5)
    tk.Button(atm, text="Logout", width=25, bg="#e74c3c", fg="white", command=lambda: [atm.destroy(), root.deiconify()]).pack(pady=20)

# --- Main App Start ---
root = tk.Tk()
root.title('ATM Login')
root.geometry('300x350')

tk.Label(root, text="ATM SYSTEM", font=('Arial', 16, 'bold')).pack(pady=25)
tk.Label(root, text='Account Number').pack()
acc_entry = tk.Entry(root)
acc_entry.pack(pady=5)

tk.Label(root, text='PIN').pack()
pin_entry = tk.Entry(root, show='*')
pin_entry.pack(pady=5)

tk.Button(root, text="LOGIN", width=15, bg="#2ecc71", fg="white", font=('Arial', 10, 'bold'), command=login).pack(pady=25)

root.mainloop()
        