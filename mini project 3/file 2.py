from file import*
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
