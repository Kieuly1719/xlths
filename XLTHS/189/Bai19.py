import numpy as np
import scipy.io as sio
import sounddevice as sd
import time

def apply_reverb(x_input, Fs, tau_ms, a):
    """
    Áp dụng hiệu ứng vang (reverberation) lên tín hiệu âm thanh.
    
    Args:
        x_input (np.array): Tín hiệu âm thanh đầu vào.
        Fs (int): Tần số lấy mẫu.
        tau_ms (float): Độ trễ τ tính bằng mili-giây.
        a (float): Hệ số suy giảm.
        
    Returns:
        np.array: Tín hiệu âm thanh đầu ra với hiệu ứng vang.
    """
    # Bước 1: Tính toán độ trễ D (số mẫu)
    tau_s = tau_ms / 1000.0  # Đổi ms sang giây
    D = int(round(tau_s * Fs))
    print(f"Với τ = {tau_ms} ms, độ trễ D = {D} mẫu.")
    
    # Chuẩn hóa tín hiệu đầu vào về dạng float trong khoảng [-1, 1]
    # Tệp handel.mat là 8-bit, giá trị từ -128 đến 127
    x_normalized = x_input.astype(np.float32) / 128.0
    
    # Khởi tạo mảng y (tín hiệu đầu ra) bằng các số 0
    y_output = np.zeros_like(x_normalized)
    
    # Bước 2: Áp dụng phương trình sai phân y[n] = x[n] + a*y[n-D]
    for n in range(len(x_normalized)):
        if n < D:
            # Nếu chưa đủ mẫu để lấy trễ, đầu ra bằng đầu vào
            y_output[n] = x_normalized[n]
        else:
            # Áp dụng công thức đệ quy
            y_output[n] = x_normalized[n] + a * y_output[n - D]
            
    # Chuẩn hóa tín hiệu đầu ra để tránh bị rè/vỡ tiếng (clipping)
    max_val = np.max(np.abs(y_output))
    if max_val > 1.0:
        y_output /= max_val
        
    return y_output

# --- CHƯƠNG TRÌNH CHÍNH ---

# Tải tệp handel.mat
try:
    mat_data = sio.loadmat('handel.mat')
    x = mat_data['y'].flatten()
    Fs = int(mat_data['Fs'][0, 0])
except FileNotFoundError:
    print("LỖI: Không tìm thấy tệp 'handel.mat'. Vui lòng tải về.")
    exit()

# --- Câu (a) ---
y_a = apply_reverb(x, Fs, tau_ms=50, a=0.7)
print("\nĐang phát âm thanh câu (a) với τ = 50 ms...")
sd.play(y_a, Fs)
sd.wait()
print("Nhận xét (a): Âm thanh có tiếng vang ngắn, tạo cảm giác như trong một căn phòng nhỏ, hơi 'kim loại'.")
time.sleep(1) # Chờ 1 giây

# --- Câu (b) ---
y_b = apply_reverb(x, Fs, tau_ms=100, a=0.7)
print("\nĐang phát âm thanh câu (b) với τ = 100 ms...")
sd.play(y_b, Fs)
sd.wait()
print("Nhận xét (b): Tiếng vang rõ ràng hơn, có độ trễ vừa phải, âm thanh nghe có chiều sâu hơn, giống trong một hội trường.")
time.sleep(1)

# --- Câu (c) ---
y_c = apply_reverb(x, Fs, tau_ms=500, a=0.7)
print("\nĐang phát âm thanh câu (c) với τ = 500 ms...")
sd.play(y_c, Fs)
sd.wait()
print("Nhận xét (c): Độ trễ rất dài, nghe rõ từng tiếng vọng riêng biệt (echo) thay vì hòa vào nhau thành tiếng vang (reverb). Hiệu ứng này giống như tiếng vọng lại trong hẻm núi.")

# --- Câu (d) ---
print("\n--- Trả lời câu (d) ---")
print("Âm thanh tự nhiên nhất thường phụ thuộc vào ngữ cảnh. Tuy nhiên, trong 3 trường hợp trên, τ = 100 ms (câu b) thường được coi là tạo ra hiệu ứng vang dễ chịu và tự nhiên nhất cho một đoạn nhạc.")