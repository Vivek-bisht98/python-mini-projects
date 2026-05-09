import random
print("WELCOME TO THE OUR GAME")
while True: 
    item_choice=["Rock","Paper","Scissor"]
    comp_choice = random.choice(item_choice)

    user_choice = input("Enter your choice - Rock,Paper,Scissor :")
    if user_choice == comp_choice:
        print("Computer Choice is ",comp_choice)
        print("Both choice are same. Play Again")
    elif user_choice == "Rock":
        if comp_choice == "Paper":
            print("Computer Choice is ",comp_choice)
            print("OHH NO...YOU LOST")

        else :
            print("Computer Choice is ",comp_choice)
            print("OHH NO...YOU Win")


    elif user_choice == "Paper":
        if comp_choice == "Rock":
            print("Computer Choice is ",comp_choice)
            print("CONGRATS...YOU WIN")
        else :
            print("Computer Choice is ",comp_choice)
            print("OHH NO...YOU LOST")

    elif user_choice == "Scissor":
        if comp_choice == "Paper":
            print("Computer Choice is ",comp_choice)
            print("CONGRATS...YOU WIN")
        else :
            print("Computer Choice is ",comp_choice)
            print("OHH NO...YOU LOST")
