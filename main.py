def verificar_paridade(numero):
    """
    Verifica se um número inteiro é par ou ímpar.

    Argumento:
    numero (int): O número a ser verificado.

    Retorna:
    str: Uma mensagem indicando se o número é par ou ímpar.
    """
    if numero % 2 == 0:
        return f"O número {numero} é **par**."
    else:
        return f"O número {numero} é **ímpar**."

# --- Exemplos de uso ---

# 1. Teste com um número par
numero1 = 10
resultado1 = verificar_paridade(numero1)
print(f"Resultado 1: {resultado1}")

# 2. Teste com um número ímpar
numero2 = 7
resultado2 = verificar_paridade(numero2)
print(f"Resultado 2: {resultado2}")

# 3. Teste com entrada do usuário
try:
    entrada_usuario = input("\nDigite um número inteiro: ")
    numero_usuario = int(entrada_usuario)
    resultado_usuario = verificar_paridade(numero_usuario)
    print(f"Resultado do Usuário: {resultado_usuario}")
except ValueError:
    print("Entrada inválida. Por favor, digite apenas números inteiros.")