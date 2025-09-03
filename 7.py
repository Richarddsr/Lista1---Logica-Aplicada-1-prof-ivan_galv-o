print("PERCENTUAL DE VOTOS")
total_eleitores = int(input("Digite o total de eleitores: "))
votos_brancos = int(input("Digite os votos brancos: "))
votos_nulos = int(input("Digite os votos nulos: "))
votos_validos = int(input("Digite os votos válidos: "))

soma_votos = votos_brancos + votos_nulos + votos_validos

if soma_votos == total_eleitores:
    
    percentual_brancos = (votos_brancos * 100) / total_eleitores
    percentual_nulos = (votos_nulos * 100) / total_eleitores
    percentual_validos = (votos_validos * 100) / total_eleitores
    
    print(f"Votos brancos: {percentual_brancos:.2f}%")
    print(f"Votos nulos: {percentual_nulos:.2f}%")
    print(f"Votos válidos: {percentual_validos:.2f}%")
else:
    print("ERRO: A soma dos votos não confere com o total de eleitores!")
    print(f"Soma dos votos: {soma_votos}")
    print(f"Total de eleitores: {total_eleitores}")

print()
print("FIM DOS PROGRAMAS")


def triangulo_equilatero():

    print("\n=== TRIÂNGULO EQUILÁTERO ===")
    lado1 = float(input("Digite o primeiro lado: "))
    lado2 = float(input("Digite o segundo lado: "))
    lado3 = float(input("Digite o terceiro lado: "))
    
    if lado1 == lado2 == lado3:
        print("É um triângulo equilátero!")
    else:
        print("Não é um triângulo equilátero.")

def triangulo_isosceles():
    
    print("\n=== TRIÂNGULO ISÓSCELES ===")
    lado1 = float(input("Digite o primeiro lado: "))
    lado2 = float(input("Digite o segundo lado: "))
    lado3 = float(input("Digite o terceiro lado: "))
    
    if lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print("É um triângulo isósceles!")
    else:
        print("Não é um triângulo isósceles.")

def maior_lado_escaleno():
    
    print("\nMAIOR LADO DO TRIÂNGULO ESCALENO")
    lado1 = float(input("Digite o primeiro lado: "))
    lado2 = float(input("Digite o segundo lado: "))
    lado3 = float(input("Digite o terceiro lado: "))
    
    if lado1 != lado2 and lado1 != lado3 and lado2 != lado3:
        maior = max(lado1, lado2, lado3)
        print(f"O maior lado é: {maior}")
    else:
        print("Este não é um triângulo escaleno.")

def area_triangulo():
    
    print("\n=== ÁREA DO TRIÂNGULO ===")
    base = float(input("Digite a base do triângulo: "))
    altura = float(input("Digite a altura do triângulo: "))
    
    area = (base * altura) / 2
    print(f"A área do triângulo é: {area}")

def desconto_produto():
    
    print("\nDESCONTO DE 25%")
    preco = float(input("Digite o preço do produto: R$ "))
    
    desconto = preco * 0.25
    novo_preco = preco - desconto
    
    print(f"Preço original: R$ {preco:.2f}")
    print(f"Desconto de 25%: R$ {desconto:.2f}")
    print(f"Novo preço: R$ {novo_preco:.2f}")

def idade_em_dias():
  
    print("\nIDADE EM DIAS")
    anos = int(input("Digite os anos: "))
    meses = int(input("Digite os meses: "))
    dias = int(input("Digite os dias: "))
    
    total_dias = (anos * 365) + (meses * 30) + dias
    print(f"Sua idade em dias é: {total_dias} dias")

def percentual_votos():
  
    print("\nPERCENTUAL DE VOTOS")
    total_eleitores = int(input("Digite o total de eleitores: "))
    votos_brancos = int(input("Digite os votos brancos: "))
    votos_nulos = int(input("Digite os votos nulos: "))
    votos_validos = int(input("Digite os votos válidos: "))
    
    soma_votos = votos_brancos + votos_nulos + votos_validos
    
    if soma_votos == total_eleitores:
        percentual_brancos = (votos_brancos * 100) / total_eleitores
        percentual_nulos = (votos_nulos * 100) / total_eleitores
        percentual_validos = (votos_validos * 100) / total_eleitores
        
        print(f"Votos brancos: {percentual_brancos:.2f}%")
        print(f"Votos nulos: {percentual_nulos:.2f}%")
        print(f"Votos válidos: {percentual_validos:.2f}%")
    else:
        print("ERRO: A soma dos votos não confere com o total de eleitores!")
        print(f"Soma dos votos: {soma_votos}")
        print(f"Total de eleitores: {total_eleitores}")

