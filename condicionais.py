# Condicionais permitem que o programa tome decisões conforme uma condição.
# O "if" (se) testa a primeira condição. Se for verdadeira, executa seu bloco.
# O "elif" (senão, se) só é testado quando as condições anteriores são falsas.
# O "else" (senão) é executado quando nenhuma das condições é verdadeira.
# Apenas um dos três blocos será executado.
# Atenção: "=" guarda um valor, enquanto "==" compara se dois valores são iguais.
# A indentação (espaço no início da linha) indica o que pertence a cada bloco.

x = int(input("Digite um número"))
if x == 8:
    print("Igual a 8")
elif x == 2:
    print("É igual a 2")
else:
    print("Não é 8 e nem 2")