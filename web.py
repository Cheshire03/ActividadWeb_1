from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qsl, urlparse


contenido = {
    '/': 'home.html',
    '/proyecto/1': '1.html',
    '/proyecto/2': '2.html',
    '/proyecto/3': '3.html',
}

class WebRequestHandler(BaseHTTPRequestHandler):
    def url(self):
        return urlparse(self.path)

    def query_data(self):
        return dict(parse_qsl(self.url().query))

    def do_GET(self):
        print(f'{self.url()}')
        try:
            camino = self.url().path
            ruta = contenido[camino]
            with open(f'{ruta}') as archivo:
                html = archivo.read()
                html = archivo.read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html") 
            self.end_headers() 
            self.wfile.write(html.encode("utf-8"))
        except:
            self.send_error(404,"Página no encontrada")

    def get_response(self):

        caminos = ": ".join(f"{c}" for c in self.url().path.split('/') if c!="")
        queries = ", ".join(f"{key}: {value}" for key, value in self.query_data().items())

        return f"""
    <h1> Hola Web </h1>
    <h1> {caminos} {queries} </h1>
    <p> URL Parse Result : {self.url()}         </p>
    <p> Path Original: {self.path}         </p>
    <p> Headers: {self.headers}      </p>
    <p> Query: {self.query_data()}   </p>
"""


if __name__ == "__main__":
    print("Starting server")
    server = HTTPServer(("localhost", 8000), WebRequestHandler)
    server.serve_forever()
