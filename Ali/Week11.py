index = 1
f = 0
for index in range (1, 11):
    f += 1
    print(f)

star = "*"
num = 1
for index in range(1, 6):
    print(star * num)
    num += 1


for index in range(0, 6):
    print(star * num)
    num -= 1

t = sum(range(1, 11))
print(t)

password = "1234"
password =  input("Enter your password: ")

while password != "1234":
    print("Incorrect password.")
    password = input("Enter your password: ")

num = int(input("Enter a number: "))
for index in range (1, num + 1):
    f += 1
    print(f)

numbers = [12, 75, 100, 150, 180, 145, 525, 50]
for bibble in numbers:
    if bibble > 500:
        break
    if bibble > 100:
        continue
    if bibble % 5 == 0:
        print(bibble)

# not sure how to do this one: reverse an integer number

nyhooh = int(input("Enter a number: "))
num = 1
for index in range(1, 16):
    print(nyhooh * num)
    num += 1