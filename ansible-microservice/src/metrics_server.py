from prometheus_client import start_http_server, Gauge
import time
import os

# Метрика, которая показывает тип хоста
host_type = Gauge("host_type_info", "Type of host: vm, container, or physical", ["type"])

def detect_host_type():
    # Проверим контейнер
    if os.path.exists("/.dockerenv") or os.path.exists("/run/.containerenv"):
        return "container"

    # Проверим виртуализацию
    try:
        with open("/sys/class/dmi/id/product_name") as f:
            prod = f.read().lower()
            if "virtual" in prod or "vmware" in prod or "qemu" in prod:
                return "vm"
    except:
        pass

    return "physical"

if __name__ == "__main__":
    # Запускаем HTTP сервер на 8080 порту
    start_http_server(8080)
    while True:
        t = detect_host_type()
        host_type.labels(type=t).set(1)
        time.sleep(10)
