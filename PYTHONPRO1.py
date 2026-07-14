None
meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            "AURA": 'Usado para identificar características de uma pessoa',
            'NPC': 'Pessoa que age de forma automática, igual um robô',
            }
word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print('essa palavra não está no dicionário!')
