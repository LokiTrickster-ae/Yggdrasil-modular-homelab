import os
from dotenv import load_dotenv
import time
import serial
import subprocess
from serial import SerialException
from RPLCD.i2c import CharLCD

PUERTO_SERIE='/dev/serial0'
BAUDIOS=115200
MODELO_LCD='PCF8574'
DIREC_I2C=0X27

HORA_WAKEUP=7
HORA_TURNOFF=23

load_dotenv()
ip_nodos=[os.getenv("IP_VANAHEIM"), os.getenv("IP_MUSPELHEIM")]


"""
Recuperacion de los datos de los sensores de temperatura de la Raspberry Pi Pico
"""

def  lista_temp(puerto):

    try:
        temps=[]
        sensores_temp=puerto.readline().decode('utf-8', 'ignore').strip()
        
        if sensores_temp=="":
            return[]
        else:
            sensores_temp=sensores_temp.split(',')

            if(len(sensores_temp)==5):
                sensores_temp=sensores_temp[:3]
                for sensor in sensores_temp:
                    sensor=sensor.split(':')
                    temps.append(sensor[1])

                return temps

            else:
                return[]

    except serial.SerialException:
        return[]


"""
Ping a los nodos
"""

def ping_nodos(ips):

    resultado_nodos=[]

    try:
        for ip in ips:
            resultado_nodos.append((subprocess.run(['ping', '-c', '1', '-W', '1', ip], check=False)).returncode)
            
        return resultado_nodos

    except (subprocess.SubprocessError, OSError):
        return[]


def main():

    pico_serial = serial.Serial(PUERTO_SERIE, BAUDIOS, timeout=1)
    lcd = CharLCD(MODELO_LCD, DIREC_I2C,port=1, cols=16, rows=2)

    try:

        while(True):
            if lcd.backlight_enabled==False:
                lcd.backlight_enabled=True

            lcd.home()
            temps=lista_temp(pico_serial)
            lcd.write_string(('ATX: ' + temps[0]).ljust(16))
            lcd.cursor_pos=(1, 0)
            lcd.write_string(('LAB: ' + temps[1] + ' '+ temps[2]).ljust(16))

            time.sleep(5)

            lcd.home()
            power_nodos=ping_nodos(ip_nodos)

            if power_nodos[0]==0:
                lcd.write_string('Vanaheim ON'.ljust(16))
            else:
                lcd.write_string('Vanaheim OFF'.ljust(16))
            
            if power_nodos[1]==0:
                lcd.write_string('Muspelheim ON'.ljust(16))
            else:
                lcd.write_string('Muspelheim OFF'.ljust(16))
            
            time.sleep(5)

    except KeyboardInterrupt:
        lcd.backlight_enabled=False

if __name__ == "__main__":
    main()

'''
try:
    while(True):
        
        if (datos==""):
            continue
        else:    
            datos = datos.split(',')
            if (lcd.backlight_enabled==False):
                lcd.backlight_enabled=True
            print(datos)    
            lcd.write_string(datos[0])
except KeyboardInterrupt:
    lcd.backlight_enabled=False

'''


