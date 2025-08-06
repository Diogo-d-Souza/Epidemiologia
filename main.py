import matplotlib.pyplot as plt

# Parâmetros
N = 500  # Total de estudantes
beta = 0.6  # Taxa de infecção (alta porque o sarampo é altamente contagioso)
gamma = 0.1  # Taxa de recuperação
dias = 160

# Estados iniciais
S = [N - 1]  # Suscetíveis
I = [1]      # Infectados
R = [0]      # Recuperados

# Simulação
for _ in range(dias):
    novo_infectado = beta * S[-1] * I[-1] / N
    novo_recuperado = gamma * I[-1]

    S.append(S[-1] - novo_infectado)
    I.append(I[-1] + novo_infectado - novo_recuperado)
    R.append(R[-1] + novo_recuperado)

# Plot
plt.figure(figsize=(10,6))
plt.plot(S, label='Suscetíveis')
plt.plot(I, label='Infectados')
plt.plot(R, label='Recuperados')
plt.title('Simulação SIR do Sarampo em Ambiente Escolar')
plt.xlabel('Dias')
plt.ylabel('Número de Estudantes')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()