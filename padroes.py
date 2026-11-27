from src.dominio.pagamento import PagamentoPIX, PagamentoDebito, PagamentoCredito
from src.dominio.excecoes import PagamentoInvalidoError
from abc import ABC, abstractmethod

class FabricaPagamento:

    TIPOS = ["Pix", "Cartão de Débito", "Cartão de Crédito"]

    @staticmethod
    def criar(tipo, valor, numero_cartao=None, parcelas=1):
        if tipo == "Pix":
            return PagamentoPIX(valor)
        if tipo == "Cartão de Débito":
            return PagamentoDebito(valor)
        if tipo == "Cartão de Crédito":
            if not numero_cartao or not numero_cartao.isdigit():
                raise PagamentoInvalidoError("Número do cartão inválido!")
            if parcelas < 1:
                raise PagamentoInvalidoError("Número de parcelas inválido!")
            return PagamentoCredito(valor, numero_cartao, parcelas)
        raise PagamentoInvalidoError("Forma de pagamento desconhecida: " + str(tipo))



class BombaCombustivel:
    tipos_combustivel = {1: "Diesel", 2: "Gasolina", 3: "Etanol"}

    _instancia = None

    def __init__(self):
        self.__reservatorios = {tipo: 5000 for tipo in self.tipos_combustivel.values()}

    @classmethod
    def get_instance(cls):
        if cls._instancia is None:
            cls._instancia = BombaCombustivel()
        return cls._instancia

    def __validar_combustivel(self, combustivel):
        if combustivel not in self.tipos_combustivel:
            raise ValueError("Opção Inválida\n")
        return self.tipos_combustivel[combustivel]

    def nivel(self, combustivel):#mostra o nível disponível no reservatório
        tipo = self.__validar_combustivel(combustivel)
        return self.__reservatorios[tipo]

    def validar_abastecimento(self, combustivel, litros):
        tipo = self.__validar_combustivel(combustivel)
        if litros <= 0 or litros > 70:  
            raise ValueError("Quantidade inválida\n")

        if litros > self.__reservatorios[tipo]:#verifica se o reservatório tem litros suficiente
            raise ValueError("Combustível insuficiente no reservatório\n")

        return tipo

    def abastecer(self, combustivel, litros):
        tipo = self.validar_abastecimento(combustivel, litros)

        self.__reservatorios[tipo] -= litros
        return litros

    def repor(self, combustivel, litros):
        tipo = self.__validar_combustivel(combustivel)
        espaco = 5000 - self.__reservatorios[tipo]

        if litros <= 0 or litros > espaco:
            raise ValueError(f"Quantidade inválida. Espaço disponível: {espaco:.2f} L\n")

        self.__reservatorios[tipo] += litros

class RegraPreco(ABC):

    @abstractmethod
    def calcular(self, litros, preco_litro):
        ...

class PrecoSimples(RegraPreco):

    def calcular(self, litros, preco_litro):
        return litros * preco_litro



class PrecoComDesconto(RegraPreco):

    def __init__(self, litros_minimos, percentual):
        if litros_minimos < 0:
            raise ValueError("litros mínimos inválidos")
        if percentual <= 0 or percentual >= 1:
            raise ValueError("percentual de desconto inválido")
        self.__litros_minimos = litros_minimos
        self.__percentual = percentual

    def calcular(self, litros, preco_litro):
        total = litros * preco_litro
        if litros >= self.__litros_minimos:
            total *= (1 - self.__percentual)
        return total


class Combustivel:

    def __init__(self, nome: str, preco_litro: float, regra=None):
        self.__nome = nome
        self.__preco_litro = preco_litro
        self.__regra = PrecoSimples()
        if regra is not None:
            self.regra = regra

    @property
    def nome(self) -> str:
        return self.__nome

    @property
    def preco_litro(self) -> float:
        return self.__preco_litro

    @preco_litro.setter
    def preco_litro(self, novo_preco: float) -> None:
        if novo_preco <= 0:
            raise ValueError("Preço inválido: deve ser maior que zero")
        self.__preco_litro = novo_preco

    
    @property
    def regra(self):
        return self.__regra

    @regra.setter
    def regra(self, nova_regra):
        if not isinstance(nova_regra, RegraPreco):
            raise ValueError("regra de preço inválida")
        self.__regra = nova_regra

    
    def calcular_preco_final(self, litros: float) -> float:
        return self.__regra.calcular(litros, self.__preco_litro)

class Gasolina(Combustivel):
    def __init__(self, nome: str = "Gasolina Comum", preco_litro: float = 6.73):
        super().__init__(nome, preco_litro, PrecoSimples())


class Diesel(Combustivel):
    def __init__(self, nome: str = "Diesel S10", preco_litro: float = 7.59):
        super().__init__(nome, preco_litro, PrecoSimples())


class Etanol(Combustivel):
    def __init__(self, nome: str = "Etanol", preco_litro: float = 4.36):
        super().__init__(nome, preco_litro, PrecoComDesconto(30.0, 0.05))#5% de descontro para abastecimentos acima de 30L
