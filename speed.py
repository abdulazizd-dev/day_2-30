distance=float(input("Masofani kiriting >>> "))
soat=int(input("Soatni kiriting >>> "))
daq=int(input("Daqiqani kiriting >>> "))

jami=soat + daq / 60

tezlik_kmh=distance/jami
tezlik_ms = tezlik_kmh/3.6

print(f"O'rtacha tezlik >>> {tezlik_kmh:.2f} km/soat")
print(f"O'rtacha tezlik >>> {tezlik_ms: .2f} m/s")