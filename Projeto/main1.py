#Teste do módulo classificador
from classificador import classificar_email

email = {
    "remetente": "HSLS@gruposanta.com.br",
    "assunto": "Seu exame ficou pronto!",
    "conteudo": "O seu exame feito no laboratório no último dia 03/05/2026 está disponível no aplicativo."

}

categoria = classificar_email(email)

print(categoria)