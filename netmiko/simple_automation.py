import os
from netmiko import ConnectHandler
from netmiko.exceptions import (
    NetmikoTimeoutException, 
    NetmikoAuthenticationException,
)
from datetime import datetime
from getpass import getpass

host = input("host: ")
username = input("username: ")
password = getpass("password: ")

device = {
    "host": host,
    "username": username,
    "password": password,
    "device_type": "huawei"
}

time_stamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
try:
    connection = ConnectHandler(**device)
    connection.send_command("screen-length 0 temporary")
    disp_curr = connection.send_command("display current-configuration")

    folder = "backups"
    os.makedirs(folder, exist_ok=True)

    filename = f"{host}_{time_stamp}.txt"
    file_path = os.path.join(folder, filename)
    
    with open(file_path, 'w', encoding="utf-8") as f:
        f.write(disp_curr)
        print(f"Saved to: {file_path}")

except NetmikoTimeoutException:
    print(f"Device {host} not reachable.")
except NetmikoAuthenticationException:
    print(f"Authentication failed for {host}.")

finally:
    if connection:
        connection.disconnect()