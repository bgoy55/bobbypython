message = "tPavnahegAsjsCacMasdkvinwAvenanolNsavehne"

def find_secret_word(message):
    hidden_word = ""
    for letter in message:
        #if letter == letter.upper():
        if letter != letter.lower():
            hidden_word = hidden_word + letter
    return hidden_word

print(find_secret_word(message))