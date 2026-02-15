# ammeter_adapter.py
from Ammeters.client import request_current_from_ammeter


class AmmeterAdapter:
    def __init__(self, name: str, port: int, command: str):
        self.name = name
        self.port = port
        self.command = command.encode()

    def read_current(self) -> float:
        return request_current_from_ammeter(self.port, self.command)
