import tkinter as tk
from tkinter import messagebox, filedialog
import qrcode
from PIL import ImageTk

class GeradorQRCode:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Gerador de QR Code Profissional")
        self.janela.geometry("400x550")
        self.janela.configure(bg="#f0f0f0")

        # Variáveis
        self.imagem_qr = None

        # Construir a Interface
        self.criar_interface()

    def criar_interface(self):
        """Cria os elementos visuais da janela"""
        
        # Título
        lbl_titulo = tk.Label(self.janela, text="Gerador de QR Code", font=("Arial", 16, "bold"), bg="#f0f0f0")
        lbl_titulo.pack(pady=20)

        # Campo de Entrada
        lbl_instrucao = tk.Label(self.janela, text="Digite o link ou texto abaixo:", bg="#f0f0f0")
        lbl_instrucao.pack(pady=5)
        
        self.entrada_texto = tk.Entry(self.janela, font=("Arial", 12), width=35)
        self.entrada_texto.pack(pady=10)

        # Botão Gerar
        btn_gerar = tk.Button(self.janela, text="Gerar QR Code", command=self.gerar_qr, 
                              bg="#2ecc71", fg="white", font=("Arial", 10, "bold"), width=20)
        btn_gerar.pack(pady=10)

        # Área de Visualização do QR Code
        self.painel_imagem = tk.Label(self.janela, bg="white", width=250, height=250)
        self.painel_imagem.pack(pady=20)

        # Botão Salvar
        self.btn_salvar = tk.Button(self.janela, text="Salvar Imagem", command=self.salvar_qr, 
                                   bg="#3498db", fg="white", font=("Arial", 10, "bold"), width=20)
        self.btn_salvar.pack(pady=10)
        self.btn_salvar.config(state=tk.DISABLED) # Desativado até que um QR seja gerado

    def gerar_qr(self):
        """Lógica para criar o QR Code baseado no texto inserido"""
        conteudo = self.entrada_texto.get()

        if not conteudo:
            messagebox.showwarning("Aviso", "Por favor, digite algo para gerar o QR Code!")
            return

        # Configuração do QR Code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(conteudo)
        qr.make(fit=True)

        # Criar a imagem
        img = qr.make_image(fill_color="black", back_color="white")
        self.imagem_qr = img # Armazena para salvar depois

        # Converter para formato que o Tkinter entende
        img_tk = ImageTk.PhotoImage(img.resize((250, 250)))
        self.painel_imagem.config(image=img_tk)
        self.painel_imagem.image = img_tk
        
        # Ativar botão de salvar
        self.btn_salvar.config(state=tk.NORMAL)

    def salvar_qr(self):
        """Abre caixa de diálogo para salvar o arquivo"""
        if self.imagem_qr:
            caminho_arquivo = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG files", "*.png"), ("All files", "*.*")],
                title="Salvar QR Code como..."
            )
            if caminho_arquivo:
                self.imagem_qr.save(caminho_arquivo)
                messagebox.showinfo("Sucesso", f"QR Code salvo em:\n{caminho_arquivo}")

# Iniciar o Aplicativo
if __name__ == "__main__":
    raiz = tk.Tk()
    app = GeradorQRCode(raiz)
    raiz.mainloop()