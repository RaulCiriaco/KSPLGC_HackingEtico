#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
HERRAMIENTA DE HACKING ÉTICO - INTERFAZ GRÁFICA COMPLETA
Ciberseguridad - Grupo 3801
Integra Keylogger y Sniffer en una sola interfaz
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import threading
import subprocess
import os
import sys
import platform
import smtplib
import re
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders

# Agregar módulos al path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from modules.port_scanner import PortScanner
from modules.password_generator import PasswordGenerator
from modules.keylogger.keylogger_ui import KeyloggerUI
from modules.sniffer.sniffer_ui import SnifferUI


class HackingEticoGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Hacking Ético - Herramienta Profesional")
        self.root.geometry("1300x800")
        self.root.configure(bg='#1e1e1e')
        
        # Variables compartidas
        self.ip_victima = tk.StringVar()
        self.scanner = PortScanner()
        
        # Variables para correo
        self.email_atacante = tk.StringVar()
        self.password_email = tk.StringVar()
        self.email_victima = tk.StringVar()
        
        # Variables para servidores
        self.ip_atacante = tk.StringVar(value=self.obtener_ip_local())
        self.puerto_keylogger = tk.IntVar(value=4444)
        self.puerto_sniffer = tk.IntVar(value=5555)
        
        # Configurar estilo
        self.configurar_estilo()
        
        # Crear interfaz
        self.crear_menu()
        self.crear_notebook()
        
        # Cargar configuración de correo
        self.cargar_config_correo()
    
    def obtener_ip_local(self):
        """Obtiene la IP local de la máquina"""
        try:
            import socket
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except:
            return "127.0.0.1"
    
    def configurar_estilo(self):
        estilo = ttk.Style()
        estilo.theme_use('clam')
        
        estilo.configure('TNotebook', background='#1e1e1e')
        estilo.configure('TNotebook.Tab', background='#2d2d2d', foreground='white', padding=[10, 5])
        estilo.map('TNotebook.Tab', background=[('selected', '#007acc')])
        
        estilo.configure('TLabelframe', background='#1e1e1e', foreground='white')
        estilo.configure('TLabelframe.Label', background='#1e1e1e', foreground='white')
        estilo.configure('TLabel', background='#1e1e1e', foreground='white')
        estilo.configure('TButton', background='#007acc', foreground='white')
        
    def crear_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        archivo_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Archivo", menu=archivo_menu)
        archivo_menu.add_command(label="Salir", command=self.root.quit)
        
        config_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Configuración", menu=config_menu)
        config_menu.add_command(label="Configurar Correo", command=self.abrir_config_correo)
        
        ayuda_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Ayuda", menu=ayuda_menu)
        ayuda_menu.add_command(label="Acerca de", command=self.mostrar_acerca)
        ayuda_menu.add_command(label="Manual", command=self.mostrar_manual)
    
    def abrir_config_correo(self):
        self.notebook.select(self.tab_config)
        messagebox.showinfo("Configuración", "Configure su correo en la pestaña 'Configuración'")
    
    def crear_notebook(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Crear pestañas
        self.tab_escaneo = ttk.Frame(self.notebook)
        self.tab_contrasenas = ttk.Frame(self.notebook)
        self.tab_sniffer = ttk.Frame(self.notebook)
        self.tab_keylogger = ttk.Frame(self.notebook)
        self.tab_logs = ttk.Frame(self.notebook)
        self.tab_config = ttk.Frame(self.notebook)
        
        self.notebook.add(self.tab_escaneo, text="Punto 1: Escaneo de Puertos")
        self.notebook.add(self.tab_contrasenas, text="Punto 2: Generador de Contraseñas")
        self.notebook.add(self.tab_sniffer, text="Punto 3: Sniffer Remoto")
        self.notebook.add(self.tab_keylogger, text="Punto 4: Keylogger Remoto")
        self.notebook.add(self.tab_logs, text="Logs Recibidos")
        self.notebook.add(self.tab_config, text="Configuración")
        
        # Configurar cada pestaña
        self.configurar_tab_escaneo()
        self.configurar_tab_contrasenas()
        
        # Inicializar Sniffer UI
        self.sniffer_ui = SnifferUI(self, self.tab_sniffer, self.ip_atacante, self.puerto_sniffer,
                                     self.email_atacante, self.password_email, self.email_victima)
        self.sniffer_ui.crear_interfaz()
        
        # Inicializar Keylogger UI
        self.keylogger_ui = KeyloggerUI(self, self.tab_keylogger, self.ip_atacante, self.puerto_keylogger,
                                         self.email_atacante, self.password_email, self.email_victima)
        self.keylogger_ui.crear_interfaz()
        
        self.configurar_tab_logs()
        self.configurar_tab_config()
    
    def configurar_tab_escaneo(self):
        frame = ttk.LabelFrame(self.tab_escaneo, text="Configuración de Escaneo", padding=10)
        frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        ttk.Label(frame, text="IP/Dominio de la Víctima:").grid(row=0, column=0, sticky='w', pady=5)
        ttk.Entry(frame, textvariable=self.ip_victima, width=30).grid(row=0, column=1, pady=5)
        
        ttk.Label(frame, text="Tipo de Escaneo:").grid(row=1, column=0, sticky='w', pady=5)
        self.tipo_escaneo = tk.StringVar(value="rapido")
        ttk.Radiobutton(frame, text="Rápido (Puertos comunes)", variable=self.tipo_escaneo, value="rapido").grid(row=1, column=1, sticky='w')
        ttk.Radiobutton(frame, text="Rango específico", variable=self.tipo_escaneo, value="rango").grid(row=2, column=1, sticky='w')
        ttk.Radiobutton(frame, text="Completo (1-65535)", variable=self.tipo_escaneo, value="completo").grid(row=3, column=1, sticky='w')
        
        self.frame_rango = ttk.Frame(frame)
        self.frame_rango.grid(row=4, column=0, columnspan=2, pady=5)
        self.frame_rango.grid_remove()
        
        ttk.Label(self.frame_rango, text="Puerto inicial:").pack(side='left', padx=5)
        self.puerto_inicio = tk.StringVar(value="1")
        ttk.Entry(self.frame_rango, textvariable=self.puerto_inicio, width=8).pack(side='left', padx=5)
        ttk.Label(self.frame_rango, text="Puerto final:").pack(side='left', padx=5)
        self.puerto_fin = tk.StringVar(value="1024")
        ttk.Entry(self.frame_rango, textvariable=self.puerto_fin, width=8).pack(side='left', padx=5)
        
        def on_tipo_cambio(*args):
            if self.tipo_escaneo.get() == "rango":
                self.frame_rango.grid()
            else:
                self.frame_rango.grid_remove()
        
        self.tipo_escaneo.trace('w', on_tipo_cambio)
        
        self.btn_escanear = ttk.Button(frame, text="Iniciar Escaneo", command=self.iniciar_escaneo)
        self.btn_escanear.grid(row=5, column=0, columnspan=2, pady=10)
        
        self.progreso_escaneo = ttk.Progressbar(frame, mode='indeterminate')
        self.progreso_escaneo.grid(row=6, column=0, columnspan=2, sticky='ew', pady=5)
        
        ttk.Label(frame, text="Resultados del Escaneo:").grid(row=7, column=0, sticky='w', pady=5)
        self.txt_resultados = scrolledtext.ScrolledText(frame, height=15, width=80, 
                                                        bg='#2d2d2d', fg='#00ff00', font=('Consolas', 10))
        self.txt_resultados.grid(row=8, column=0, columnspan=2, pady=5, sticky='nsew')
        
        frame.grid_rowconfigure(8, weight=1)
        frame.grid_columnconfigure(1, weight=1)
    
    def iniciar_escaneo(self):
        if not self.ip_victima.get():
            messagebox.showerror("Error", "Ingrese la IP/Dominio de la víctima")
            return
        
        self.btn_escanear.config(state='disabled')
        self.progreso_escaneo.start()
        self.txt_resultados.delete('1.0', tk.END)
        self.txt_resultados.insert('1.0', f"Escaneando {self.ip_victima.get()}...\n\n")
        
        tipo = self.tipo_escaneo.get()
        if tipo == "rapido":
            puertos = "21,22,23,25,53,80,110,135,139,143,443,445,993,995,1433,3306,3389,5432,8080"
        elif tipo == "rango":
            puertos = f"{self.puerto_inicio.get()}-{self.puerto_fin.get()}"
        else:
            puertos = "1-65535"
        
        def finalizar():
            self.progreso_escaneo.stop()
            resultados = self.scanner.obtener_resultados()
            
            self.txt_resultados.delete('1.0', tk.END)
            
            if resultados and len(resultados) > 0:
                if 'error' in resultados[0]:
                    self.txt_resultados.insert('1.0', f"ERROR: {resultados[0]['error']}")
                else:
                    self.txt_resultados.insert('1.0', f"PUERTOS ABIERTOS EN {self.ip_victima.get()}\n")
                    self.txt_resultados.insert('1.0', "="*50 + "\n\n")
                    for r in resultados:
                        self.txt_resultados.insert(tk.END, f"Puerto {r['puerto']}: {r['servicio']} -> {r['estado']}\n")
                    self.txt_resultados.insert(tk.END, f"\nTotal: {len(resultados)} puertos abiertos\n")
            else:
                self.txt_resultados.insert('1.0', "No se encontraron puertos abiertos\n")
            
            self.btn_escanear.config(state='normal')
        
        self.scanner.escanear(self.ip_victima.get(), puertos, None)
        self.root.after(100, lambda: self.verificar_escaneo(finalizar))
    
    def verificar_escaneo(self, finalizar):
        if self.scanner.esta_escaneando():
            self.root.after(500, lambda: self.verificar_escaneo(finalizar))
        else:
            finalizar()
    
    def configurar_tab_contrasenas(self):
        frame = ttk.LabelFrame(self.tab_contrasenas, text="Generador de Contraseñas Seguras", padding=10)
        frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Fila 0: Cantidad
        ttk.Label(frame, text="Cantidad:").grid(row=0, column=0, sticky='w', pady=5)
        self.cantidad_contrasenas = tk.IntVar(value=5)
        ttk.Spinbox(frame, from_=1, to=50, textvariable=self.cantidad_contrasenas, width=10).grid(row=0, column=1, pady=5)
        
        # Fila 1: Longitud
        ttk.Label(frame, text="Longitud (mínimo 8):").grid(row=1, column=0, sticky='w', pady=5)
        self.longitud_contrasena = tk.IntVar(value=12)
        ttk.Spinbox(frame, from_=8, to=32, textvariable=self.longitud_contrasena, width=10).grid(row=1, column=1, pady=5)
        
        # Fila 2: Opciones de inclusión
        ttk.Label(frame, text="Incluir:").grid(row=2, column=0, sticky='w', pady=5)
        self.incluir_mayus = tk.BooleanVar(value=True)
        self.incluir_minus = tk.BooleanVar(value=True)
        self.incluir_numeros = tk.BooleanVar(value=True)
        self.incluir_especiales = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(frame, text="Mayúsculas (A-Z)", variable=self.incluir_mayus).grid(row=3, column=0, columnspan=2, sticky='w')
        ttk.Checkbutton(frame, text="Minúsculas (a-z)", variable=self.incluir_minus).grid(row=4, column=0, columnspan=2, sticky='w')
        ttk.Checkbutton(frame, text="Números (0-9)", variable=self.incluir_numeros).grid(row=5, column=0, columnspan=2, sticky='w')
        ttk.Checkbutton(frame, text="Caracteres especiales (!@#$%)", variable=self.incluir_especiales).grid(row=6, column=0, columnspan=2, sticky='w')
        
        # Frame para botones (Generar y Copiar)
        frame_botones = ttk.Frame(frame)
        frame_botones.grid(row=7, column=0, columnspan=2, pady=10)
        
        self.btn_generar = ttk.Button(frame_botones, text="🎲 Generar Contraseñas", command=self.generar_contrasenas)
        self.btn_generar.pack(side='left', padx=5)
        
        self.btn_copiar = ttk.Button(frame_botones, text="📋 Copiar Seleccionada", command=self.copiar_contrasena_seleccionada)
        self.btn_copiar.pack(side='left', padx=5)
        
        # Área de texto para mostrar contraseñas
        ttk.Label(frame, text="Contraseñas Generadas:").grid(row=8, column=0, sticky='w', pady=5)
        self.txt_contrasenas = scrolledtext.ScrolledText(frame, height=15, width=80, 
                                                         bg='#2d2d2d', fg='#00ff00', font=('Consolas', 10))
        self.txt_contrasenas.grid(row=9, column=0, columnspan=2, pady=5, sticky='nsew')
        
        # Configurar atajos de teclado
        self.txt_contrasenas.bind('<Control-c>', lambda e: self.copiar_contrasena_seleccionada())
        self.txt_contrasenas.bind('<Control-a>', lambda e: self.seleccionar_todas_contrasenas())
        
        frame.grid_rowconfigure(9, weight=1)
        frame.grid_columnconfigure(1, weight=1)
    
    def generar_contrasenas(self):
        try:
            cantidad = self.cantidad_contrasenas.get()
            longitud = self.longitud_contrasena.get()
            
            # Validar que al menos un tipo de caracter esté seleccionado
            if not (self.incluir_mayus.get() or self.incluir_minus.get() or 
                    self.incluir_numeros.get() or self.incluir_especiales.get()):
                messagebox.showerror("Error", "Seleccione al menos un tipo de caracter para incluir")
                return
            
            contrasenas = PasswordGenerator.generar_multiples(
                cantidad, longitud,
                incluir_mayus=self.incluir_mayus.get(),
                incluir_minus=self.incluir_minus.get(),
                incluir_numeros=self.incluir_numeros.get(),
                incluir_especiales=self.incluir_especiales.get()
            )
            
            self.txt_contrasenas.delete('1.0', tk.END)
            for i, pwd in enumerate(contrasenas, 1):
                valida, msg = PasswordGenerator.validar(pwd)
                estado = "✓" if valida else "✗"
                # Formato: número. contraseña  [✓/✗] mensaje
                self.txt_contrasenas.insert(tk.END, f"{i}. {pwd}  [{estado}] {msg}\n")
            
            # Guardar las contraseñas para copiarlas después
            self.ultimas_contrasenas = contrasenas
            
            # Habilitar botón de copiar
            self.btn_copiar.config(state='normal')
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar contraseñas: {str(e)}")
    
    def copiar_contrasena_seleccionada(self):
        """Copia la contraseña seleccionada en el Text widget"""
        try:
            # Verificar si hay texto seleccionado
            if not self.txt_contrasenas.tag_ranges(tk.SEL):
                messagebox.showwarning("Sin selección", 
                                       "Por favor, seleccione una contraseña primero.\n"
                                       "Haga clic y arrastre para seleccionar una línea completa.")
                return
            
            # Obtener el texto seleccionado
            seleccion = self.txt_contrasenas.get(tk.SEL_FIRST, tk.SEL_LAST)
            
            # Extraer solo la contraseña usando expresión regular
            # Formato esperado: "N. CONTRASEÑA  [✓/✗] mensaje"
            patron = r'\d+\.\s+([^\s]+)\s+\[[✓✗]\]'
            match = re.search(patron, seleccion)
            
            if match:
                contrasena = match.group(1)
                # Copiar al portapapeles
                self.root.clipboard_clear()
                self.root.clipboard_append(contrasena)
                messagebox.showinfo("Copiado", f"Contraseña copiada al portapapeles:\n\n{contrasena}")
            else:
                # Si no encuentra el patrón, intentar copiar solo la primera palabra
                palabras = seleccion.strip().split()
                if palabras and len(palabras) >= 2:
                    # Asumir que el segundo elemento es la contraseña (después del número)
                    contrasena = palabras[1]
                    self.root.clipboard_clear()
                    self.root.clipboard_append(contrasena)
                    messagebox.showinfo("Copiado", f"Contraseña copiada al portapapeles:\n\n{contrasena}")
                else:
                    messagebox.showwarning("Error", 
                                          "No se pudo extraer la contraseña del texto seleccionado.\n"
                                          "Seleccione una línea completa con el formato: 'N. contraseña'")
        except tk.TclError:
            messagebox.showwarning("Sin selección", "No hay texto seleccionado. Seleccione una contraseña primero.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al copiar: {str(e)}")
    
    def seleccionar_todas_contrasenas(self):
        """Selecciona todo el texto en el widget de contraseñas"""
        self.txt_contrasenas.tag_add(tk.SEL, '1.0', tk.END)
        self.txt_contrasenas.mark_set(tk.INSERT, '1.0')
        self.txt_contrasenas.see(tk.INSERT)
        return 'break'  # Evita que se propague el evento
    
    def configurar_tab_logs(self):
        frame = ttk.LabelFrame(self.tab_logs, text="Logs Recibidos", padding=10)
        frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(btn_frame, text="Actualizar Logs", command=self.actualizar_logs).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Abrir Carpeta Logs", command=self.abrir_carpeta_logs).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Limpiar Logs", command=self.limpiar_logs).pack(side='left', padx=5)
        
        logs_notebook = ttk.Notebook(frame)
        logs_notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Pestaña Keylogger
        self.keylogger_logs_tab = ttk.Frame(logs_notebook)
        logs_notebook.add(self.keylogger_logs_tab, text="Keylogger")
        self.txt_keylogger_logs_archivo = scrolledtext.ScrolledText(self.keylogger_logs_tab, 
                                                                     bg='#2d2d2d', fg='#00ff00', font=('Consolas', 9))
        self.txt_keylogger_logs_archivo.pack(fill='both', expand=True)
        
        # Pestaña Sniffer
        self.sniffer_logs_tab = ttk.Frame(logs_notebook)
        logs_notebook.add(self.sniffer_logs_tab, text="Sniffer")
        self.txt_sniffer_logs_archivo = scrolledtext.ScrolledText(self.sniffer_logs_tab, 
                                                                    bg='#2d2d2d', fg='#00ff00', font=('Consolas', 9))
        self.txt_sniffer_logs_archivo.pack(fill='both', expand=True)
        
        self.actualizar_logs()
        self.actualizar_logs_periodicamente()
    
    def actualizar_logs(self):
        try:
            with open("logs/keylogger/teclas_recibidas.txt", "r", encoding='utf-8', errors='ignore') as f:
                self.txt_keylogger_logs_archivo.delete('1.0', tk.END)
                self.txt_keylogger_logs_archivo.insert('1.0', f.read())
        except:
            pass
        
        try:
            with open("logs/sniffer/paquetes_capturados.txt", "r", encoding='utf-8', errors='ignore') as f:
                self.txt_sniffer_logs_archivo.delete('1.0', tk.END)
                self.txt_sniffer_logs_archivo.insert('1.0', f.read())
        except:
            pass
    
    def actualizar_logs_periodicamente(self):
        self.actualizar_logs()
        self.root.after(3000, self.actualizar_logs_periodicamente)
    
    def abrir_carpeta_logs(self):
        if os.path.exists("logs"):
            if platform.system() == 'Windows':
                os.startfile("logs")
            else:
                subprocess.Popen(["xdg-open", "logs"])
    
    def limpiar_logs(self):
        if messagebox.askyesno("Confirmar", "¿Eliminar todos los logs?"):
            for archivo in ["logs/keylogger/teclas_recibidas.txt", "logs/sniffer/paquetes_capturados.txt"]:
                try:
                    os.makedirs(os.path.dirname(archivo), exist_ok=True)
                    with open(archivo, "w", encoding='utf-8') as f:
                        f.write("")
                except:
                    pass
            self.actualizar_logs()
            messagebox.showinfo("Éxito", "Logs limpiados")
    
    def configurar_tab_config(self):
        frame = ttk.LabelFrame(self.tab_config, text="Configuración de Correo", padding=10)
        frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        ttk.Label(frame, text="Correo del Atacante (Gmail):").grid(row=0, column=0, sticky='w', pady=5)
        ttk.Entry(frame, textvariable=self.email_atacante, width=40).grid(row=0, column=1, pady=5)
        
        ttk.Label(frame, text="Contraseña de Aplicación:").grid(row=1, column=0, sticky='w', pady=5)
        ttk.Entry(frame, textvariable=self.password_email, width=40, show="*").grid(row=1, column=1, pady=5)
        
        ttk.Label(frame, text="Correo de la Víctima:").grid(row=2, column=0, sticky='w', pady=5)
        ttk.Entry(frame, textvariable=self.email_victima, width=40).grid(row=2, column=1, pady=5)
        
        ayuda_texto = """INSTRUCCIONES PARA GMAIL:
1. Active la verificación en dos pasos en su cuenta de Gmail
2. Genere una "Contraseña de aplicación" de 16 dígitos
3. Use ESA contraseña, no su contraseña normal
4. La contraseña de aplicación se genera en: Seguridad de Google → Contraseñas de aplicación"""
        
        txt_ayuda = tk.Text(frame, height=6, bg='#2d2d2d', fg='yellow', font=('Consolas', 10), wrap='word')
        txt_ayuda.insert('1.0', ayuda_texto)
        txt_ayuda.config(state='disabled')
        txt_ayuda.grid(row=3, column=0, columnspan=2, pady=10, sticky='ew')
        
        btn_frame = ttk.Frame(frame)
        btn_frame.grid(row=4, column=0, columnspan=2, pady=10)
        
        ttk.Button(btn_frame, text="Guardar Configuración", command=self.guardar_config_correo).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Probar Envío", command=self.probar_envio).pack(side='left', padx=5)
        
        frame.grid_columnconfigure(1, weight=1)
    
    def guardar_config_correo(self):
        os.makedirs("config", exist_ok=True)
        with open("config/correo_config.txt", 'w', encoding='utf-8') as f:
            f.write(self.email_atacante.get() + "\n")
            f.write(self.password_email.get() + "\n")
            f.write(self.email_victima.get() + "\n")
        messagebox.showinfo("Éxito", "Configuración guardada correctamente")
    
    def cargar_config_correo(self):
        os.makedirs("config", exist_ok=True)
        config_file = "config/correo_config.txt"
        if os.path.exists(config_file):
            try:
                with open(config_file, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                    if len(lines) >= 1:
                        self.email_atacante.set(lines[0].strip())
                    if len(lines) >= 2:
                        self.password_email.set(lines[1].strip())
                    if len(lines) >= 3:
                        self.email_victima.set(lines[2].strip())
            except:
                pass
    
    def probar_envio(self):
        if not self.email_atacante.get() or not self.password_email.get():
            messagebox.showerror("Error", "Configure su correo primero")
            return
        
        resultado = self.enviar_correo(
            self.email_victima.get() if self.email_victima.get() else self.email_atacante.get(),
            "Prueba de configuración",
            "Este es un correo de prueba. La configuración funciona correctamente.",
            None
        )
        
        if resultado:
            messagebox.showinfo("Éxito", "Correo de prueba enviado correctamente")
        else:
            messagebox.showerror("Error", "No se pudo enviar el correo. Verifique su configuración.")
    
    def enviar_correo(self, destinatario, asunto, cuerpo, archivo_adjunto):
        try:
            msg = MIMEMultipart()
            msg['From'] = self.email_atacante.get()
            msg['To'] = destinatario
            msg['Subject'] = asunto
            
            msg.attach(MIMEText(cuerpo, 'plain', 'utf-8'))
            
            if archivo_adjunto and os.path.exists(archivo_adjunto):
                with open(archivo_adjunto, 'rb') as f:
                    part = MIMEBase('application', 'octet-stream')
                    part.set_payload(f.read())
                    encoders.encode_base64(part)
                    part.add_header('Content-Disposition', f'attachment; filename={os.path.basename(archivo_adjunto)}')
                    msg.attach(part)
            
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(self.email_atacante.get(), self.password_email.get())
            server.send_message(msg)
            server.quit()
            return True
        except Exception as e:
            print(f"Error enviando correo: {e}")
            return False
    
    def mostrar_acerca(self):
        messagebox.showinfo("Acerca de",
            "HERRAMIENTA DE HACKING ÉTICO\n\n"
            "Proyecto Final - Ciberseguridad\n"
            "Grupo 3801\n\n"
            "Puntos:\n"
            "Punto 1: Escaneo de puertos (20 pts)\n"
            "Punto 2: Generador de contraseñas (20 pts)\n"
            "Punto 3: Sniffer remoto (30 pts)\n"
            "Punto 4: Keylogger remoto (30 pts)\n\n"
            "Solo para fines educativos")
    
    def mostrar_manual(self):
        manual = """MANUAL DE USUARIO

PUNTO 1 - ESCANEO DE PUERTOS:
1. Ingrese la IP de la víctima
2. Seleccione tipo de escaneo
3. Haga clic en "Iniciar Escaneo"

PUNTO 2 - GENERADOR DE CONTRASEÑAS:
1. Seleccione cantidad y longitud
2. Elija tipos de caracteres
3. Haga clic en "Generar Contraseñas"
4. Para copiar una contraseña: selecciónela y haga clic en "Copiar Seleccionada"
   También puede usar Ctrl+C para copiar o Ctrl+A para seleccionar todo

PUNTO 3 - SNIFFER REMOTO:
1. En la pestaña Sniffer, configure su IP
2. Haga clic en "Iniciar Servidor Sniffer"
3. Genere el payload (.py o .exe)
4. Envíe a la víctima por correo o USB
5. Los paquetes capturados aparecerán en tiempo real

PUNTO 4 - KEYLOGGER REMOTO:
1. En la pestaña Keylogger, configure su IP
2. Haga clic en "Iniciar Servidor Keylogger"
3. Genere el payload (.py o .exe)
4. Envíe a la víctima por correo o USB
5. Las teclas aparecerán en tiempo real

CONFIGURACIÓN DE CORREO:
1. Use una cuenta de Gmail
2. Active verificación en dos pasos
3. Genere una "Contraseña de aplicación"
4. Use ESA contraseña en el programa

ADVERTENCIA LEGAL:
Solo para fines educativos en entornos autorizados."""
        
        messagebox.showinfo("Manual de Usuario", manual)


if __name__ == "__main__":
    # Crear carpetas necesarias
    for carpeta in ["logs", "logs/keylogger", "logs/sniffer", "payloads", "payloads/keylogger", "payloads/sniffer", "config"]:
        os.makedirs(carpeta, exist_ok=True)
    
    root = tk.Tk()
    app = HackingEticoGUI(root)
    root.mainloop()