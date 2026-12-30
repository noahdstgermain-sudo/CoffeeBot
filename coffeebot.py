'''
Coded on Wed Dec 30 2026
Created By Noah StGermain

This is is a simple text chatbot called CoffeeBot. 
You type messages to it, and it replies based on keywords.
It can say hello, list coffee types, describe what each drink is, 
list syrup flavors, and show prices, though it can't take orders 
yet. It keeps chatting with you until you type `stop`.
'''

menu = {
    "Espresso": 2.99,
    "Latte": 4.99,
    "Cappuccino": 5.99,
    "Americano": 2.99,
    "Doppio": 1.99
}

flavors = [
    "French Vanilla",
    "Hazelnut",
    "Caramel"
]

descriptions = {
    "espresso": "A single, concentrated shot of strong, rich coffee brewed under high pressure.",
    "latte": "Espresso mixed with a large amount of steamed milk and topped with a thin layer of milk foam.",
    "cappuccino": "Equal parts espresso, steamed milk, and thick, airy milk foam, giving it a stronger coffee flavor and frothier texture than a latte.",
    "americano": "Espresso diluted with hot water, making it similar in strength and size to regular drip coffee.",
    "doppio": "A double shot of espresso, giving you twice the amount of coffee and caffeine."
}

print("🪴 Hey there! I am CoffeeBot! You can type 'stop' to stop any time! What can I help you with?\n")

running = True
while running == True:
    user_input = input("> ").lower().strip()
    word_check = user_input.split()

    if user_input == "stop":
        print("🪴 Bye!\n")
        running = False

    elif "hi" in word_check or "hello" in word_check or "hi!" in word_check or "hello!" in word_check:
        print("🪴 Hey there! What can I help you with?\n")

    elif "how are you" in user_input:
        print("🪴 Doing great, thanks!\n")

    elif "types" in word_check or "type" in word_check or "types?" in word_check or "type?" in word_check:
        menu_items = list(menu)

        if len(menu_items) == 0:
            print("🪴 We don't have coffee right now.\n")

        elif len(menu_items) == 1:
            print(f"🪴 We have {menu_items[0]}.\n")

        elif len(menu_items) == 2:
            print(f"🪴 We have {menu_items[0]} and {menu_items[1]}.\n")

        else:
            print(f"🪴 We have {', '.join(menu_items[:-1])}, and {menu_items[-1]}! Would you like me to describe any for you? Type a name or 'no' if not.\n")
            
            while True:
                choice = input("> ").lower().strip()

                if choice == "stop":
                    print("🪴 Bye!\n")
                    running = False
                    break

                if choice in ("no", "n", "stop"):
                    print("🪴 Okay! What else can I help you with?\n")
                    break

                matched = False

                for name, desc in descriptions.items():
                    if name in choice:
                        print(f"🪴 {desc} Would you like me to describe any other ones? (Type a name or 'no'.)\n")
                        matched = True
                        break

                if not matched:
                    print("🪴 I didn't see a coffee name there. Type a coffee name or 'no'.\n")


    elif "flavors" in word_check or "flavor" in word_check or "flavors?" in word_check or "flavor?" in word_check:
       
        if len(flavors) == 0:
            print("🪴 We don't have flavors right now.\n")

        elif len(flavors) == 1:
            print(f"🪴 We have {flavors[0]}.\n")

        elif len(flavors) == 2:
            print(f"🪴 We have {flavors[0]} and {flavors[1]}.\n")

        else:
            print(f"🪴 We have {', '.join(flavors[:-1])}, and {flavors[-1]}!\n")


    elif "price" in word_check or "prices" in word_check or "price?" in word_check or "prices?" in word_check:
        for coffee, price in menu.items():
            print(f"🪴 {coffee}: ${price:.2f}")
        print()

    elif "want to have" in user_input or "want a" in user_input or "i would like" in user_input:
        print("🪴 I can't take orders yet.\n")

    else:
        print("🪴 I don't know that one yet.\n")
