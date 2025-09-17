import random
import time

energy = 100
food = 100
water = 100
morale = 100
check = True

print("🏝️ Welcome to the Survival Island Game! Coded by Miro!")
time.sleep(1)

def check_status(day):
    global water, food, energy, morale, check
    if water <= 0:
        print(f"\n💀 You died from thirst on day {day} with:")
    elif food <= 0:
        print(f"\n💀 You died from hunger on day {day} with:")
    elif energy <= 0:
        print(f"\n💀 Your energy was drained and you died from exhaustion on day {day} with:")
    elif morale <= 0:
        print(f"\n💀 You lost hope and ended your life on day {day} with:")
    else:
        return False  # още си жив

    # ако е влязло тук – значи си мъртъв
    print(f"💧 {water} water, 🍖 {food} food, ⚡ {energy} energy, 😀 {morale} morale")
    check = False
    return True


# избор на режим
mode = ""
while mode not in ["easy", "medium", "hard"]:
    mode = input("What mode do you want - easy, medium or hard? ")

if mode == "easy":
    for day in range(1, 31):
        print("\n")
        print("In the end of the day you will lose 10 water, 10 food, 5 energy and 5 morale.")
        if day % 7 == 0:
            print("\n🌪️ A storm hit the island! You lost 12 energy and 8 food, morale -2")
            energy -= 12
            food -= 8
            morale -= 2
            if check_status(day): break

        if day % 3 == 0:
            uv = random.randint(5, 10)
            print(f"\n☀️ Hot sun! UV index {uv}. Lost {uv} energy, {2*uv} water and {int(uv*0.7)} morale.")
            water -= 2 * uv
            energy -= uv
            morale -= int(uv * 0.7)
            if check_status(day): break

        print(f"\n📅 Day {day}")
        print(f"⚡ Energy: {energy} | 🍖 Food: {food} | 💧 Water: {water}")
        if morale > 80: print(f"😀 Morale: {morale}\n")
        elif morale > 64: print(f"😃 Morale: {morale}\n")
        elif morale > 51: print(f"🙂 Morale: {morale}\n")
        elif morale > 34: print(f"😐 Morale: {morale}\n")
        elif morale > 21: print(f"😞 Morale: {morale}\n")
        else: print(f"😭 Morale: {morale}\n")

        print("(1) Hunting → +35 food, -17 energy, -5 morale")
        print("(2) Collecting water → +35 water, -9 energy")
        print("(3) Rest → +25 energy, +12 morale, -8 food, -8 water")
        print("(4) Exploring → random event")

        choice = int(input("Enter your choice: "))
        while choice not in [1, 2, 3, 4]:
            choice = int(input("Enter correct choice (1-4): "))

        if choice == 1:
            print("Hunting..."); time.sleep(1)
            food += 35; energy -= 17; morale -= 5
        elif choice == 2:
            print("Collecting water..."); time.sleep(1)
            water += 35; energy -= 9
        elif choice == 3:
            print("Resting..."); time.sleep(2)
            energy += 25; morale += 12; food -= 8; water -= 8
        elif choice == 4:
            print("Exploring..."); time.sleep(2)
            rand = random.choice(["water", "food", "animal", "gold", "nothing", "scenery"])
            if rand == "water": print("💧 Found spring! +45 water"); water += 45
            elif rand == "food": print("🍖 Found fruits! +45 food"); food += 45
            elif rand == "animal": print("🐺 Animal attack! -25 energy, -10 morale"); energy -= 25; morale -= 10
            elif rand == "gold": print("💰 Found useless gold.")
            elif rand == "nothing": print("😞 Found nothing... morale -4"); morale -= 4
            elif rand == "scenery": print("🌅 Beautiful sunrise! +25 morale"); morale += 25
        if check_status(day): break

        water -= 10; food -= 10; morale -= 5; energy -= 5
        if check_status(day): break

        print("✅ You survived the day!")
        time.sleep(1.5)

elif mode == "medium":
    for day in range(1, 31):
        print("\n")
        print("In the end of the day you will lose 10 water, 10 food, 5 energy and 5 morale.")
        if day % 5 == 0:
            print("\n🌪️ A storm hit the island! -15 energy, -10 food, morale -5")
            energy -= 15; food -= 10; morale -= 5
            if check_status(day): break

        if day % 3 == 0:
            uv = random.randint(5, 12)
            print(f"\n☀️ Hot sun! UV index {uv}. Lost {uv} energy, {2*uv} water and {int(uv*0.7)} morale.")
            water -= 2 * uv; energy -= uv; morale -= int(uv * 0.7)
            if check_status(day): break

        print(f"\n📅 Day {day}")
        print(f"⚡ Energy: {energy} | 🍖 Food: {food} | 💧 Water: {water}")
        if morale > 80: print(f"😀 Morale: {morale}\n")
        elif morale > 64: print(f"😃 Morale: {morale}\n")
        elif morale > 51: print(f"🙂 Morale: {morale}\n")
        elif morale > 34: print(f"😐 Morale: {morale}\n")
        elif morale > 21: print(f"😞 Morale: {morale}\n")
        else: print(f"😭 Morale: {morale}\n")

        print("(1) Hunting → +30 food, -20 energy, -5 morale")
        print("(2) Collecting water → +30 water, -10 energy")
        print("(3) Rest → +20 energy, +10 morale, -10 food, -10 water")
        print("(4) Exploring → random event")

        choice = int(input("Enter your choice: "))
        while choice not in [1, 2, 3, 4]:
            choice = int(input("Enter correct choice (1-4): "))

        if choice == 1:
            print("Hunting..."); time.sleep(1)
            food += 30; energy -= 20; morale -= 5
        elif choice == 2:
            print("Collecting water..."); time.sleep(1)
            water += 30; energy -= 10
        elif choice == 3:
            print("Resting..."); time.sleep(2)
            energy += 20; morale += 10; food -= 10; water -= 10
        elif choice == 4:
            print("Exploring..."); time.sleep(2)
            rand = random.choice(["water", "food", "animal", "gold", "nothing", "scenery"])
            if rand == "water": print("💧 Found spring! +40 water"); water += 40
            elif rand == "food": print("🍖 Found fruits! +40 food"); food += 40
            elif rand == "animal": print("🐺 Animal attack! -30 energy, -15 morale"); energy -= 30; morale -= 15
            elif rand == "gold": print("💰 Found useless gold.")
            elif rand == "nothing": print("😞 Found nothing... morale -5"); morale -= 5
            elif rand == "scenery": print("🌅 Beautiful sunrise! +20 morale"); morale += 20
        if check_status(day): break

        water -= 10; food -= 10; morale -= 5; energy -= 5
        if check_status(day): break

        print("✅ You survived the day!")
        time.sleep(1.5)

elif mode == "hard":
    for day in range(1, 31):
        print("\n")
        print("In the end of the day you will lose 11 water, 10 food, 5 energy and 6 morale.")
        if day % 4 == 0:
            print("\n🌪️ A storm hit the island! -17 energy, -12 food, morale -6")
            energy -= 17; food -= 12; morale -= 6
            if check_status(day): break

        if day % 3 == 0:
            uv = random.randint(7, 12)
            print(f"\n☀️ Hot sun! UV index {uv}. Lost {uv} energy, {2*uv} water and {int(uv*0.8)} morale.")
            water -= 2 * uv; energy -= uv; morale -= int(uv * 0.8)
            if check_status(day): break

        print(f"\n📅 Day {day}")
        print(f"⚡ Energy: {energy} | 🍖 Food: {food} | 💧 Water: {water}")
        if morale > 80: print(f"😀 Morale: {morale}\n")
        elif morale > 64: print(f"😃 Morale: {morale}\n")
        elif morale > 51: print(f"🙂 Morale: {morale}\n")
        elif morale > 34: print(f"😐 Morale: {morale}\n")
        elif morale > 21: print(f"😞 Morale: {morale}\n")
        else: print(f"😭 Morale: {morale}\n")

        print("(1) Hunting → +25 food, -20 energy, -5 morale")
        print("(2) Collecting water → +25 water, -15 energy")
        print("(3) Rest → +17 energy, +9 morale, -11 food, -12 water")
        print("(4) Exploring → random event")

        choice = int(input("Enter your choice: "))
        while choice not in [1, 2, 3, 4]:
            choice = int(input("Enter correct choice (1-4): "))

        if choice == 1:
            print("Hunting..."); time.sleep(1)
            food += 25; energy -= 20; morale -= 5
        elif choice == 2:
            print("Collecting water..."); time.sleep(1)
            water += 25; energy -= 15
        elif choice == 3:
            print("Resting..."); time.sleep(2)
            energy += 17; morale += 9; food -= 11; water -= 12
        elif choice == 4:
            print("Exploring..."); time.sleep(2)
            rand = random.choice(["water", "food", "animal", "gold", "nothing", "scenery"])
            if rand == "water": print("💧 Found spring! +35 water"); water += 35
            elif rand == "food": print("🍖 Found fruits! +35 food"); food += 35
            elif rand == "animal": print("🐺 Animal attack! -35 energy, -17 morale"); energy -= 35; morale -= 17
            elif rand == "gold": print("💰 Found useless gold.")
            elif rand == "nothing": print("😞 Found nothing... morale -6"); morale -= 6
            elif rand == "scenery": print("🌅 Beautiful sunrise! +15 morale"); morale += 15
        if check_status(day): break

        water -= 11; food -= 10; morale -= 5; energy -= 6
        if check_status(day): break

        print("✅ You survived the day!")
        time.sleep(1.5)

if check:
    print("\n🎉 Congratulations! You survived 30 days on the island! Final stats:")
    print(f"💧 {water} water, 🍖 {food} food, ⚡ {energy} energy, 😀 {morale} morale")
