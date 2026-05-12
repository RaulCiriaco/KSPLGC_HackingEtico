import nmap
import socket
import threading
import subprocess
import sys

class PortScanner:
    """PUNTO 1: Escaneo de puertos lógicos remotos"""
    
    def __init__(self):
        self.resultado = []
        self.progreso = 0
        self.escaneando = False
    
    def escanear(self, ip_victima, puertos="1-1024", callback=None):
        """
        Escanea puertos de una IP remota
        """
        self.escaneando = True
        self.resultado = []
        self.progreso = 0
        
        try:
            # Validar IP
            socket.inet_aton(ip_victima)
            
            # Usar python-nmap sin argumentos que requieran root
            # -sT es escaneo TCP connect (no requiere root)
            # -Pn asume host activo
            nm = nmap.PortScanner()
            
            def escanear_thread():
                try:
                    # Usar -sT en lugar de -sS (no requiere root)
                    nm.scan(ip_victima, puertos, arguments='-sT -Pn -T4')
                    
                    if ip_victima in nm.all_hosts():
                        for proto in nm[ip_victima].all_protocols():
                            ports = nm[ip_victima][proto].keys()
                            for port in ports:
                                if nm[ip_victima][proto][port]['state'] == 'open':
                                    self.resultado.append({
                                        'puerto': port,
                                        'protocolo': proto,
                                        'servicio': nm[ip_victima][proto][port]['name'],
                                        'estado': 'ABIERTO'
                                    })
                                self.progreso += 1
                                if callback:
                                    callback(self.progreso, len(ports))
                    
                    self.escaneando = False
                    if callback:
                        callback(100, 100)
                        
                except Exception as e:
                    # Si falla, intentar con socket directo (más lento pero no requiere nmap)
                    self.escanear_con_socket(ip_victima, puertos, callback)
            
            thread = threading.Thread(target=escanear_thread)
            thread.start()
            return True
            
        except socket.error:
            self.resultado = [{'error': f'IP inválida: {ip_victima}'}]
            self.escaneando = False
            return False
    
    def escanear_con_socket(self, ip_victima, puertos, callback=None):
        """
        Escaneo alternativo usando socket (no requiere nmap ni root)
        """
        self.resultado = []
        
        # Parsear rango de puertos
        if '-' in puertos:
            inicio, fin = map(int, puertos.split('-'))
            lista_puertos = range(inicio, fin + 1)
        elif ',' in puertos:
            lista_puertos = [int(p) for p in puertos.split(',')]
        else:
            lista_puertos = [int(puertos)]
        
        total = len(lista_puertos)
        
        for i, puerto in enumerate(lista_puertos):
            if not self.escaneando:
                break
            
            try:
                # Intentar conexión TCP
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(0.5)  # Timeout rápido
                resultado = sock.connect_ex((ip_victima, puerto))
                sock.close()
                
                if resultado == 0:
                    # Puerto abierto
                    try:
                        servicio = socket.getservbyport(puerto)
                    except:
                        servicio = "desconocido"
                    
                    self.resultado.append({
                        'puerto': puerto,
                        'protocolo': 'tcp',
                        'servicio': servicio,
                        'estado': 'ABIERTO'
                    })
                
                self.progreso = int((i + 1) / total * 100)
                if callback:
                    callback(self.progreso, total)
                    
            except:
                pass
        
        self.escaneando = False
        if callback:
            callback(100, total)
    
    def obtener_resultados(self):
        return self.resultado
    
    def esta_escaneando(self):
        return self.escaneando