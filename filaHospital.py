# SISTEMA DE TRIAGEM HOSPITALAR
# Lista Encadeada Simples com prioridade
#QUESTÃO 1 de 2 – Lista Encadeada
#Enunciado: Com a finalidade de melhorar o atendimento e priorizar os casos mais urgentes, 
#a direção de um hospital criou um sistema de triagem em que um profissional da saúde classifica a ordem de atendimento com base numa avaliação prévia do paciente, entregando-lhe um cartão numerado verde (V) ou amarelo (A), que define o menor ou maior grau de urgência da ocorrência, respectivamente. Para informatizar esse processo, a direção do hospital contratou você para desenvolver uma fila de chamada seguindo as seguintes regras:
#  - Pacientes com cartão numerado amarelo (A) são chamados antes dos pacientes com cartão numerado verde (V)
#  - Entre os pacientes com cartão numerado amarelo (A), os que tem numeração menor são atendidos antes.
#  - Entre os pacientes com cartão numerado verde (V), os que tem numeração menor são atendidos antes.
#  - As numerações dos cartões verdes (V) iniciam em 1.
#  - As numerações dos cartões amarelos (A) iniciam em 201.
# Elabore um programa em Python que:
# A. Deve-se implementar uma Lista Encadeada Simples em que: [EXIGÊNCIA DE CÓDIGO 1 de 7];
#   a. O Nodo representa um cartão numerado contendo: número, cor e um ponteiro para o próximo;
#   b. A lista é não circular, ou seja, seu último elemento aponta para nulo;
# B. Deve-se implementar a função inserirSemPrioridade(nodo) em que: [EXIGÊNCIA DE CÓDIGO 2 de 7];
#   a. Deve-se andar pela lista a partir da cabeça (head) e inserir o nodo no final da lista.
# C. Deve-se implementar a função inserirComPrioridade(nodo) em que: [EXIGÊNCIA DE CÓDIGO 3 de 7];
#   a. Deve-se andar pela lista a partir da cabeça (head) e inserir o nodo após todos os nodos com cor “A” que estão na lista.
#   b. O nodo inserido deve sempre estar antes de todos os nodos com cor “V”.
# D. Deve-se implementar a função inserir() em que: [EXIGÊNCIA DE CÓDIGO 4 de 7];
#   a. Deve-se solicitar ao usuário a cor (“A” ou “V”).
#   b. A partir da cor, o número (inteiro) do paciente deve ser atribuído automaticamente seguindo a ordem numérica. Por exemplo: o primeiro paciente “V” será o 1, o segundo 2, e assim por diante.
#   c. Deve-se criar um nodo com a cor e o número atribuído ao paciente.
#   d. Se a lista estiver vazia, a cabeça (head) da lista deve apontar para o nodo criado. Senão, se a cor do nodo for “V”, deve-se chamar a função inserirSemPrioridade(nodo). Senão, se a cor do nodo for “A”, deve-se chamar a função inserirComPriordade(nodo).
# E. Deve-se implementar a função imprimirListaEspera() em que: [EXIGÊNCIA DE CÓDIGO 5 de 7];
#   a. Deve-se imprimir todos os cartões e seus respectivos números a partir do primeiro até o último da lista.
# F. Deve-se implementar a função atenderPaciente() em que: [EXIGÊNCIA DE CÓDIGO 6 de 7];
#   a. Deve-se remover o primeiro paciente da fila e imprimir uma mensagem chamando o paciente para atendimento informando o número do seu cartão.
# G. Deve-se implementar um menu para utilização do sistema em que: [EXIGÊNCIA DE CÓDIGO 7 de 7];
#   a. Deve-se apresentar as opções (1 – adicionar paciente a fila, 2 – mostrar pacientes na fila, 3 – chamar paciente, 4 – sair)
#   b. Se escolhida a opção 1, chamar a função inserir().
#   c. Se escolhida a opção 2, chamar a função imprimirListaEspera().
#   d. Se escolhida a opção 3, chamar a função atenderPaciente().
#   e. Se escolhida a opção 4, encerrar o programa.
#   f. Se escolhida uma opção diferente as opções disponíveis, volte para o menu.

# Classe que representa cada paciente (nodo da lista)
class Nodo:
    def __init__(self, num, cor):
        self.num = num
        self.cor = cor
        self.proximo = None


# Lista Encadeada
class ListaEncadeada:
    def __init__(self):
        self.head = None
        self.contador_verde = 1
        self.contador_amarelo = 201

    # EXIGÊNCIA 2/7: inserirSemPrioridade()
    def inserirSemPrioridade(self, nodo):
        if self.head is None:
            self.head = nodo
        else:
            atual = self.head
            while atual.proximo is not None:
                atual = atual.proximo
            atual.proximo = nodo

    # EXIGÊNCIA 3/7: inserirComPrioridade()
    def inserirComPrioridade(self, nodo):
        if self.head is None:
            self.head = nodo
        elif self.head.cor == "V":
            # se o primeiro já for verde, insere no início
            nodo.proximo = self.head
            self.head = nodo
        else:
            # anda até o último amarelo
            atual = self.head
            while atual.proximo is not None and atual.proximo.cor == "A":
                atual = atual.proximo
            nodo.proximo = atual.proximo
            atual.proximo = nodo

    # EXIGÊNCIA 4/7: inserir()
    def inserir(self):
        cor = input("Informe a cor do cartão (A ou V): ").strip().upper()

        if cor == "A":
            num = self.contador_amarelo
            self.contador_amarelo += 1
        elif cor == "V":
            num = self.contador_verde
            self.contador_verde += 1
        else:
            print("\nEssa cor é inválida! Por favor use apenas 'A' para pacientes urgentes ou 'V' para pacientes não urgentes.")
            return

        novo = Nodo(num, cor)

        if self.head is None:
            self.head = novo
        elif cor == "V":
            self.inserirSemPrioridade(novo)
        else:  # cor == "A"
            self.inserirComPrioridade(novo)

        print(f"\nPaciente adicionado: Cartão {cor}{num}")

    # EXIGÊNCIA 5/7: imprimirListaEspera()
    def imprimirListaEspera(self):
        if self.head is None:
            print("\nNenhum paciente esta na fila.")
            return

        atual = self.head
        print("\nLista de Espera:")
        while atual is not None:
            print(f" -> Cartão {atual.cor}{atual.num}")
            atual = atual.proximo
        print()

    # EXIGÊNCIA 6/7: atenderPaciente()
    def atenderPaciente(self):
        if self.head is None:
            print("\nNão há nenhum paciente para atender no momento.")
            return

        paciente = self.head
        self.head = paciente.proximo
        print(f"\nChamando paciente com cartão {paciente.cor}{paciente.num} para atendimento.")


# EXIGÊNCIA 7/7: MENU PRINCIPAL
def menu():
    fila = ListaEncadeada()

    while True:
        print("\n MENU ")
        print("Para adicionar um paciente digite 1")
        print("Para mostrar os pacientes na fila de espera digite 2")
        print("Para chamar um paciente digite 3")
        print("Para sair do menu digite 4")


        opcao = input("\nO que deseja fazer: ")

        if opcao == "1":
            fila.inserir()
        elif opcao == "2":
            fila.imprimirListaEspera()
        elif opcao == "3":
            fila.atenderPaciente()
        elif opcao == "4":
            print("Estamos encerrando o sistema de triagem, até breve!.")
            break
        else:
            print("A opção escolhida não é válida! Por favor, tente novamente.")


# Execução principal
if __name__ == "__main__":
    menu()
