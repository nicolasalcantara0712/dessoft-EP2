import random


def transforma_base(lista):
    resultado = {}

    for questao in lista:
        nivel = questao['nivel']

        if nivel not in resultado:
            resultado[nivel] = []

        resultado[nivel].append(questao)

    return resultado


def valida_questao(questao):
    erros = {}

    # Verifica se as chaves obrigatórias existem
    if 'titulo' not in questao:
        erros['titulo'] = 'nao_encontrado'

    if 'nivel' not in questao:
        erros['nivel'] = 'nao_encontrado'

    if 'opcoes' not in questao:
        erros['opcoes'] = 'nao_encontrado'

    if 'correta' not in questao:
        erros['correta'] = 'nao_encontrado'

    # Verifica se existem exatamente 4 chaves
    if len(questao) != 4:
        erros['outro'] = 'numero_chaves_invalido'

    # Valida o título
    if 'titulo' in questao:
        if questao['titulo'].strip() == '':
            erros['titulo'] = 'vazio'

    # Valida o nível
    if 'nivel' in questao:
        if questao['nivel'] not in ['facil', 'medio', 'dificil']:
            erros['nivel'] = 'valor_errado'

    # Valida as opções
    if 'opcoes' in questao:
        opcoes = questao['opcoes']

        if len(opcoes) != 4:
            erros['opcoes'] = 'tamanho_invalido'

        elif set(opcoes.keys()) != {'A', 'B', 'C', 'D'}:
            erros['opcoes'] = 'chave_invalida_ou_nao_encontrada'

        else:
            opcoes_vazias = {}

            for letra in ['A', 'B', 'C', 'D']:
                if opcoes[letra].strip() == '':
                    opcoes_vazias[letra] = 'vazia'

            if len(opcoes_vazias) > 0:
                erros['opcoes'] = opcoes_vazias

    # Valida a resposta correta
    if 'correta' in questao:
        if questao['correta'] not in ['A', 'B', 'C', 'D']:
            erros['correta'] = 'valor_errado'

    return erros


def valida_questoes(lista):
    resultado = []

    for questao in lista:
        erros = valida_questao(questao)
        resultado.append(erros)

    return resultado


def sorteia_questao(questoes, nivel):
    lista_questoes = questoes[nivel]
    questao = random.choice(lista_questoes)

    return questao


def sorteia_questao_inedita(questoes, nivel, questoes_sorteadas):
    questao = sorteia_questao(questoes, nivel)

    while questao in questoes_sorteadas:
        questao = sorteia_questao(questoes, nivel)

    questoes_sorteadas.append(questao)

    return questao


def questao_para_texto(questao, id):
    return f'''----------------------------------------
QUESTAO {id}

{questao['titulo']}

RESPOSTAS:
A: {questao['opcoes']['A']}
B: {questao['opcoes']['B']}
C: {questao['opcoes']['C']}
D: {questao['opcoes']['D']}'''


def gera_ajuda(questao):
    incorretas = []

    for letra in questao['opcoes']:
        if letra != questao['correta']:
            incorretas.append(questao['opcoes'][letra])

    quantidade = random.randint(1, 2)
    sorteadas = random.sample(incorretas, quantidade)

    return 'DICA:\nOpções certamente erradas: ' + ' | '.join(sorteadas)