valor = float(input("digite o valor da compra: "))
if valor > 100:
  valor_final = valor *0.10 # aplica 10 de desconto 
  print(f"valor final com desconto: R${valor_final:.2f}")
else:
  print(f"valor final: R${valor:.2f}")