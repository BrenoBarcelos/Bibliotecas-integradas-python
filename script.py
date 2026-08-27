import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def criar_dados():
    """
    Cria um DataFrame com dados fictícios de vendas.
    """

    dados = {
        "Produto": [
            "Notebook",
            "Mouse",
            "Teclado",
            "Monitor",
            "Notebook",
            "Mouse",
            "Teclado",
            "Monitor",
            "Notebook",
            "Mouse",
            "Teclado",
            "Monitor"
        ],
        "Categoria": [
            "Informática",
            "Periféricos",
            "Periféricos",
            "Informática",
            "Informática",
            "Periféricos",
            "Periféricos",
            "Informática",
            "Informática",
            "Periféricos",
            "Periféricos",
            "Informática"
        ],
        "Quantidade": [
            3, 15, 10, 5,
            4, 20, 12, 7,
            2, 18, 15, 6
        ],
        "Preco_Unitario": [
            3500.00,
            80.00,
            150.00,
            1200.00,
            3500.00,
            80.00,
            150.00,
            1200.00,
            3500.00,
            80.00,
            150.00,
            1200.00
        ]
    }

    df = pd.DataFrame(dados)

    # Calcula o valor total de cada venda
    df["Valor_Total"] = df["Quantidade"] * df["Preco_Unitario"]

    return df


def analisar_dados(df):
    """
    Realiza cálculos estatísticos utilizando NumPy.
    """

    valores = df["Valor_Total"].to_numpy()

    media = np.mean(valores)
    mediana = np.median(valores)
    desvio_padrao = np.std(valores)

    maior_venda = np.max(valores)
    menor_venda = np.min(valores)

    return {
        "media": media,
        "mediana": mediana,
        "desvio_padrao": desvio_padrao,
        "maior_venda": maior_venda,
        "menor_venda": menor_venda
    }


def mostrar_resumo(df, estatisticas):
    """
    Mostra os principais resultados no terminal.
    """

    print("=" * 60)
    print("           RELATÓRIO DE VENDAS")
    print("=" * 60)

    print("\nDados das vendas:")
    print(df.to_string(index=False))

    print("\n" + "=" * 60)
    print("           ESTATÍSTICAS")
    print("=" * 60)

    print(f"Quantidade total de produtos vendidos: "
          f"{df['Quantidade'].sum()}")

    print(f"Faturamento total: "
          f"R$ {df['Valor_Total'].sum():,.2f}")

    print(f"Média por venda: "
          f"R$ {estatisticas['media']:,.2f}")

    print(f"Mediana das vendas: "
          f"R$ {estatisticas['mediana']:,.2f}")

    print(f"Desvio-padrão: "
          f"R$ {estatisticas['desvio_padrao']:,.2f}")

    print(f"Maior venda: "
          f"R$ {estatisticas['maior_venda']:,.2f}")

    print(f"Menor venda: "
          f"R$ {estatisticas['menor_venda']:,.2f}")

    print("\n" + "=" * 60)


def gerar_grafico(df):
    """
    Gera gráficos utilizando Matplotlib.
    """

    # Agrupa o faturamento por produto
    vendas_por_produto = (
        df.groupby("Produto")["Valor_Total"]
        .sum()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(10, 6))

    barras = plt.bar(
        vendas_por_produto.index,
        vendas_por_produto.values,
        color=[
            "#3498db",
            "#2ecc71",
            "#f39c12",
            "#e74c3c"
        ]
    )

    plt.title(
        "Faturamento Total por Produto",
        fontsize=16,
        fontweight="bold"
    )

    plt.xlabel("Produto", fontsize=12)
    plt.ylabel("Faturamento (R$)", fontsize=12)

    plt.grid(
        axis="y",
        linestyle="--",
        alpha=0.3
    )

    # Mostra o valor em cima de cada barra
    for barra in barras:
        valor = barra.get_height()

        plt.text(
            barra.get_x() + barra.get_width() / 2,
            valor,
            f"R$ {valor:,.0f}",
            ha="center",
            va="bottom",
            fontsize=9
        )

    plt.tight_layout()

    # Salva o gráfico
    plt.savefig(
        "grafico_vendas.png",
        dpi=300,
        bbox_inches="tight"
    )

    # Exibe o gráfico
    plt.show()


def salvar_csv(df):
    """
    Salva os dados em um arquivo CSV.
    """

    df.to_csv(
        "vendas.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("\nArquivo 'vendas.csv' salvo com sucesso!")


def main():
    """
    Função principal do programa.
    """

    try:
        # 1. Criar os dados
        df = criar_dados()

        # 2. Analisar os dados com NumPy
        estatisticas = analisar_dados(df)

        # 3. Mostrar resultados
        mostrar_resumo(df, estatisticas)

        # 4. Salvar os dados
        salvar_csv(df)

        # 5. Gerar gráfico
        gerar_grafico(df)

        print("\nPrograma executado com sucesso!")

    except Exception as erro:
        print(f"\nOcorreu um erro: {erro}")


if __name__ == "__main__":
    main()
