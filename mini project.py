#Name input
login = input("Enter Your Name Here ...").strip().lower()

#VIP
vip_class = ["ahmed", "gamal", "mahmed"]
#normal
normal_class = ["hazem", "mona", "menna", "reda"]

#prices of products
print("Sir, please enter the prices of product.")
price1 = int(input("price of product one is >> ").strip())
price2 = int(input("price of product two is >> ").strip())
price3 = int(input("price of product three is >> ").strip())


#bill
all_prices = [price1, price2, price3]

total = price1 + price2 + price3
average = sum(all_prices) / len(all_prices)
total_after_tax = total + (total * .15)
normal = total_after_tax - (total_after_tax * .05)
vip = total_after_tax - (total_after_tax * .20)

#if vip
if login in vip_class:

    #over 1000
    if total > 1000:
        print("=" * 50)
        print("Okay sir!")
        print(f"The total price before tax is >> {total}")
        print(f"The average price before tax is >> {average:.2f}")
        print(f"The total price after tax is >> {total_after_tax:.2f}")
        print("Discount Value is 20% for VIP class")
        print(f"The final price after Discount include tax is >> {vip :.2f} ")
        print("Sir, you have a special gift 🎁 please go to the closest branch and recive it ;)")

    #not over 1000
    else:
        print("=" * 50)
        print("Okay sir!")
        print(f"The total price before tax is >> {total}")
        print(f"The average price before tax is >> {average:.2f}")
        print(f"The total price after tax is >> {total_after_tax:.2f}")
        print("Discount Value is 20% for VIP class")
        print(f"The final price after Discount include tax is >> {vip :.2f} ")

#if normal
elif login in normal_class:

    #over 1000
    if total > 1000:
        print("=" * 50)
        print("Okay sir!")
        print(f"The total price before tax is >> {total}")
        print(f"The average price before tax is >> {average:.2f}")
        print("Discount Value is 5% for normal particepate")
        print("For more Discount join The VIPs class")
        print(f"The total price after tax is >> {total_after_tax:.2f}")
        print(f"The final price after Discount include tax is >> {normal :.2f} ")
        print("Sir, you have a special gift 🎁 please go to the closest branch and recive it ;)")
    
    #not over 1000
    else:
        print("=" * 50)
        print("Okay sir!")
        print(f"The total price before tax is >> {total}")
        print(f"The average price before tax is >> {average:.2f}")
        print("Discount Value is 5% for normal particepate")
        print("For more Discount join The VIPs class")
        print(f"The total price after tax is >> {total_after_tax:.2f}")
        print(f"The final price after Discount include tax is >> {normal :.2f} ")

#if none
else:
    print("=" * 50)
    print("your card isn't recognized or you are not registered in the market")
    print("Do you want to keep in unrecognized register?")
    y_n = input("(yes/no)").strip().lower()

    #if yes
    if y_n == "yes" or y_n =="y":
        print("=" * 50)
        print("Okay sir!")
        print(f"The total price before tax is >> {total}")
        print(f"The average price before tax is >> {average :.2f}")
        print(f"The price after tax is >> {total_after_tax :.2f}")

    #if NO
    elif y_n == "no" or y_n == "n":
        print("=" * 50)
        print("(; Okay sir you should register in market to get more option and Discont on products ;)")

    else:
        print("=" * 50)
        print("Sorry this command isn't avalible here.")
