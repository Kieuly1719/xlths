import numpy as np
import matplotlib.pyplot as plt
from scipy import ndimage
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

# --- CÂU (a): ĐÁP ỨNG XUNG ---
# Từ phân tích, ta có đáp ứng xung là [1, -2, 1]
impulse_response_h = np.array([1, -2, 1])

# --- CÂU (b): XỬ LÝ THEO TỪNG HÀNG ---
# Áp dụng tích chập 1D dọc theo trục 1 (hàng)
processed_rows = ndimage.convolve1d(lena_array, impulse_response_h, axis=1, mode='constant', cval=0.0)

# --- CÂU (c): XỬ LÝ THEO TỪNG CỘT ---
# Áp dụng tích chập 1D dọc theo trục 0 (cột)
processed_cols = ndimage.convolve1d(lena_array, impulse_response_h, axis=0, mode='constant', cval=0.0)

# --- HIỂN THỊ KẾT QUẢ ---
plt.figure(figsize=(18, 6))

# Ảnh gốc
plt.subplot(1, 3, 1)
plt.imshow(lena_array, cmap='gray')
plt.title('Ảnh gốc Lena')
plt.axis('off')

# Ảnh xử lý theo hàng
plt.subplot(1, 3, 2)
plt.imshow(np.abs(processed_rows), cmap='gray')
plt.title('(b) Xử lý theo hàng (Phát hiện cạnh dọc)')
plt.axis('off')

# Ảnh xử lý theo cột
plt.subplot(1, 3, 3)
plt.imshow(np.abs(processed_cols), cmap='gray')
plt.title('(c) Xử lý theo cột (Phát hiện cạnh ngang)')
plt.axis('off')

plt.tight_layout()
plt.show()