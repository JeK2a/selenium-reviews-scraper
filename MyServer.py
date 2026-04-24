# Python 3 server example
from http.server import BaseHTTPRequestHandler, HTTPServer
import time

from Reviews import Reviews

# from signal import signal, SIGPIPE, SIG_DFL, SIG_UNBLOCK, SIG_IGN, SIG_SETMASK
# # signal(SIGPIPE, SIG_UNBLOCK)
# signal(SIGPIPE,SIG_DFL)

# hostName = "192.168.1.156"
# hostName = "192.168.1.174"
hostName = "localhost"
serverPort = 8088

class MyServer(BaseHTTPRequestHandler):
    def do_HEAD(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

    def do_GET(self):
        print(self.requestline)

        if self.requestline == "GET / HTTP/1.1":
            self.send_response(200, "Ok!")

        else:
            print("!=")
            self.send_error(404)

        self.send_header('Content', 'text/xml; charset=UTF-8')
        self.end_headers()

        if self.requestline != "GET / HTTP/1.1":
            return

        print("test start")
        reviews = Reviews.get_reviews()
        self.wfile.write(bytes(reviews, "utf-8"))
        # for x in range(15):
        #     print("test " + str(x))
        #     self.wfile.write(bytes(str(x), "utf-8"))
        #     time.sleep(2)
        # self.wfile.write(bytes("Test", "utf-8"))
        # self.wfile.flush()
        # self.wfile.close()
        print("test end")

if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Server started http://%s:%s" % (hostName, serverPort))

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        print("except")
        pass

    webServer.server_close()
    print("Server stopped.")