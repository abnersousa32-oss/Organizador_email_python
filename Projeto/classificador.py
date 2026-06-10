
#Palavras chaves para categorizar

palavras_importantes = [
    "udf",
    "ead",
    "pedido",
    "fatura",
    "conta",
    "currículo",
    "selecionado",
    "diploma",
    "certificado",
    "banco"
]

palavras_descartar = [
    "código",
    "benefício",
    "cupom",
    "aniversário",
    "loja",
    "viagem",
    "uber",
    "99pop",
    "ifood",
]

palavras_verificar = []


def preparar_texto(email):
#Função para formatar o texto em um texto no formato padrão

    texto = (
        email["remetente"] +
        " " +
        email["assunto"] +
        " " +
        email["conteudo"] +
        " " 
    
).lower()
    
    return texto



def classificar_email(email):

    texto = preparar_texto(email)

    score_importante = 0
    score_verificar = 0
    score_descartar = 0

    #Analisa palavras imprtantes
    for palavra in palavras_importantes:

        if palavra in texto:
            score_importante +=10
    
    #Analisa palavras a descartar
    for palavra in palavras_descartar:

        if palavra in texto:
            score_descartar +=10

    #Analisa palavras a verificar
    for palavra in palavras_verificar:

        if palavra in texto:
            score_verificar +=10

    maior_score = max (
        score_importante,
        score_descartar,
        score_verificar
    )


    if maior_score == 0:
        return "VERIFICAR"
    
    elif maior_score == score_importante:
        return "IMPORTANTE"
    
    elif maior_score == score_descartar:
        return "DESCARTAR"
    
    return "passinho do romano"




