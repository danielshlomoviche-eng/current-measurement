import threading
import time
import json
from datetime import datetime
from statistics import mean, median, stdev
import re
import io
import sys

from Ammeters.Circutor_Ammeter import CircutorAmmeter
from Ammeters.Entes_Ammeter import EntesAmmeter
from Ammeters.Greenlee_Ammeter import GreenleeAmmeter

from ammeter_factory import AmmeterFactory
from sampler import Sampler
# --- Emulator threads ---
def run_greenlee_emulator():
    greenlee = GreenleeAmmeter(5001)
    print("✅ Greenlee emulator ready")

def run_entes_emulator():
    entes = EntesAmmeter(5002)
    print("✅ ENTES emulator ready")

def run_circutor_emulator():
    circutor = CircutorAmmeter(5003)
    print("✅ CIRCUTOR emulator ready")

# --- Wrapper to extract float from emulator print ---
def safe_read_current(ammeter):
    """
    קורא את read_current() של אמולטור, לוכד את ההדפסה ומחזיר float
    """
    buffer = io.StringIO()
    old_stdout = sys.stdout
    sys.stdout = buffer

    try:
        ammeter.read_current()
    except Exception as e:
        return None
    finally:
        sys.stdout = old_stdout

    output = buffer.getvalue()
    match = re.search(r"Current:\s*([0-9.]+)A", output)
    if match:
        return float(match.group(1))
    return None

# --- Sampler ---
class Sampler:
    def __init__(self, ammeters, measurements_count=5, frequency_hz=1):
        self.ammeters = ammeters
        self.measurements_count = measurements_count
        self.frequency = frequency_hz
        self.sleep_time = 1 / frequency_hz

    def run(self):
        results = {type(ammeter).__name__.lower(): [] for ammeter in self.ammeters}

        for _ in range(self.measurements_count):
            timestamp = time.time()
            for ammeter in self.ammeters:
                current = safe_read_current(ammeter)
                ammeter_key = type(ammeter).__name__.lower()
                results[ammeter_key].append({
                    "timestamp": timestamp,
                    "value": current
                })

            time.sleep(self.sleep_time)
        return results

# --- Main execution ---
if __name__ == "__main__":
    # Start emulator threads
    threading.Thread(target=run_greenlee_emulator, daemon=True).start()
    threading.Thread(target=run_entes_emulator, daemon=True).start()
    threading.Thread(target=run_circutor_emulator, daemon=True).start()
    time.sleep(1)

    # Create ammeters
    ammeters = [
        GreenleeAmmeter(5001),
        EntesAmmeter(5002),
        CircutorAmmeter(5003)
    ]

    # Run sampler
    sampler = Sampler(ammeters, measurements_count=5, frequency_hz=1)
    raw_results = sampler.run()
    print("📊 Raw results:", raw_results)

    # --- Compute statistics ---
    stats = {}
    for ammeter_name, data in raw_results.items():
        values = [d['value'] for d in data if d['value'] is not None]
        if not values:
            stats[ammeter_name] = None
            continue
        stats[ammeter_name] = {
            "count": len(values),
            "mean": mean(values),
            "median": median(values),
            "stdev": stdev(values) if len(values) > 1 else 0,
            "min": min(values),
            "max": max(values)
        }

    # --- Save JSON ---
    run_id = datetime.now().strftime("%Y-%m-%dT%H-%M-%S")
    run_data = {
        "run_id": run_id,
        "timestamp": datetime.now().isoformat(),
        "results": raw_results,
        "statistics": stats
    }

    filename = f"results_{run_id}.json"
    with open(filename, "w") as f:
        json.dump(run_data, f, indent=4)

    print(f"\n✅ Results saved to {filename}")
    print(json.dumps(stats, indent=4))
