import zmq
import numpy as np
from PIL import Image
import io
import time

def generate_random_image(width, height):
    """生成一張隨機色彩的圖像，並返回其二進位數據。"""
    print(f"Generating random {width}x{height} image...")
    # 生成隨機顏色
    random_color = np.random.randint(0, 256, 3, dtype=np.uint8)
    # 建立 3D Numpy 陣列
    image_array = np.full((height, width, 3), random_color, dtype=np.uint8)
    
    # 使用 Pillow 將 Numpy 轉成常見格式 (例如 PNG) 
    # 這裡我們選擇 PNG 格式，因為它在 C++ 端比較容易保存
    img = Image.fromarray(image_array, 'RGB')
    
    # 將圖片保存到記憶體中的位元組流 (BytesIO)
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format='PNG')
    
    # 返回原始二進位數據
    return img_byte_arr.getvalue()

def run_server():
    # 建立 ZMQ Context
    context = zmq.Context()
    # 建立一個 REPLY 類型的 Socket
    socket = context.socket(zmq.REP)
    
    # 綁定到 IPC 地址
    # ZMQ 會在當前目錄下建立一個名為 'image_pipe' 的文件檔案
    ipc_endpoint = "ipc://image_pipe"
    socket.bind(ipc_endpoint)
    
    print(f"Python Image Server is running on {ipc_endpoint}...")

    while True:
        # 1. 接收 Request (C++ 端的請求)
        message = socket.recv_string()
        print(f"Received request: {message}")
        
        # 2. 生成圖像數據
        image_data = generate_random_image(WIDTH, HEIGHT)
        print(f"Image generated (Size: {len(image_data)} bytes).")
        
        # 3. 發送 Reply (將二進位圖像數據發送出去)
        # ZMQ 預設 recv() 和 send() 都使用位元組流
        socket.send(image_data)
        print("Image data sent.")

# 圖像尺寸
WIDTH = 640
HEIGHT = 480

if __name__ == "__main__":
    try:
        run_server()
    except KeyboardInterrupt:
        print("Server stopping...")