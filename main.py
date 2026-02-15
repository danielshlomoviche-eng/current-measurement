import threading
import time
import json
from datetime import datetime
from statistics import mean, median, stdev

from Ammeters.Circutor_Ammeter import CircutorAmmeter
from Ammeters.Entes_Ammeter import EntesAmmeter
from Ammeters.Greenlee_Ammeter import GreenleeAmmeter

from ammeter_factory import AmmeterFactory
from sampler import Sampler

# --- Emulator functions ---
def run_greenlee_emulator():
    greenlee = GreenleeAmmeter(5001)
    greenlee.start_server()
    print("✅ Greenlee emulator running on port 5001")

def run_entes_emulator():
    entes = EntesAmmeter(5002)
    entes.start_server()
    print("✅ ENTES emulator running on port 5002")

def run_circutor_emulator():
    circutor = CircutorAmmeter(5003)
    circutor.start_server()
    print("✅ CIRCUTOR emulator running on port 5003")


if __name__ == "__main__":
    print("⏳ Starting emulators...")

    # Start emulators in threads
    threading.Thread(target=run_greenlee_emulator, daemon=True).start()
    threading.Thread(target=run_entes_emulator, daemon=True).start()
    threading.Thread(target=run_circutor_emulator, daemon=True).start()

    time.sleep(5)  # wait for servers to be ready

    # --- Factory and Sampler setup ---
    factory = AmmeterFactory("config/config.yaml")
    ammeters = factory.create_ammeters()
    sampling_config = factory.config["testing"]["sampling"]
    sampler = Sampler(ammeters, sampling_config)

    # --- Run Sampler ---
    print("📊 Running sampler...")
    raw_results = sampler.run()

    # --- Debug: check raw sampler output ---
    print("Raw results from sampler:")
    print(json.dumps(raw_results, indent=4))

    # --- Organize results per ammeter ---
    results = {}
    for ammeter_name, measurements in raw_results.items():
        results[ammeter_name] = []
        for m in measurements:
            # --- Flexible extraction of current ---
            current_value = None

            # 1. If 'current' exists at top level
            if 'current' in m:
                current_value = m['current']
            # 2. If 'value' exists at top level
            elif 'value' in m:
                current_value = m['value']
            # 3. If 'measurement' dict contains 'current'
            elif 'measurement' in m and isinstance(m['measurement'], dict):
                current_value = m['measurement'].get('current')
            # 4. Add more rules here if needed for other nested formats

            results[ammeter_name].append({
                'timestamp': m.get('timestamp', time.time()),
                'value': current_value
            })

    # --- Compute statistics per ammeter ---
    stats = {}
    for ammeter_name, data in results.items():
        values = [entry['value'] for entry in data if entry['value'] is not None]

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

    # --- Create run metadata ---
    run_id = datetime.now().strftime("%Y-%m-%dT%H-%M-%S")
    run_data = {
        "run_id": run_id,
        "timestamp": datetime.now().isoformat(),
        "config": sampling_config,
        "results": results,
        "statistics": stats
    }

    # --- Save to JSON file ---
    filename = f"result/results_{run_id}.json"
    with open(filename, "w") as f:
        json.dump(run_data, f, indent=4)

    print(f"\n✅ Sampling completed. Results saved to {filename}")
    print(json.dumps(stats, indent=4))

