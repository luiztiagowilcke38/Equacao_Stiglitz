# =============================================================================
# Autor: Luiz Tiago Wilcke
# Fonte: Simulação numérica avançada inspirada no livro "Métodos Numéricos"
# Contexto: Este algoritmo resolve as restrições da curva "No-Shirking Condition"
# (Condição de Não-Vadiagem) do célebre Modelo de Salário de Eficiência de 
# Shapiro-Stiglitz. Utiliza-se o Método de Newton-Raphson abordado no Livro 
# para encontrar a taxa natural de desemprego de equilíbrio (u*), onde o salário
# pago restringe perfeitamente a penalização estrutural do mercado.
# =============================================================================

import numpy as np
import matplotlib.pyplot as plt

def shapiro_stiglitz_nsc(u, e, w_res, q, rho):
    """
    Equação da Condição de Não-Vadiagem (No-Shirking Condition - NSC)
    w(u) = w_res + e + (e * (rho + b + q) / q) * (1 / u)
    
    Nós queremos encontrar 'u' (desemprego) de equilíbrio para um dado 
    salário real ofertado pelas firmas, w_oferecido.
    Definimos f(u) = w_oferecido - w_nsc(u) = 0
    """
    b = 0.05 # Taxa exógena de separação de emprego
    w_nsc = w_res + e + (e * (rho + b + q) / q) * (1.0 / u)
    return w_nsc

def df_du_nsc(u, e, q, rho):
    """
    Derivada da NSC em relação ao desemprego 'u', essencial para o 
    método de Newton-Raphson.
    f'(u) = d/du [ w_oferecido - w_nsc(u) ] = d/du [ - ... * u^{-1} ]
    f'(u) = (e * (rho + b + q) / q) * (1.0 / u**2)
    """
    b = 0.05
    return (e * (rho + b + q) / q) * (1.0 / u**2)

def newton_raphson_stiglitz(w_oferecido, e, w_res, q, rho, u0, tol=1e-8, max_iter=100):
    """
    Implementação Numérica do Método de Newton-Raphson para achar a raiz f(u) = 0.
    """
    u = u0
    erros = []
    
    for i in range(max_iter):
        # f(u) = w_oferecido - w_nsc
        fu = w_oferecido - shapiro_stiglitz_nsc(u, e, w_res, q, rho)
        # f'(u)
        dfu = df_du_nsc(u, e, q, rho)
        
        u_novo = u - fu / dfu
        erro = abs(u_novo - u)
        erros.append(erro)
        
        if erro < tol:
            return u_novo, i+1, erros
            
        u = u_novo
        
    raise RuntimeError("O Método Numérico de Newton não convergiu no modelo de Stiglitz.")

def run_simulation():
    # Parâmetros Estruturais Econômicos
    w_res = 1.0  # Salário de reserva
    e = 0.5      # Esforço necessário no trabalho
    q = 0.15     # Probabilidade de ser pego vadiando
    rho = 0.03   # Taxa de desconto intertemporal
    
    w_oferta_firme = 4.5  # As firmas pagam 4.5 de salário
    
    print(f"=== Modelo de Shapiro-Stiglitz ===")
    print(f"Buscando equilíbrio numérico para Salário Ofertado = {w_oferta_firme}")
    
    # Executa Newton-Raphson
    u_inicial = 0.5 # Chute: 50% de desemprego
    u_eq, iteracoes, hist_erros = newton_raphson_stiglitz(
        w_oferta_firme, e, w_res, q, rho, u_inicial
    )
    
    print(f"Convergência atingida em {iteracoes} iterações.")
    print(f"Taxa de Desemprego de Equilíbrio (u*): {u_eq * 100:.2f}%")
    
    # Plotagem
    u_vals = np.linspace(0.01, 0.30, 200)
    w_nsc_vals = [shapiro_stiglitz_nsc(uv, e, w_res, q, rho) for uv in u_vals]
    
    plt.figure(figsize=(10, 6))
    plt.plot(u_vals * 100, w_nsc_vals, 'b-', lw=2, label="Curva NSC (Shapiro-Stiglitz)")
    plt.axhline(w_oferta_firme, color='r', linestyle='--', label=f"Salário Ofertado ({w_oferta_firme})")
    plt.axvline(u_eq * 100, color='g', linestyle='-.', label=f"Equilíbrio u* = {u_eq*100:.2f}%")
    
    plt.scatter([u_eq*100], [w_oferta_firme], color='black', zorder=5)
    
    plt.title("Modelo Salário de Eficiência (Stiglitz) via Métodos Numéricos\nAutor: Luiz Tiago Wilcke", fontsize=14)
    plt.xlabel("Taxa de Desemprego (%)")
    plt.ylabel("Salário Real w")
    plt.ylim(2, 10)
    plt.legend()
    plt.grid(True, alpha=0.4)
    plt.tight_layout()
    plt.savefig("equacao_Stiglitz_solucao.pdf")
    print("Gráfico 'equacao_Stiglitz_solucao.pdf' gerado com sucesso na pasta.")

if __name__ == "__main__":
    run_simulation()
