import csv

arquivo = open("tudo.csv", "r")

leitor = csv.reader(arquivo)

for linha in leitor:
    print(linha)

arquivo.close()
