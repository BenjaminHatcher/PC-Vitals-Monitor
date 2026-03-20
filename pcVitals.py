import psutil
import time

print("--- DEBUG: Script has started! ---")

def run_monitor():
    print("--- PC Vital Signs Monitor Started ---")
    print("Press Ctrl+C to stop.\n")

    try:
        while True:
            cpu_usage = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()

            output = f"CPU: {cpu_usage}%    RAM: {memory.percent}%"
            print(output)

            time.sleep(2);
    except KeyboardInterrupt:
        print("\nMonitoring stopped by user")

if __name__ == "__main__":
    run_monitor()
    
