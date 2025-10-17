"""
CP1404 Practical
Hex Colours
"""


COLOUR_TO_HEX = {"ABSOLUTE ZERO": "#0048ba",
                 "ACID GREEN": "#b0bf1a",
                 "AMBER": "#ffbf00",
                 "BITTER LIME": "#bfff00",
                 "BLACK": "#000000",
                 "BLUE VIOLET": "#8a2be2",
                 "BRILLIANT ROSE": "#ff55a3",
                 "CANARY": "#ffff99",
                 "CARIBBEAN GREEN": "#00cc99",
                 "HOT MAGENTA": "#ff1dce",
                 "ICEBERG": "#71a6d2"}


for colour, hex_code in COLOUR_TO_HEX.items():
    print(f"{colour:4} is {hex_code} ")

print(COLOUR_TO_HEX)

state_code = input("Enter a colour from the list above").upper()
while state_code != "":
    if state_code in COLOUR_TO_HEX:
        print(state_code, "is", COLOUR_TO_HEX[state_code])
    else:
        print("Invalid colour,  please try again")
    state_code = input("Enter a colour from the list above").upper()