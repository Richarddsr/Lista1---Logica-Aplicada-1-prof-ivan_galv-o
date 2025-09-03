print("MAIOR LADO DO TRIÂNGULO ESCALENO")
lado1 = float(input("Digite o primeiro lado: "))
lado2 = float(input("Digite o segundo lado: "))
lado3 = float(input("Digite o terceiro lado: "))


if lado1 != lado2 and lado1 != lado3 and lado2 != lado3:
   
    if lado1 > lado2 and lado1 > lado3:
        print(f"O maior lado é: {lado1}")
    elif lado2 > lado3:
        print(f"O maior lado é: {lado2}")
    else:
        print(f"O maior lado é: {lado3}")
else:
    print("Este não é um triângulo escaleno.")

print()

