# math game
import random

x = random.randint(1,10)
y = random.randint(1,10)

while True:
    print("1. Main")
    print("2. Quit")
    cois = int(input("= "))
    if cois == 1:
        print("--Level--")
        print("1. Easy")
        print("2. Medium")
        print("3. Hard")
        print("4. Extreme")
        play = int(input("= "))
        if play == 1:
            print("Level Easy")
            print(x, "+", y)
            ans = int(input("= "))
            if ans = x + y:
                print("the awnser is", x+y)
                print("yea u got it")
                break
            else:
                print("try again")
                print(x,"+",y)
                ans = int(input("= "))
                if ans = x+y:
                    print("the awnser is", x+y)
                    print("yea kamu berhasil")
                    break
        if play == 2:
            print("Medium Level")
            print(x, "-", y)
            ans = int(input("= "))
            if ans = x-y:
                print("the awnser is", x-y)
                print("yeah kamu benar king!")
                break
            else:
                print("Coba lagi nub")
                print(x, "-", y)
                ans = int(input("= "))
                if ans = x-y:
                    print("the awnser is", x-y)
                    print("yea kamu berhasil")
                    break
        if play == 3:
            print("Hard Level")
            print(x, "*", y)
            ans = int(input("= "))
            if ans = x*y:
                print("the awnser is", x*y)
                print("yeah kamu benar king!")
                break
            else:
                print("Coba lagi nub")
                print(x, "*", y)
                ans = int(input("= "))
                if ans = x*y:
                    print("the awnser is", x*y)
                    print("yea kamu berhasil")
                    break


    else:
        print("thx for playing")
        break
