import pandas as pd

# Criar DataFrame com controle de produtos
produtos = {
    'ID_Produto': [1001, 1002, 1003, 1004, 1005],
    'Nome_Produto': ['Notebook', 'Mouse', 'Teclado', 'Monitor', 'Webcam'],
    'Preco': [3500.00, 85.50, 250.00, 1200.00, 320.00],
    'Quantidade_Estoque': [15, 120, 45, 8, 32],
    'Categoria': ['Eletrônicos', 'Periféricos', 'Periféricos', 'Eletrônicos', 'Periféricos']
}

df_produtos = pd.DataFrame(produtos)

print("="*80)
print("CONTROLE DE PRODUTOS - LOJA".center(80))
print("="*80)
print()

# Exibir o dataframe
print(df_produtos.to_string(index=False))
print()

# Informações adicionais
print("="*80)
print("INFORMAÇÕES DO ESTOQUE".center(80))
print("="*80)
print()

print(f"Total de Produtos: {len(df_produtos)}")
print(f"Valor Total em Estoque: R$ {(df_produtos['Preco'] * df_produtos['Quantidade_Estoque']).sum():.2f}")
print(f"Quantidade Total em Estoque: {df_produtos['Quantidade_Estoque'].sum()} unidades")
print()

# Produtos por categoria
print("Quantidade por Categoria:")
print(df_produtos['Categoria'].value_counts())

# Produto mais caro
produto_caro = df_produtos.loc[df_produtos['Preco'].idxmax()]
print(f"Produto Mais Caro: {produto_caro['Nome_Produto']} (R$ {produto_caro['Preco']:.2f})")

# Produto com maior estoque
produto_estoque = df_produtos.loc[df_produtos['Quantidade_Estoque'].idxmax()]
print(f"Produto com Maior Estoque: {produto_estoque['Nome_Produto']} ({produto_estoque['Quantidade_Estoque']} unidades)")
print()

# Salvar em CSV
df_produtos.to_csv('controle_produtos.csv', index=False, encoding='utf-8')
print("✓ Arquivo 'controle_produtos.csv' salvo com sucesso!")
