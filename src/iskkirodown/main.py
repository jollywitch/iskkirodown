from mcstatus import JavaServer as ms
from flask import Flask, render_template, jsonify

app = Flask(__name__)

def getData():
    try:
        server = ms.lookup("kkiro.kr")
        status = server.status()
        if status:
            serverFlag = False
            color = "green"
            online = status.players.online
            onlineMax = status.players.max
            if status.players.sample:
                names = sorted([player.name for player in status.players.sample])
            else:
                names = []
    
    except Exception as e:
        serverFlag = True
        color = "red"
        online = None
        onlineMax = None
        names = None

    return {
        "serverFlag": serverFlag,
        "color": color,
        "online": online,
        "onlineMax": onlineMax,
        "names": names
    }


@app.route("/")
def isKkiroDown():
    datas = getData()
    return render_template("index.html")

@app.route("/data")
def data():
    return jsonify(getData())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=53535, debug=True)
