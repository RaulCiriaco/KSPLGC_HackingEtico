# 🔐 HERRAMIENTA DE HACKING ÉTICO - KSPLGC_PROYECTO

## 📋 Descripción General

Herramienta educativa desarrollada para la materia de Ciberseguridad, que demuestra técnicas de monitorización de red y captura de teclado con fines exclusivamente educativos y de diagnóstico autorizado.

### ✅ Puntos Implementados

| Punto | Descripción | Valor |
|-------|-------------|-------|
| **Punto 1** | Escáner de Puertos | 20 pts |
| **Punto 2** | Generador de Contraseñas Seguras | 20 pts |
| **Punto 3** | Sniffer Remoto (Captura de tráfico) | 30 pts |
| **Punto 4** | Keylogger Remoto (Captura de teclas y pantallas) | 30 pts |

---

## 🖥️ Requisitos del Sistema

### Atacante (Ubuntu/Linux)
```bash
# Dependencias principales
sudo apt update
sudo apt install python3 python3-pip -y

# Librerías Python
pip install keyboard pillow pynput scapy pyinstaller
```

### Víctima (Windows)
```powershell
# Requisitos para Sniffer
1. Instalar Npcap: https://npcap.com (marcar "WinPcap API-compatible mode")
2. pip install scapy

# Requisitos para Keylogger
pip install keyboard pillow
```

---

## 🚀 Instalación y Ejecución

### 1. Clonar / Descargar el proyecto
```bash
cd ~/Escritorio
git clone <repo-url>
cd KSPLGC_proyecto
```

### 2. Ejecutar la interfaz principal
```bash
python main.py
```

### 3. Estructura del proyecto
```
KSPLGC_proyecto/
├── main.py                          # Interfaz gráfica principal
├── modules/
│   ├── port_scanner.py              # Escáner de puertos
│   ├── password_generator.py        # Generador de contraseñas
│   ├── keylogger/                   # Módulo Keylogger
│   │   ├── keylogger_ui.py
│   │   ├── keylogger_server.py
│   │   ├── keylogger_generator.py
│   │   └── keylogger_payload.py
│   └── sniffer/                     # Módulo Sniffer
│       ├── sniffer_ui.py
│       ├── sniffer_server.py
│       ├── sniffer_generator.py
│       └── sniffer_payload_windows.py
├── logs/                            # Logs recibidos
│   ├── keylogger/
│   └── sniffer/
├── payloads/                        # Payloads generados
   ├── keylogger/
   └── sniffer/

```



## 📖 Manual de Uso

### 🔍 Punto 1: Escáner de Puertos

1. Ingresar IP/Dominio de la víctima
2. Seleccionar tipo de escaneo:
   - **Rápido**: Puertos comunes (21,22,23,25,53,80,110,135,139,143,443,445,993,995,1433,3306,3389,5432,8080)
   - **Rango específico**: Definir puerto inicial y final
   - **Completo**: Escanea del 1 al 65535
3. Click en "Iniciar Escaneo"
4. Resultados mostrarán puertos abiertos con su servicio asociado

### 🔐 Punto 2: Generador de Contraseñas

1. Seleccionar cantidad de contraseñas (1-50)
2. Ajustar longitud (mínimo 8 caracteres)
3. Elegir tipos de caracteres a incluir:
   - Mayúsculas (A-Z)
   - Minúsculas (a-z)
   - Números (0-9)
   - Caracteres especiales (!@#$%)
4. Click "Generar Contraseñas"
5. Para copiar: seleccionar una contraseña y usar:
   - Botón "Copiar Seleccionada"
   - Ctrl+C en teclado
   - Ctrl+A para seleccionar todas

### 📡 Punto 3: Sniffer Remoto

#### En máquina Atacante (Ubuntu):
1. Ir a pestaña "Sniffer Remoto"
2. Configurar IP del atacante (IP local)
3. Configurar puerto (ej: 5555)
4. Click "Iniciar Servidor Sniffer"
5. Click "Generar .py (Windows)"
6. Enviar archivo generado a la víctima

#### En máquina Víctima (Windows):
```powershell
# Instalar dependencias
pip install scapy

# Ejecutar como Administrador
python sniffer_windows_192.168.x.x.py
```

#### Pruebas de funcionamiento:
```powershell
# Generar tráfico de prueba
ping -n 5 8.8.8.8
curl http://httpbin.org/get
nslookup google.com
```

### ⌨️ Punto 4: Keylogger Remoto

#### En máquina Atacante (Ubuntu):
1. Ir a pestaña "Keylogger Remoto"
2. Configurar IP del atacante
3. Configurar puerto (ej: 4444)
4. Click "Iniciar Servidor Keylogger"
5. Click "Generar ELF (Linux)" o "Generar .EXE (Windows)"
6. Enviar archivo a la víctima

#### En máquina Víctima (Linux):
```bash
chmod +x keylogger
sudo ./keylogger
```

#### En máquina Víctima (Windows):
```cmd
Keylogger_Setup.exe
# (Ejecutar como Administrador)
```

---

## 📁 Ubicación de Logs

| Tipo | Ruta |
|------|------|
| Teclas | `logs/keylogger/teclas_recibidas.txt` |
| Capturas | `logs/keylogger/capturas/` |
| Sniffer | `logs/sniffer/paquetes_capturados.txt` |

---

## ⚠️ ADVERTENCIA LEGAL IMPORTANTE

**Esta herramienta es EXCLUSIVAMENTE para fines educativos.**

El uso de esta herramienta sin autorización explícita del propietario del sistema es **ILEGAL** y constituye un delito en la mayoría de las jurisdicciones.

Al utilizar este software, usted acepta que:

1. ✅ Sólo lo utilizará en sistemas de su propiedad
2. ✅ Sólo lo utilizará con autorización por escrito del propietario
3. ✅ No lo utilizará para actividades maliciosas
4. ✅ Asume toda la responsabilidad legal por su uso

**Las instituciones educativas no se hacen responsables del mal uso de esta herramienta.**



## 🐛 Solución de Problemas Comunes

| Problema | Solución |
|----------|----------|
| Puerto en uso | Matar proceso: `sudo fuser -k 5555/tcp` |
| Sniffer no captura | Ejecutar como Administrador en Windows |
| Keylogger no captura en Linux | Ejecutar con `sudo` |
| Capturas en negro | Cambiar a X11: "Ubuntu on Xorg" |
| .exe no se genera | Ejecutar generación en Windows |

---

## 📞 Soporte

- Raúl Ciriaco Castillo
ciriacoral1567@gmail.com
- Brandon Mendoza Castillo
brandonmendozacastillo3@gmail.com

---


## 🔐 Conclusiones sobre el uso del software y seguridad

### 1. Propósito Educativo
Esta herramienta demuestra cómo funcionan técnicas reales de monitoreo (sniffing y keylogging) utilizadas tanto por administradores de red legítimos como por atacantes maliciosos. Su valor radica en entender el "cómo" para poder implementar defensas efectivas.

### 2. Riesgos de Seguridad Demostrados

| Riesgo | Impacto | Mitigación |
|--------|---------|-------------|
| **Tráfico en texto plano** | Contraseñas, emails y datos sensibles viajan visibles | Usar HTTPS, SSH, TLS en todas las comunicaciones |
| **Puertos abiertos no seguros** | Punto de entrada para atacantes | Firewall, limitar puertos expuestos |
| **Keyloggers** | Captura total de actividad del usuario | Antivirus, restricción de ejecutables no firmados |
| **Sniffing en red local** | Intercepción de tráfico entre dispositivos | Redes segmentadas, switches (no hubs), VPN |

### 3. Medidas de Seguridad Esenciales

#### Para proteger sistemas:
- ✅ **Usar Always HTTPS/TLS** - Todo tráfico debe estar encriptado
- ✅ **Implementar 2FA** - Contraseñas no son suficientes
- ✅ **Restringir ejecutables** - Solo software firmado puede ejecutarse
- ✅ **Firewall y segmentación** - Limitar comunicación entre dispositivos
- ✅ **Detección de amenazas** - Antivirus, EDR, monitoreo de red

#### Para trabajar con esta herramienta:
- 🔒 **Entorno aislado** - Usar máquinas virtuales, no equipos de producción
- 🔒 **Red aislada** - No conectar a Internet o usar redes de pruebas
- 🔒 **Consentimiento documentado** - Obtener autorización por escrito
- 🔒 **Límite de tiempo** - Destruir datos después de la práctica

### 4. Reflexión Final

El conocimiento de estas técnicas no es inherentemente malo; es **neutral**. El uso ético o malicioso depende completamente del operador.

**Lo que aprendimos:**
- La seguridad por oscuridad no funciona
- La encriptación es obligatoria, no opcional
- La autenticación de dos factores es crítica
- El monitoreo de red legítimo existe (administradores)
- Las mismas herramientas pueden ser usadas para bien o para mal

**Recomendación final:** Use este conocimiento para **proteger**, no para atacar. Un profesional de ciberseguridad ético sabe cómo operan los atacantes para poder defender mejor.

---

> "Con el poder de conocer las vulnerabilidades, viene la responsabilidad de proteger."