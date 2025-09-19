from operator import length_hint

print("NOTAS - Média")
nome = input("Qual nome do aluno: ")
nota=input("Digite a nota do aluno: ")

Notas={
    "Joana Andrade":100.00,
    "Pedro Cardoso":70.00,
    "Analice Rebouças":80.00,
    "Murilo Gonçalves":30.00,
    "Cassiano Costa":50.00,
}

Notas[nome]=nota

print(Notas)