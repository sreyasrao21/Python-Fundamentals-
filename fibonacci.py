def fibbo(n):
    if n==0:
        return 0
    return n + fibbo(n-1)
print(fibbo(int(input("Enter the value: "))))