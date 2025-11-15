import sqlite3

conn = sqlite3.connect('pacientes.db')
cursor = conn.cursor()
cursor.execute( """
 CREATE TABLE IF NOT EXISTS Pacientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    idade TEXT,
    telefone TEXT
   )
""")
class Pacientes:
  def __init__(self, nome, idade, telefone):
    self.nome = nome
    self.idade = idade
    self.telefone = telefone

dados_pacientes = []

def cadastrar_paciente(nome, idade, telefone):
    nome = input('Digite o nome do paciente: ')
    idade = input('Digite a idade do paciente: ')
    telefone = input('Digite o telefone do paciente: ')
    novo_paciente = Pacientes(nome, idade, telefone)
    dados_pacientes.append(novo_paciente)
    print("Paciente cadastrado com sucesso!")
    cursor.execute('INSERT INTO Pacientes (nome, idade, telefone) VALUES (?, ?, ?)', (novo_paciente.nome, novo_paciente.idade, novo_paciente.telefone))
    conn.commit()

def estatisticas():
   print('Número total de pacientes : ', len(dados_pacientes))
   print('Idade média dos pacientes : ', sum(int(paciente.idade) for paciente in dados_pacientes) / len(dados_pacientes) if dados_pacientes else 0)
   print('Paciente mais novo : ', min(dados_pacientes, key=lambda p: int(p.idade)).nome if dados_pacientes else 'N/A')
   print('Paciente mais velho : ', max(dados_pacientes, key=lambda p: int(p.idade)).nome if dados_pacientes else 'N/A')

def buscar_paciente():
    nome_busca = input('Digite o nome do paciente a ser buscado: ')
    encontrados = [p for p in dados_pacientes if p.nome.lower() == nome_busca.lower()]
    if encontrados:
        for paciente in encontrados:
            print(f'Nome: {paciente.nome}, Idade: {paciente.idade}, Telefone: {paciente.telefone}')
    else:
        print('Paciente não encontrado.')

def listar_pacientes():
    cursor.execute('SELECT * FROM Pacientes ORDER BY nome')
    pacientes = cursor.fetchall()
    print("Lista de Pacientes:")
    for paciente in pacientes:
        print(f"ID: {pacientes[0]} - Nome: {pacientes[1]}, Idade: {pacientes[2]}, Telefone: {pacientes[3]}")
    conn.commit()



print("=== SISTEMA CLÍNICA VIDA+ ===")
while True:
  acao = input('1 - Cadastrar Paciente\n2 - Ver estatísticas\n3 - Buscar Paciente\n4 - Listar todos os pacientes\n5 - Sair\nEscolha uma opção: ')
  if acao == '1':
    cadastrar_paciente(None, None, None)
  elif acao == '2':
    estatisticas()
  elif acao == '3':
    buscar_paciente()
  elif acao == '4':
    listar_pacientes()
  elif acao == '5':
    print("Encerrando o sistema.\nAté mais !")
    break
  else:
    print("Opção inválida. Por favor, tente novamente.")

conn.close()  