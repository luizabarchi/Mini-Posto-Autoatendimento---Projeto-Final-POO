from src.dominio.excecoes import (EstoqueInsuficienteError, LimiteAbastecimentoError, SmartGasError)

class BombaCombustivel:
    tipos_combustivel = {1: "diesel", 2: "gasolina", 3: "etanol"}
    CAPACIDADE_MAXIMA = 5000 # capacidade do tanque
    LIMITE_ABASTECIMENTO = 70 # limite por abastecimento
    NIVEL_RESERVA = 1000 # limite de reserva

    def __init__(self):
        self.__reservatorios = {tipo: self.CAPACIDADE_MAXIMA for tipo in self.tipos_combustivel.values()}
        self.__observadores = [] # padrão Observer: lista de ouvintes

    def adicionar_observador(self, observador): # registra observador
        if observador not in self.__observadores:
            self.__observadores.append(observador)

    def __notificar_reserva(self, tipo, nivel_atual): # notifica reserva baixa
        for observador in self.__observadores:
            observador(tipo.capitalize(), nivel_atual)
        
    def __validar_combustivel(self, combustivel):
        if combustivel not in self.tipos_combustivel:
            raise SmartGasError("Opção Inválida\n") # exceção específica
        return self.tipos_combustivel[combustivel]
    
    def nivel(self, combustivel):#retorna o nível de combustível disponível no reservatório(como o reservatório é privado, o nível mostra o valor para os exteriores)
        tipo = self.__validar_combustivel(combustivel)
        return self.__reservatorios[tipo]

    def validar_abastecimento(self, combustivel, litros):
        tipo = self.__validar_combustivel(combustivel)
        if litros <=0 or litros > self.LIMITE_ABASTECIMENTO:#70 limite máximo de abastecimento
            raise LimiteAbastecimentoError("Quantidade inválida\n") # exceção específica

        if litros > self.__reservatorios[tipo]:#se o reservatório tem litros suficiente
            raise EstoqueInsuficienteError("Combustível insuficiente no reservatório\n") # exceção específica

        return tipo
        
    def abastecer(self, combustivel, litros):
        tipo = self.validar_abastecimento(combustivel, litros)
          
        self.__reservatorios[tipo] -= litros
        if self.__reservatorios[tipo] <= self.NIVEL_RESERVA: # verifica reserva
            self.__notificar_reserva(tipo, self.__reservatorios[tipo])
        return litros#Conferir a necessidade com a classe de pagamento

    def repor(self, combustivel, litros):
        tipo = self.__validar_combustivel(combustivel)
        espaco = self.CAPACIDADE_MAXIMA - self.__reservatorios[tipo]

        if litros <= 0 or litros > espaco:
            raise EstoqueInsuficienteError(f"Quantidade inválida. Espaço disponível: {espaco:.2f} L\n") # exceção específica

        self.__reservatorios[tipo] += litros
