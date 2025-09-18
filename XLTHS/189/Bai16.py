import numpy as np
import matplotlib.pyplot as plt
from scipy import ndimage  # Dùng ndimage để có hàm convolve1d tiện lợi
from PIL import Image

# --- CÂU (a): TẢI VÀ HIỂN THỊ ẢNH GỐC ---
try:
    # Tải và chuyển ảnh sang ảnh xám
    lena_image_color = Image.open('C:/Users/ADMIN/Downloads/lena.jpg')
    lena_image_gray = lena_image_color.convert('L')
    lena_array = np.array(lena_image_gray)
    print("Tải ảnh Lena thành công.")

except FileNotFoundError:
    print("LỖI: Không tìm thấy tệp 'lena.tif'.")
    exit()

# --- Định nghĩa bộ lọc 1D ---
# h[n] = 1/5 * [1, 1, 1, 1, 1]
h_1d_filter = np.ones(5) / 5.0

# --- CÂU (b): LỌC 1D THEO TỪNG HÀNG ---
# Áp dụng bộ lọc 1D dọc theo trục 1 (trục hàng)
# mode='constant', cval=0.0 xử lý các pixel ở biên ảnh bằng cách coi chúng là 0
blurred_rows = ndimage.convolve1d(lena_array, h_1d_filter, axis=1, mode='constant', cval=0.0)

# --- CÂU (c): LỌC 1D THEO TỪNG CỘT ---
# Áp dụng bộ lọc 1D dọc theo trục 0 (trục cột)
blurred_cols = ndimage.convolve1d(lena_array, h_1d_filter, axis=0, mode='constant', cval=0.0)

# --- CÂU (d): LỌC THEO CỘT LÊN KẾT QUẢ CỦA CÂU (b) ---
# Lấy ảnh đã làm mờ theo hàng (result of part b)
# và tiếp tục làm mờ nó theo cột
blurred_rows_then_cols = ndimage.convolve1d(blurred_rows, h_1d_filter, axis=0, mode='constant', cval=0.0)

# --- HIỂN THỊ TẤT CẢ KẾT QUẢ ---
plt.figure(figsize=(12, 12))

# (a) Ảnh gốc
plt.subplot(2, 2, 1)
plt.imshow(lena_array, cmap='gray')
plt.title('(a) Ảnh gốc Lena')
plt.axis('off')

# (b) Làm mờ theo hàng
plt.subplot(2, 2, 2)
plt.imshow(blurred_rows, cmap='gray')
plt.title('(b) Làm mờ theo hàng (Horizontal Blur)')
plt.axis('off')

# (c) Làm mờ theo cột
plt.subplot(2, 2, 3)
plt.imshow(blurred_cols, cmap='gray')
plt.title('(c) Làm mờ theo cột (Vertical Blur)')
plt.axis('off')

# (d) Làm mờ hàng rồi tới cột
plt.subplot(2, 2, 4)
plt.imshow(blurred_rows_then_cols, cmap='gray')
plt.title('(d) Làm mờ hàng rồi tới cột')
plt.axis('off')

plt.tight_layout()
plt.show()