cp = int(input("Enter your costprice."))
sp = int(input("Enter your selling price."))
if cp>sp:
    print(f"It's a loss of {cp-sp}!")
elif cp<sp:
    print(f"It's a profit of {sp-cp}!")
else:
    print("You have not made any gain.")