#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <zmq.hpp> // 建議使用cppzmq這個高階wrapper

int main() {
    // 建立 ZMQ Context
    zmq::context_t context(1);
    
    // 建立一個 REQUEST 類型的 Socket
    zmq::socket_t socket(context, ZMQ_REQ);
    
    // 連接到與 Python 伺服器相同的 IPC 地址
    const std::string ipc_endpoint = "ipc://image_pipe";
    std::cout << "C++ Client connecting to " << ipc_endpoint << "..." << std::endl;
    socket.connect(ipc_endpoint);

    // 1. 發送請求
    std::string request_msg = "REQUEST_IMAGE";
    zmq::message_t request(request_msg.size());
    memcpy(request.data(), request_msg.data(), request_msg.size());
    
    std::cout << "Sending request..." << std::endl;
    socket.send(request, zmq::send_flags::none);

    // 2. 接收回應 (圖像二進位數據)
    std::cout << "Waiting for image data..." << std::endl;
    zmq::message_t reply;
    socket.recv(reply, zmq::recv_flags::none);

    // 獲取數據指針和尺寸
    const void* image_data = reply.data();
    size_t image_size = reply.size();

    std::cout << "Received image data: " << image_size << " bytes." << std::endl;

    // 3. 檔案存取: 將二進位數據寫入檔案 (例如 saved_image.png)
    const std::string filename = "received_image.png";
    std::ofstream output_file(filename, std::ios::binary);
    
    if (!output_file.is_open()) {
        std::cerr << "Error: Could not open " << filename << " for writing." << std::endl;
        return 1;
    }
    
    // 這裡我們直接寫入 raw 數據，因為 Python 已經幫我們將 Numpy 
    // 轉成了 PNG 格式的二進位流
    output_file.write(static_cast<const char*>(image_data), image_size);
    output_file.close();

    std::cout << "Image successfully saved as " << filename << std::endl;

    return 0;
}