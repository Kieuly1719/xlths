import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
from PIL import Image

# --- CÂU (a): TẢI VÀ HIỂN THỊ ẢNH LENA ---
try:
    # Tải ảnh, PIL tự động xử lý các định dạng như .tif, .png, .jpg
    lena_image_color = Image.open('C:/Users/ADMIN/Downloads/lena.jpg')
    
    # Chuyển ảnh sang ảnh xám để xử lý
    lena_image_gray = lena_image_color.convert('L')
    
    # Chuyển ảnh thành mảng numpy để tính toán
    lena_array = np.array(lena_image_gray)
    
    print("Tải ảnh Lena thành công.")

except FileNotFoundError:
    print("LỖI: Không tìm thấy tệp 'lena.tif'.")
    print("Vui lòng tải ảnh và đặt nó vào cùng thư mục với script này.")
    exit()

# --- CÂU (b): LỌC ẢNH VỚI BỘ LỌC 3x3 ---
# Giả sử bộ lọc h[m, n] từ (2.75) là một bộ lọc làm sắc nét (sharpening)
# Đây là một kernel 3x3 phổ biến
h_sharpen = np.array([
    [ 0, -1,  0],
    [-1,  5, -1],
    [ 0, -1,  0]
])

# Áp dụng phép tích chập 2D (convolution)
# mode='same' đảm bảo ảnh đầu ra có cùng kích thước với ảnh đầu vào
# boundary='fill', fillvalue=0 tương ứng với "zero boundary conditions"
sharpened_lena = signal.convolve2d(lena_array, h_sharpen, mode='same', boundary='fill', fillvalue=0)

# --- CÂU (c): LỌC ẢNH VỚI BỘ LỌC TRUNG BÌNH 5x5 ---
# Tạo bộ lọc h[m, n] = 1/25 cho -2 <= m, n <= 2
# Đây là một bộ lọc trung bình (averaging filter) 5x5
h_blur = np.ones((5, 5)) / 25.0

# Áp dụng phép tích chập 2D
blurred_lena = signal.convolve2d(lena_array, h_blur, mode='same', boundary='fill', fillvalue=0)

# --- HIỂN THỊ TẤT CẢ KẾT QUẢ ---
plt.figure(figsize=(18, 6))

# Hiển thị ảnh gốc
plt.subplot(1, 3, 1)
plt.imshow(lena_array, cmap='gray')
plt.title('Ảnh gốc Lena')
plt.axis('off')

# Hiển thị ảnh sau khi làm sắc nét
plt.subplot(1, 3, 2)
plt.imshow(sharpened_lena, cmap='gray')
plt.title('(b) Lọc làm sắc nét 3x3')
plt.axis('off')

# Hiển thị ảnh sau khi làm mờ
plt.subplot(1, 3, 3)
plt.imshow(blurred_lena, cmap='gray')
plt.title('(c) Lọc trung bình 5x5')
plt.axis('off')

plt.show()