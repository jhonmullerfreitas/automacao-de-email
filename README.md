# Automação de Envio de Emails

Essa é uma aplicação desenvolvida em Python onde você pode enviar mensagem de email para vários contatos que estão em uma planilha que contém as colunas Email, Assunto e Mensagem.

## Bibliotecas Utilizadas
Openpyxl - biblioteca usada para trabalhar com planilhas excel. </br>
Python-dotenv - biblioteca usada para carregar variáveis de ambiente.

## Instruções de clonagem, instalação e utilização do projeto:

### Requisitos:
- É necessário ter o Python 3.15.2 ou versões posteriores (pode funcionar também com versões antigas)
- Ter instalado as bibliotecas citadas acima de forma global ou em ambiente virtual "venv".
- Ter o Git instalado em sua máquina para clonar o projeto, ou apenas baixar da maneira tradicional.

### Clonagem:
- Execute o comando em seu terminal: `$ git clone https://github.com/jhonmullerfreitas/automacao-de-email.git`
- Entre na pasta do projeto: `$ cd automacao-de-email`

### Instalação das libs:
- Crie um ambiente virtual na raiz do projeto: `$ python -m venv venv`
- Acesse o ambiente virtual com o comando: `$ venv\Scripts\activate`
- *Obs: se você não quiser utilizar o ambiente virtual e instalar as libs de forma global, basta seguir os passos a partir daqui.*
- Instale as libs com o comando: `$ pip install -r requirements.txt`

### Variáveis .env
- Crie na raíz do projeto um arquivo chamado: .env (*obs: coloque o ponto na frente do env*)
- Copie o conteúdo do arquivo .env.example e cole dentro do .env
- Na variável REMETENTE, informe o email que será utilizado para o envio (tem que ser um gmail)
- Na variável SENHA_DO_APP, não será a senha do seu email, mas sim uma senha exclusiva para app gerada na configuração do gmail, acesse esse link para saber como gerar a senha: https://support.google.com/accounts/answer/185833?hl=pt-BR
- Gere a senha do app e cole na variável SENHA_DO_APP

### Executando o projeto:
- Na pasta raiz do projeto, execute o comando `$ python main.py`
- No terminal ele vai pedir para que você informe o caminho da planilha que contém as listas de email com os conteúdos, você deve informar o caminho da planilha.
- *Obs: se você copiar o caminho e colar no terminal, é possível que ele cole o caminho dentro de aspas duplas, remova as aspas duplas.*
- Ao apertar enter, ele começará a executar o envio para cada email de dentro da planilha e mostrará a mensagem "Email enviado com sucesso!" para cada email enviado.

### Informações importantes sobre a planilha em excel:
- A planilha deve ter apenas três colunas preenchidas: Email, Assunto, Mensagem
- A planilha começará a ser lida pelo programa a partir da segunda linha (então o que estiver na primeira linha será ignorado)
- O nome da guia da planilha deverá ser exatamente "lista_email", ou o programa não conseguirá identificar a guia.

| Email | Assunto | Mensagem |
| :--- | :---: | ---: |
| primeiro@gmail.com | Primeiro Envio | Olá esse é o primeiro envio |
| segundo@gmail.com | Segundo Envio | Olá esse é o segundo envio |
