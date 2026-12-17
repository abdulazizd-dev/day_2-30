son=int(input("3 xonali son kiriting >>> "))
a=son//100
b=son//10 % 10
c=son%10
cnt=a+b+c
tes=c*100+b*10+a
print(f"Yig'ondi >>> {a} + {b} + {c} = {cnt}")
print(f"Teskarisi >>> {tes}")