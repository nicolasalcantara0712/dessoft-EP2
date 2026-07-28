from funcoes import (
    valida_questoes,
    transforma_base,
    sorteia_questao_inedita,
    questao_para_texto,
    gera_ajuda
)

from questoes import questoes


# ==========================================
# CONFIGURAÇÕES
# ==========================================

premios = [
    1000,
    5000,
    10000,
    30000,
    50000,
    100000,
    300000,
    500000,
    1000000
]


# ==========================================
# CORES DO TERMINAL
# ==========================================

VERDE = '\033[92m'
VERMELHO = '\033[91m'
AMARELO = '\033[93m'
AZUL = '\033[94m'
CIANO = '\033[96m'
RESET = '\033[0m'


# ==========================================
# VALIDAÇÃO DA BASE
# ==========================================

erros = valida_questoes(questoes)

base_valida = True

for erro in erros:
    if erro != {}:
        base_valida = False


if not base_valida:
    print(VERMELHO + 'ERRO: A base de perguntas possui problemas.' + RESET)
    print(erros)
    exit()


questoes_por_nivel = transforma_base(questoes)


# ==========================================
# FUNÇÃO PRINCIPAL DO JOGO
# ==========================================

def jogar(nome):

    questoes_sorteadas = []

    pulos = 3
    ajudas = 2
    premio_atual = 0

    print()
    print(CIANO + '=' * 50 + RESET)
    print(CIANO + '             FORTUNA DESSOFT!' + RESET)
    print(CIANO + '=' * 50 + RESET)

    print()
    print(f'Olá, {nome}!')
    print()
    print('Você está prestes a jogar Fortuna DesSoft!')
    print()
    print('REGRAS:')
    print('- Você começa com 3 pulos.')
    print('- Você começa com 2 ajudas.')
    print('- A ajuda só pode ser utilizada uma vez por pergunta.')
    print('- Se errar uma pergunta, perde todo o prêmio.')
    print('- Você pode parar depois de acertar uma pergunta.')
    print('- O objetivo é chegar a R$ 1.000.000!')
    print()

    input('Pressione ENTER para começar...')


    # ==========================================
    # LOOP DAS PERGUNTAS
    # ==========================================

    for numero in range(len(premios)):

        # Define o nível da pergunta
        if numero < 3:
            nivel = 'facil'

        elif numero < 6:
            nivel = 'medio'

        else:
            nivel = 'dificil'


        # Verifica se ainda existem perguntas inéditas
        # disponíveis naquele nível
        quantidade_nivel = len(questoes_por_nivel[nivel])

        quantidade_sorteadas_nivel = 0

        for questao_sorteada in questoes_sorteadas:
            if questao_sorteada['nivel'] == nivel:
                quantidade_sorteadas_nivel += 1


        if quantidade_sorteadas_nivel >= quantidade_nivel:

            print()
            print(
                VERMELHO +
                'Não há mais perguntas inéditas disponíveis neste nível.' +
                RESET
            )

            return False


        # Sorteia a primeira pergunta da rodada
        questao = sorteia_questao_inedita(
            questoes_por_nivel,
            nivel,
            questoes_sorteadas
        )


        # Indica se a ajuda já foi usada nesta pergunta
        ajuda_usada_nesta_questao = False


        # ==========================================
        # LOOP DA PERGUNTA ATUAL
        # ==========================================

        while True:

            print()
            print(
                AZUL +
                questao_para_texto(questao, numero + 1) +
                RESET
            )

            print()
            print(
                AMARELO +
                f'Prêmio atual: R$ {premio_atual:,}'.replace(',', '.') +
                RESET
            )

            print(f'Pulos disponíveis: {pulos}')
            print(f'Ajudas disponíveis: {ajudas}')


            resposta = input(
                '\nDigite A, B, C, D, "pula" ou "ajuda": '
            ).strip().lower()


            # ======================================
            # AJUDA
            # ======================================

            if resposta == 'ajuda':

                if ajuda_usada_nesta_questao:

                    print()
                    print(
                        VERMELHO +
                        'Você já utilizou a ajuda nesta pergunta!' +
                        RESET
                    )

                elif ajudas > 0:

                    print()
                    print(
                        AMARELO +
                        gera_ajuda(questao) +
                        RESET
                    )

                    ajudas -= 1

                    ajuda_usada_nesta_questao = True

                    print()
                    print(
                        f'Você ainda tem {ajudas} ajuda(s).'
                    )

                else:

                    print()
                    print(
                        VERMELHO +
                        'Você não tem mais ajudas disponíveis!' +
                        RESET
                    )

                continue


            # ======================================
            # PULO
            # ======================================

            elif resposta == 'pula':

                if pulos > 0:

                    pulos -= 1

                    print()
                    print(
                        AMARELO +
                        'Você pulou esta pergunta!' +
                        RESET
                    )

                    print(
                        f'Você ainda tem {pulos} pulo(s).'
                    )


                    # Verifica se ainda existe uma pergunta inédita
                    # disponível no mesmo nível

                    quantidade_nivel = len(
                        questoes_por_nivel[nivel]
                    )

                    quantidade_sorteadas_nivel = 0

                    for questao_sorteada in questoes_sorteadas:

                        if questao_sorteada['nivel'] == nivel:
                            quantidade_sorteadas_nivel += 1


                    if quantidade_sorteadas_nivel >= quantidade_nivel:

                        print()
                        print(
                            VERMELHO +
                            'Não há outra pergunta inédita disponível '
                            'neste nível.' +
                            RESET
                        )

                        print(
                            'O jogo será encerrado.'
                        )

                        return False


                    # Sorteia outra pergunta do mesmo nível
                    # sem avançar o prêmio

                    questao = sorteia_questao_inedita(
                        questoes_por_nivel,
                        nivel,
                        questoes_sorteadas
                    )

                    # A nova pergunta pode receber uma nova ajuda
                    ajuda_usada_nesta_questao = False

                    continue


                else:

                    print()
                    print(
                        VERMELHO +
                        'Você não tem mais pulos disponíveis!' +
                        RESET
                    )

                    print()
                    print(
                        'A pergunta continuará sendo exibida.'
                    )

                    continue


            # ======================================
            # VALIDAÇÃO DA RESPOSTA
            # ======================================

            elif resposta not in ['a', 'b', 'c', 'd']:

                print()
                print(
                    VERMELHO +
                    'Opção inválida!' +
                    RESET
                )

                print(
                    'Digite A, B, C, D, pula ou ajuda.'
                )

                continue


            # ======================================
            # RESPOSTA CORRETA
            # ======================================

            elif resposta.upper() == questao['correta']:

                premio_atual = premios[numero]

                print()
                print(
                    VERDE +
                    'CORRETO! Você acertou!' +
                    RESET
                )

                print()
                print(
                    AMARELO +
                    f'Você ganhou R$ {premio_atual:,}'.replace(',', '.') +
                    RESET
                )


                # ==================================
                # VITÓRIA
                # ==================================

                if premio_atual == 1000000:

                    print()
                    print(
                        VERDE +
                        'PARABÉNS! VOCÊ GANHOU R$ 1.000.000!' +
                        RESET
                    )

                    return True


                # ==================================
                # PERGUNTA SE QUER CONTINUAR
                # ==================================

                while True:

                    continuar = input(
                        '\nDeseja continuar? (sim/nao): '
                    ).strip().lower()


                    if continuar == 'sim':

                        break


                    elif continuar == 'nao':

                        print()
                        print(
                            CIANO +
                            f'Você decidiu parar com '
                            f'R$ {premio_atual:,}.'
                            .replace(',', '.') +
                            RESET
                        )

                        return True


                    else:

                        print()
                        print(
                            VERMELHO +
                            'Digite apenas sim ou nao.' +
                            RESET
                        )


                # Sai do loop da pergunta
                # e vai para a próxima etapa do prêmio

                break


            # ======================================
            # RESPOSTA ERRADA
            # ======================================

            else:

                print()
                print(
                    VERMELHO +
                    'RESPOSTA ERRADA!' +
                    RESET
                )

                print()
                print(
                    VERMELHO +
                    'Você perdeu todo o seu prêmio e saiu sem nada!' +
                    RESET
                )

                return False


    return True


# ==========================================
# INÍCIO DO PROGRAMA
# ==========================================

print()
print(CIANO + '=' * 50 + RESET)
print(CIANO + '             FORTUNA DESSOFT!' + RESET)
print(CIANO + '=' * 50 + RESET)


while True:

    nome = input('\nDigite seu nome: ').strip()


    # ======================================
    # VALIDAÇÃO DO NOME
    # ======================================

    while nome == '':

        print()
        print(
            VERMELHO +
            'O nome não pode ficar vazio.' +
            RESET
        )

        nome = input('Digite seu nome: ').strip()


    # ======================================
    # INICIA O JOGO
    # ======================================

    resultado = jogar(nome)


    # ======================================
    # MENSAGEM FINAL
    # ======================================

    print()
    print(CIANO + '=' * 50 + RESET)


    if resultado:

        print(
            VERDE +
            'FIM DE JOGO! Obrigado por jogar!' +
            RESET
        )

    else:

        print(
            VERMELHO +
            'FIM DE JOGO! Mais sorte na próxima vez!' +
            RESET
        )


    print(CIANO + '=' * 50 + RESET)


    # ======================================
    # NOVO JOGO
    # ======================================

    while True:

        novo_jogo = input(
            '\nDeseja jogar novamente? (sim/nao): '
        ).strip().lower()


        if novo_jogo == 'sim':

            break


        elif novo_jogo == 'nao':

            print()
            print(
                'Obrigado por jogar Fortuna DesSoft!'
            )

            exit()


        else:

            print()
            print(
                VERMELHO +
                'Digite apenas sim ou nao.' +
                RESET
            )