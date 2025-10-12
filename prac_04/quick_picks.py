import random

MIN_NUMBER = 1
MAX_NUMBER = 45
NUMBERS_EACH_PICK = 6

def main():
    """Program to generate however many quick picks the user inputs"""
    number_of_picks = int(input("How many quick picks?: "))

    for i in range(number_of_picks):
        quick_pick = []
        while len(quick_pick) < NUMBERS_EACH_PICK:
            random_number = random.randint(MIN_NUMBER, MAX_NUMBER)
            while random_number in quick_pick: # if number is already in quick_pick list, choose another random number
                random_number = random.randint(MIN_NUMBER, MAX_NUMBER)
            quick_pick.append(random_number) # keep adding random numbers to quick_pick until the
            quick_pick.sort() # print in ascending order
        print(" ".join(f"{random_number:2}" for random_number in quick_pick))

main()