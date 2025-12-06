from art import logo
print(logo)

auction = {}
repeat = True
bidder = ""
max_bid = 0

while repeat:
    # TODO-1: Ask the user for input
    name = input("What is your name?: ")
    price = int(input("What is your bid?: $"))

    # TODO-2: Save data into dictionary {name: price}
    auction[name] = price

    # TODO-3: Whether if new bids need to be added
    more_bidder = ""
    while more_bidder != "yes" and more_bidder != "no":
        more_bidder = input("Are there any other bidders? Type 'yes' or 'no'.\n").lower()

        if more_bidder != "yes" and more_bidder != "no":
            print("Invalid input.")

    if more_bidder == "no":
        repeat = False
    else:
        print("\n" * 100)

# TODO-4: Compare bids in dictionary
for name in auction:
    if auction[name] > max_bid:
        winner = name
        max_bid = auction[name]

print(f"The winner is {winner} with a bid of ${max_bid}")

