# Import các thư viện cần thiết
import scipy.io as sio
import numpy as np
import matplotlib.pyplot as plt
import sounddevice as sd

# --- BƯỚC 1: TẢI VÀ ĐỌC DỮ LIỆU ---
try:
    # Tải tệp dữ liệu 'handel.mat'
    mat_data = sio.loadmat('handel.mat')
    print("Tải tệp 'handel.mat' thành công.")

    # Lấy dữ liệu âm thanh (y) và tần số lấy mẫu (Fs) từ tệp
    y = mat_data['y'].flatten()  # Lấy vector dữ liệu âm thanh và làm phẳng nó
    Fs = int(mat_data['Fs'][0, 0])  # Lấy giá trị tần số lấy mẫu,cho biết có bao nhiêu mẫu âm thanh được ghi lại mỗi giây

    # --- BƯỚC 2: HIỂU DỮ LIỆU DỰA TRÊN ĐỀ BÀI ---
    # Đề bài cho biết: Fs = 8192 mẫu/giây
    # Điều này có nghĩa là biến 'Fs' chúng ta vừa đọc sẽ có giá trị là 8192.
    # Mỗi giây của đoạn nhạc được biểu diễn bởi 8192 con số trong vector 'y'.
    print(f"Tần số lấy mẫu từ tệp: Fs = {Fs} Hz")
    
    # Tổng thời gian của đoạn âm thanh có thể được tính
    duration = len(y) / Fs
    print(f"Vector 'y' có {len(y)} mẫu.")
    print(f"Tổng thời gian của đoạn âm thanh là: {duration:.2f} giây.")

    # Đề bài cho biết: 8-bit cho mỗi mẫu
    # Điều này có nghĩa là mỗi giá trị trong vector 'y' ban đầu được lượng tử hóa
    # bằng 2^8 = 256 mức. Tuy nhiên, khi tải vào Python, các giá trị này
    # thường được chuẩn hóa về khoảng [-1.0, 1.0] dưới dạng số thực (float).
    print("Dữ liệu là 8-bit, nghĩa là mỗi mẫu có 256 mức biên độ khả dĩ.")

    # --- BƯỚC 3: PHÁT ÂM THANH ---
    print("\nĐang chuẩn bị phát âm thanh...")
    sd.play(y, Fs)
    print("Đang phát... (Vui lòng chờ cho đến khi âm thanh kết thúc)")
    sd.wait()  # Chờ cho đến khi phát xong
    print("Phát âm thanh hoàn tất.")

    # --- BƯỚC 4: VẼ BIỂU ĐỒ SÓNG ÂM ---
    # Tạo một vector thời gian để vẽ đồ thị cho đẹp
    time_vector = np.arange(len(y)) / Fs

    plt.figure(figsize=(15, 5))
    plt.plot(time_vector, y)
    plt.title('Biểu đồ sóng âm của tệp "handel.mat"')
    plt.xlabel('Thời gian (giây)')
    plt.ylabel('Biên độ')
    plt.grid(True)
    plt.show()

except FileNotFoundError:
    print("\nLỖI: Không tìm thấy tệp 'handel.mat'.")
    print("Vui lòng tải tệp và đặt nó vào cùng thư mục với script này.")