# Crie um programa em python que solicite ao usuário o peso e a altura e cálcule o seu IMC. IMC = 


# peso = float(input("Digite o peso em kg: "))
# altura = float(input("Digite a altura em metros: "))

# IMC = peso / (altura ** 2)

# print(f"O seu peso é {peso} e sua altura é {altura}, logo, seu IMC é: {IMC:.2f}")

# #operadores condicionais: ==,===, !=, <, >, <=, >=

# if (IMC < 18.5):
#     print("Você está abaixo do peso.")
# elif (IMC >= 18.5 and IMC < 25):
#     print("Você está com o peso normal.")
# elif (IMC >= 25 and IMC < 30):
#     print("Você está com sobrepeso.")   
# else:
#     print("Você está acima do peso.")

# Listas

# listaFrutas = ['maça','banana','laranja']

# print(listaFrutas[0])  #maça
# print(listaFrutas[1])  #banana  

# #append
# listaFrutas.append('goiaba')
# listaFrutas.insert(2,'morango')
# listaFrutas.pop()
# listaFrutas.pop(0)

# print(listaFrutas)

# Dicionarios

# aluno = {
#     'nome': 'Maria',
#     'idade': 25,
#     'curso':'Python'
# }

# print(aluno)
# print(aluno['nome'])
# print(aluno.get('idade','idade não fornecida'))

# for i in range(1,11):
#     print(i)

# for fruta in listaFrutas:
#     print(fruta)

# Crie um programa para receber do teclado o nome, idade e curso de um aluno, salve esses valores em um dicionário chamado aluno, e depois inclua esse dicionário em uma lista de alunos, quando cadastrar 3 alunos printar a lista completa e encerrar o programa

# alunos = []
# pessoa = {}


# for i in range(3):
#     pessoa['nome'] = input("Digite o nome do aluno: ")
#     pessoa['idade'] = int(input("Digite a idade do aluno: "))
#     pessoa['curso'] = input("Digite o curso do aluno: ")

#     alunos.append(pessoa)

# print(alunos)

# for i in range(3):
#     nome = input("Digite o nome do aluno: ")
#     idade = int(input("Digite a idade do aluno: "))
#     curso = input("Digite o curso do aluno: ")

#     aluno['nome'] = nome
#     aluno['idade'] = idade
#     aluno['curso'] = curso

#     alunos.append(aluno)
# print(alunos)

import requests

# # url='https://fakestoreapi.com/products/1'

# # resposta = requests.get(url)

# # print(resposta.status_code)
# # print(resposta.text)

# opcao = input("Temos 20 produtos, escolha um dos 20:")

# url=f'https://fakestoreapi.com/products/{opcao}'

# resposta = requests.get(url)
# print('O produto que você escolheu foi:')
# # print(resposta.text)

# produto = resposta.json()

# print(produto['image'])
# print(f'O produto é: {produto["title"]} \nE custa: R${produto["price"]}')

# nome = input("Digite um nome para consultar no IBGE: ")

# url_ibge= f'https://servicodados.ibge.gov.br/api/v2/censos/nomes/{nome}'

# resposta_ibge = requests.get(url_ibge)

# informacao = resposta_ibge.json()

# ano_inicial = informacao[0]['res'][-1]['periodo']

# ano_inicial = ano_inicial.split(',')[0]

# ano_inicial = ano_inicial.split('[')[1]

# ano_final = informacao[0]['res'][-1]['periodo']

# ano_final = ano_final.split(',')[1]

# ano_final = ano_final.split('[')[0]

# print(ano_inicial)

# print(ano_final)

# print(f'Consultando o nome {nome} no GE, verificamos que ele foi usado {informacao[0]["res"][-1]["frequencia"]} vezes no Brasil no período de {ano_inicial} a {ano_final}.')

# from google import genai
# import os
# import requests
# import dotenv


# The client gets the API key from the environment variable `GEMINI_API_KEY`.
# client = genai.Client()

# dotenv.load_dotenv()

# api_key = os.getenv("GEMINI_API_KEY")

# modelo = 'gemini-2.5-flash'

# url_base = f"https://generativelanguage.googleapis.com/v1beta/models"

# url = f'{url_base}/{modelo}:generateContent?key={api_key}'

# print(url)

# payload = {
#     "contents": [
#         {
#             "parts": [
#                 {"text": "Explique o que é uma API em uma frase simples." }
#             ]
#         }
#     ],
# }

# mensagem = input('Faça uma pergunta:')

# payload = {
#     "contents": [
#         {
#             "parts": [
#                 {"text": mensagem }
#             ]
#         }
#     ],
# }

# resposta = requests.post(url, headers={"x-goog-api-key": api_key}, json=payload)

# resposta = resposta.json()
# print(resposta['candidates'][0]['content']['parts'][0]['text'])

# Código completo
from google import genai
import os
import requests
import dotenv
# dotenv.load_dotenv()
# API_KEY = os.getenv('GEMINI_API_KEY')
# modelo = 'gemini-2.5-flash'
# url_base = f"https://generativelanguage.googleapis.com/v1beta/models"
# url = f"{url_base}/{modelo}:generateContent?key={API_KEY}"
# print(url)


# mensagem = input('Faça sua pergunta')
# payload = {
#     "contents":[
#         {
#             "parts":[
#                 {"text":mensagem}
#             ]
#         }
#     ]
# }
# resposta = requests.post(url,json=payload)
# resposta = resposta.json()

# texto_resp = resposta['candidates'][0]['content']['parts'][0]['text']

# print(f'O gemini respondeu: {texto_resp}')

# def conversar_gemini(modelo='gemini-2.5-flash',mensagem=''):
#     dotenv.load_dotenv()
#     API_KEY = os.getenv('GEMINI_API_KEY')
#     url_base = f"https://generativelanguage.googleapis.com/v1beta/models"
#     url = f"{url_base}/{modelo}:generateContent?key={API_KEY}"
#     payload = {
#         "contents":[
#             {   "role":"user",
#                 "parts":[
#                     {"text":mensagem}
#                 ]
#             }
#         ]
#     }
#     resposta = requests.post(url,json=payload)
#     resposta = resposta.json()
#     # texto_resp = resposta['candidates'][0]['content']['parts'][0]['text']
#     return resposta

# while True:
#     opcao = input('1 - Converse com o atendente\n2 - Sair\nResposta: ')
#     if opcao == '1':
#         mensagem = input('Digite sua pergunta: ')
#         resposta = conversar_gemini(mensagem=mensagem)
#         print(f'resposta: {resposta}')
#     elif opcao == '2':
#         print('Saindo')
#         break



def conversar_gemini(modelo='gemini-2.5-flash',payload=''):
    dotenv.load_dotenv()
    API_KEY = os.getenv('GEMINI_API_KEY')
    url_base = f"https://generativelanguage.googleapis.com/v1beta/models"
    url = f"{url_base}/{modelo}:generateContent?key={API_KEY}"
    resposta = requests.post(url,json=payload)
    resposta = resposta.json()
    # texto_resp = resposta['candidates'][0]['content']['parts'][0]['text']
    return resposta


payload = {
            "contents":[]
        }

while True:
    opcao = input('1 - Converse com o atendente\n2 - Sair\nResposta: ')
    if opcao == '1':
        mensagem = input('Digite sua pergunta: ')

        content = { "role":"user","parts":[{"text":mensagem}]}
        payload['contents'].append(content)

        resposta = conversar_gemini(payload=payload)

        resposta_gemini = resposta['candidates'][0]['content']

        payload['contents'].append(resposta_gemini)

        print(f'resposta: {payload}')

    elif opcao == '2':
        print('Saindo')
        break
