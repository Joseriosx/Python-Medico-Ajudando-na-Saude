# ---Projeto Python Médico---

#Dados dos Pacientes
def dados_pacientes():
    print('--------------------------')
    print('---Cadastro do Paciente---')
    while True:
            try:
                  nome = input('Digite o nome do paciente: ')
                  idade = int(input('Idade: '))
                  print(f'Seu nome é {nome} e você tem {idade} anos.')
                  print('Você confirma que as informações estão corretas? (digite "sim" ou "não")')
                  confirmacao = input().lower()
                  if confirmacao == 'sim':
                        print('Ótimo! Vamos dar procedimento.')
                        break
                  else:
                        print('Ok, insira corretamente os dados. ')
            except ValueError:                 
                print("Entrada inválida. Por favor, insira apenas números para idade, peso e altura.")

    
    return {
        "nome": nome,
        "idade": idade,
    }
pacientes = dados_pacientes()

#Selecionar o que o usuário deseja fazer
def opcoes():
      print('------')
      print('Selecione o que deseja fazer:')
      print("Digite '1' para calcular IMC")
      print("Digite '2' para gerar um relatório com recomendações dado os seus sintomas")
      print('------')
opcoes()
opcao = int(input())
nome_paciente = pacientes['nome']

if opcao == 1: #Calcular IMC
      import calculadoraIMC
      print(f'Calculando o IMC para o paciente {nome_paciente}')
      resultadoIMC = calculadoraIMC.main()
      print(resultadoIMC)
else: #Gerar relatório
    import google.generativeai as genai
    import os
    genai.configure(api_key="AIzaSyCzVi_Nb1TOGGAssgQzOZAnScIDRiX-HrM")
    model = genai.GenerativeModel('gemini-pro-latest')
    chat = model.start_chat(history=[])
    print("A seguir, descreva os sintomas que você está sentindo para receber recomendações gerais")
    sintomas = input()
    pergunta = (f'({sintomas}), A partir dos sintomas ditos entre parenteses, gere um relatório curto e de fácil entendimento sugerindo recomendações gerais, como solicitar um médico, hidratação ou exercícios leves')
    response = chat.send_message(pergunta)
    print(f"Indicações: {response.text}\n")
