from http.server import BaseHTTPRequestHandler, HTTPServer
import json

routes = {
    "/": {"title": "home", "body": "Welcome to Blade's Homepage"},
    "/about": {"title": "about", "body": "This is what you know about Blade"},
    "/contact": {"title": "contact", "body": "You know nothing about Balde here. It is a secret."},
    "/form": {"title": "Form Post Example", "body": open("form.html", "r").read()},
    "/api/response": "{\"message\": \"api response\"}"
}

class MyServer(BaseHTTPRequestHandler):
    # this method handdles all the GET requests
    def do_GET(self):
        if self.path in routes:
            # set up the restulf api response
            if self.path.startswith("/api/"):
                self.send_response(200) # 200 means OK
                self.send_header("Content-type", "application/json")
                self.end_headers()
                message = json.dumps(routes[self.path])
                self.wfile.write(bytes(message, "UTF-16"))
                return
            else:
                # we will send a response to the client
                self.send_response(200) # 200 means OK
                self.send_header("Content-type", "text/html")
                self.end_headers()
                message = self.load_template(routes[self.path]["title"], routes[self.path]["body"])
                self.wfile.write(bytes(message, "UTF-16"))
                return
        else:
            # we will send a response to the client
            self.send_response(404) # 200 means OK
            self.send_header("Content-type", "text/html")
            self.end_headers()
            message = self.load_template("404", "404 Not Found")
            self.wfile.write(bytes(message, "UTF-16"))
            return
        
    def do_POST(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)    
        message = f"<html><body><h1>{post_data}</h1></body></html>"
        self.wfile.write(bytes(message, "UTF-16"))
        return
        
    def load_template(self, title, body):
        with open("template.html", "r") as file:
            template = file.read()
        message = template.replace("##title##", title)
        message = message.replace("##body##", body)
        return message
    
if __name__ == "__main__":
    webServer = HTTPServer(("localhost", 8080), MyServer)
    print("Server started at the local host port numer is 8080")
    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass
    webServer.server_close()
    print("Server stopped.")
    