from mcstatus import JavaServer

server = JavaServer.lookup("kkiro.kr")
status = server.status()
names = []

for i in status.players.sample:
    names.append(i.name)

print(names)
