pesos = int(input('What do you have left in pesos? '))
soles = int(input('What do you have left in soles? '))
reais = int(input('What do you have left in reais? '))

usd = (pesos * 0.000287) + (soles * 0.2879) + (reais * 0.1799)
print(float(usd))
