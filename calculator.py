things = {
    "md":35.5,
    "t":29.5,
    "cm":30.5,
    "buff":79,
    "bacha":9,
    "choti dahi":19,
    "badi dahi":33,
    "10 wale cup":9,
    "tadka":9.5,
    "Plain lassi":9,
    "Plain premium":19,
    "33 wali bread":32,
    "20 wali bread":18,
    "10 wali bread":9,
    "10 wale bund":9.5,
    "fruit bread":19,
    "brown bread":58,}

total = 0

for item in things:
    user_input = input(f"Enter {item} quantity: ")
    if user_input == "":
        qty = 0
    else:
        qty = int(user_input)

    total = total + (things[item]*qty)



print ("Total = ", total)