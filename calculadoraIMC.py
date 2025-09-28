def dados_pacientes():
    print('--Informações para IMC--')
    while True:
            try:
                  peso = int(input('Peso: '))
                  altura_cm = int(input('Altura em cm (ex: 175): '))
                  print(f'Você pesa {peso}kg, tem {altura_cm}cm de altura')
                  print('Você confirma que as informações estão corretas? (digite "sim" ou "não")')
                  confirmacao = input().lower()
                  if confirmacao == 'sim':
                        print('Ótimo! Vamos dar procedimento.')
                        break
                  else:
                        print('Ok, insira corretamente os dados. ')
            except ValueError:                 
                print("Entrada inválida. Por favor, insira apenas números para idade, peso e altura.")

    altura_m = altura_cm / 100
    
    return {
        "peso": peso,
        "altura": altura_m
    }

def calcular_imc(peso, altura):

    if altura == 0:
        return 0
    return peso / (altura ** 2)

def analisar_imc(imc):

    if imc < 18.5:
        return "Abaixo do peso"
    elif 18.5 <= imc < 25:
        return "Peso normal"
    elif 25 <= imc < 30:
        return "Sobrepeso"
    elif 30 <= imc < 35:
        return "Obesidade Grau I"
    elif 35 <= imc < 40:
        return "Obesidade Grau II"
    else:
        return "Obesidade Grau III (Mórbida)"

def gerar_recomendacoes(classificacao_imc):

    recomendacoes = []

    recomendacoes.append("beba bastante água.")
    recomendacoes.append("Lembre-se que estas são sugestões gerais e não substituem uma consulta médica.")
    
    if classificacao_imc == "Abaixo do peso":
        recomendacoes.append("Considere uma dieta rica em nutrientes para ganhar peso de forma saudável.")
        recomendacoes.append("Consulte um nutricionista para um plano alimentar personalizado.")
    
    elif classificacao_imc == "Peso normal":
        recomendacoes.append("Parabéns! Continue mantendo um estilo de vida ativo e uma dieta balanceada.")
        recomendacoes.append("Pratique atividades físicas regularmente para manter a saúde.")
        
    elif classificacao_imc == "Sobrepeso" or "Obesidade" in classificacao_imc:
        recomendacoes.append("Aumente a ingestão de frutas, vegetais e fibras.")
        recomendacoes.append("Inicie atividades físicas leves, como caminhadas diárias de 30 minutos.")
        recomendacoes.append("Evite alimentos ultraprocessados e ricos em açúcar.")
        recomendacoes.append("É altamente recomendável procurar um médico e um nutricionista.")
        
    return recomendacoes

def exibir_relatorio(paciente, imc, classificacao, recomendacoes):

    print("\n--- Relatório de Saúde Geral ---")
    print("-" * 30)
    print(f"Seu IMC é: {imc:.2f}")
    print(f"Classificação: {classificacao}")
    print("\n--- Recomendações ---")
    for rec in recomendacoes:
        print(f"• {rec}")
    print("\nAVISO: Este programa oferece apenas sugestões gerais e não substitui o diagnóstico de um profissional de saúde.")

def main():

    dados_paciente = dados_pacientes()
    
    valor_imc = calcular_imc(dados_paciente['peso'], dados_paciente['altura'])
    
    classificacao = analisar_imc(valor_imc)
    
    recomendacoes = gerar_recomendacoes(classificacao)
    
    exibir_relatorio(dados_paciente, valor_imc, classificacao, recomendacoes)

if __name__ == "__main__":
    main()