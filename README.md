# zmq-python-cpp-image-transfer_sample

這是一個示範如何利用 ZeroMQ (IPC 模式) 讓 Python 傳送影像資料至 C++ 的極簡範例。此範例非常適合作為跨語言且對延遲要求有一定標準的專案基礎（例如機器視覺處理中，Python 負責接收模型推理結果或相機影像，並傳給 C++ 渲染與整合）。

## 目錄結構
- `image_server.py`: Python 伺服器，模擬相機不斷產生隨機色彩的圖像（透過 Numpy 和 Pillow），並利用 ZMQ IPC `image_pipe` 廣播/回應二進位流 (BytesIO)。
- `cpp/image_client.cpp`: C++ 客戶端，透過 `cppzmq` 連接 IPC 管道，接收圖片位元組並寫入本機端的 `received_image.png` 檔案。
- `cpp/CMakeLists.txt`: C++ 原生編譯配置。
- `requirements.txt`: Python 相依套件 (Pillow, numpy, pyzmq)。

## 環境需求
- **macOS / Linux** 系統 (因為我們使用 `ipc://`，Windows 未支援完整 IPC 檔案 Socket，可改用 `tcp://`)
- **Python 3** (建議 3.10 以上)
- **CMake** (3.15+) 與 C++17 編譯器 (Apple Clang / GCC)
- **ZeroMQ** 開發庫 (macOS 可透過 `brew install zeromq` 安裝)

## 安裝與執行測試

### 1. Python 伺服器端
在 `ZMQ_sample` 目錄下建立虛擬環境並安裝相依套件：
```bash
# 建立並進入虛擬環境
python3 -m venv venv
source venv/bin/activate

# 安裝套件
pip install -r requirements.txt

# 啟動伺服器
python image_server.py
```
> 伺服器會開始等待請求，當接收到來自 C++ 的請求時，會即時產生一張隨機顏色的 `.png` 陣列傳送過去。

### 2. C++ 客戶端 (需開啟另一個終端機)
保持 Python 伺服器運作，在新的終端機視窗中（請確保也在 `ZMQ_sample` 目錄底下）：
```bash
# 建立並進入 cpp 編譯目錄
cd cpp
cmake .
make

# 執行客戶端
./image_client
```
> 客戶端會連接 `../image_pipe`，發送一次請求，接收到二進位圖片後會印出位元組數，並將圖片存於 `cpp/received_image.png`。

---
## 開發注意事項
1. 此範例採用的是 REQ/REP (請求-回應) 模式。如果需要做到 30 FPS 的持續影像串流傳輸，建議將 ZMQ 模式改為 PUB/SUB (發布-訂閱)。
2. 本地記憶體傳輸如果追求極致速度，可使用 `inproc://`，但它限制在同一程序的執行緒間。`ipc://` 是跨程序最快的方式。
