def fib(n):
    if n < 2:
        return n
    f = [0] * (n + 1)
    f[1] = 1
    for i in range(2, n + 1):
        f[i] = f[i - 1] + f[i - 2]
    return f[n]

print(fib(10))  # 55
print(fib(40))  # 102334155

#Ozimtushinib olishim uchun
#F(0)=0, F(1)=1
#F(2)=0+1=1
#F(3)=1+1=2
#F(4)=1+2=3
#F(5)=2+3=5
#F(6)=3+5=8
