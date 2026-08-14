import openpyxl
from urllib.parse import quote
import webbrowser
from time import sleep
import pyautogui

workbook = openpyxl.load_workbook("clientes.xlsx")
pagina_clientes = workbook['Sheet1']
webbrowser.open("https://whatsapp.com/")
sleep(30)

for linha in pagina_clientes.iter_rows(min_row=2):
    nome = linha[0].value
    telefone = linha[1].value
    vencimento = linha[2].value.strptime("%d/%m/%Y")

    menssagem =     f'óla {nome}! Seu boleto vence no dia {vencimento}. Favor pagar no link: https://linkficticio.com' 

    try:
        link_message_whatsapp = f"https://web.whatsapp.com/send?phone={telefone}&text={quote(menssagem)}"
        webbrowser.open(link_message_whatsapp)
        sleep(10)
        seta = pyautogui.locateCenterOnScreen('setinhawhats')
        sleep(5)
        pyautogui.click(seta[0], seta[1])
        sleep(5)
        pyautogui.hotkey('ctrl','w')
        sleep(5)
    except:
        print(f'Não foi possivel enviar mensagem para {nome}')
        with open('erro.csv', 'a', newline='', encoding='utf-8') as arquivo:
            arquivo.write(f'{nome}, {telefone}')
    

