import random

symbols = ["🍒", "🍋", "🍊", "⭐", "💎"]

coins = 10
while True:
    print(f"You have {coins} coins")
    bet = int(input("Place a bet: "))
    if bet > coins:
        print("You are betting too much")
    elif bet < 1:
        print("You have to place a positive bet")
    else:
        coins -= bet
        s1 = random.choice(symbols)
        s2 = random.choice(symbols)
        s3 = random.choice(symbols)
    
        print(f"{s1}|{s2}|{s3}")
 
        if s1 == s2 == s3:
            print("Jackpot!")
            win = bet * 3
            print(f"You win {win} coins!")
            coins += win
        elif s1 == s2 or s1 == s3 or s2 == s3:
            win = int(bet * 1.5)
            print("Win!")
            print(f"You win {win} coins!")
            coins += win
        else:
            print("Loss!")
            
            
        if coins < 1:
            print("You lose!")
            break
        exit = input("Do you want to exit y or n? ").lower() == "y"
        if exit: break
        print("")



