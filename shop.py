print("Nimalar xohlaysiz shep")
product= str(input("1-mahsulot nomini kiriting >>> "))
cnt=int(input("Nechta olasiz >>> "))
price=float(input("Narini kiriting >>> "))
product2= str(input("2-mahsulot nomini kiriting >>> "))
cnt2=int(input("Nechta olasiz >>> "))
price2=float(input("Narini kiriting >>> "))


print(f"{product} >>>  {cnt*price}")
print(f"{product2} >>> {cnt2*price2}")
p1=(cnt*price)
p2=(cnt2*price2)
jami=p1+p2
print(f"Jami >>> {jami}")
print("Bizda 10% chegirma bor")


money=float(input("Qancha puliz bor >>> "))
newprice=jami*0.1
chegirma=jami-newprice
print("Chegirmadan keyingi summa >>> ",chegirma)
qaytim=money-chegirma
print(f"Qaytim >>> {qaytim:.2f}")
print("MrAbel dokoniga xush kelibsiz")
print("11.12.2026")
