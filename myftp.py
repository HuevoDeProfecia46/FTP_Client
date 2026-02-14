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
    sendCommand(clientSocket, "QUIT")
    dataIn = clientSocket.recv(1024)
    data = dataIn.decode("utf-8")
    print(data)
    clientSocket.close()

def sendCommand(socket, command):
    dataOut = command + "\r\n" #\r\n is the carriage return and line feed and is required to end each command
    dataOut = dataOut.encode("utf-8")  #Have to send a buffer so it's encoded in utf 8
    socket.sendall(dataOut)


#THIS METHOD NEEDS TO BE FIXED, RECV() NEEDS TO BE PUT IN A LOOP SO THAT IT CAN RECEIVE THE WHOLE MESSAGE
def receiveData(clientSocket):
        data = b"" 
        while True:
            dataIn = clientSocket.recv(1024)
            data += dataIn
            if b'\r\n' in dataIn:
                break
        return data.decode("utf-8")


def modePASV(clientSocket):
    command = "PASV" + "\r\n"
    clientSocket.sendall(command.encode("utf-8")) #sends PASV command to server to attempt to initiate passive mode
    data = receiveData(clientSocket)
    status = 0
    if data.startswith("227"):

        status = 227
        dataSocket = socket(AF_INET, SOCK_STREAM)

        #This creates a list of the numbers sent by the server to find out IP address and Port number
        #Expected response is: 227 Entering passive mode (h1 , h2 , h3, h4 , p1 , p2)
        data = data.split('(' , maxsplit=1)
        data[1] = data[1].split(')' , maxsplit=1)
        nums = data[1][0].split(',') # nums = [h1 , h2 , h3 , h4 , p1 , p2]

        port = (int(nums[-2]) * 256) + int(nums[-1])  #Last two numbers sent by server are used to calculate port number
        ip = nums[0] + "." + nums[1] + "." + nums[2] + "." + nums[3] #First four numbers signifying an IP address

        dataSocket.connect((ip, port))

        return status, dataSocket
    else:
        return -1 , None #could not enter passive mode
        
def commandLS(clientSocket):
    #COMPLETE
    pasvStatus, dataSocket = modePASV(clientSocket)
    if pasvStatus != 227:
        print("Unable to enter passive mode.")
        return False
    sendCommand(clientSocket, "LIST")

    reply = receiveData(clientSocket)
    print(reply)

    status_code = reply.split()[0]
    if status_code != "150":
        print("Failed to retrieve directory listing.")
    else:
        file_list = b""
        while True:
            chunk = dataSocket.recv(1024)
            if not chunk:
                break
            file_list += chunk
        print(file_list.decode("utf-8"))
        dataSocket.close()
    final_reply = receiveData(clientSocket)
    print(final_reply)
    return final_reply.startswith("226")

def commandDELETE(clientSocket, filename):
    status_code = 0
    sendCommand(clientSocket, "DELE " + filename)
    reply = receiveData(clientSocket)
    print(reply)
    if reply.startswith("250"):
        status_code = 250
        return status_code
    elif reply.startswith("550"):
        status_code = 550
        return status_code
    return None


def commandPUT(clientSocket, filename):
    #NEEDS ERROR HANDLING
    pasvStatus, dataSocket = modePASV(clientSocket)
    if pasvStatus != 227:
        print ("Unable to enter passive mode.")
        return False
    sendCommand(clientSocket, "STOR " + filename)
    reply = receiveData(clientSocket)
    print(reply)

    try:
        with open(filename, "rb") as f:
            dataSocket.sendall(f.read())
    except FileNotFoundError:
        print("File could not be found")
        return False
    except PermissionError:
        print("Permission denied")
        return False
    except IOError as ioerror:
        print(f"An unexpected IO error occurred: {ioerror}")

    dataSocket.close()
    final_reply = receiveData(clientSocket)
    print(final_reply)
    return True

def commandCD(clientSocket , remote_dir):
    print()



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
    print("DATA IN = " + dataIn)

    status = 0

    #220 = successful connection
    if dataIn.startswith("220"):
        status = 220

        while status != 230:
            username = input("Enter the username: ")
            formattedUser = "USER " + username
            print("Sending username")

            sendCommand(clientSocket, formattedUser)

            dataIn = receiveData(clientSocket)
            if not dataIn.startswith("331"):
                print("Invalid username")
            else:
                print("Username valid reply")
                status = 331

            password = input("Enter the password: ")
            formattedPassword = "PASS " + password
            print("Sending password")

            sendCommand(clientSocket, formattedPassword)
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
        pasvStatus, dataSocket = modePASV(clientSocket)
        if pasvStatus == 227:
            print("List of available commands: ls, cd, get , put, delete, quit")
            while True:
                user_input = input("myftp>")

                #clientSocket.sendall((user_input + "\r\n").encode("utf-8")) #COMMENTED this and reply and print(reply) out because they were causing issues. Each command handles it on their own.

                if user_input.lower() == "quit": #quit command
                    quitFTP(clientSocket) #need to implement this
                    break
               # reply = receiveData(clientSocket)
                #print(reply)

                if user_input.lower() == "ls": #ls command
                    commandLS(clientSocket)
                elif user_input.split()[0].lower() == "delete": #delete command
                  filename = user_input.split()[1]
                  if commandDELETE(clientSocket, filename) == 250:
                      print("Successfully deleted file")
                  else:
                      print("Failed to delete file")
                elif user_input.split()[0].lower() == "put": #put command
                  filename = user_input.split()[1]
                  if commandPUT(clientSocket, filename):
                      print("Successfully added file")

                
        elif pasvStatus == -1: #-1 means connection could not be initiated
            dataSocket.close()
            clientSocket.close()
            print("Could not initiate passive mode")
            sys.exit(1)

    
    print("Disconnecting...")

    clientSocket.close()
    sys.exit() #Terminate the program after sending the corresponding data

main() 