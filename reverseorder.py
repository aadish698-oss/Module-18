n = int(input("Enter the value of n  :"))

print("numbers from {0} to {1} are: ".format(n,1))

for i in range(n,0,-1):
    print(i)

for i in range(1, n+3, 3):
    print(i)