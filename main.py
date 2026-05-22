import os
import platform
import matplotlib.pyplot as plt


def limpar_tela():
    """Limpa a tela do terminal."""
    sistema = platform.system()

    if sistema == "Windows":
        os.system("cls")
    else:
        os.system("clear")


def ler_probabilidade(mensagem):
    """Lê probabilidades em diferentes formatos (0.01, 1%, 1/100)."""
    while True:
        entrada = input(mensagem).strip().replace(",", ".")
        try:
            if "%" in entrada:
                valor = float(entrada.replace("%", "")) / 100
            elif "/" in entrada:
                partes = entrada.split("/")
                if len(partes) != 2:
                    raise ValueError
                numerador = float(partes[0])
                denominador = float(partes[1])
                if denominador == 0:
                    print("❌ O denominador da fração não pode ser zero.")
                    continue
                valor = numerador / denominador
            else:
                valor = float(entrada)

            if 0 <= valor <= 1:
                return valor
            else:
                print("❌ O valor precisa estar entre 0 e 1.")
        except ValueError:
            print("❌ Entrada inválida. Exemplos: 0.01, 1% ou 1/100")


def ler_inteiro_positivo(mensagem):
    """Lê e valida um número inteiro positivo para a população."""
    while True:
        try:
            valor = int(input(mensagem).strip())
            if valor > 0:
                return valor
            print("❌ A quantidade deve ser maior que zero.")
        except ValueError:
            print("❌ Por favor, digite um número inteiro válido.")


def gerar_grafico_com_populacao(titulo, label_res, pct_res, qtd_res, label_inv, pct_inv, qtd_inv, total_grupo):
    """Gera um gráfico de barras duplo mostrando porcentagem e quantidade de pessoas."""
    labels = [label_res, label_inv]
    porcentagens = [pct_res * 100, pct_inv * 100]
    quantidades = [qtd_res, qtd_inv]
    
    # Configuração da figura com 2 subplots lado a lado
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5))
    fig.suptitle(f"{titulo}\n(Total do Grupo Analisado: {int(total_grupo)} pessoas)", fontsize=13, fontweight="bold")

    # Gráfico 1: Porcentagem (%)
    barras1 = ax1.bar(labels, porcentagens, color=["#4CAF50", "#FF5252"], width=0.4)
    ax1.set_ylabel("Probabilidade (%)")
    ax1.set_title("Visão Percentual")
    ax1.set_ylim(0, 105)
    ax1.grid(axis="y", linestyle="--", alpha=0.5)
    
    for barra in barras1:
        alt = barra.get_height()
        ax1.annotate(f"{alt:.2f}%", xy=(barra.get_x() + barra.get_width()/2, alt),
                     xytext=(0, 3), textcoords="offset points", ha="center", va="bottom", fontweight="bold")

    # Gráfico 2: Quantidade Absoluta (Pessoas)
    barras2 = ax2.bar(labels, quantidades, color=["#2196F3", "#FF9800"], width=0.4)
    ax2.set_ylabel("Quantidade de Pessoas")
    ax2.set_title("Visão Absoluta (Nº de Pessoas)")
    # Ajusta o topo do gráfico para não cortar o texto
    ax2.set_ylim(0, max(quantidades) * 1.15 if max(quantidades) > 0 else 10)
    ax2.grid(axis="y", linestyle="--", alpha=0.5)

    for barra in barras2:
        alt = barra.get_height()
        ax2.annotate(f"{int(alt)}", xy=(barra.get_x() + barra.get_width()/2, alt),
                     xytext=(0, 3), textcoords="offset points", ha="center", va="bottom", fontweight="bold")

    plt.tight_layout()
    print("\n📊 Feche a janela do gráfico para continuar...")
    plt.show()


def calcular_doenca_dado_positivo():
    """Calcula P(Doença | Teste Positivo) com base na população."""
    print("\n=== Cálculo: P(Doença | Teste Positivo) ===\n")

    populacao = ler_inteiro_positivo("Qual o tamanho da população total a ser considerada? ")
    p_doenca = ler_probabilidade("Qual a prevalência da doença na população? (P(Doença)): ")
    p_pos_dado_doenca = ler_probabilidade("Qual a sensibilidade do teste? (P(Positivo | Doença)): ")
    p_pos_dado_saudavel = ler_probabilidade("Qual a taxa de falso positivo do teste? (P(Positivo | Saudável)): ")

    p_saudavel = 1 - p_doenca

    # Populações teóricas baseadas na prevalência
    total_doentes = populacao * p_doenca
    total_saudaveis = populacao * p_saudavel

    # Quem testou positivo de verdade e quem foi falso positivo
    verdadeiros_positivos = total_doentes * p_pos_dado_doenca
    falsos_positivos = total_saudaveis * p_pos_dado_saudavel
    total_testes_positivos = verdadeiros_positivos + falsos_positivos

    if total_testes_positivos <= 0:
        print("\n❌ Não foi possível realizar o cálculo (Nenhum teste resultou positivo).")
        return

    resultado_pct = verdadeiros_positivos / total_testes_positivos

    print("\n========== RESULTADO ==========")
    print(f"Total de pessoas que testaram POSITIVO: {int(total_testes_positivos)} de {populacao}")
    print(f"  └─ Doentes reais (Verdadeiro Positivo): {int(verdadeiros_positivos)}")
    print(f"  └─ Saudáveis (Falso Positivo): {int(falsos_positivos)}")
    print(f"\nProbabilidade Real: {resultado_pct * 100:.2f}%\n")
    print("================================\n")

    gerar_grafico_com_populacao(
        titulo="Análise Após Teste Positivo",
        label_res="Estar Doente\n(Verdadeiro Positivo)",
        pct_res=resultado_pct,
        qtd_res=verdadeiros_positivos,
        label_inv="Estar Saudável\n(Falso Positivo)",
        pct_inv=1 - resultado_pct,
        qtd_inv=falsos_positivos,
        total_grupo=total_testes_positivos
    )


def calcular_saudavel_dado_negativo():
    """Calcula P(Saudável | Teste Negativo) com base na população."""
    print("\n=== Cálculo: P(Saudável | Teste Negativo) ===\n")

    populacao = ler_inteiro_positivo("Qual o tamanho da população total a ser considerada? ")
    p_saudavel = ler_probabilidade("Qual a proporção de pessoas saudáveis? (P(Saudável)): ")
    p_neg_dado_saudavel = ler_probabilidade("Qual a especificidade do teste? (P(Negativo | Saudável)): ")
    p_neg_dado_doenca = ler_probabilidade("Qual a taxa de falso negativo? (P(Negativo | Doença)): ")

    p_doenca = 1 - p_saudavel

    # Populações teóricas
    total_saudaveis = populacao * p_saudavel
    total_doentes = populacao * p_doenca

    # Quem testou negativo de verdade e quem foi falso negativo
    verdadeiros_negativos = total_saudaveis * p_neg_dado_saudavel
    falsos_negativos = total_doentes * p_neg_dado_doenca
    total_testes_negativos = verdadeiros_negativos + falsos_negativos

    if total_testes_negativos <= 0:
        print("\n❌ Não foi possível realizar o cálculo (Nenhum teste resultou negativo).")
        return

    resultado_pct = verdadeiros_negativos / total_testes_negativos

    print("\n========== RESULTADO ==========")
    print(f"Total de pessoas que testaram NEGATIVO: {int(total_testes_negativos)} de {populacao}")
    print(f"  └─ Saudáveis reais (Verdadeiro Negativo): {int(verdadeiros_negativos)}")
    print(f"  └─ Doentes (Falso Negativo): {int(falsos_negativos)}")
    print(f"\nProbabilidade Real: {resultado_pct * 100:.2f}%\n")
    print("================================\n")

    gerar_grafico_com_populacao(
        titulo="Análise Após Teste Negativo",
        label_res="Estar Saudável\n(Verdadeiro Negativo)",
        pct_res=resultado_pct,
        qtd_res=verdadeiros_negativos,
        label_inv="Estar Doente\n(Falso Negativo)",
        pct_inv=1 - resultado_pct,
        qtd_inv=falsos_negativos,
        total_grupo=total_testes_negativos
    )


def menu():
    while True:
        print("=" * 50)
        print("     CALCULADORA DO TEOREMA DE BAYES")
        print("=" * 50)

        print("\nEscolha uma opção:\n")
        print("1 - Calcular P(Doença | Teste Positivo)")
        print("2 - Calcular P(Saudável | Teste Negativo)")
        print("3 - Sair\n")

        opcao = input("Digite sua opção: ").strip()
        limpar_tela()

        if opcao == "1":
            calcular_doenca_dado_positivo()
        elif opcao == "2":
            calcular_saudavel_dado_negativo()
        elif opcao == "3":
            print("Encerrando o programa. Até mais!")
            break
        else:
            print("❌ Opção inválida. Tente novamente.\n")

        input("Pressione ENTER para voltar ao menu...")
        limpar_tela()


if __name__ == "__main__":
    limpar_tela()
    menu()