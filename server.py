#!/usr/bin/env python3
"""
Servidor HTTP simples para servir o site pessoal
Execute: python server.py
"""

import http.server
import socketserver
import webbrowser
import os
import sys

# Configurações
PORT = 8000
HOST = 'localhost'

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Adiciona headers para evitar problemas de CORS
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

def main():
    # Verifica se os arquivos necessários existem
    required_files = ['index.html', 'styles.css', 'script.js']
    missing_files = [f for f in required_files if not os.path.exists(f)]
    
    if missing_files:
        print(f"❌ Arquivos não encontrados: {', '.join(missing_files)}")
        print("Certifique-se de que todos os arquivos estão na mesma pasta que este script.")
        sys.exit(1)
    
    # Tenta encontrar uma porta disponível
    for port in range(PORT, PORT + 10):
        try:
            with socketserver.TCPServer((HOST, port), CustomHTTPRequestHandler) as httpd:
                print(f"🚀 Servidor iniciado em http://{HOST}:{port}")
                print(f"📁 Servindo arquivos da pasta: {os.getcwd()}")
                print("🌐 Abrindo navegador...")
                print("⏹️  Pressione Ctrl+C para parar o servidor")
                
                # Abre o navegador automaticamente
                webbrowser.open(f'http://{HOST}:{port}')
                
                # Inicia o servidor
                httpd.serve_forever()
                
        except OSError as e:
            if "Address already in use" in str(e):
                print(f"⚠️  Porta {port} já está em uso, tentando {port + 1}...")
                continue
            else:
                print(f"❌ Erro ao iniciar servidor: {e}")
                sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n👋 Servidor parado. Até logo!")
        sys.exit(0)
