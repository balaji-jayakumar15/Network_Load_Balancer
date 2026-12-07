class Server:

    def __init__(self, name):

        self.name = name
        self.load = 0
        self.requests = 0
        self.online = True


servers = [

    Server("SERVER 1"),

    Server("SERVER 2"),

    Server("SERVER 3")

]


def get_best_server():

    online_servers = [

        server for server in servers

        if server.online

    ]

    if len(online_servers) == 0:

        return None

    return min(

        online_servers,

        key=lambda s: s.load

    )


def assign_request():

    server = get_best_server()

    if server is None:

        return None

    server.requests += 1

    server.load += 10

    if server.load > 100:

        server.load = 100

    return server


def reduce_load():

    for server in servers:

        if server.online:

            if server.load > 0:

                server.load -= 2

                if server.load < 0:

                    server.load = 0

def toggle_server(index):

    servers[index].online = not servers[index].online