import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import os
from dotenv import load_dotenv
from openpyxl import load_workbook

def ler_planilha():

    caminho_da_planilha = input("Informe o caminho da planilha com os emails: ")
    planilha_de_emails = load_workbook(caminho_da_planilha)
    lista_emails = planilha_de_emails['lista_email']

    for linha in lista_emails.iter_rows(min_row=2,values_only=True):
        destinatario = linha[0]
        assunto = linha[1]
        corpo_do_email = linha[2]

        enviar_email(destinatario, assunto, corpo_do_email)

def enviar_email(destinatario, assunto, corpo_do_email):

    load_dotenv()
    remetente = os.getenv("REMETENTE")
    senha = os.getenv("SENHA_DO_APP")

    mensagem = MIMEMultipart()
    mensagem["From"] = remetente
    mensagem["To"] = destinatario
    mensagem["Subject"] = assunto
    mensagem.attach(MIMEText(corpo_do_email, "plain"))

    servidor = smtplib.SMTP("smtp.gmail.com", 587)
    servidor.starttls()
    servidor.login(remetente, senha)
    servidor.sendmail(remetente, destinatario, mensagem.as_string())
    servidor.quit()
    print("Email enviando com sucesso!")

ler_planilha()