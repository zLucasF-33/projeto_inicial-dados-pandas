import pandas as pd

df = pd.read_csv("pacientes.csv")

#tabela de registro dos pacientes
print("========= Dados carregados========")
print(df)

#Valor gasto medio por doença
print("\n ===Valor medio gasto por doença===")
media_doenca = df.groupby("doenca")["valor_gasto"].mean()
print(media_doenca)
media_doenca.to_csv("gasto_por_doenca.csv")

#Numero de paciente por cidade
paciente_cidade = df.groupby("cidade").size()
print(paciente_cidade)
paciente_cidade.to_csv("pacientes_por_cidade.csv")

#Pacientes com gasto acima da media geral
print("\n===Pacientes com gastos acima da media===")
acima_media = df["valor_gasto"].mean()
print(df[df["valor_gasto"] > acima_media])