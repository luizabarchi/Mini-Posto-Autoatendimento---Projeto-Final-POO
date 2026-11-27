from abc import ABC, abstractmethod
from datetime import datetime
from src.dominio.excecoes import PagamentoInvalidoError # exceção 

class Pagamento(ABC): 
    #Classe abstrata pois ninguém realiza um pagamento sem especificar (pix/débito/crédito)
    def __init__(self, valor:float): 
        if valor <= 0: # validação de valor
            raise PagamentoInvalidoError("O valor do pagamento deve ser maior que zero.")
        self._valor = valor
        self._confirmado = False
        self._data_hora = datetime.now()
        self._descricao_pagamento = self.descricao_pagamento
        #hora e data específicas do pagamento

    @property #encapsulamento
    def valor(self):
        return self._valor

    @property
    def confirmado(self):
        return self._confirmado

    #definir a descricao do pagamento para facilitar a exibição na nota fiscal
    @property
    @abstractmethod
    def descricao_pagamento(self):
        pass

    @abstractmethod #polimorfismo
    def processar_pagamento(self):
        pass

class PagamentoPIX(Pagamento):
    def __init__(self, valor: float, chave_pix: str = "smartgas@pix.com"):
        super().__init__(valor) #chama a classe Pagamento
        self._chave_pix = chave_pix

    @property #encapsulamento
    def chave_pix(self):
        return self._chave_pix

    @property
    def descricao_pagamento(self):
        return "Pix"

    def processar_pagamento(self): #Altera o atributo privado de False para True, liberando a bomba
        self._confirmado = True 
        return True 

class PagamentoDebito(Pagamento):

    @property
    def descricao_pagamento(self):
        return "Cartão de Débito"

    def processar_pagamento(self):
        self._confirmado = True
        return True
    
class PagamentoCredito(Pagamento): # herda da classe abstrata Pagamento
    def __init__(self, valor: float, numero_cartao: str, parcelas: int = 1):
        numero_limpo = numero_cartao.strip() # remove espaços em branco extras
        if not numero_limpo.isdigit() or len(numero_limpo) < 13 or len(numero_limpo) > 19: # valida cartão (13 a 19 dígitos)
            raise PagamentoInvalidoError("Número do cartão inválido (13 a 19 dígitos).")
        if parcelas < 1 or parcelas > 12: # valida intervalo de parcelas (1 a 12x)
            raise PagamentoInvalidoError("Número de parcelas inválido (1 a 12x).")
        self._numero_cartao = numero_limpo # encapsula o número do cartão
        self._parcelas = parcelas # define antes do super().__init__ para descricao_pagamento funcionar
        super().__init__(valor) # inicializa o valor e _descricao_pagamento na superclasse

    @property 
    def parcelas(self): # permite leitura controlada das parcelas
        return self._parcelas
        
    @property
    def descricao_pagamento(self): # polimorfismo: descrição específica do crédito
        return f"Cartão de Crédito ({self._parcelas}x)" # exibe parcelas na nota

    def processar_pagamento(self):
        self._confirmado = True
        return True

class PagamentoFactory: # padrão Factory: centraliza criação dos pagamentos
    @staticmethod
    def criar(tipo: str, valor: float, numero_cartao: str = "", parcelas: int = 1) -> Pagamento:
        chave = tipo.strip().lower()
        if chave in ("1", "pix"):
            return PagamentoPIX(valor)
        if chave in ("2", "debito", "cartão de débito", "cartao de debito"):
            return PagamentoDebito(valor)
        if chave in ("3", "credito", "cartão de crédito", "cartao de credito"):
            return PagamentoCredito(valor, numero_cartao, parcelas)
        raise PagamentoInvalidoError("Forma de pagamento inválida.")
