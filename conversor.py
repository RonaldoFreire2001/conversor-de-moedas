
import requests
from datetime import datetime
import openpyxl
import os

#linha para menu
def linha(tam = 42):
   return "-" *tam
    
#validar número inteiro
def leiaint(msg):
    while True:
        n = str(input(msg))
        if n.isnumeric():
            return int(n)
        else:
            print("Por favor, a opção deve ser um número inteiro")
#vakidar número real

def leiafloat(msg):
    while True:
        try:
            n = float(input(msg))
            return n
        except ValueError:
            print(" ERRO! DIGITE UM VALOR VÁLIDO: ")
#LITERALMENTE PARA CONVERTER 
def conversor_moedas(valor,de, para):
    url = ("https://api.exchangerate.host/convert?access_key=200490dbc9744942893fec959e799629&from={de}&to={para}&amount={valor}")
    try:
        resposta = requests.get(url)
        dados = resposta.json()
        print(dados)
    except Exception:
        print("ERRO. Verifque sua conexão ou tente novamnete mais tarde...")
        return False

    
    if resposta.status_code==200 and dados["success"]:
        resultado = dados["result"]
        
        print(linha())
        print(f"{valor:.2f} {de.upper()} = {resultado:.2f} {para.upper()}")
        print(linha())
        return resultado
    else:
       print("Houve um erro ao obter retorno da API")
       return None

#verificar a moeda
def verificar_moeda(de, para):
    url = "https://api.exchangerate.host/list?access_key=200490dbc9744942893fec959e799629"
    try:    
        resposta = requests.get(url)   
        dados = resposta.json()
    except Exception:
            print("Erro ao verificar API para analisar as moedas")
            return False
    if resposta.status_code == 200:
        simbolos = dados.get("currencies", {})
        return de.upper() in simbolos and para.upper() in simbolos

    return False


#PARA SALVAR O HISTÓRICO EM TXT
def salvar_historico_txt(valor, de, para, resultado):
    agora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    linha =(f"[{agora}] {valor:.2f} {de.upper()} = {resultado:.2f} {para.upper()}\n ")
    with open("historico.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(linha)
    
#PARA SALVAR EM EXCEL
def salvar_excel(valor,de, para, resultado):
    agora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')

    try:
        wb = openpyxl.load_workbook("historico.xlsx")
        folha = wb.active


    except FileNotFoundError:
        wb= openpyxl.Workbook()
        folha = wb.active
        folha.append(["Data", "Valor", "Moeda de Origem", "Moeda de destino", "Resultado"    ])

    folha.append([agora, valor, de.upper(), para.upper(), resultado])
    wb.save("historico.xlsx")


#menu onde chamará todas as outras funções
def menu():
    while True:
        print(linha())
        print("CONVERSOR DE MOEDAS ESTÁ ON!")
        print(linha())
        lista = ["Fazer nova conversão", "Ver histórico de conversões", "Sair do programa" ]
        c= 1
        for item in lista:
            print(f'{c} - {item} ')
            c+= 1
        res = leiaint("Qual opção?")
        
        if res == 1:
            valor = leiafloat("Digite o valor a ser convertido: ")
            de = str(input("Qual a moeda original desse valor? ")).upper().strip()
            para = str(input("Para qual moeda você deseja converter? ")).upper().strip()
            # faz a verificação da moeda
            if not verificar_moeda(de,para):
                print(f'X ERRO!! Uma ou duas moedas são inválidas.')
                continue
            resultado = conversor_moedas(valor,de, para)
            if resultado is not None:
                 salvar_historico_txt(valor,de, para, resultado)
                 salvar= str(input(" o histórico foi salvo em txt, deseja salvar também em EXCEL?[S/N]")).upper().strip()
                 if salvar in "S":
                    salvar_excel(valor,de, para, resultado)
                
        elif res == 2:
            
            print(linha())
            print(f"HISTÓRICO DE CONSULTAS".center(42))
            print(linha())
            if os.path.exists("historico.txt"):
                with open("historico.txt", "r",encoding= "utf-8") as ver:
                    print(f'{ver.read()}\n')
            else:
                print("ERRO!! Por favor, faça uma conversão primeiro!")
           
        elif res == 3:
            print("SAINDO DO PROGRAMA... ")
            break
        else:
            print("POR FAVOR, DIGITE UMA OPÇÃO VÁLIDA")


try:
    menu()
except Exception as e:
    print(f'\nERRO DETECTADO, {e}')
finally:
    input("Aperte ENTER para sair")



