import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import hashlib
import datetime

# ==========================================
# 🎨 BRIGHT THEME & CONFIGURATION
# ==========================================
APP_NAME = "Ansh Finance Bank"
DB_NAME = "ansh_bank_v2.db"

# Professional Bright Color Palette
COLORS = {
    "bg": "#f4f6f9",        # Light Gray/White Background
    "fg": "#2c3e50",        # Dark Blue-Grey Text (High Contrast)
    "header_bg": "#3498db", # Bright Blue Header
    "header_fg": "#ffffff", # White Text on Header
    "btn_bg": "#2980b9",    # Darker Blue for Buttons
    "btn_fg": "#ffffff",    # White Button Text
    "danger": "#e74c3c",    # Red for Exit/Logout
    "success": "#27ae60",   # Green for Deposit/Success
    "entry_bg": "#ffffff",  # White Input Field
    "entry_fg": "#2c3e50",  # Dark Text in Input
    "accent": "#f39c12"     # Orange Accent
}

# Real Bank List (50+ Banks)
BANK_LIST = [
    "State Bank of India", "HDFC Bank", "ICICI Bank", "Axis Bank", "Punjab National Bank",
    "Bank of Baroda", "Canara Bank", "Union Bank of India", "Bank of India", "IndusInd Bank",
    "Kotak Mahindra Bank", "Yes Bank", "IDFC First Bank", "Federal Bank", "Indian Bank",
    "Central Bank of India", "IDBI Bank", "Indian Overseas Bank", "UCO Bank", "Bank of Maharashtra",
    "Punjab & Sind Bank", "South Indian Bank", "Karur Vysya Bank", "Bandhan Bank", "RBL Bank",
    "City Union Bank", "Jammu & Kashmir Bank", "Tamilnad Mercantile Bank", "Karnataka Bank",
    "DBS Bank", "Standard Chartered Bank", "Citibank", "HSBC", "Deutsche Bank", "Barclays Bank",
    "Bank of America", "JPMorgan Chase", "Royal Bank of Scotland", "BNP Paribas", "Société Générale",
    "Credit Suisse", "Mizuho Bank", "MUFG Bank", "Sumitomo Mitsui Banking Corp", "Woori Bank",
    "Shinhan Bank", "First Abu Dhabi Bank", "Emirates NBD", "Qatar National Bank", "Doha Bank"
]

LANG = {
    "EN": {
        "title": "Ansh Finance Bank",
        "login": "Login",
        "register": "Create Account",
        "acc_num": "Account Number",
        "pass": "Password",
        "conf_pass": "Confirm Password",
        "name": "Full Name",
        "submit": "Submit",
        "welcome": "Welcome",
        "balance": "Available Balance",
        "deposit": "Deposit",
        "withdraw": "Withdraw",
        "transfer": "Transfer Funds",
        "history": "Transaction History",
        "exit": "Exit",
        "logout": "Logout",
        "success": "Success",
        "error": "Error",
        "insufficient": "Insufficient Funds!",
        "trans_success": "Transaction Successful!",
        "reg_success": "Account Created! Your Account No is:",
        "login_fail": "Invalid Credentials",
        "pass_fail": "Incorrect Password!",
        "amount": "Enter Amount",
        "select_bank": "Select Recipient Bank",
        "ifsc": "IFSC Code",
        "branch": "Branch Name",
        "rec_name": "Recipient Name"
    },
    "HI": {
        "title": "अंश फाइनेंस बैंक",
        "login": "लॉगिन करें",
        "register": "खाता बनाएं",
        "acc_num": "खाता संख्या",
        "pass": "पासवर्ड",
        "conf_pass": "पासवर्ड की पुष्टि करें",
        "name": "पूरा नाम",
        "submit": "जमा करें",
        "welcome": "स्वागत है",
        "balance": "उपलब्ध राशि",
        "deposit": "जमा करें",
        "withdraw": "निकालें",
        "transfer": "पैसे भेजें",
        "history": "लेन-देन इतिहास",
        "exit": "बंद करें",
        "logout": "लॉग आउट",
        "success": "सफल",
        "error": "त्रुटि",
        "insufficient": "अपर्याप्त राशि!",
        "trans_success": "लेनदेन सफल रहा!",
        "reg_success": "खाता बन गया! आपका खाता नंबर है:",
        "login_fail": "गलत विवरण",
        "pass_fail": "गलत पासवर्ड!",
        "amount": "राशि दर्ज करें",
        "select_bank": "प्राप्तकर्ता बैंक चुनें",
        "ifsc": "IFSC कोड",
        "branch": "शाखा का नाम",
        "rec_name": "प्राप्तकर्ता का नाम"
    }
}

# ==========================================
# 🔐 BACKEND
# ==========================================
class BankBackend:
    def __init__(self):
        self.conn = sqlite3.connect(DB_NAME)
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                acc_num INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                password TEXT,
                balance REAL DEFAULT 0.0
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                acc_num INTEGER,
                type TEXT,
                amount REAL,
                details TEXT,
                date TEXT
            )
        """)
        self.conn.commit()

    def encrypt_pass(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def create_account(self, name, password):
        enc_pass = self.encrypt_pass(password)
        self.cursor.execute("INSERT INTO users (name, password, balance) VALUES (?, ?, ?)", 
                            (name, enc_pass, 0.0))
        self.conn.commit()
        return self.cursor.lastrowid

    def login(self, acc_num, password):
        enc_pass = self.encrypt_pass(password)
        self.cursor.execute("SELECT * FROM users WHERE acc_num=? AND password=?", (acc_num, enc_pass))
        return self.cursor.fetchone()

    def check_password(self, acc_num, password):
        enc_pass = self.encrypt_pass(password)
        self.cursor.execute("SELECT * FROM users WHERE acc_num=? AND password=?", (acc_num, enc_pass))
        return self.cursor.fetchone() is not None

    def get_balance(self, acc_num):
        self.cursor.execute("SELECT balance FROM users WHERE acc_num=?", (acc_num,))
        res = self.cursor.fetchone()
        return res[0] if res else 0.0

    def update_balance(self, acc_num, amount, trans_type, details=""):
        current_bal = self.get_balance(acc_num)
        
        # Check sufficient funds for Withdraw/Transfer
        if trans_type in ["Withdraw", "Transfer"] and current_bal < amount:
            return False
        
        if trans_type == "Deposit":
            new_bal = current_bal + amount
        else:
            new_bal = current_bal - amount

        self.cursor.execute("UPDATE users SET balance=? WHERE acc_num=?", (new_bal, acc_num))
        
        # Log Transaction
        date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.cursor.execute("INSERT INTO transactions (acc_num, type, amount, details, date) VALUES (?, ?, ?, ?, ?)",
                            (acc_num, trans_type, amount, details, date))
        self.conn.commit()
        return True

    def get_history(self, acc_num):
        self.cursor.execute("SELECT type, amount, details, date FROM transactions WHERE acc_num=? ORDER BY id DESC LIMIT 15", (acc_num,))
        return self.cursor.fetchall()

# ==========================================
# 🖥️ FRONTEND (GUI)
# ==========================================
class BankApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Ansh Finance Bank")
        self.configure(bg=COLORS["bg"])
        self.resizable(False, False)
        self.center_window(self, 900, 650)

        self.db = BankBackend()
        self.current_user = None
        self.current_lang = "EN"

        self.container = tk.Frame(self, bg=COLORS["bg"])
        self.container.pack(fill="both", expand=True)

        self.show_login_screen()

    def center_window(self, window, width, height):
        screen_width = window.winfo_screenwidth()
        screen_height = window.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        window.geometry(f'{width}x{height}+{x}+{y}')

    def get_text(self, key):
        return LANG[self.current_lang][key]

    def toggle_language(self):
        self.current_lang = "HI" if self.current_lang == "EN" else "EN"
        self.refresh_screen()

    def refresh_screen(self):
        for widget in self.container.winfo_children():
            widget.destroy()
        if self.current_user:
            self.show_dashboard()
        else:
            self.show_login_screen()

    def clear_frame(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    # --- UI COMPONENTS ---
    def create_label(self, parent, text, size=12, color=COLORS["fg"], bold=False):
        font_style = ("Segoe UI", size, "bold" if bold else "normal")
        lbl = tk.Label(parent, text=text, font=font_style, bg=COLORS["bg"], fg=color)
        lbl.pack(pady=(10, 2))
        return lbl

    def create_entry(self, parent, show=None):
        entry = tk.Entry(parent, font=("Segoe UI", 12), bg=COLORS["entry_bg"], fg=COLORS["entry_fg"], 
                         show=show, relief="solid", bd=1)
        entry.pack(pady=5, ipadx=5, ipady=5, fill="x", padx=50)
        return entry

    def create_button(self, parent, text, command, bg=COLORS["btn_bg"]):
        btn = tk.Button(parent, text=text, font=("Segoe UI", 11, "bold"), bg=bg, fg=COLORS["btn_fg"],
                        activebackground=COLORS["accent"], activeforeground="#ffffff",
                        command=command, relief="flat", cursor="hand2", width=20, height=1)
        btn.pack(pady=15)
        return btn

    # --- SCREENS ---
    def show_login_screen(self):
        self.clear_frame()
        
        # Branding
        tk.Label(self.container, text=f"🏦 {self.get_text('title')}", font=("Segoe UI", 32, "bold"), 
                 bg=COLORS["bg"], fg=COLORS["header_bg"]).pack(pady=50)

        form_frame = tk.Frame(self.container, bg=COLORS["bg"])
        form_frame.pack(fill="x", padx=200)

        self.create_label(form_frame, self.get_text("acc_num"))
        acc_entry = self.create_entry(form_frame)

        self.create_label(form_frame, self.get_text("pass"))
        pass_entry = self.create_entry(form_frame, show="*")

        def perform_login():
            try:
                acc = int(acc_entry.get())
                pwd = pass_entry.get()
                user = self.db.login(acc, pwd)
                if user:
                    self.current_user = user
                    self.show_dashboard()
                else:
                    messagebox.showerror(self.get_text("error"), self.get_text("login_fail"))
            except ValueError:
                messagebox.showerror(self.get_text("error"), "Invalid Account Number")

        self.create_button(form_frame, self.get_text("login"), perform_login, bg=COLORS["success"])
        self.create_button(form_frame, self.get_text("register"), self.show_register_screen, bg=COLORS["btn_bg"])
        
        tk.Button(self.container, text="🌐 Change Language (EN/HI)", command=self.toggle_language,
                  bg=COLORS["bg"], fg=COLORS["fg"], bd=0, font=("Segoe UI", 10)).pack(side="bottom", pady=20)

    def show_register_screen(self):
        self.clear_frame()

        tk.Label(self.container, text=self.get_text("register"), font=("Segoe UI", 24, "bold"), 
                 bg=COLORS["bg"], fg=COLORS["header_bg"]).pack(pady=30)

        form_frame = tk.Frame(self.container, bg=COLORS["bg"])
        form_frame.pack(fill="x", padx=200)

        self.create_label(form_frame, self.get_text("name"))
        name_entry = self.create_entry(form_frame)

        self.create_label(form_frame, self.get_text("pass"))
        pass_entry = self.create_entry(form_frame, show="*")

        def perform_register():
            name = name_entry.get()
            pwd = pass_entry.get()
            if name and pwd:
                acc_id = self.db.create_account(name, pwd)
                messagebox.showinfo(self.get_text("success"), f"{self.get_text('reg_success')} {acc_id}")
                self.show_login_screen()
            else:
                messagebox.showerror(self.get_text("error"), "All fields required")

        self.create_button(form_frame, self.get_text("submit"), perform_register, bg=COLORS["success"])
        self.create_button(form_frame, "Back", self.show_login_screen, bg=COLORS["danger"])

    def show_dashboard(self):
        self.clear_frame()
        acc_num, name, _, _ = self.current_user
        
        # Header
        header = tk.Frame(self.container, bg=COLORS["header_bg"], height=80)
        header.pack(fill="x")
        tk.Label(header, text=f"{self.get_text('welcome')}, {name}", font=("Segoe UI", 18, "bold"), 
                 bg=COLORS["header_bg"], fg=COLORS["header_fg"]).pack(side="left", padx=20, pady=20)
        
        tk.Button(header, text=self.get_text("logout"), bg=COLORS["danger"], fg="white", font=("Segoe UI", 10, "bold"),
                  command=lambda: (setattr(self, 'current_user', None), self.show_login_screen())).pack(side="right", padx=20)

        # Balance Card
        balance_frame = tk.Frame(self.container, bg="white", bd=1, relief="solid")
        balance_frame.pack(pady=20, ipadx=40, ipady=10)
        
        current_bal = self.db.get_balance(acc_num)
        
        tk.Label(balance_frame, text=self.get_text("balance"), font=("Segoe UI", 14), bg="white", fg="#7f8c8d").pack()
        tk.Label(balance_frame, text=f"₹ {current_bal:,.2f}", font=("Segoe UI", 36, "bold"), 
                 bg="white", fg=COLORS["success"]).pack(pady=5)

        # Action Buttons
        actions_frame = tk.Frame(self.container, bg=COLORS["bg"])
        actions_frame.pack(pady=20)

        btn_opts = {"width": 18, "font": ("Segoe UI", 12), "bd": 0, "pady": 10, "height": 2}

        # Row 1
        b1 = tk.Button(actions_frame, text=f"⬇ {self.get_text('deposit')}", bg=COLORS["success"], fg="white", 
                       command=lambda: self.ask_password_and_transact("Deposit"), **btn_opts)
        b1.grid(row=0, column=0, padx=15, pady=10)

        b2 = tk.Button(actions_frame, text=f"⬆ {self.get_text('withdraw')}", bg=COLORS["danger"], fg="white", 
                       command=lambda: self.ask_password_and_transact("Withdraw"), **btn_opts)
        b2.grid(row=0, column=1, padx=15, pady=10)

        # Row 2 (Transfer & History)
        b3 = tk.Button(actions_frame, text=f"💸 {self.get_text('transfer')}", bg=COLORS["accent"], fg="white", 
                       command=self.show_transfer_window, **btn_opts)
        b3.grid(row=1, column=0, padx=15, pady=10)

        b4 = tk.Button(actions_frame, text=f"📜 {self.get_text('history')}", bg=COLORS["btn_bg"], fg="white", 
                       command=self.show_history, **btn_opts)
        b4.grid(row=1, column=1, padx=15, pady=10)

    # --- TRANSACTION LOGIC WITH PASSWORD CHECK ---
    
    def ask_password_and_transact(self, trans_type):
        # 1. First Window: Enter Amount
        amt_win = tk.Toplevel(self)
        amt_win.title(trans_type)
        amt_win.configure(bg=COLORS["bg"])
        self.center_window(amt_win, 350, 250)
        
        tk.Label(amt_win, text=f"{trans_type} Amount", bg=COLORS["bg"], font=("Segoe UI", 12)).pack(pady=10)
        amt_entry = tk.Entry(amt_win, font=("Segoe UI", 12))
        amt_entry.pack(pady=5)
        
        def proceed_to_pass():
            try:
                amt = float(amt_entry.get())
                if amt <= 0: raise ValueError
                amt_win.destroy()
                self.prompt_password(trans_type, amt) # Go to password prompt
            except ValueError:
                messagebox.showwarning("Error", "Invalid Amount")

        tk.Button(amt_win, text="Next ➡", command=proceed_to_pass, bg=COLORS["btn_bg"], fg="white").pack(pady=15)

    def show_transfer_window(self):
        # Transfer Window
        t_win = tk.Toplevel(self)
        t_win.title(self.get_text("transfer"))
        t_win.configure(bg=COLORS["bg"])
        self.center_window(t_win, 500, 550)

        tk.Label(t_win, text=self.get_text("transfer"), font=("Segoe UI", 16, "bold"), bg=COLORS["bg"], fg=COLORS["header_bg"]).pack(pady=10)

        # Recipient Name
        tk.Label(t_win, text=self.get_text("rec_name"), bg=COLORS["bg"]).pack()
        rec_name_entry = tk.Entry(t_win, width=30)
        rec_name_entry.pack(pady=5)

        # Bank List Dropdown
        tk.Label(t_win, text=self.get_text("select_bank"), bg=COLORS["bg"]).pack()
        bank_combo = ttk.Combobox(t_win, values=BANK_LIST, width=27, state="readonly")
        bank_combo.pack(pady=5)
        bank_combo.current(0)

        # IFSC & Branch
        tk.Label(t_win, text=self.get_text("ifsc"), bg=COLORS["bg"]).pack()
        ifsc_entry = tk.Entry(t_win, width=30)
        ifsc_entry.pack(pady=5)

        tk.Label(t_win, text=self.get_text("branch"), bg=COLORS["bg"]).pack()
        branch_entry = tk.Entry(t_win, width=30)
        branch_entry.pack(pady=5)

        # Amount
        tk.Label(t_win, text=self.get_text("amount"), bg=COLORS["bg"]).pack()
        amt_entry = tk.Entry(t_win, width=30)
        amt_entry.pack(pady=5)

        def proceed_transfer():
            try:
                amt = float(amt_entry.get())
                rec_name = rec_name_entry.get()
                bank = bank_combo.get()
                if amt <= 0 or not rec_name: raise ValueError
                
                details = f"Transfer to {rec_name} ({bank})"
                t_win.destroy()
                self.prompt_password("Transfer", amt, details)
            except ValueError:
                messagebox.showerror("Error", "Invalid Details or Amount")

        tk.Button(t_win, text="Proceed to Pay", command=proceed_transfer, bg=COLORS["success"], fg="white", width=20).pack(pady=20)

    def prompt_password(self, trans_type, amount, details=""):
        # Password Verification Popup
        pwd_win = tk.Toplevel(self)
        pwd_win.title("Security Check")
        pwd_win.configure(bg=COLORS["bg"])
        self.center_window(pwd_win, 350, 200)

        tk.Label(pwd_win, text=f"Confirm {trans_type} of ₹{amount}", bg=COLORS["bg"], font=("Segoe UI", 10)).pack(pady=5)
        tk.Label(pwd_win, text="Enter Login Password:", bg=COLORS["bg"], font=("Segoe UI", 10, "bold")).pack(pady=5)
        
        pass_entry = tk.Entry(pwd_win, show="*", font=("Segoe UI", 12))
        pass_entry.pack(pady=5)

        def verify_and_execute():
            password = pass_entry.get()
            acc_num = self.current_user[0]
            
            if self.db.check_password(acc_num, password):
                success = self.db.update_balance(acc_num, amount, trans_type, details)
                pwd_win.destroy()
                if success:
                    messagebox.showinfo("Success", self.get_text("trans_success"))
                    self.show_dashboard()
                else:
                    messagebox.showerror("Failed", self.get_text("insufficient"))
            else:
                messagebox.showerror("Error", self.get_text("pass_fail"))

        tk.Button(pwd_win, text="Confirm Transaction", command=verify_and_execute, bg=COLORS["success"], fg="white").pack(pady=15)

    def show_history(self):
        top = tk.Toplevel(self)
        top.title(self.get_text("history"))
        top.configure(bg=COLORS["bg"])
        self.center_window(top, 700, 400)

        tk.Label(top, text=self.get_text("history"), font=("Segoe UI", 16, "bold"), 
                 bg=COLORS["bg"], fg=COLORS["header_bg"]).pack(pady=10)

        history = self.db.get_history(self.current_user[0])
        
        # Treeview
        tree_frame = tk.Frame(top)
        tree_frame.pack(fill="both", expand=True, padx=20, pady=20)

        cols = ("Type", "Amount", "Details", "Date")
        tree = ttk.Treeview(tree_frame, columns=cols, show="headings")
        tree.heading("Type", text="Type")
        tree.heading("Amount", text="Amount")
        tree.heading("Details", text="Details")
        tree.heading("Date", text="Date")
        
        tree.column("Type", width=100)
        tree.column("Amount", width=100)
        tree.column("Details", width=250)
        tree.column("Date", width=150)

        for item in history:
            tree.insert("", "end", values=item)
            
        tree.pack(fill="both", expand=True)

if __name__ == "__main__":
    app = BankApp()
    app.mainloop()