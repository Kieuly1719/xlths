import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
from PIL import Image

# --- CÂU (a): TẢI VÀ HIỂN THỊ ẢNH LENA ---
try:
    # Tải và chuyển ảnh sang ảnh xám
    lena_image_color = Image.open('C:/Users/ADMIN/Downloads/lena.jpg')
    lena_image_gray = lena_image_color.convert('L')
    lena_array = np.array(lena_image_gray, dtype=float) # Chuyển sang float để tính toán
    print("Tải ảnh Lena thành công.")

except FileNotFoundError:
    print("LỖI: Không tìm thấy tệp 'lena.tif'. Vui lòng tải về.")
    exit()

# --- CÂU (b): ÁP DỤNG BỘ LỌC SOBEL X (PHÁT HIỆN CẠNH DỌC) ---
# Đây là kernel Sobel để dò gradient theo trục X
sobel_x_kernel = np.array([
    [1, 0, -1],
    [2, 0, -2],
    [1, 0, -1]
])

# Áp dụng tích chập 2D
filtered_image_x = signal.convolve2d(lena_array, sobel_x_kernel, mode='same', boundary='symm')

# --- CÂU (c): ÁP DỤNG BỘ LỌC SOBEL Y (PHÁT HIỆN CẠNH NGANG) ---
# Đây là kernel Sobel để dò gradient theo trục Y
sobel_y_kernel = np.array([
    [ 1,  2,  1],
    [ 0,  0,  0],
    [-1, -2, -1]
])

# Áp dụng tích chập 2D
filtered_image_y = signal.convolve2d(lena_array, sobel_y_kernel, mode='same', boundary='symm')

# --- HIỂN THỊ KẾT QUẢ ---
plt.figure(figsize=(15, 10))

# Ảnh gốc
plt.subplot(2, 2, 1)
plt.imshow(lena_array, cmap='gray')
plt.title('(a) Ảnh gốc Lena')
plt.axis('off')

# Ảnh sau khi lọc Sobel X
plt.subplot(2, 2, 2)
plt.imshow(np.abs(filtered_image_x), cmap='gray')
plt.title('(b) Kết quả lọc Sobel X (Phát hiện cạnh dọc)')
plt.axis('off')

# Ảnh sau khi lọc Sobel Y
plt.subplot(2, 2, 3)
plt.imshow(np.abs(filtered_image_y), cmap='gray')
plt.title('(c) Kết quả lọc Sobel Y (Phát hiện cạnh ngang)')
plt.axis('off')

# Thêm: Kết hợp cả hai để có biên độ cạnh tổng thể
edge_magnitude = np.sqrt(filtered_image_x**2 + filtered_image_y**2)
plt.subplot(2, 2, 4)
plt.imshow(edge_magnitude, cmap='gray')
plt.title('Biên độ cạnh tổng thể (kết hợp b và c)')
plt.axis('off')

plt.tight_layout()
plt.show()