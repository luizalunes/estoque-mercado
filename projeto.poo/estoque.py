from abc import ABC, abstractmethod


class Produto:
    def __init__(self, codigo, nome, preco, quantidade):
        self.__codigo = codigo
        self.__nome = nome
        self.__preco = preco
        self.__quantidade = quantidade

    @property
    def codigo(self):
        return self.__codigo

    @property
    def nome(self):
        return self.__nome

    @property
    def preco(self):
        return self.__preco

    @property
    def quantidade(self):
        return self.__quantidade

    def set_preco(self, preco):
        if preco >= 0:
            self.__preco = preco
        else:
            print("Erro: preço não pode ser negativo.")

    def set_quantidade(self, quantidade):
        if quantidade >= 0:
            self.__quantidade = quantidade
        else:
            print("Erro: quantidade inválida.")

    def adicionar_estoque(self, qtd):
        if qtd > 0:
            self.__quantidade += qtd
        else:
            print("Erro: quantidade inválida.")

    def remover_estoque(self, qtd):
        if 0 < qtd <= self.__quantidade:
            self.__quantidade -= qtd
        else:
            print("Erro: estoque insuficiente.")

    def __str__(self):
        return f"{self.nome} - R${self.preco:.2f} | Estoque: {self.quantidade}"

    def exibir(self):
        print(f"Código: {self.__codigo}")
        print(f"Nome: {self.__nome}")
        print(f"Preço: R${self.__preco:.2f}")
        print(f"Quantidade: {self.__quantidade}")


class OperacaoEstoque(ABC):

    @abstractmethod
    def executar(self):
        pass


class EntradaEstoque(OperacaoEstoque):
    def __init__(self, produto, quantidade):
        self.produto = produto
        self.quantidade = quantidade

    def executar(self):
        self.produto.adicionar_estoque(self.quantidade)


class SaidaEstoque(OperacaoEstoque):
    def __init__(self, produto, quantidade):
        self.produto = produto
        self.quantidade = quantidade

    def executar(self):
        self.produto.remover_estoque(self.quantidade)


class Estoque:
    def __init__(self):
        self.produtos = []

    def adicionar_produto(self, produto):
        self.produtos.append(produto)

    def listar_produtos(self):
        print("\n=== Produtos em Estoque ===")
        for produto in self.produtos:
            print(produto)


class Cliente:
    def __init__(self, nome):
        self.nome = nome

    def consultar_produto(self, produto):
        print(f"{self.nome} consultou o produto: {produto.nome}")

class Funcionario:
    def __init__(self, nome, cargo, salario):
        self.__nome = nome
        self.__cargo = cargo
        self.__salario = salario

    @property
    def nome(self):
        return self.__nome

    @property
    def cargo(self):
        return self.__cargo

    @property
    def salario(self):
        return self.__salario

    def exibir(self):
        print(f"Nome: {self.__nome}")
        print(f"Cargo: {self.__cargo}")
        print(f"Salário: R${self.__salario:.2f}")


class Gerente(Funcionario):
    def __init__(self, nome, salario, setor):
        super().__init__(nome, "Gerente", salario)
        self.__setor = setor

    @property
    def setor(self):
        return self.__setor

    def aprovar_compra(self):
        print(f"O gerente {self.nome} aprovou uma compra do setor {self.__setor}.")

class Pagamento:
    def __init__(self, funcionario, valor):
        self.funcionario = funcionario
        self.valor = valor

    def realizar_pagamento(self):
        print(f"Pagamento de R${self.valor:.2f} realizado para {self.funcionario.nome}.")

p1 = Produto(1, "Feijão", 25.90, 10)
p2 = Produto(2, "Macarrão", 9.50, 20)

estoque = Estoque()
estoque.adicionar_produto(p1)
estoque.adicionar_produto(p2)

entrada = EntradaEstoque(p1, 5)
entrada.executar()

saida = SaidaEstoque(p2, 8)
saida.executar()

cliente = Cliente("Maria")
cliente.consultar_produto(p1)

funcionario = Funcionario("João", "Estoquista", 1800.00)

gerente = Gerente("Carlos", 3500.00, "Estoque")

pagamento = Pagamento(funcionario, funcionario.salario)

estoque.listar_produtos()

print("\n=== Funcionário ===")
funcionario.exibir()

print("\n=== Gerente ===")
gerente.exibir()
gerente.aprovar_compra()

print("\n=== Pagamento ===")
pagamento.realizar_pagamento()