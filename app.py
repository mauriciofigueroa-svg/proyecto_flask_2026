from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# Configuración de conexión única
def get_db_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='ujcv_2026_1_progra2',
        ssl_disabled=True
    )

@app.route("/")
def inicio():
    return render_template('inicio.html')

# ---------------------------------------------------------
# SECCIÓN DE CLIENTES (CORREGIDA)
# ---------------------------------------------------------

@app.route("/clientes/")
def clientes_index():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clientes")
    datos = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('clientes/index.html', lista_clientes=datos)

@app.route("/clientes/agregar")
def clientes_agregar():
    return render_template('clientes/agregar.html')

@app.route("/clientes/agregar_datos", methods=['POST'])
def clientes_agregar_datos():
    conn = get_db_connection()
    cursor = conn.cursor()
    sql = "INSERT INTO clientes (CliNombre, CliApellido, CliCorreo, CliTelefono, CliDireccion) VALUES (%s, %s, %s, %s, %s)"
    # Importante: Estos nombres deben coincidir con el name="" de agregar_cliente.html
    valores = (
        request.form['CliNombre'], 
        request.form['CliApellido'], 
        request.form['CliCorreo'], 
        request.form['CliTelefono'], 
        request.form['CliDireccion']
    )
    cursor.execute(sql, valores)
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('clientes_index'))

@app.route("/clientes/editar/<string:codigo>", methods=['GET', 'POST'])
def editar_cliente(codigo):
    conn = get_db_connection()
    cursor = conn.cursor()
    if request.method == 'GET':
        cursor.execute("SELECT * FROM clientes WHERE CliCodigo = %s", (codigo,))
        cliente = cursor.fetchone()
        cursor.close()
        conn.close()
        return render_template('clientes/editar.html', cliente=cliente)
    else:
        sql = "UPDATE clientes SET CliNombre=%s, CliApellido=%s, CliCorreo=%s, CliTelefono=%s, CliDireccion=%s WHERE CliCodigo=%s"
        valores = (
            request.form['CliNombre'], 
            request.form['CliApellido'], 
            request.form['CliCorreo'], 
            request.form['CliTelefono'], 
            request.form['CliDireccion'], 
            codigo
        )
        cursor.execute(sql, valores)
        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for('clientes_index'))

@app.route("/clientes/eliminar/<string:codigo>", methods=['GET', 'POST'])
def eliminar_cliente(codigo):
    conn = get_db_connection()
    cursor = conn.cursor()
    if request.method == 'GET':
        cursor.execute("SELECT * FROM clientes WHERE CliCodigo = %s", (codigo,))
        cliente = cursor.fetchone()
        cursor.close()
        conn.close()
        return render_template('clientes/eliminar.html', cliente=cliente)
    else:
        cursor.execute("DELETE FROM clientes WHERE CliCodigo = %s", (codigo,))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for('clientes_index'))

# ---------------------------------------------------------
# SECCIÓN DE PRODUCTOS (CORREGIDA)
# ---------------------------------------------------------

@app.route("/productos/")
def productos_index():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos")
    datos = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('productos/index.html', lista_productos=datos)

@app.route("/productos/agregar")
def productos_agregar():
    return render_template('productos/agregar.html')

@app.route("/productos/agregar_datos", methods=['POST'])
def productos_agregar_datos():
    conn = get_db_connection()
    cursor = conn.cursor()
    sql = "INSERT INTO productos (ProNombre, ProDescripcion, ProPrecio, ProCosto, ProStock) VALUES (%s, %s, %s, %s, %s)"
    # Estos nombres coinciden con el agregar_producto.html que te pasé (SIN TILDE)
    valores = (
        request.form['Nombre'], 
        request.form['Descripcion'], 
        request.form['Precio'], 
        request.form['Costo'], 
        request.form['Stock']
    )
    cursor.execute(sql, valores)
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('productos_index'))

@app.route("/productos/editar/<string:codigo>", methods=['GET', 'POST'])
def editar_producto(codigo):
    conn = get_db_connection()
    cursor = conn.cursor()
    if request.method == 'GET':
        cursor.execute("SELECT * FROM productos WHERE ProCodigo = %s", (codigo,))
        producto = cursor.fetchone()
        cursor.close()
        conn.close()
        return render_template('productos/editar.html', producto=producto)
    else:
        sql = "UPDATE productos SET ProNombre=%s, ProDescripcion=%s, ProPrecio=%s, ProCosto=%s, ProStock=%s WHERE ProCodigo=%s"
        valores = (
            request.form['Nombre'], 
            request.form['Descripcion'], 
            request.form['Precio'], 
            request.form['Costo'], 
            request.form['Stock'], 
            codigo
        )
        cursor.execute(sql, valores)
        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for('productos_index'))

@app.route("/productos/eliminar/<string:codigo>", methods=['GET', 'POST'])
def eliminar_producto(codigo):
    conn = get_db_connection()
    cursor = conn.cursor()
    if request.method == 'GET':
        cursor.execute("SELECT * FROM productos WHERE ProCodigo = %s", (codigo,))
        producto = cursor.fetchone()
        cursor.close()
        conn.close()
        return render_template('productos/eliminar.html', producto=producto)
    else:
        cursor.execute("DELETE FROM productos WHERE ProCodigo = %s", (codigo,))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for('productos_index'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)