class bankmanagement():
    def __init__(self):
        self.file="Bankacc.txt"
    def create_account(self):
        acc_no=int(input("enter your account number:"))
        name=input("enter account holder name:")
        bank_bal=int(input("enter your account balance:"))
        try:
            with open (self.file,"r") as f:
                bankm=f.readlines()
        except:
            bankm=[]
        for bank in bankm:
            if bank.strip()=="":
                continue
            a,n,b= bank.strip().split(",")
            if a== str(acc_no):
                print("already account created")
                return
        with open(self.file,"a") as f:
            f.write(str(acc_no)+","+name+","+str(bank_bal)+"\n")
            print("account created")
    def view_accounts(self):
        with open(self.file,"r") as f:
            bankm=f.readlines()
        if not bankm:
            print("no accounts to view")
            return
        print("\nAccounts")
        for bank in bankm:
            if bank.strip()=="":
                continue
            a,n,b=bank.strip().split(",")
            print("\naccount no:",a,"\naccount holder name:",n,"\nbank balance:",b)
    def search_account(self):
        acc_no=int(input("enter your account number:"))
        with open(self.file,"r") as f:
            bankm=f.readlines()
        found=False
        for bank in bankm:
            if bank.strip()=="":
                continue
            a,n,b=bank.strip().split(",")
            if a==str(acc_no):
                print("\naccount no:",a,"\naccount holder name:",n,"\nbank balnce:",b)
                found=True
        if not found:
            print("invalid account number")
    def deposit_money(self):
        acc_no=int(input("enter your account no:"))
        depo=int(input("enter amount:"))
        with open(self.file,"r") as f:
            bankm=f.readlines()
        new_bal=[]
        found=False
        for bank in bankm:
            if bank.strip()=="":
                continue
            a,n,b=bank.strip().split(",")
            if a==str(acc_no):
                new_balance=int(b)+depo
                new_bal.append(a+","+n+","+str(new_balance)+"\n")
                found=True
            else:
                new_bal.append(bank)
        with open (self.file,"w") as f:
            f.writelines(new_bal)
        
        if found:
            print("amount deposited successfully")
        else:
            print("invalid account number")
    def withdraw_money(self):
        acc_no=int(input("enter your account no:"))
        withdraw=int(input("enter amount:"))
        with open(self.file,"r") as f:
            bankm= f.readlines()
        draw=[]
        found=False
        for bank in bankm:
            if bank.strip()=="":
                continue
            a,n,b=bank.strip().split(",")
            if a==str(acc_no):
                found=True
                if int(b)>=withdraw:
                    new_balance=int(b)-withdraw
                    draw.append(a+","+n+","+str(new_balance)+"\n")
                    print("amount withdraw successfully")
                  
                else:
                    print("insufficient balance :(")
                    draw.append(bank)
            else:
                draw.append(bank)
                    
        with open(self.file,"w" ) as f:
            f.writelines(draw)
        if not found:
            print("invalid account number")
system=bankmanagement()
while True:
    print("\n BANK MANAGEMENT SYSTEM")
    print("1.create account")
    print("2.view accounts")
    print("3.search acounts")
    print("4.deposit money")
    print("5.withdraw money")
    print("6.exit BMS")
    choice=int(input("enter your choice:"))
    if choice==1:
        system.create_account()
    elif choice==2:
        system.view_accounts()
    elif choice==3:
        system.search_account()
    elif choice==4:
        system.deposit_money()
    elif choice==5:
        system.withdraw_money()
    elif choice==6:
        print("-------------exiting BANK MANAGEMENT SYSTEM--------------")
        break
    else:
        print("invalid choice")
            
        

            
