# Equação de Stiglitz - Solução Numérica

Este subdiretório contém o script `stiglitz_model.py` focado num clássico dilema macroeconômico usando métodos computacionais.

## Autor
**Luiz Tiago Wilcke**

## Origem e Metodologia
O código foi extraído do arcabouço técnico do livro de **Métodos Numéricos**. A metodologia se baseia no uso fundamental do modelo iterativo de **Newton-Raphson** para encontrar raízes de equações estritamente não-lineares.  
No roteiro econômico, ele computa exatamente o Ponto de Equilíbrio Desemprego x Salário Real modelado formalmente pela **Condição de Não-Vadiagem (No-Shirking Condition)** das literaturas de Shapiro & Stiglitz. Onde salários determinam eficiências e desemprego age como mecanismo inibidor disciplinador exato.

## Como Executar
```bash
python3 stiglitz_model.py
```
Isso produzirá as avaliações de log no terminal e renderizará um gráfico matemático chamado `equacao_Stiglitz_solucao.pdf`.
