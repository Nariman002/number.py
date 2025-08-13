low = 0
high = 100

target = int(input("0-100 arasında bir ədəd daxil edin (məs: 40): "))

steps = 0
while low <= high:
    guess = (low + high) // 2
    steps += 1
    print(f"Təxmin: {guess}")
    
    if guess == target:
        print(f"\n✅ Tapıldı! Ədəd: {guess} ({steps} addımda)")
        break
    elif guess < target:
        low = guess + 1
    else:
        high = guess - 1
