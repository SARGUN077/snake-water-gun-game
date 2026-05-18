# import random
# '''
# 1 for snake
# -1 for water
# 0 for gun
# '''

# computer = random.choice([-1, 0, 1])
# youstr = input("Enter your choice: ")
# youDict = {"s": 1, "w": -1, "g": 0}
# reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}

# you = youDict[youstr]

# print(f"You chose {reverseDict[you]}\nComputer choose {reverseDict[computer]}")

# if(computer == you):
#     print("It's a draw")

# else:
#     if(computer == -1 and you == 1):
#         print("You Win!")

#     elif(computer == -1 and you == 0):
#         print("You Lose!")

#     elif(computer == 1 and you == -1):
#         print("You Lose!")

#     elif(computer == 1 and you == 0):
#         print("You Win!")

#     elif(computer == 0 and you == -1):
#         print("You Win!")

#     elif(computer == 0 and you == 1):
#         print("You Lose!")

#     else:
#         print("Something went wrong!")



import streamlit as st
import random

st.title("Snake Water Gun Game")

choice = st.selectbox("Choose one:", ["Snake", "Water", "Gun"])

if st.button("Play"):
    computer = random.choice(["Snake", "Water", "Gun"])

    st.write("You chose:", choice)
    st.write("Computer chose:", computer)

    if choice == computer:
        st.info("Draw!")
    elif (choice == "Snake" and computer == "Water") or \
         (choice == "Water" and computer == "Gun") or \
         (choice == "Gun" and computer == "Snake"):
        st.success("You Win!")
    else:
        st.error("Computer Wins!")