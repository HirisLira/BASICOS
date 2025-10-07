nome=input("nome do cliente")
ano_de_nasc=int(input("ano de nascimento"))
ano_atual= 2025

idade= ano_atual- ano_de_nasc
if idade > 18:
    print ("maior de idade")
    