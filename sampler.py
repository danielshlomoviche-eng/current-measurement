# import time
#
#
# class Sampler:
#     def __init__(self, ammeters, measurements_count, sampling_frequency_hz):
#         self.ammeters = ammeters
#         self.measurements_count = measurements_count
#         self.sampling_frequency_hz = sampling_frequency_hz
#         self.sleep_time = 1 / sampling_frequency_hz
#
#     def run(self):
#         results = {ammeter.name: [] for ammeter in self.ammeters}
#
#         for _ in range(self.measurements_count):
#             timestamp = time.time()
#
#             for ammeter in self.ammeters:
#                 current = ammeter.read_current()
#                 results[ammeter.name].append({
#                     "timestamp": timestamp,
#                     "value": current
#                 })
#
#             time.sleep(self.sleep_time)
#
#         return results
# import time
#
#
# class Sampler:
#     def __init__(self, ammeters, sampling_config):
#         self.ammeters = ammeters
#         self.measurements_count = sampling_config["measurements_count"]
#         self.frequency = sampling_config["sampling_frequency_hz"]
#
#         if self.measurements_count is None or self.frequency is None:
#             raise ValueError("measurements_count and sampling_frequency_hz must be defined")
#
#         self.sleep_time = 1 / self.frequency
#
#     def run(self):
#         results = {ammeter.name: [] for ammeter in self.ammeters}
#
#         for _ in range(self.measurements_count):
#             timestamp = time.time()
#
#             for ammeter in self.ammeters:
#                 current = ammeter.read_current()
#                 results[ammeter.name].append({
#                     "timestamp": timestamp,
#                     "value": current
#                 })
#
#             time.sleep(self.sleep_time)
#
#         return results

import time


class Sampler:
    def __init__(self, ammeters, sampling_config):
        self.ammeters = ammeters
        self.measurements_count = sampling_config["measurements_count"]
        self.frequency = sampling_config["sampling_frequency_hz"]

        if self.measurements_count is None or self.frequency is None:
            raise ValueError("measurements_count and sampling_frequency_hz must be defined")

        self.sleep_time = 1 / self.frequency

    def run(self):
        results = {ammeter.name: [] for ammeter in self.ammeters}

        for _ in range(self.measurements_count):
            timestamp = time.time()

            for ammeter in self.ammeters:
                current = ammeter.read_current()
                results[ammeter.name].append({
                    "timestamp": timestamp,
                    "value": current
                })

            time.sleep(self.sleep_time)

        return results
