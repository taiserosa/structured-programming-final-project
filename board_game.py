import random
from time import sleep

print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
print("BEM-VINDOS AO JOGO DE TABULEIRO EM PYTHON!\n             VAMOS COMEÇAR!")
print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")

jogador1 = str(input("Informe o nome do primeiro jogador: "))
jogador2 = str(input("Informe o nome do segundo jogador: "))


perguntas = {
    "De quem é a famosa frase “Penso, logo existo”?": {
        "opcoes": [
            "a) Platão",
            "b) Galileu Galilei",
            "c) Descartes",
            "d) Sócrates",
            "e) Francis Bacon"],
        "resposta": "c"
    },
    "De onde é a invenção do chuveiro elétrico?": {
        "opcoes": [
            "a) França",
            "b) Inglaterra",
            "c) Brasil",
            "d) Austrália",
            "e) Itália" ],
        "resposta": "c"
    },
    "Atualmente, quantos elementos químicos a tabela periódica possui?": {
        "opcoes": [
            "a) 113 ",
            "b) 109 ",
            "c) 108 ",
            "d) 118 ",
            "e) 92"],
        "resposta": "d"
    },
    "Quais os países que têm a maior e a menor expectativa de vida do mundo?": {
        "opcoes": [
            "a) Japão e Serra Leoa",
            "b) Austrália e Afeganistão ",
            "c) Itália e Chade ",
            "d) Brasil e Congo ",
            "e) Estados Unidos e Angola "],
        "resposta": "a"
    },
    "Quanto tempo a luz do Sol demora para chegar à Terra?": {
        "opcoes": [
            "a) 12 minutos",
            "b) 1 dia",
            "c) 12 horas ",
            "d) 8 minutos ",
            "e) 12 segundos "],
        "resposta": "d"
    },
    "Quais são os três predadores do reino animal reconhecidos pela habilidade de caçar em grupo, se camuflar para surpreender as presas e possuir sentidos apurados, respectivamente:": {
        "opcoes": [
            "a) Tubarão branco, crocodilo e sucuri",
            "b) Tigre, gavião e orca",
            "c) Hiena, urso branco e lobo cinzento",
            "d) Orca, onça e tarântula",
            "e) Leão, tubarão branco e urso cinzento"],
        "resposta": "c"
    },
    "Em que ordem surgiram os modelos atômicos?": {
        "opcoes": [
            "a) Thomson, Dalton, Rutherford, Rutherford-Bohr",
            "b) Rutherford-Bohr, Rutherford, Thomson, Dalton",
            "c) Dalton, Rutherford-Bohr, Thomson, Rutherford",
            "d) Dalton, Thomson, Rutherford-Bohr, Rutherford",
            "e) Dalton, Thomson, Rutherford, Rutherford-Bohr"],
        "resposta": "e"
    },
    "Qual a velocidade da luz?": {
        "opcoes": [
            "a) 300 000 000 metros por segundo (m/s)",
            "b) 150 000 000 metros por segundo (m/s)",
            "c) 199 792 458 metros por segundo (m/s)",
            "d) 299 792 458 metros por segundo (m/s)",
            "e) 30 000 000 metros por segundo (m/s)"],
        "resposta": "d"
    },
    "Em qual local da Ásia o português é língua oficial?": {
        "opcoes": [
            "a) Índia",
            "b) Filipinas",
            "c) Moçambique",
            "d) Macau",
            "e) Portugal"],
        "resposta": "d"
    },
    "Em que estado australiano fica situada a cidade de Sydney?": {
        "opcoes": [
            "a) Nova Gales do Sul",
            "b) Victoria",
            "c) Tasmânia",
            "d) Queensland",
            "e) Norfolk"],
        "resposta": "a"
    },
    "Qual é o maior arquipélago da Terra?": {
        "opcoes": [
            "a) As Filipinas",
            "b) A Indonésia",
            "c) As Bahamas",
            "d) A Finlândia",
            "e) As Maldivas"],
        "resposta": "b"
    },
    "Chernobyl e Césio-137 fazem parte dos maiores acidentes nucleares da história. Em que países aconteceram, respectivamente?": {
        "opcoes": [
            "a) Rússia e Espanha",
            "b) Ucrânia e Brasil",
            "c) Estados Unidos e Ucrânia",
            "d) Japão e Brasil",
            "e) Taiwan e Alemanha"],
        "resposta": "b"
    },
    "Países Baixos, Mianmar e Irã são países que mudaram de nomes. Antes eram chamados respectivamente de:": {
        "opcoes": [
            "a) Holanda, Ceilão e Pérsia",
            "b) Birmânia, Pérsia e Holanda",
            "c) Holanda, Birmânia e Pérsia",
            "d) Suazilândia, Birmânia e Pérsia",
            "e) Holanda, Birmânia e Sião"],
        "resposta": "c"
    },
    "Quanto tempo durou a erupção do vulcão nas ilhas Canárias em 2021 e alguns dos danos causados?": {
        "opcoes": [
            "a) Cerca de três meses e destruiu residências e plantações",
            "b) Cerca de três semanas e aproximadamente 50 tremores de terra",
            "c) Cerca de seis meses e a morte de mais de 10 mil pessoas",
            "d) Cerca de três meses e um tsunami que atingiu a costa brasileira",
            "e) Cerca de 19 dias e destruição de metade dos municípios da Ilha"],
        "resposta": "a"
    },
    "Em qual das alternativas os dois filmes tem como tema a Segunda Guerra Mundial?": {
        "opcoes": [
            "a) Sonho de uma Noite de Verão, de Michael Hoffman (1999) e Macbeth: Ambição e Guerra, de Justin Kurzel (2015)",
            "b) A Batalha de Passchendaele, de Paul Gross (2008) e Cavalo de Guerra, de Steven Spielberg (2011)",
            "c) O Império do Sol, de Steven Spielberg (1987) e A vida é bela, de Roberto Benini (1997)",
            "d) Anti-herói, de Dito Montiel (2003) e Meia-noite em Paris, Woody Allen (2011)",
            "e) Estrelas além do tempo, de Theodore Melfi (2016) e Pantera negra, de Ryan Coogler (2018)"],
        "resposta": "c"
    },
    "Que acontecimento histórico comemorou 30 anos em 9 de novembro de 2019?": {
        "opcoes": [
            "a) Queda da Bastilha",
            "b) Grande depressão",
            "c) Transferência da soberania de Macau à China",
            "d) Queda do muro de Berlim",
            "e) Revolução cubana"],
        "resposta": "d"
    },
    "É um dos maiores nomes da literatura brasileira. Ucraniana, em 2020 faria 100 anos. De quem estamos falando?": {
        "opcoes": [
            "a) Lygia Fagundes Telles",
            "b) Clarice Lispector",
            "c) Cecília Meireles",
            "d) Rachel de Queiroz",
            "e) Svetlana Aleksiévitch"],
        "resposta": "b"
    },
    "Quais as maiores pandemias da história?": {
        "opcoes": [
            "a) Gripe espanhola e câncer",
            "b) Varíola e hipertensão",
            "c) Peste negra e covid-19",
            "d) Cólera e colesterol",
            "e) Asma e Gripe espanhola"],
        "resposta": "c"
    },
    "O que é o Acordo de Paris?": {
        "opcoes": [
            "a) Acordo internacional que trata da restrição de imigrantes em Paris",
            "b) Acordo internacional que trata da proteção da França dos atentados terroristas",
            "c) Acordo internacional que trata do Desenvolvimento Sustentável",
            "d) Acordo internacional que trata da poluição radioativa",
            "e) Acordo internacional que trata do aquecimento global"],
        "resposta": "e"
    },
    "O que é Brexit?": {
        "opcoes": [
            "a) Saída do Reino Unido da Zona Euro",
            "b) Saída do Reino Unido da União Europeia",
            "c) Saída da Inglaterra do Reino Unido",
            "d) Fim da monarquia no Reino Unido",
            "e) Mudança do sistema de governo no Reino Unido"],
        "resposta": "b"
    },
}

tabuleiro1 = ["[]"] * 20
tabuleiro2 = ["[]"] * 20

posicao_jogador1 = -1
posicao_jogador2 = -1
perguntas_restantes = list(perguntas.items())
random.shuffle(perguntas_restantes)

while True:
    print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
    print(f"É a vez de {jogador1}")
    dado = random.randint(1, 6)
    input("Aperte enter para jogar o dado!")
    sleep(1)
    print(f"{jogador1} tirou {dado} no dado! Responda corretamente a pergunta e avance {dado} casas!")

    if not perguntas_restantes:
        perguntas_restantes = list(perguntas.items())
        random.shuffle(perguntas_restantes)

    pergunta_escolhida = perguntas_restantes.pop()
    print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")

    print(f"Sua pergunta dessa rodada é:\n{pergunta_escolhida[0]}")

    for opcao in pergunta_escolhida[1]["opcoes"]:
        print(opcao)
    print()

    resposta_jogador1 = str(input("Informe a sua resposta (a / b / c / d / e): ")).strip().lower()
    print()

    if resposta_jogador1 == pergunta_escolhida[1]["resposta"]:
        posicao_jogador1 = min(posicao_jogador1 + dado, len(tabuleiro1) - 1)
        if posicao_jogador1 >= len(tabuleiro1) - 1:
            posicao_jogador1 = len(tabuleiro1) - 1
            tabuleiro1 = ["[]"] * 20
            tabuleiro1[posicao_jogador1] = "[X]"
            print(f"\n{jogador1}: " + " ".join(tabuleiro1))
            print(f"{jogador2}: " + " ".join(tabuleiro2))
            print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
            print(f"FIM DE JOGO! {jogador1.upper()} VENCEU!")
            print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
            break
        elif posicao_jogador1 < len(tabuleiro1):
            print(f"Parabéns! Você acertou a pergunta e avançou {dado} casas!")
            tabuleiro1 = ["[]"] * 20
            tabuleiro1[posicao_jogador1] = "[X]"
            print(f"\n{jogador1}: " + " ".join(tabuleiro1))
            print(f"{jogador2}: " + " ".join(tabuleiro2))
    else:
        print("Resposta errada! Você permaneceu no mesmo lugar!")

    print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
    print(f"É a vez de {jogador2}")
    dado = random.randint(1, 6)
    input("Aperte enter para jogar o dado!")
    sleep(1)
    print(f"{jogador2} tirou {dado} no dado! Responda corretamente a pergunta e avance {dado} casas!")

    if not perguntas_restantes:
        perguntas_restantes = list(perguntas.items())
        random.shuffle(perguntas_restantes)

    pergunta_escolhida = perguntas_restantes.pop()
    print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")

    print(f"Sua pergunta dessa rodada é:\n{pergunta_escolhida[0]}")

    for opcao in pergunta_escolhida[1]["opcoes"]:
        print(opcao)
    print()

    resposta_jogador2 = str(input("Informe a sua resposta (a / b / c / d / e): ")).strip().lower()
    print()

    if resposta_jogador2 == pergunta_escolhida[1]["resposta"]:
        posicao_jogador2 = min(posicao_jogador2 + dado, len(tabuleiro2) - 1)
        if posicao_jogador2 >= len(tabuleiro2) - 1:
            posicao_jogador2 = len(tabuleiro2) - 1
            tabuleiro2 = ["[]"] * 20
            tabuleiro2[posicao_jogador2] = "[X]"
            print(f"\n{jogador1}: " + " ".join(tabuleiro1))
            print(f"{jogador2}: " + " ".join(tabuleiro2))
            print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
            print(f"FIM DE JOGO! {jogador2.upper()} VENCEU!")
            print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
            break
        elif posicao_jogador2 < len(tabuleiro2):
            print(f"Parabéns! Você acertou a pergunta e avançou {dado} casas!")
            tabuleiro2 = ["[]"] * 20
            tabuleiro2[posicao_jogador2] = "[X]"
            print(f"\n{jogador1}: " + " ".join(tabuleiro1))
            print(f"{jogador2}: " + " ".join(tabuleiro2))
    else:
        print("Resposta errada! Você permaneceu no mesmo lugar!")