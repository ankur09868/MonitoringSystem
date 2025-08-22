import psutil
import socket
import requests
import time

API_URL = "http://127.0.0.1:1001/api/system-data/"  # Django endpoint

def collect_system_info():
    info = {
        "hostname": socket.gethostname(),
        "cpu_percent": psutil.cpu_percent(interval=1),
        "total_memory": psutil.virtual_memory().total,
        "used_memory": psutil.virtual_memory().used,
        "memory_percent": psutil.virtual_memory().percent
    }
    return info

def collect_processes():

    # 1. Initialize CPU measurement for all processes
    for proc in psutil.process_iter():
        try:
            proc.cpu_percent(interval=None)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    # 2. Small sleep to allow CPU % calculation
    time.sleep(0.5)  # only 0.5 second delay total

    # 3. Collect process info with updated CPU %
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'ppid', 'memory_percent']):
        try:
            pinfo = proc.info
            pinfo['cpu_percent'] = proc.cpu_percent(interval=None)
            processes.append(pinfo)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return processes

def send_data():
    print("Sending System Info ...")
    data = collect_system_info()
    data['processes'] = collect_processes()
    
    try:
        response = requests.post(API_URL, json=data)
        print(response.json())
    except requests.exceptions.RequestException as e:
        print("Error sending data:", e)

if __name__ == "__main__":
    send_data()
