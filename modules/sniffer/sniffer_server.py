#!/usr/bin/env python3
# sniffer_server.py - Servidor que recibe paquetes

import socket
import threading
import json
import os
from datetime import datetime

class SnifferServer:
    def __init__(self, host='0.0.0.0', puerto=5555):
        self.host = host
        self.puerto = puerto
        self.running = True
        self.callback = None
        self.server = None
        os.makedirs("logs/sniffer", exist_ok=True)

    def set_callback(self, callback):
        self.callback = callback

    def manejar_cliente(self, conn, addr):
        print(f"[+] Cliente conectado: {addr}")
        
        try:
            while self.running:
                data = conn.recv(65536)
                if not data:
                    break
                
                try:
                    datos = json.loads(data.decode('utf-8'))
                    
                    if datos.get('tipo') == 'sniffer':
                        hostname = datos.get('hostname', 'desconocido')
                        paquetes = datos.get('paquetes', [])
                        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        
                        for p in paquetes:
                            info = p.get('data', p.get('src', ''))
                            payload = p.get('payload', '')
                            
                            linea = f"[{timestamp}] {hostname}: {info}"
                            if payload:
                                linea += f"\n           └─ PAYLOAD: {payload}"
                            
                            # Guardar en archivo
                            with open("logs/sniffer/paquetes_capturados.txt", "a", encoding='utf-8') as f:
                                f.write(linea + "\n")
                            
                            # Mostrar en terminal
                            print(linea)
                            
                            # Enviar a la UI
                            if self.callback:
                                self.callback(hostname, info, timestamp, payload)
                                
                except json.JSONDecodeError:
                    if data == b'ping':
                        conn.send(b'pong')
                    continue
                    
        except Exception as e:
            print(f"[!] Error: {e}")
        finally:
            conn.close()
            print(f"[-] Cliente desconectado: {addr}")

    def start(self):
        try:
            self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server.bind((self.host, self.puerto))
            self.server.listen(5)
            print(f"[*] Servidor Sniffer escuchando en {self.host}:{self.puerto}")
            
            while self.running:
                try:
                    self.server.settimeout(1)
                    conn, addr = self.server.accept()
                    threading.Thread(target=self.manejar_cliente, args=(conn, addr), daemon=True).start()
                except socket.timeout:
                    continue
        except Exception as e:
            print(f"[!] Error: {e}")
        finally:
            if self.server:
                self.server.close()

    def stop(self):
        self.running = False
        if self.server:
            self.server.close()