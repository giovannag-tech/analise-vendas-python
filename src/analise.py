import pandas as pd
import matplotlib.pyplot as plt

# Ler arquivo
df = pd.read_csv("dados/vendas.csv")

# Criar faturamento
df["Faturamento"] = df["Quantidade"] * df["Valor_Unitario"]

# Faturamento por produto
produto = df.groupby("Produto")["Faturamento"].sum()

plt.figure(figsize=(8,5))
produto.plot(kind="bar")
plt.title("Faturamento por Produto")
plt.ylabel("Valor (R$)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("imagens/faturamento_produto.png")

plt.show()


print("\nCategoria que mais faturou:")
print(df.groupby("Categoria")["Faturamento"].sum())


plt.figure(figsize=(6,4))

df.groupby("Cidade")["Faturamento"].sum().plot(kind="bar")

plt.title("Faturamento por Cidade")
plt.xlabel("Cidade")
plt.ylabel("Faturamento")
plt.tight_layout()

plt.savefig("imagens/faturamento_cidade.png")
plt.show()


plt.figure(figsize=(6,4))

df.groupby("Categoria")["Faturamento"].sum().plot(kind="pie", autopct="%1.1f%%")

plt.title("Participação por Categoria")
plt.ylabel("")

plt.tight_layout()

plt.savefig("imagens/faturamento_categoria.png")
plt.show()