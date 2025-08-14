idade = int(input("digite a idade"))
if 0 <= idade <= 12:
    print("criança")
elif 13<= idade <= 17:
    print("adolescente")
elif idade >=18:
    print("adulto") 
else:
    print("idade invalida")
