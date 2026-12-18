# ### Problema

# Você está desenvolvendo um programa para monitorar a temperatura de uma máquina. O sistema recebe a temperatura atual da máquina e precisa verificar se existe risco de superaquecimento.
# A regra é:

# - se a temperatura for **80 °C ou maior**, deve ser exibido um alerta;
# - caso contrário, deve informar que a temperatura está normal.

# temperatura = int(input("Qual a temperatura atual em graus celsius."))

# if temperatura >= 80:
#     print("ALERTA: Alta temperatura!")
# else:
#     print("Temperatura normal")

### Problema

# Agora o sistema precisa monitorar uma máquina continuamente. A máquina começa com uma determinada temperatura. A cada ciclo de monitoramento, a temperatura aumenta **5 °C**.

# O sistema deve continuar realizando o monitoramento **enquanto a temperatura estiver abaixo de 80 °C**. Quando a temperatura atingir ou ultrapassar 80 °C, o monitoramento deverá ser encerrado e o sistema deverá informar que a temperatura está elevada.

temperatura = int(input("Digite a temperatura da máquina: "))

while temperatura < 80:

    
    if temperatura >= 80:
        print("ALERTA: Alta temperatura!")
    else:
        print("Temperatura normal")
        print("monitorando equipamento ", temperatura)
        temperatura += 5

print("Temperatura elevada!")    