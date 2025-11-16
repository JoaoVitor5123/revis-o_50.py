# Leia o nome do aluno e três notas (0–10). Calcule a média aritmética e mostre:
# “Aprovado” (média ≥ 7.0), “Recuperação” (5.0–6.9) ou “Reprovado” (< 5.0).
# Exiba: Nome: <nome> | Média: X.Y | Situação: <...>.
nome = input("Digite seu nome: ")
for i in range(3):
    nota = float(input("Digite sua nota: "))
    continue
media = (nota + nota + nota )/3
if media > 7:
   situação = "Aprovado!"
elif media > 5:
    situação = "Recuperação!"
elif media < 5:
     situação =  "Reprovado!"
print(f"O Aluno {nome}| A sua média foi {media}| E sua situação é {situação}")