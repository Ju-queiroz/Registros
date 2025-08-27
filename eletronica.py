prova = {
    'Pergunta 1' :
    {
        'enunciado' : 'A expressão 17%7 resulta em:',
        'alternativas' :
        {
            'a' : '2',
            'b' : '3',
            'c' : '5',
        },
        'resposta' : 'b',
    },
    'Pergunta 2' :
    {
        'enunciado' : 'Qual o resultado de "10" + "1"? ',
        'alternativas' :
        {
            'a' : '11',
            'b' : '6',
            'c' : '101',
            'd' : '34'
        },
        'resposta' : 'c',
    },
    'Pergunta 3' :
    {
        'enunciado' : 'Qual o cubo de 2?',
        'alternativas' :
        {
            'a': '4',
            'b': '8'
        }, 
        'resposta' : 'b',
    },
    'Pergunta 4':
    {
        'enunciado' : 'Quanto é 1 + 1? ',
        'alternativas':
        {
            'a' : '2',
            'b': '8',
        },
        'resposta': 'a',
    },

}



respostas = 0
#exibindo as perguntas e enunciados
for pergunta, dados_pergunta in prova.items():
    print(f'{pergunta}: \n{dados_pergunta["enunciado"]}')
    #exibindo as alternativas
    for resposta, dados_resposta in dados_pergunta["alternativas"].items():
        print(f'\t\t{resposta}) {dados_resposta}')
    #lê a resposta do usuário
    resposta_usuario = input('\nSua resposta: ')
    #Verifica se acertou ou não
    if resposta_usuario == dados_pergunta['resposta']:
        print("Resposta CORRETA! :]")
        respostas +=1
    else:
        print("Resposta ERRADA! :[")
    print()

#mostra a nota
quantidade_perguntas = len(prova)
porcentagem_acerto = respostas / quantidade_perguntas * 100
print("_" * 40)
print(f'Você acertou {respostas}/{quantidade_perguntas}', end=' ')
#operador ternário
print("perguntas.") if respostas > 1 else print("pergunta.")
print(f'Sua porcentagem de acerto foi de {porcentagem_acerto:.1f}%')
print("_" * 40)





 
 