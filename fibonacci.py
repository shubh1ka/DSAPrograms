n = int(input())
a=0
b=1
fib=0
for i in range(0,n):
    print(a,end=" ")
    fib=a+b
    a = b
    b=fib


