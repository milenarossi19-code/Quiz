import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)


TOKEN = os.getenv("BOT_TOKEN")


quiz = [

{
"materia":"biologia",
"domanda":"Qual è la funzione principale dei mitocondri?",
"risposte":[
"Produzione di energia ATP",
"Sintesi delle proteine",
"Controllo del DNA",
"Digestione cellulare"
],
"corretta":0
},

{
"materia":"biologia",
"domanda":"Quale molecola contiene l'informazione genetica?",
"risposte":[
"RNA messaggero",
"DNA",
"ATP",
"Glucosio"
],
"corretta":1
},

{
"materia":"chimica",
"domanda":"Qual è il simbolo chimico dell'ossigeno?",
"risposte":[
"O",
"H",
"C",
"N"
],
"corretta":0
},

{
"materia":"chimica",
"domanda":"Il pH 7 indica una soluzione:",
"risposte":[
"Acida",
"Basica",
"Neutra",
"Radioattiva"
],
"corretta":2
},

{
"materia":"logica",
"domanda":"Se tutti i medici sono laureati e Luca è medico, cosa possiamo dire?",
"risposte":[
"Luca non è laureato",
"Luca è laureato",
"Luca è studente",
"Non si può sapere"
],
"corretta":1
}

]


utenti={}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
    """
🩺 Benvenuta/o su SanQuiz Professioni Sanitarie!

Comandi:

/quiz - quiz casuale
/biologia - domande biologia
/chimica - domande chimica
/logica - domande logica
/punteggio - il tuo risultato

Buono studio! 📚
"""
)


def crea_quiz(lista):

    import random
    return random.choice(lista)



async def manda_domanda(update, context, materia=None):

    user=update.message.from_user.id

    if materia:
        lista=[q for q in quiz if q["materia"]==materia]
    else:
        lista=quiz


    domanda=crea_quiz(lista)

    context.user_data["domanda"]=domanda


    testo=f"""
🧠 {domanda['materia'].upper()}

{domanda['domanda']}

"""

    for i,r in enumerate(domanda["risposte"]):
        testo+=f"{i+1}) {r}\n"


    testo+="\nRispondi con 1,2,3 o 4"


    await update.message.reply_text(testo)



async def quiz_random(update,context):
    await manda_domanda(update,context)



async def biologia(update,context):
    await manda_domanda(update,context,"biologia")


async def chimica(update,context):
    await manda_domanda(update,context,"chimica")


async def logica(update,context):
    await manda_domanda(update,context,"logica")



async def risposta(update,context):

    try:
        scelta=int(update.message.text)-1

        domanda=context.user_data.get("domanda")

        if not domanda:
            return


        if scelta==domanda["corretta"]:

            punti=context.user_data.get("punti",0)+1
            context.user_data["punti"]=punti

            await update.message.reply_text(
            f"✅ Corretta!\nPunti: {punti}"
            )

        else:

            corretta=domanda["risposte"][domanda["corretta"]]

            await update.message.reply_text(
            f"❌ Sbagliata.\nLa risposta era: {corretta}"
            )


    except:
        pass



async def punteggio(update,context):

    punti=context.user_data.get("punti",0)

    await update.message.reply_text(
    f"📊 Il tuo punteggio attuale è: {punti}"
    )



def main():

    app=Application.builder().token(TOKEN).build()


    app.add_handler(CommandHandler("start",start))
    app.add_handler(CommandHandler("quiz",quiz_random))
    app.add_handler(CommandHandler("biologia",biologia))
    app.add_handler(CommandHandler("chimica",chimica))
    app.add_handler(CommandHandler("logica",logica))
    app.add_handler(CommandHandler("punteggio",punteggio))


    app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, risposta)
    )


    app.run_polling()



if __name__=="__main__":
    main()
