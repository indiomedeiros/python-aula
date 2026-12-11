


print("Bem-vindo(a)! Vamos fazer uma entrevista rapida.")

nome = input("Qual e o seu nome?") 
area = input("Qual area voce quer aprender?") 
disponibilidade = input("Qual sua disponibilidade (manha/tarde/noite)? noite")
nivel = input("Qual seu nivel (iniciante/intermediario/avancado)? iniciante")

print(f"""
=============================
RESUMO DA ENTREVISTA
-----------------------------
Nome: {nome}
Area de interesse: {area}
Disponibilidade: {disponibilidade}
Nivel: {nivel}
=============================
Obrigado(a), {nome}! Em breve entraremos em contato.
""")