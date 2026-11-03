import argparse
import signal
import sys
from http.server import HTTPServer, BaseHTTPRequestHandler


#------ Handle class -------
#
#
class Handler(BaseHTTPRequestHandler):
    #------ do_GET -------
    #
    # Custom method for handling all GET HTTP requests.
    #
    #
    def do_GET(self):
        if self.path == "/":
            body = "Hi world!".encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/plan; charset=utf-8")
            self.end_headers()
            self.wfile.write(body)
    
#------ Handle sigterm -------
#
# Received a SIGTERM which makes a clean close of the program when executing docker stop.
#
#
def handle_sigterm(signum, frame):
    print("SIGTERM received, closing...", flush=True)
    sys.exit(0)

#------ Main method -------
#
# Centralizes the implementation of the core logic, serves the API content via a GET endpoint, and displays a simple "Hello, world." 
#
#
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8080)
    
    args = parser.parse_args()
    
    signal.signal(signal.SIGTERM, handle_sigterm)

    server = HTTPServer(("0.0.0.0", args.port), Handler)
    print(f"Listening from port {args.port}", flush=True)
    server.serve_forever()

if __name__ == "__main__":
    main()