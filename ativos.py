import csv


ativos_ibovespa = [
    ["Código", "Nome do Ativo", "Setor", "Preço Atual(R$)",
     "Preço Médio (R$)", "Total de Ações"],
    
    ["ITUB4", "Itau Unibanco", "Financeiro", 38.49, 28.50, 100],
    ["PETROBRAS" "Petrobras PN", "Energia", 24.50, 22.30, 150],
    ["VALE3", "Vale S.A", "Materiais Básicos", 82.75, 80.00, 50],
    ["B3SA3", "B3 S.A", "Financeiro", 13.80, 12.50, 200],
    ["WEGE3", "WEG S.A", "Industria", 44.90, 43.00, 100],
    ["ABEV3", "AMBEV S.A", "Consumo", 15.20, 28.50, 100],
    ["MGLU3", "Magazine Luiza", "Varejo", 20.10, 28.50, 100],
    ["LREN3", "Lojas Renner", "Varejo", 30.50, 28.50, 100],
    
]

file_path = "ativos.csv"
with open(file_path, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(ativos_ibovespa)