balance=0
def check_balance():
    print("Tptal balanve in your account is:",balance)

def deposite(d_amt):
    global balance
    balance = balance + d_amt
    print(d_amt,"Rs. deposited!")

def withdraw(w_amt):
    global balance
    if balance < w_amt:
        print("Insufficient funds!")
    else:
        balance = balance + w_amt
        print(w_amt,"Rs. withdraw!")
