import pandas as pd 
df = pd.read_excel('produtos.xlsx')
df.columns = df.columns.str.strip()
print(df.columns.tolist())
df['VALOR TOTAL'] = df['QUANTIDADE'] * df['PREÇO']
df['ESTOQUE BAIXO'] = df['QUANTIDADE'].apply(
    lambda quantidade : 'SIM' if quantidade < 100 else 'NÃO'
) 
print(df) 
total_estoque = df['VALOR TOTAL'].sum()
print(f'Valor total do estoque' , total_estoque)   

df.to_excel('relatório.xlsx', index=False)
print("Relatório excel criado com sucesso!")
