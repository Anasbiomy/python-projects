import random


def show_score() :
    if not traying_list :
        print("Ther is no traying in the list")
    else:
        print(f"the best last score is {min(traying_list)}")
counter = 0 
traying_list = []
gussing_pc = random.randint(1 , 10)

value = input("do you want to play a game ".lower())
if value == "no" :
    exit()
else :
        show_score()

while value == "yes" :
    counter+=1
    try :
        gussing_user = int(input("Inter a numbet between 0 and 10 : "))
        if gussing_user >10 or gussing_user<0 :
            raise ValueError("pleas guess number in the range : ")
        # print(counter)

        if gussing_user == gussing_pc :
            traying_list.append(counter)
            print("you win ! ")
            show_score()
            value =input("do you want to play again : ".lower())
            if value == "No" :
                print("Thanks for your playing in our game have a nice day ")
            else:
                counter = 0 
                gussing_pc = random.randint(0 , 10)
                show_score()
                continue    
        elif gussing_user>gussing_pc :
            print("lower ")
        elif gussing_user<gussing_pc :
            print("higher ")
            counter+=1

    except ValueError as err:
        print(err)



      
     



   


   






