import random
word_ch = ["yousf","samim","farzad"]

fri_word = random.choice(word_ch)
print(fri_word)

num_word = len(fri_word)
print(num_word)
listof = []
for we in fri_word:
    listof += "-"
print(f"{''.join(listof)}")
endgame = False
vlues = 6
while  endgame== False:
    guess = input("guess the letters : ").lower()
    for a in range(0, num_word):
        if fri_word[a] == guess:
            listof[a]= guess

    if guess not in fri_word:
        vlues -= 1
        print("your guess is wrong")
        if vlues == 0:
            endgame = True
            print("you lost")

    print(f"{' '.join(listof)}")
    if "-" not in listof:
        endgame = True
        print("you have won the match")


