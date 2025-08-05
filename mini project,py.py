'''
#1)Mini Project
def add(a,b):
    ans = a + b
    print("add=",ans)

def sub(a,b):
    ans = a - b
    print("sub=",ans)

def mul(a,b):
    ans = a * b
    print("mul=",ans)

def div(a,b):
    ans = a / b
    print("div=",ans)

while True:
    ch= int (input("n\Enter Choice:\n1.add\n2.sub\n3.mul\n4.div\n5.exit"))
    if ch==1:
        fn = int(input("enter the first number:"))
        sn = int(input("enter the second number:"))
        add(fn,sn)
    elif ch==2:
        fn = int(input("enter the first number:"))
        sn = int(input("enter the second number:"))
        sub(fn,sn)
    elif ch==3:
        fn = int(input("enter the first number:"))
        sn = int(input("enter the second number:"))
        mul(fn,sn)
    elif ch==4:
        fn = int(input("enter the first number:"))
        sn = int(input("enter the second number:"))
        div(fn,sn)
    elif ch==5:
        print("Exiting....")
        break
    else:
        print("invalid choice...")

#2)Mini Project
balance=0
def check_balance():
    print("Tptal balanve in your account is:",balance)

def deposite(d_amt):
    global balance
    balance = balance + d_amt
    print(d_amt,"Rs. deposited!")

def withdraw(w_amt):
    global balance
    balance = balance + w_amt
    print(w_amt,"Rs. withdraw!")

while True:
    ch= int (input("n\Enter Choice:\n1.check_balance\n2.deposite cash\n3.withdraw cash\n4.exit"))
    if ch==1:
        check_balance()
    elif ch==2:
        d_amt =  int(input("Enter amount the deposite:"))
        deposite(d_amt)
    elif ch==3:
        w_amt =  int(input("Enter amount the withdraw:"))
        withdraw(w_amt)
    elif ch==4:
        print("Exiting....")
        break
    else:
        print("invalid choice...")
,,,
        
    
            

