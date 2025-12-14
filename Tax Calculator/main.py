inputYears = int(input("How old are you in years?"))
decades = inputYears // 10
years = inputYears % 10
if(years == 0):
    print("You are " + str(decades) +" decades old")
else:
    if(years == 1):
        print("You are " + str(decades) +" decades and " + str(years) + " year old")
    else:
        print("You are " + str(decades) +" decades and " + str(years) + " years old")