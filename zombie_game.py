import time
import sys
input("Привет, это игра на зомби выживание (Нажмите Enter чтобы продолжить)")
def dots():
    for i in range(4):
        time.sleep(0.5)
        print(".", end="", flush=True)
    print("\r" + " " * (4 + 1), end="\r", flush=True)
dots()
print("")
print("Правила: Выбирай на свою интуицию, у тебя 100xp❤️")

heroes = ["Борец: Сильный, Имеется харизма, оружие: бензопила",
         "Баскетболист: Имеется реакция, оружие: топор",
         "Программист: Имеется логическое мышление, оружие: ноутбук",
         "Псих: Сильный и ловкий, имеется реакция, красивая внешность, оружие: катана"]
weapon_info = ["Бензопила: Хорошо в узих местах, шумный, медленный",
               "Топор: Нормально везде и во всем, шума мало",
               "Ноутбук: Нужно безопасное место, подключение к камерам, шанс связаться с выжившими",
               "Катана: Хорош в открытой местности, бесшумный, быстрый"]
hp = 100

def check_hp():
    if hp <= 0:
        print("\n💔 Ваше здоровье упало до 0. Вы погибли...")
        sys.exit()
    else:
        print(f"❤️ Осталось здоровья: {hp}%")


while True:

    try:

        hero = int(input("Давай выберем героя, выбери число от 1 до 4: "))
        dots()
        if hero == 1:
            print("Ваш персонаж: ", heroes[0])
            break
        elif hero == 2:
            print("Ваш персонаж: ", heroes[1])
            break
        elif hero == 3:
            print("Ваш персонаж: ", heroes[2])
            break
        elif hero == 4:
            print("Ваш персонаж: ", heroes[3])
            break
        else:
            print("Введите от 1 до 4")
    except ValueError:
            print("Введите число!")    
dots()
print("Давай узнаем информацию о твоем оружий? (Нажмите Enter чтобы продолжить)")
input()
dots()
if hero == 1:
     print(weapon_info[0])
elif hero == 2:
     print(weapon_info[1])
elif hero == 3:
      print(weapon_info[2])
elif hero == 4:
      print(weapon_info[3])
import time
print("Давай продолжем игру. Вы находитесь в общщежитии: после душа, зайдя в комнату увидели что на вашего друга напал зомби...")
dots()
answer1 = ("Ваши действия:")

while True:
    try:
        answer1 = int(input("Убить зомби(1), Убежать(2), Поговорить с зомби(3), Обездвижить зомби(4): "))
        if answer1 == 1:
            dots()
            if hero == 1: print("Вы убили его! Пришли на шум другие зомби, но вы их тоже убили.")
            elif hero == 2: print("Вы срубили голову зомби топором.")
            elif hero == 3: 
                print("Вы ударили его ноутбуком, и он вас убил.")
                sys.exit()
            elif hero == 4: print("Вы срубили голову зомби катаной!")
            break
        elif answer1 == 2:
            dots()
            if hero == 1: print("Вы убежали, вас мучает совесть.")
            elif hero == 2: print("Вы убежали и чувствуете вину.")
            elif hero == 3: print("Вы убежали и логически оправдали свои действия.")
            elif hero == 4: print("Вы убежали, вам наплевать.")
            break
        elif answer1 == 3:
            dots()
            if hero == 1:
                print("Зомби напал на вас, вы заражены.")
                hp -= 20
                check_hp()
            elif hero == 2: print("Зомби напал на вас, но вы среагировали.")
            elif hero == 3:
                print("Зомби напал на вас и вы умерли\nИгра закончена.")
                sys.exit()
            elif hero == 4: print("Зомби напал на вас, но вы его прикончили.")
            break
        elif answer1 == 4:
            dots()
            if hero == 1: print("Вы его связали одеялом.")
            elif hero == 2:
                print("Вы его обездвижили, но вы заражены.")
                hp -= 20
                check_hp()                
            elif hero == 3:
                print("Вы попытались, но вас убили.")
                sys.exit()
            elif hero == 4: print("Вы срубили ему руки и ноги.")
            break
        else:
            print("Введите число от 1 до 4!")
    except ValueError:
        print("Введите число!")

a = input("Продолжить игру? Да/Нет: ")
if a.lower() == "да":
    print("Продолжаем игру!")
    dots()
else:
    print("Выход из игры")
    dots()
    sys.exit()

print("Чтобы вы не сделали, вам товарища не спасти, и вам нужно поскорее уходить отсюда...")
print("КУДА ВЫ ПОЙДЕТЕ?: ")

while True:
    try:
        answer2 = int(input("Безопасная комната(1),Спущусь по лестнице(2), Выйду через окно(3), Поднимусь на крышу(4): "))
        if answer2 == 1:
            dots()
            if hero == 1:
                print("Вы заперлись и умерли с голоду.")
                sys.exit()
            elif hero == 2:
                print("Вы заперлись и умерли с голоду.")
                sys.exit()
            elif hero == 3: 
                print("Вы подключились к камерам и выбрались! (не встретив зомби)")
            elif hero == 4:
                print("Вы заперлись и умерли с голоду.")
                sys.exit()
            break
        elif answer2 == 2:
            dots()
            if hero == 1: 
                print("Вы встретили зомби, шум привлек других и вы умерли.")
                sys.exit()
            elif hero == 2:
                print("Вы убили зомби но вы заражены.")
                hp -= 20
                check_hp()
            elif hero == 3:
                print("Вы встретили зомби и погибли.")
                sys.exit()
            
            elif hero == 4: print("Вы встретили зомби и убили их!")
            break
        elif answer2 == 3:
            dots()
            if hero == 1: 
                print("Вы прыгнули и разбились.")
                sys.exit()
            elif hero == 2: print("Вы смогли перепрыгнуть на дерево и спустились!")
            elif hero == 3:
                print("Вы прыгнули и разбились.")
                sys.exit()
            elif hero == 4:
                print("Перепрыгнули на дерево и получили травму.")
                hp -= 20 
                check_hp()
            break
        elif answer2 == 4:
            dots()
            if hero == 1: print("На крыше, вы спустили лестницу и выбрались.")
            elif hero == 2:
                print("Лестница заела, вам не хватило сил спустить и вас убили.")
                sys.exit()
            elif hero == 3:
                print("Вас убили на крыше.")
                sys.exit()
            elif hero == 4:
                print("Вы смогли спустить лестницу но вас успели заразить.")
                hp -= 20
                check_hp()
            break
        else:
            print("Введите число от 1 до 4!")
    except ValueError:
        print("Введите число!")
a = input("\nПродолжить игру? Да/Нет: ")
if a.lower() == "да":
    print("Продолжаем игру!")
    dots()
else:
    print("Выход из игры...")
    sys.exit()

print("Вы выбрались наружу, проходя через спрот площадку увидели парочку на дереве, снизу их ждут зомби и они не могут выбраться")
print("ПОМОЖЕТЕ ИМ?")
while True:
    try:
        answer3 = int(input("Убить 2 зомби(1), Пройти мимо(2), Бросить камень в 1 зомби(3), Бросить им кусок мяса(4): "))
        if answer3 == 1:
            dots()
            if hero == 1:
                print("Вы убиваете этих зомбаков, вы заражены.")
                hp -= 20 
                check_hp()
            elif hero == 2: print("Вы сзади рубите голову одному зомбаку, затем второму.")
            elif hero == 3: 
                print("Вы умерли а парочка спряталась.")
                sys.exit()
            elif hero == 4:
                print("Вы одним движением катаны рассекаете им головы.")
            break
        elif answer3 == 2:
            dots()
            if hero == 1: print("Вы прошли мимо и вас мучает совесть.")
            elif hero == 2: print("Вы ушли, и чувствуете вину за это.")
            elif hero == 3: print("Вы ушли и логический оправдали свои действия.")
            elif hero == 4: print("Вы прошли мимо (вам наплевать).")
            break
        elif answer3 == 3:
            dots()
            if hero == 1: print("Вы отвлекли зомби на себя и спасли парочку!")
            elif hero == 2: print("Вы отвлекли зомби на себя и спасли парочку!")
            elif hero == 3:
                print("Вы отвлекли зомби на себя и вас убили, при этом пара выжила.")
                sys.exit()
            elif hero == 4: print("Вы отвлекли зомби на себя и спасли парочку!")
            break
        elif answer3 == 4:
            dots()
            if hero == 1: print("Зомби отвлеклись на мясо.")
            elif hero == 2: print("Зомби отвлеклись на мясо.")
            elif hero == 3: print("Зомби отвлеклись на мясо.")
            elif hero == 4: print("Зомби отвлеклись на мясо.")
            break
        else:
            print("Введите число от 1 до 4!")
    except ValueError:
        print("Введите число!")
a = input("\nПродолжить игру? Да/Нет: ")
if a.lower() == "да":
    print("Продолжаем игру!")
    dots()
else:
    print("Выход из игры...")
    sys.exit()



print("Вы вошли в универ и встретили охранника.")
answer4 = ("ЧТО БУДЕТЕ ДЕЛАТЬ? (он не знает о происходящем)")

while True:
    try:
        answer4 = int(input("Убить его(1), Рассказать о бо всем(2), Проигнорировать(3), Выйти из универа(4): "))
        if answer4 == 1:
            dots()
            if hero == 1: print("Вы убили его и вас мучает совесть.")
            elif hero == 2: print("Вы убили его и вы чувствуете вину.")
            elif hero == 3: 
                print("Вас побили и вы ранены.")
                hp -= 20
                check_hp()
            elif hero == 4: print("Вы убили его.")
            break
        elif answer4 == 2:
            dots()
            if hero == 1: print("Благодаря харизме вам поверили на слово.")
            elif hero == 2:
                print("Он не поверил и вы подрались.")
                hp -= 20
                check_hp()
            elif hero == 3: print("Вы показали камеры общежития и вам поверили.")
            elif hero == 4: 
                print("Он не поверил и вы подрались.")
                hp -= 20
                check_hp()
            break
        elif answer4 == 3:
            dots()
            if hero == 1:
                print("Ему не понравилось, и он напал на вас, Вы его убили ударом.")
                hp -= 20
                check_hp()
            elif hero == 2: print("Он схватил вас за руку но вывырубили его одним ударом.")
            elif hero == 3:
                print("Он вас побил за такое отношение и вы умерли.")
                sys.exit()
            elif hero == 4: print("Он начал применять силу но вы его без проблем вырубили.")
            break
        elif answer4 == 4:
            dots()
            if hero == 1:
                print("На вас начал нападать зомби, вы убежали в универ, но он успел вас ранить.")
                hp -= 20
                check_hp()
            elif hero == 2: print("Вы увидели зомби и убежали в универ.")              
            elif hero == 3:
                print("Вы вышли, но вас убили")
                sys.exit()
            elif hero == 4: print("На вас начал нападать зомби, вы убежали в универ.")
            break
        else:
            print("Введите число от 1 до 4!")
    except ValueError:
        print("Введите число!")

a = input("Продолжить игру? Да/Нет: ")
if a.lower() == "да":
    print("Продолжаем игру!")
    dots()
else:
    print("Выход из игры")
    dots()
    sys.exit()
