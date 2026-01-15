import requests
import time
import re

class EmailService:
    def __init__(self):
        self.base_url = "https://www.1secmail.com/api/v1/"
        self.active_email = ""
        self.login = ""
        self.domain = ""

    def gerar_email(self):
        """Gera um e-mail temporário aleatório"""
        action = "?action=genRandomMailbox&count=1"
        resp = requests.get(f"{self.base_url}{action}")
        self.active_email = resp.json()[0]
        self.login, self.domain = self.active_email.split("@")
        return self.active_email

    def esperar_codigo(self, tentativas=10):
        """Aguarda chegar um email e tenta extrair números (códigos 2FA)"""
        print(f"📥 Aguardando e-mail em {self.active_email}...")
        
        for _ in range(tentativas):
            # Checa a caixa de entrada
            check_url = f"{self.base_url}?action=getMessages&login={self.login}&domain={self.domain}"
            resp = requests.get(check_url).json()
            
            if len(resp) > 0:
                # Pegar o ID da mensagem mais recente
                msg_id = resp[0]['id']
                
                # Ler o conteúdo da mensagem
                read_url = f"{self.base_url}?action=readMessage&login={self.login}&domain={self.domain}&id={msg_id}"
                msg_data = requests.get(read_url).json()
                text_body = msg_data.get('textBody', '') or msg_data.get('body', '')
                
                print(f"📩 E-mail recebido: {msg_data['subject']}")
                
                # Procura por um código numérico de 4 a 6 dígitos
                match = re.search(r'\b\d{4,6}\b', text_body)
                if match:
                    return match.group(0) # Retorna o código
                else:
                    return "E-mail recebido, mas não achei código."
            
            time.sleep(5) # Espera 5 segundos antes de tentar de novo
            
        return "Nenhum e-mail chegou."