import numpy as np
import scipy.io as sio
import sounddevice as sd
import matplotlib.pyplot as plt
import time

# Hàm reverb của Bài 19 (để so sánh)
def reverb_19(x_input, Fs, tau_ms, a):
    tau_s = tau_ms / 1000.0
    D = int(round(tau_s * Fs))
    x_normalized = x_input.astype(np.float32) / np.max(np.abs(x_input))
    y_output = np.zeros_like(x_normalized)
    for n in range(len(x_normalized)):
        if n < D:
            y_output[n] = x_normalized[n]
        else:
            y_output[n] = x_normalized[n] + a * y_output[n - D]
    max_val = np.max(np.abs(y_output))
    if max_val > 0: y_output /= max_val
    return y_output

# Hàm reverb của Bài 50 (câu b)
def reverb_50(x_input, Fs, tau_ms, a):
    """Cài đặt bộ tạo vang y[n] = x[n-D] + a*y[n-D]"""
    tau_s = tau_ms / 1000.0
    D = int(round(tau_s * Fs))
    print(f"Thực thi câu 50 với τ = {tau_ms} ms, D = {D} mẫu.")
    
    x_normalized = x_input.astype(np.float32) / np.max(np.abs(x_input))
    y_output = np.zeros_like(x_normalized)
    
    for n in range(len(x_normalized)):
        # Chỉ khi n >= D thì x[n-D] và y[n-D] mới tồn tại
        if n >= D:
            y_output[n] = x_normalized[n - D] + a * y_output[n - D]
            
    max_val = np.max(np.abs(y_output))
    if max_val > 0: y_output /= max_val
    return y_output

# --- Thực thi câu (c) ---
Fs = 8192
a = 0.7
tau_ms = 100 # Chọn một độ trễ để minh họa, ví dụ 100ms
D = int(round((tau_ms/1000.0) * Fs))

# Tạo tín hiệu xung
N = 4 * D # Độ dài đủ để thấy vài tiếng vang
impulse = np.zeros(N)
impulse[0] = 1.0

# Lấy đáp ứng xung
h_19 = reverb_19(impulse, Fs, tau_ms, a)
h_50 = reverb_50(impulse, Fs, tau_ms, a)

# Vẽ đồ thị
plt.figure(figsize=(12, 6))
plt.stem(h_19, linefmt='b-', markerfmt='bo', basefmt=' ', label='Đáp ứng xung Bài 19 (y[n]=x[n]+ay[n-D])')
plt.stem(h_50, linefmt='r:', markerfmt='rx', basefmt=' ', label='Đáp ứng xung Bài 50 (y[n]=x[n-D]+ay[n-D])')
plt.title(f'So sánh Đáp ứng xung (a={a}, D={D})')
plt.xlabel('Mẫu (n)')
plt.ylabel('Biên độ')
plt.legend()
plt.grid(True)
plt.show()

# --- Thực thi câu (d) ---
# Tải tệp handel.mat
try:
    mat_data = sio.loadmat('handel.mat')
    handel_audio = mat_data['y'].flatten()
    Fs = int(mat_data['Fs'][0, 0])
except FileNotFoundError:
    print("LỖI: Không tìm thấy tệp 'handel.mat'.")
    exit()

print("\n--- Thực nghiệm với τ = 100 ms ---")

# Áp dụng bộ lọc bài 19
y_19 = reverb_19(handel_audio, Fs, tau_ms=100, a=0.7)
print("Đang phát âm thanh từ bộ lọc Bài 19 (âm thanh gốc phát ngay lập tức)...")
sd.play(y_19, Fs)
sd.wait()
time.sleep(1)

# Áp dụng bộ lọc bài 50
y_50 = reverb_50(handel_audio, Fs, tau_ms=100, a=0.7)
print("Đang phát âm thanh từ bộ lọc Bài 50 (có độ trễ 'pre-delay')...")
sd.play(y_50, Fs)
sd.wait()