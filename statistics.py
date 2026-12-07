class NetworkStatistics:

    def __init__(self):

        self.total_requests = 0

        self.balanced_requests = 0

        self.dropped_requests = 0

        self.response_time = 15

    def add_request(self):

        self.total_requests += 1

        self.balanced_requests += 1

    def drop_request(self):

        self.dropped_requests += 1

    def reset(self):

        self.total_requests = 0

        self.balanced_requests = 0

        self.dropped_requests = 0

    def average_response(self):

        return self.response_time