import random
import matplotlib.pyplot as plt

math_prob = 1/6

def dice_roll():
    return random.choice([1,2,3,4,5,6])

def prob_visual(n):
    ones,twos,threes,fours,fives,sixes = 0,0,0,0,0,0
    ones_prob = []
    twos_prob = []
    threes_prob = []
    fours_prob = []
    fives_prob = []
    sixes_prob = []
    dice_roll_counts = []

    for i in range(1,n+1):
        roll = dice_roll()
        if roll == 1:
            ones += 1
        elif roll == 2:
            twos += 1
        elif roll == 3:
            threes += 1
        elif roll == 4:
            fours += 1
        elif roll == 5:
            fives += 1
        else:
            sixes += 1

        ones_prob.append(ones/i)
        twos_prob.append(twos/i)
        threes_prob.append(threes/i)
        fours_prob.append(fours/i)
        fives_prob.append(fives/i)
        sixes_prob.append(sixes/i)
        dice_roll_counts.append(i)
    
    plt.figure(figsize=(8,6))
    plt.plot(dice_roll_counts, ones_prob, label='1 Probability', color='blue')
    plt.plot(dice_roll_counts, twos_prob, label='2 Probability', color='orange')
    plt.plot(dice_roll_counts, threes_prob, label='3 Probability', color='green')
    plt.plot(dice_roll_counts, fours_prob, label='4 Probability', color='red')
    plt.plot(dice_roll_counts, fives_prob, label='5 Probability', color='purple')
    plt.plot(dice_roll_counts, sixes_prob, label='6 Probability', color='brown')
    plt.axhline(y=math_prob, color='black', linestyle='--', label='Math Probability (1/6)')
    plt.title('Dice Roll Probability Visualization')
    plt.xlabel('number of dice rolls')
    plt.ylabel('probability')
    plt.grid()
    plt.tight_layout()
    plt.legend()
    plt.show()

if __name__ == "__main__":
    try:
        rolling = int(input("Enter number of dice rolls for probability visualizatio: "))
        prob_visual(rolling)

    except ValueError:
        print("Please enter only numbers, for better visual go above 100")