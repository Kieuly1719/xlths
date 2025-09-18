import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
from PIL import Image

# --- TẢI ẢNH LENA ---
try:
    # Tải và chuyển ảnh sang ảnh xám
    lena_image_color = Image.open('C:/Users/ADMIN/Downloads/lena.jpg')
    lena_image_gray = lena_image_color.convert('L')
    lena_array = np.array(lena_image_gray, dtype=float)
    print("Tải ảnh Lena thành công.")

except FileNotFoundError:
    print("LỖI: Không tìm thấy tệp 'lena.tif'. Vui lòng tải về.")
    exit()

# --- CÂU (a): ÁP DỤNG BỘ LỌC LAPLACIAN ---
laplacian_kernel = np.array([
    [0, 1, 0],
    [1, -4, 1],
    [0, 1, 0]
])
laplacian_image = signal.convolve2d(lena_array, laplacian_kernel, mode='same', boundary='symm')

# --- CÂU (b): ĐÁP ỨNG XUNG MỚI ---
# Từ phân tích toán học, ta có kernel làm sắc nét (edge-enhancement)
sharpen_kernel = np.array([
    [0, -1, 0],
    [-1, 5, -1],
    [0, -1, 0]
])

# --- CÂU (c): ÁP DỤNG BỘ LỌC LÀM SẮC NÉT ---
sharpened_image = signal.convolve2d(lena_array, sharpen_kernel, mode='same', boundary='symm')

# --- HIỂN THỊ KẾT QUẢ ---
plt.figure(figsize=(18, 6))

# Ảnh gốc
plt.subplot(1, 3, 1)
plt.imshow(lena_array, cmap='gray')
plt.title('Ảnh gốc Lena')
plt.axis('off')

# (a) Ảnh sau khi lọc Laplacian
plt.subplot(1, 3, 2)
plt.imshow(np.abs(laplacian_image), cmap='gray')
plt.title('(a) Lọc Laplacian (Phát hiện cạnh)')
plt.axis('off')

# (c) Ảnh sau khi tăng cường cạnh
plt.subplot(1, 3, 3)
# Cần clip giá trị pixel về khoảng [0, 255] để hiển thị đúng
sharpened_image_display = np.clip(sharpened_image, 0, 255)
plt.imshow(sharpened_image_display, cmap='gray')
plt.title('(c) Ảnh tăng cường cạnh (Làm sắc nét)')
plt.axis('off')

plt.tight_layout()
plt.show()