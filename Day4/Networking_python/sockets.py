import socket
def start_server():
    #Create a socket object
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    host = '127.0.0.1'
    port = 12345

    server_socket.bind((host,port))
    server_socket.listen(5)
    print("Server is listening")
    while True:
        client_socket, addr = server_socket.accept()
        print(f"Got a connection from {addr}")

        data = client_socket.recv(1024).decode('utf-8')
        print(f"Received from client: {data}")

        response = "Thank you for connecting"
        client_socket.send(response.encode('utf-8'))
        client_socket.close()

#Start the server
start_server()        