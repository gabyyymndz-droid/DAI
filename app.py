from flask import Flask, jsonify, request

app = Flask(__name__)
libros = {
    101: {
        "id": 101, "titulo": "CleanCode", "autor": "Robert C. Martin", "disponible": True},
    102: {
        "id": 102, "titulo": "Python Crash", "autor": "Eric Matthes", "disponible": True},
    103: {  
        "id": 103, "titulo": "Architecture Patterns", "autor": "GoF", "disponible": False}
    }

@app.get("/")
def inicio():
    return jsonify(
        {
            "mensaje": "API REST de Biblioteca Universitaria",
            "version": "1.0",
            "endpoints": [
                "GET /libros"  #muestra todos los libros
                "GET /libros/<id>," #muestra un libro por id
                "POST /libros", #agrega un libro
                "PUT/libro/<id>", #actualiza un libro por id
                "DELETE /libro/<id>" #elimina un libro por id
            ]
        }
    )

if __name__ == "__main__":
    app.run(debug=True)