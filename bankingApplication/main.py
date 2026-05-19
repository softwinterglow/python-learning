def show_balance():
    print(f"your balance is {balance:.2f}")

def deposit():
    amount = float(input("enter an amount to be deposited: "))
    if amount<0:
        print("not a valid amount: ")
        return 0
    else:
        return amount

def withDraw():
    amount = float(input("enter the amount you want to withdraw: "))
    if amount<0:
        print("invalid amount: ")
        return 0
    elif amount>balance:
        print("infsufficient balance: ")
        return 0
    else:
        return amount
        
         

balance = 0
is_running = True

while is_running:
    print("Banking program: ")
    print("1.Show balance: ")
    print("2.Deposit: ")
    print("3.Withdraw: ")
    print("4.Exit: ")

    choice = int(input("enter your choice: "))

    if choice ==1:
        show_balance()
    elif choice == 2:
        balance +=deposit() 
    elif choice ==3:
        balance -=withDraw()
    elif choice ==4:
        is_running= False
    else:
        print("That is not a valid choice: ")        


print("Thank you have a nice day! : ")
