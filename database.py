import sqlite3
import pandas as pd

DB_NAME = "usuarios_api.db"

def conectar():
    return sqlite3.connect(DB_NAME)

def crear_tabla():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            usuario TEXT,
            correo TEXT,
            ciudad TEXT,
            telefono TEXT,
            sitio_web TEXT
        )
    ''')
    conn.commit()
    conn.close()
    
def guardar_usuarios(usuarios):
    conn = conectar()
    cursor = conn.cursor()
    for usuario in usuarios:
        cursor.execute('''
            INSERT INTO usuarios (nombre, usuario, correo, ciudad, telefono, sitio_web)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (usuario['name'],
            usuario['username'],
            usuario['email'],
            usuario['address']['city'],
            usuario['phone'],
            usuario['website']))
    conn.commit()
    conn.close()
    

def consultar_usuarios():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM usuarios')
    usuarios = cursor.fetchall()
    conn.close()
    return usuarios

def eliminar_usuarios(usuario_id=None):
    conn = conectar()
    cursor = conn.cursor()
    
    if usuario_id is None:
        cursor.execute('DELETE FROM usuarios')
    else:
        cursor.execute('DELETE FROM usuarios WHERE id = ?', (usuario_id,))
        
    filas_eliminadas = cursor.rowcount
        
    conn.commit()
    conn.close()
    
    return filas_eliminadas