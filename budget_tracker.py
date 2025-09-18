import os

budget={
    "income":0.0,
    "expences":[]
      
}
def add_income():
    amount= float(input("enter your income: $"))
    budget["income"] +=amount
    print(f"income updated,total amount is:${budget["income"]}")
def  add_expence():
    category= input("enter expence category eg(food,rent,etc): ")
    amount= float(input("enter your expence amount: $"))
    budget["expences"].append({"category": category,"amount":amount})
    print(f"added expences of:{"amount"} in { category} category.")
def view_summarry():
    print("\n--- budget summary--")
    print(f"total income:{budget["income"]}")
    total_expences=sum(expence["amount"] for expence in budget["expences"])
    print(f"total expences:{total_expences}")
    print(f"remaining balance:{budget["income"]-total_expences}")
    print("\nexpences breakdown:")
    for expence in budget["expences"]:
        print(f"-{expence["category"]}: {expence["amount"]}")
def save_file(filename="budget.txt"):
    with open(filename,"w") as file:
        file.write(f"expence-{expence["category"]}:{expence["amount"]}\n")
    print(f"data saved to {filename}")
def main():
    while True:
        print("\n--budget tracker menu--")
        print("1.add income")
        print("2.add expence")
        print("3.view summary")
        print("4.save and exit")
        choice= int(input("choose an option (1-4): "))
        if choice ==1:
            add_income()
        elif choice==2:
            add_expence()
        elif choice==3:
            view_summarry()
        elif choice==4:
            save_file()
            print("good bye!")
            break
        else:
            print("invalid option")
if __name__ =="__main__": 
    main()           
                          
