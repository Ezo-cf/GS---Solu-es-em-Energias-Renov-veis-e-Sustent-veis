status_missao = "NORMAL"
status_temperatura = "NAO ENCONTRADA"
status_energia = "NAO ENCONTRADA"
status_comunicacao = "NAO ENCONTRADA"
fonte = "NAO ENCONTRADA"
potencia = "NAO ENCONTRADA"
status_potencia = "NAO ENCONTRADA"
while True:
    print("=================================Dados da Missão=================================")
    print("1 - Verificar Temperatura")
    print("2 - Verificar Energia")
    print("3 - Verificar Comunicacao")
    print("4 - Verificar Potencia")
    print("5 - Relatorio Final e Sair")
    escolha = int(input("Escolha um dos casos acima de acordo com o numero: "))
    match escolha:
            case 1:
                print("===================================Temperatura===================================")
                temperatura = float(input("Qual Temperatura se encontra agora (em °C)? :"))
                temperatura_kelvin = temperatura + 273.15
                print(f"Temperatura: {temperatura}°C / {temperatura_kelvin}K")
                if temperatura > 80 or temperatura < 20:
                    status_temperatura = "CRITICO"
                    print("ALERTA CRÍTICO")
                    print("TOME AS MEDIDAS NECESSÁRIAS PARA RESOLVER")
                elif temperatura > 70:
                    status_temperatura = "ALERTA"
                    print("Alerta Moderado")
                    print("Tenha atencao")
                else:
                    status_temperatura = "NORMAL"
                    print("A Temperatura esta dentro das normalidades :)")
                print("=================================================================================")
                if  temperatura > 80 or temperatura < 20:
                    status_missao = "CRITICO"
                    print(f"Status da Missao: O status da missao se encontra {status_missao}, por favor verifique a temperatura")
                elif temperatura > 70:
                    status_missao = "ALERTA"
                    print(f"Status da Missao: O status da missao se encontra {status_missao}, tenha atencao")
                else:
                    print(f"Status da Missao: {status_missao}")
            case 2:
                print("=====================================Energia=====================================")
                energia = float(input("Qual a quantidade de energia que se encontra a missao agora?(em porcentagem): "))
                print(f"Energia: {energia}")
                if energia < 0 or energia > 100:
                    print("Valor invalido")
                elif energia < 25:
                    status_energia = "CRITICO"
                    print("A energia esta acabando!!!")
                    print("RECOMENDACAO: ligar o modo de economia de energia!!!")
                else:
                    status_energia = "NORMAL"
                    print("Energia em boa quantidade para continuar o trajeto!!!")
                fonte = input("Fonte de energia atual? (Solar / Eolica / Bateria): ").capitalize()
                if fonte == "Solar":
                    print("Energia solar ativa — fonte renovável e sustentável!")
                elif fonte == "Eolica":
                    print("Energia eólica ativa — fonte renovável e sustentável!")
                elif fonte == "Bateria":
                    print("Operando em bateria — sem geração renovável ativa no momento.")
                    if energia < 50:
                        print("RECOMENDACAO: redirecionar para fonte renovável o quanto antes!")
                else:
                    print("Fonte inválida.")
                print("=================================================================================")
                if energia < 0 or energia > 100:
                    print("ERRO")
                elif energia < 25:
                    status_missao = "CRITICO"
                    print(f"Status da Missao: O status da missao se encontra {status_missao}, por favor verifique a energia e ative o modo de economia")
                else:
                    print(f"Status da Missao: {status_missao}")
            case 3:
                print("===================================Comunicacao===================================")
                comunicacao = str(input("Qual e o status da comunicacao da missao?(Responda com 'ON' ou 'OFF'): ")).upper()
                print(f"Comunicacao: {comunicacao}")
                if comunicacao == "OFF": 
                    status_comunicacao = "CRITICO"
                    print("Falha na comunicacao detectada, por favor verificar e resolver")
                elif comunicacao == "ON":
                    status_comunicacao = "NORMAL"
                    print("A comunicacao se encontra ligada e funcionando :)")
                else:
                    print("Valor Invalido")
                print("=================================================================================")
                if comunicacao == "OFF":
                    status_missao = "CRITICO"
                    print(f"Status da Missao: O status da missao se encontra {status_missao}, por favor verifique a comunicacao, pois parece que ela esta inativa")
                else:
                    print(f"Status da Missao: {status_missao}")
            case 4:
                print("==================================Potencia=================================")     
                area = float(input("Área dos painéis solares (em m²): "))
                irradiancia = float(input("Irradiância solar atual (em W/m²): "))
                eficiencia = float(input("Eficiência dos painéis (em %): ")) / 100
                potencia = area * irradiancia * eficiencia
                print(f"Potência gerada: {potencia:.2f}W")
                consumo = float(input("Consumo atual da missão (em Watts): "))
                print(f"Consumo {consumo}")
                saldo = potencia - consumo
                if saldo >= 0:
                    status_potencia = "NORMAL"
                    print(f"Saldo de potência positivo: +{saldo}W — missão sustentável!")
                else:
                    status_potencia = "CRITICO"
                    print("CRITICO")
                    print(f"Saldo de potência negativo: {saldo}W — consumo excedendo geração!")  
                print("=================================================================================")
                if status_potencia == "CRITICO":
                    status_missao = "CRITICO"
                    print(f"Status da Missao: O status da missao se encontra {status_missao}, consumo excedendo a geração!")
                else:
                    print(f"Status da Missao: {status_missao}")      
            case 5:
                print("=================================================================================")
                print("=============== RELATORIO FINAL ===============")
                print(f"Temperatura: {status_temperatura}") 
                print(f"Energia: {status_energia}")
                print(f"Fonte de Energia: {fonte}") 
                print(f"Comunicacao: {status_comunicacao}")
                if potencia != "NAO ENCONTRADA":
                    print(f"Potencia: {status_potencia} ({potencia:.2f}W gerados)")
                else:
                    print(f"Potencia: {status_potencia}")
                if status_temperatura == "CRITICO" or status_energia == "CRITICO" or status_comunicacao == "CRITICO" or status_potencia == "CRITICO":
                    status_missao = "CRITICO"
                    print(f"Status da Missao: {status_missao}. Resolva os problemas mencionados")
                else:
                    print(f"Status da Missao: {status_missao}")
                print("Saindo do programa, ate logo")
                break
            case _:
                print("=================================================================================")
                print("ERRO NA SELECAO")
                