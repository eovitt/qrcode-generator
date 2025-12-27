import pyqrcode

def gerar_qrcode():
    link = input("Digite o link para gerar o QR Code: ").strip()
    if not link: 
        print("Nenhum link informado. Encerrando.")
        return 

    nome_arquivo = input("Digite o nome do arquivo: ").strip() or "qr"

    qrcode = pyqrcode.create(link)
    qrcode.png(f"{nome_arquivo}.png", scale=8)

    print(f"QR Code gerado com sucesso: {nome_arquivo}.png")

if __name__== "__main__":
    gerar_qrcode()