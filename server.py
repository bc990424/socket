import socket
from _thread import *

store_data = ['laptop','bike','airpod','candy']
client_data = {}

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.bind(('127.0.0.1', 8080))
sock.listen(5)

def client_thread(c):
    while True:
        conn, addr = c.accept()
        client_data +={sock.recv(1024),[]}



try:
    while True:
        with sock.accept() as conn:


