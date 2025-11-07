'''
Criar sistema de biblioteca
Funções:
Adicionar livro
Remover Livro
Exibir livros
'''

tabela_exemplo = {
    "livro1": {"data": 1872, "escritor": "a"},
    "livro2": {"data": 1956, "escritor": "b"},
    "livro3": {"data": 1732, "escritor": "c"}
}


class biblioteca:
    def __init__(self,tabela_de_livros):
        self.livros = tabela_exemplo


    def menu(self):
        print("\nMenu")
        print("-" * 20)
        print("1-Adicionar Livro")
        print("2-Remover Livro")
        print("3-Mostrar livros")
        print("4-Sair")
        resposta = int(input(">>>> "))
        self.processar_resposta(resposta)

    def processar_resposta(self,resposta):
        if resposta == 1:
            self.adicionar_livro()
        elif resposta == 2:
            self.remover_livros()
        elif resposta == 3:
            self.mostar_livros(True)
        elif resposta == 4:
            self.sair()

    def adicionar_livro(self):
        lista_total = {}
        livro = input("Qual o nome do livro que você desjea adicionar: ")
        lista_total = {livro: {}}
        for atributos in self.livros["livro1"]:
            resp = input(f"{atributos}: ")
            lista_total[livro][atributos] = resp
        self.livros.update(lista_total)
        print("Livro adicionado com sucesso!")
        self.menu()

    def remover_livros(self):
        self.mostar_livros(False)
        resp = input("\nQual livro você deseja remover: ")
        self.livros.pop(resp)
        print("Livro removido com sucesso!")
        self.menu()

    def mostar_livros(self,voltar_para_o_menu):
        print()
        for livro in self.livros:
            print(livro,'|',self.limpar_string([f'{atributos}: {self.livros[livro][atributos] }' for atributos in self.livros[livro]]))
        if voltar_para_o_menu == False:
            pass
        elif voltar_para_o_menu == True:
            self.menu()

    def limpar_string(self,strings):
        return str(strings).replace('[', '').replace(']', '').replace("'", '')
    
    def sair(self):
        print("Até logo")




rodar = biblioteca(tabela_exemplo)
rodar.menu()

