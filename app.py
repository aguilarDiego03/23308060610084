from flask import Flask, render_template, request

app = Flask(__name__)
app.secret_key = 'tu_clave_secreta'

@app.route('/')
def index():
    return render_template('base.html')


@app.route('/resultado', methods=['POST'])
def resultado():
    nombre = request.form.get("nombre", "").strip()
    grasas = request.form.get("grasas", "0")
    proteinas = request.form.get("proteinas", "0")
    carbohidratos = request.form.get("carbohidratos", "0")


    grasas = int(grasas) * 9
    proteinas = int(proteinas) * 4
    carbohidratos = int(carbohidratos) * 4
    total_calorias = grasas + proteinas + carbohidratos

    if total_calorias > 0:
        if grasas >= proteinas and grasas >= carbohidratos:
            clasificacion = "Grasas"
        elif proteinas >= carbohidratos:
            clasificacion = "Proteínas"
        else:
            clasificacion = "Carbohidratos"
    else:
        clasificacion = "Sin datos suficientes"
        
        

    return render_template('resultado.html', nombre=nombre, clasificacion=clasificacion, total=total_calorias, grasas=grasas, proteinas=proteinas, carbohidratos=carbohidratos)


if __name__ == "__main__":
    app.run(debug=True)




