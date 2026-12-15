from locust import LoadTestShape




class StageShape(LoadTestShape):
        stages=[{"time_amount":60, 'u': 1, 'r': 1},{"time_amount":120, 'u': 5, 'r': 1},{"time_amount":180, 'u': 10, 'r': 3},
                {"time_amount":240, 'u': 25, 'r': 7},{"time_amount":300, 'u': 50, 'r': 25},{"time_amount":360, 'u': 50, 'r': 25},
                {"time_amount":420, 'u': 75, 'r': 42},{"time_amount":480, 'u': 83, 'r': 61},{"time_amount":540, 'u': 92, 'r': 81},
                {"time_amount":600, 'u': 100, 'r': 100}]

        def tick(self):
            run_time = self.get_run_time()

            for stage in self.stages:
                if run_time < stage["time_amount"]:
                    return stage["u"], stage["r"]