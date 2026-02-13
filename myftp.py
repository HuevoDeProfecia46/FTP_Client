# Help: https://www.eventhelix.com/networking/ftp/
# Help: https://www.eventhelix.com/networking/ftp/FTP_Port_21.pdf
# Help: https://realpython.com/python-sockets/
# Help: PASV mode may be easier in the long run. Active mode works 
# Reading: https://unix.stackexchange.com/questions/93566/ls-command-in-ftp-not-working
# Reading: https://stackoverflow.com/questions/14498331/what-should-be-the-ftp-response-to-pasv-command

#import socket module
from socket import *
import sys # In order to terminate the program

def quitFTP(clientSocket):
    # COMPLETE
    dataOut = command.encode("utf-8")
    clientSocket.sendall(dataOut)
    dataIn = clientSocket.recv(1024)
    data = dataIn.decode("utf-8")
    print(data)

def sendCommand(socket, command):
    dataOut = command.encode("utf-8")
    # Complete
    return data



def receiveData(clientSocket):
    dataIn = clientSocket.recv(1024)
    data = dataIn.decode("utf-8")
    return data

# If you use passive mode you may want to use this method but you have to complete it
# You will not be penalized if you don't
def modePASV(clientSocket):
    command = "PASV" + "\r\n"
    # Complete
    status = 0
    if data.startswith(""):
        status = 227
        # Complete
        dataSocket.connect((ip, port))
        
    return status, dataSocket

    
    
def main():
    # COMPLETE

    #Server name is given when launching the program, but it's disabled for now just to make developing easier

    #if len(sys.argv) != 2:
    #   print("Launch program with 'python myftp.py <ip or server url>'")
    #    sys.exit(1)

    #temp
    HOST =  "inet.cs.fiu.edu" #sys.argv[1]

    #Initial control TCP connection port
    port = 21

    clientSocket = socket(AF_INET, SOCK_STREAM) # TCP socket
    # COMPLETE
    clientSocket.connect((HOST, port))
    # COMPLETE

    dataIn = receiveData(clientSocket)
    print("DATA IN = " +dataIn)

    status = 0

    #220 = successful connection
    if dataIn.startswith("220"):
        status = 220


        while status != 230:
            username = input("Enter the username: ")
            formattedUser = "USER " + username + "\r\n" #\r\n is the carriage return and line feed and is required to end each command
            print("Sending username")
            clientSocket.sendall(formattedUser.encode("utf-8")) #Have to send a buffer so it's encoded in utf 8

            dataIn = receiveData(clientSocket)
            if not dataIn.startswith("331"):
                print("Invalid username")
            else:
                print("Username valid reply")
                status = 331

            password = input("Enter the password: ")
            formattedPassword = "PASS " + password + "\r\n"
            print("Sending password")
            clientSocket.sendall(formattedPassword.encode("utf-8"))
            dataIn = receiveData(clientSocket)
            print("DATA IN = " +dataIn)
            if not dataIn.startswith("230"):
                print("Invalid password")
            else:
                print("Password valid reply")
                status = 230

        print("SUCCESS")

    else:
        clientSocket.close()
        print("Failed to connect to " + HOST)
        sys.exit(1)


       
    if status == 230:
        # It is your choice whether to use ACTIVE or PASV mode. In any event:
        #We'll use PASV Mode -Joseph
        # COMPLETE
        pasvStatus, dataSocket = modePASV(clientSocket)
        if pasvStatus == 227:
            print("temp")
            # COMPLETE
    
    print("Disconnecting...")
    

    clientSocket.close()
    dataSocket.close()
    
    sys.exit()#Terminate the program after sending the corresponding data

main()

