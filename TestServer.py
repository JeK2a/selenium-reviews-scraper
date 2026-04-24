from http.server import BaseHTTPRequestHandler, HTTPServer
from Reviews import Reviews

class ReqHandler(BaseHTTPRequestHandler):
    def __init__(self, request, client_address, server):
        BaseHTTPRequestHandler.__init__( self, request, client_address, server )

    def do_GET(self):
        self.performReq(self.path)

    def performReq (self, req):
        try:
            self.send_response(200, "Ok!")
            self.send_header('Content', 'text/xml; charset=UTF-8')
            self.end_headers()
            f = "Test"
            for l in f:
                self.wfile.write(bytes(l, "utf-8"))
        except IOError:
            self.send_error(404)

if __name__=='__main__':
    server = HTTPServer(('', 8081), ReqHandler)
    print('server ok!')

    try:
        # webServer.serve_forever()
        server.serve_forever()
    except KeyboardInterrupt:
        print("except")
        pass

    server.server_close()
    print("Server stopped.")