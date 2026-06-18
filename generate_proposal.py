import sys
import subprocess
import os

# Auto-install fpdf2 if not installed
try:
    from fpdf import FPDF
except ImportError:
    print("fpdf2 não encontrado. Instalando via pip...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "fpdf2"])
    from fpdf import FPDF

class ProposalPDF(FPDF):
    def header(self):
        # Header background banner
        self.set_fill_color(7, 77, 50) # Primary color: Emerald Green (#074D32)
        self.rect(0, 0, 210, 40, 'F')
        
        # Header gold line
        self.set_fill_color(212, 175, 55) # Accent color: Gold (#D4AF37)
        self.rect(0, 40, 210, 3, 'F')
        
        # Header text
        self.set_text_color(255, 255, 255)
        self.set_font('helvetica', 'B', 16)
        self.set_xy(15, 12)
        self.cell(0, 8, "PROPOSTA COMERCIAL", ln=True)
        self.set_font('helvetica', '', 11)
        self.set_text_color(225, 237, 230)
        self.cell(0, 6, "Desenvolvimento Web, Hospedagem e Publicação", ln=True)
        
        # Clinic Logo reference (Top-right)
        self.set_text_color(212, 175, 55)
        self.set_font('helvetica', 'B', 15)
        self.set_xy(140, 12)
        self.cell(55, 8, "FISIOCENTER", align='R', ln=True)
        self.set_font('helvetica', '', 9)
        self.set_text_color(255, 255, 255)
        self.set_x(140)
        self.cell(55, 6, "Conselheiro Pena - MG", align='R')
        
        # Spacer
        self.ln(25)
        
    def footer(self):
        # Footer position
        self.set_y(-20)
        
        # Footer gold line
        self.set_fill_color(212, 175, 55)
        self.rect(0, 277, 210, 1, 'F')
        
        self.set_text_color(120, 130, 125)
        self.set_font('helvetica', 'I', 8)
        
        # Left footer content
        self.set_x(15)
        self.cell(100, 10, "Clínica Fisiocenter CP | Fisioterapia, Hidroterapia e Pilates", align='L')
        
        # Right footer content: Page number
        self.set_x(140)
        self.cell(55, 10, f"Página {self.page_no()}/{{nb}}", align='R')

    def add_section_header(self, title):
        self.ln(6)
        self.set_font('helvetica', 'B', 12)
        self.set_text_color(7, 77, 50)
        self.cell(0, 8, title, ln=True)
        
        # Underline
        self.set_fill_color(212, 175, 55)
        self.rect(15, self.get_y() - 1, 180, 0.5, 'F')
        self.ln(4)

    def write_body_text(self, text, bold_prefix="", indent=0):
        self.set_x(15 + indent)
        self.set_text_color(50, 60, 55)
        
        if bold_prefix:
            self.set_font('helvetica', 'B', 10)
            self.cell(self.get_string_width(bold_prefix) + 1, 6, bold_prefix)
            
        self.set_font('helvetica', '', 10)
        self.multi_cell(0, 6, text)
        
    def add_bullet(self, title, description):
        self.set_x(20)
        self.set_font('helvetica', 'B', 10)
        self.set_text_color(7, 77, 50)
        # Custom gold bullet symbol
        self.cell(4, 6, chr(149), ln=False)
        self.cell(self.get_string_width(title) + 1, 6, title + ": ")
        self.set_font('helvetica', '', 10)
        self.set_text_color(50, 60, 55)
        self.multi_cell(0, 6, description)
        self.ln(1)

def generate_pdf():
    pdf = ProposalPDF()
    pdf.alias_nb_pages()
    pdf.add_page()
    pdf.set_margins(15, 45, 15)
    pdf.set_auto_page_break(auto=True, margin=25)
    
    # ------------------ CAPA / INFORMAÇÕES BÁSICAS ------------------
    pdf.ln(5)
    pdf.set_font('helvetica', 'B', 14)
    pdf.set_text_color(7, 77, 50)
    pdf.cell(0, 8, "PROPOSTA DE DESENVOLVIMENTO E PUBLICAÇÃO WEB", align='C', ln=True)
    pdf.ln(2)
    
    # Client and Info Card
    pdf.set_fill_color(242, 247, 244)
    pdf.set_draw_color(209, 226, 217)
    pdf.rect(15, pdf.get_y(), 180, 36, 'DF')
    
    pdf.set_y(pdf.get_y() + 3)
    pdf.set_x(20)
    pdf.set_font('helvetica', 'B', 10)
    pdf.set_text_color(7, 77, 50)
    pdf.cell(30, 6, "Cliente:")
    pdf.set_font('helvetica', '', 10)
    pdf.set_text_color(50, 60, 55)
    pdf.cell(0, 6, "Clínica Fisiocenter CP (Fisiocenter Raggi Ltda.)", ln=True)
    
    pdf.set_x(20)
    pdf.set_font('helvetica', 'B', 10)
    pdf.set_text_color(7, 77, 50)
    pdf.cell(30, 6, "Endereço:")
    pdf.set_font('helvetica', '', 10)
    pdf.set_text_color(50, 60, 55)
    pdf.cell(0, 6, "Avenida José Maurício de Vasconcelos, 1614, Centro - Conselheiro Pena - MG", ln=True)
    
    pdf.set_x(20)
    pdf.set_font('helvetica', 'B', 10)
    pdf.set_text_color(7, 77, 50)
    pdf.cell(30, 6, "Data de Emissão:")
    pdf.set_font('helvetica', '', 10)
    pdf.set_text_color(50, 60, 55)
    pdf.cell(0, 6, "18 de Junho de 2026", ln=True)
    
    pdf.set_x(20)
    pdf.set_font('helvetica', 'B', 10)
    pdf.set_text_color(7, 77, 50)
    pdf.cell(30, 6, "Validade:")
    pdf.set_font('helvetica', '', 10)
    pdf.set_text_color(50, 60, 55)
    pdf.cell(0, 6, "15 dias a partir da data de emissão", ln=True)
    
    pdf.ln(10)
    
    # ------------------ SEÇÃO 1: INTRODUÇÃO ------------------
    pdf.add_section_header("1. Objetivos do Projeto")
    pdf.write_body_text(
        "Esta proposta comercial visa a formalização do desenvolvimento do website institucional responsivo para a "
        "Clínica Fisiocenter de Conselheiro Pena - MG, contemplando além do desenvolvimento técnico e visual, "
        "as etapas de registro de domínio personalizado, configuração de hospedagem em nuvem de alta velocidade, "
        "e publicação do site nos mecanismos de buscas como o Google."
    )
    pdf.ln(3)
    
    # ------------------ SEÇÃO 2: ESCOPO ------------------
    pdf.add_section_header("2. Escopo do Desenvolvimento do Website")
    pdf.write_body_text("O site desenvolvido consiste em uma Página Única Premium (Single-Page) com as seguintes características:")
    pdf.ln(2)
    
    pdf.add_bullet("Design Premium Personalizado", "Criação de identidade visual elegante baseada nas cores oficiais da clínica (verde e dourado) com fontes modernas e layouts balanceados.")
    pdf.add_bullet("Responsividade Completa", "Otimização do site para computadores, tablets e smartphones (Mobile-First).")
    pdf.add_bullet("Gerador de WhatsApp", "Formulário inteligente onde o paciente insere os dados para consulta e abre diretamente o chat comercial com a mensagem já pré-preenchida.")
    pdf.add_bullet("Integração com Google Maps", "Mapa interativo real para rotas rápidos e diretos até a clínica.")
    pdf.add_bullet("Carrossel e Acordeão", "Carrossel de depoimentos automatizado e FAQ dinâmico em acordeão para tirar dúvidas frequentes.")
    pdf.add_bullet("SEO Local Otimizado", "Palavras-chave focadas em Conselheiro Pena e região para melhor ranqueamento orgânico no Google.")
    
    # ------------------ SEÇÃO 3: HOSPEDAGEM E PUBLICAÇÃO ------------------
    pdf.add_section_header("3. Publicação e Hospedagem Cloud")
    pdf.write_body_text("Para que o site fique disponível na internet de forma segura e rápida, estão inclusos os seguintes serviços:")
    pdf.ln(2)
    
    pdf.add_bullet("Registro de Domínio", "Registro do endereço oficial do site na internet (ex: clinicafisiocentercp.com.br).")
    pdf.add_bullet("Hospedagem Cloud Ultra-Rápida", "Servidor em nuvem moderno que garante carregamento veloz, estabilidade superior a 99.9% e capacidade para múltiplos acessos simultâneos.")
    pdf.add_bullet("Certificado de Segurança SSL", "Instalação do certificado de segurança (cadeado verde HTTPS), obrigatório para a segurança dos dados e indexação de SEO.")
    pdf.add_bullet("Indexação no Google", "Configuração no Google Search Console e criação de Sitemap para indexação ágil nas pesquisas.")

    pdf.add_page() # Break page for financials and timeline
    
    # ------------------ SEÇÃO 4: INVESTIMENTOS ------------------
    pdf.add_section_header("4. Detalhamento dos Investimentos")
    pdf.write_body_text("Abaixo estão detalhados os valores referentes ao desenvolvimento do projeto e os custos recorrentes de manutenção:")
    pdf.ln(4)
    
    # Table headers
    pdf.set_fill_color(7, 77, 50)
    pdf.set_text_color(255, 255, 255)
    pdf.set_draw_color(209, 226, 217)
    pdf.set_font('helvetica', 'B', 9)
    
    pdf.cell(100, 8, " Item / Serviço", border=1, fill=True)
    pdf.cell(40, 8, " Frequência", border=1, fill=True, align='C')
    pdf.cell(40, 8, " Valor", border=1, fill=True, align='R')
    pdf.ln(8)
    
    # Table Row 1
    pdf.set_fill_color(255, 255, 255)
    pdf.set_text_color(50, 60, 55)
    pdf.set_font('helvetica', '', 9)
    pdf.cell(100, 8, " Desenvolvimento do Site Premium (Design + Código + Textos)", border=1)
    pdf.cell(40, 8, "Único", border=1, align='C')
    pdf.cell(40, 8, "R$ 500,00 ", border=1, align='R')
    pdf.ln(8)
    
    # Table Row 2
    pdf.set_fill_color(242, 247, 244)
    pdf.cell(100, 8, " Configuração de Servidor e Publicação (DNS, Search Console)", border=1, fill=True)
    pdf.cell(40, 8, "Único", border=1, fill=True, align='C')
    pdf.cell(40, 8, "R$ 150,00 ", border=1, fill=True, align='R')
    pdf.ln(8)
    
    # Table Row 3
    pdf.set_fill_color(255, 255, 255)
    pdf.cell(100, 8, " Hospedagem Cloud de Alto Desempenho + SSL de Segurança", border=1)
    pdf.cell(40, 8, "Anual", border=1, align='C')
    pdf.cell(40, 8, "R$ 350,00 ", border=1, align='R')
    pdf.ln(8)
    
    # Table Row 4
    pdf.set_fill_color(242, 247, 244)
    pdf.cell(100, 8, " Registro de Domínio Nacional (.com.br)", border=1, fill=True)
    pdf.cell(40, 8, "Anual", border=1, fill=True, align='C')
    pdf.cell(40, 8, "R$ 40,00 ", border=1, fill=True, align='R')
    pdf.ln(8)
    
    # Table Total Row
    pdf.set_fill_color(225, 237, 230) # Light green color
    pdf.set_font('helvetica', 'B', 9)
    pdf.set_text_color(7, 77, 50)
    pdf.cell(140, 10, " INVESTIMENTO TOTAL INICIAL (Desenvolvimento + 1º Ano Hospedagem/Domínio)", border=1, fill=True)
    pdf.cell(40, 10, "R$ 1.040,00 ", border=1, align='R', fill=True)
    pdf.ln(14)
    
    # Payment conditions box
    pdf.set_fill_color(242, 247, 244)
    pdf.set_draw_color(7, 77, 50)
    pdf.rect(15, pdf.get_y(), 180, 22, 'DF')
    pdf.set_y(pdf.get_y() + 2)
    pdf.set_x(20)
    pdf.set_font('helvetica', 'B', 10)
    pdf.set_text_color(7, 77, 50)
    pdf.cell(0, 5, "Condições de Pagamento:", ln=True)
    pdf.set_font('helvetica', '', 9.5)
    pdf.set_text_color(50, 60, 55)
    pdf.set_x(20)
    pdf.cell(0, 5, "- Sinal de 50% (R$ 520,00) para início do projeto via Pix.", ln=True)
    pdf.set_x(20)
    pdf.cell(0, 5, "- Restante de 50% (R$ 520,00) na entrega e publicação final.", ln=True)
    pdf.ln(12)
    
    # ------------------ SEÇÃO 5: CRONOGRAMA ------------------
    pdf.add_section_header("5. Cronograma de Entrega")
    pdf.write_body_text("O projeto será executado em um prazo total de 10 dias úteis, dividido nas seguintes etapas:")
    pdf.ln(2)
    
    pdf.add_bullet("Etapa 1 (Dia 1 ao 3)", "Definição de textos, aprovação de imagens de apoio e configuração do servidor.")
    pdf.add_bullet("Etapa 2 (Dia 4 ao 7)", "Desenvolvimento do código-fonte (HTML, CSS, JS), otimizações de layout e responsividade.")
    pdf.add_bullet("Etapa 3 (Dia 8 ao 9)", "Ajustes de integração do WhatsApp, testes de links de rotas e revisão geral com o cliente.")
    pdf.add_bullet("Etapa 4 (Dia 10)", "Apontamento definitivo do domínio, ativação do SSL e publicação do site no Google.")
    
    # ------------------ SEÇÃO 6: MATERIAIS NECESSÁRIOS ------------------
    pdf.add_section_header("6. Materiais a serem fornecidos pelo Cliente")
    pdf.write_body_text("Para o início e conclusão das atividades, o cliente deverá disponibilizar:")
    pdf.ln(2)
    
    pdf.add_bullet("Identidade Visual", "Logotipo oficial da clínica em alta resolução ou vetor (PDF, PNG com fundo transparente).")
    pdf.add_bullet("Imagens Reais", "Fotos da fachada, piscina de hidroterapia e salas de atendimento para personalização das seções.")
    pdf.add_bullet("Informações de Contato", "Número oficial do WhatsApp Business e links das redes sociais que deseja integrar.")
    pdf.add_bullet("Dados Cadastrais", "CNPJ ou CPF da clínica para elaboração dos recibos de prestação de serviços.")
    pdf.add_bullet("Acessos de Domínio", "Cooperação ou dados de acesso temporários ao Registro.br para publicação final do site.")
    
    # ------------------ ASSINATURA ------------------
    pdf.ln(15)
    pdf.set_y(-60)
    
    # Divider for signature
    pdf.set_fill_color(209, 226, 217)
    pdf.rect(15, pdf.get_y(), 80, 0.3, 'F')
    pdf.rect(115, pdf.get_y(), 80, 0.3, 'F')
    
    pdf.ln(3)
    pdf.set_font('helvetica', '', 9)
    pdf.set_text_color(50, 60, 55)
    
    # Representative info
    pdf.set_x(15)
    pdf.cell(80, 4, "Clínica Fisiocenter", align='C')
    pdf.set_x(115)
    pdf.cell(80, 4, "Augusto Coelho Fagundes", align='C')
    
    pdf.ln(4)
    pdf.set_x(15)
    pdf.cell(80, 4, "De acordo com a proposta", align='C')
    pdf.set_x(115)
    pdf.cell(80, 4, "CPF 118.251.136-88", align='C')
    
    # Save PDF
    output_filename = "C:/Users/augus/.gemini/antigravity/scratch/clinica-fisiocenter/Proposta_Comercial_Fisiocenter.pdf"
    pdf.output(output_filename)
    print(f"PDF gerado com sucesso em: {output_filename}")

if __name__ == "__main__":
    generate_pdf()
