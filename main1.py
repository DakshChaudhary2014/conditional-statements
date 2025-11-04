actual_cost = float(input("please enter the actual cost :"))
sales_cost = float(input("please enter the sales cost :"))

if (sales_cost > actual_cost):
    amount = sales_cost - actual_cost
    print("total profit :" , amount)

else:
    print("no profit!!")