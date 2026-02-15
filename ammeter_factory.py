# ammeter_factory.py
import yaml
from ammeter_adapter import AmmeterAdapter


class AmmeterFactory:
    def __init__(self, config_path: str):
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)

    def create_ammeters(self):
        ammeters = []
        for name, data in self.config["ammeters"].items():
            ammeters.append(
                AmmeterAdapter(
                    name=name,
                    port=data["port"],
                    command=data["command"]
                )
            )
        return ammeters

    def get_sampling_config(self):
        return self.config["testing"]["sampling"]

