import struct
import socket
import time

HOST = '192.168.1.10'
PORT = 7
WINDOW_SIZE = 4096
ARRAY_SIZE = 1460  # 2038 максимум может влезить в окно 4096 (1460 - один пакет TCP/IP-Ethernet)
ARRAY_ELEM = 254

CLIENT_SOCKET = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
CLIENT_SOCKET.connect((HOST, PORT))

# Заполняем массив
array = [ARRAY_ELEM] * ARRAY_SIZE

# Локальная проверка
checking_array = [(x + 1) % 256 for x in array]  # учтём переполнение 255->0

# ОТПРАВКА: упаковываем как беззнаковые байты (B = unsigned char)
#start_time = time.perf_counter()
packed_data = struct.pack(f'{ARRAY_SIZE}B', *array)
CLIENT_SOCKET.send(packed_data)
start_time = time.perf_counter()
print('DATA SENT TO SERVER')

# ПОЛУЧЕНИЕ ОТВЕТА
response_data = CLIENT_SOCKET.recv(WINDOW_SIZE)
if not response_data:
    print('(X) CANNOT ACCEPT DATA FROM SERVER')
else:
    # Распаковываем обработанные данные
    response = list(struct.unpack(f'{len(response_data)}B', response_data))
    end_time = time.perf_counter()

    # Проверяем
    if response == checking_array[:len(response)]:
        print('DATA HAS BEEN PROCESSED SUCCESSFULLY')
    else:
        print('DATA CORRUPTED')

    # Статистика
    ENTIRE_TIME = end_time - start_time
    print(f"Время передачи: {ENTIRE_TIME:.6f} seconds")
    print(f"Размер данных: {len(response)} байт")
   #print(f"Скорость: {len(response) * 8 / ENTIRE_TIME:.2f} bps")
    print(f"Скорость: {len(response) / ENTIRE_TIME / 1024 / 1024:.6f} Mb/s")

CLIENT_SOCKET.close()