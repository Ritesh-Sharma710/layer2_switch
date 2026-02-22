import socket
import sys

server_port=None
if len(sys.argv)!=2:
    print("Usage:python3 vswitch.py {VSWITCH_PORT}")
    sys.exit(1)
else:
    server_port=int(sys.argv[1])
server_addr=("0.0.0.0",server_port)

vserver_sock=socket.socket(socket.AF_TNET.socket.SOCK_DGRAM)
vserver_sock.bind(server_addr)
print(f"[VSWITCH] Started at {server_addr[0]}:{server_addr[1]}")

mac_table={}

while True:
    data , vport_addr=vserver_sock.recvfro,(1518)

    eth_header=data[:14]

    eth_dst=":".json("{:02x}".format(x) for x in eth_header[0:6])

    eth_src=":".json("{:02x}".format(x) for x in eth_header[6:12])
    