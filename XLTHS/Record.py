import soundfile as sf 
import matplotlib.pyplot as plt 
import numpy as np 

data_8k, fs_8k = sf.read('C:/Users/ADMIN/Documents/Audacity/Giongnoi_8kHz.wav')
data_16k, fs_16k = sf.read('C:/Users/ADMIN/Documents/Audacity/Giongnoi_16kHz.wav')
data_44k, fs_44k = sf.read('C:/Users/ADMIN/Documents/Audacity/Giongnoi_44kHz.wav')

#data_*: tập hợp các con số ghi lại độ cao thấp của giọng nói tại từng thời điểm (biên độ) => trục y trên tọa độ
#fs_*: tần số lấy mẫu của file, số giá trị trong tập data_*

print(f"[Tín hiệu 8 kHz] Số mẫu: {len(data_8k)}")
print(f"[Tín hiệu 16 kHz] Số mẫu: {len(data_16k)}")
print(f"[Tín hiệu 44.1 kHz] Số mẫu: {len(data_44k)}")

time_axis_8k = np.arange(len(data_8k)) / fs_8k
time_axis_16k = np.arange(len(data_16k)) / fs_16k
time_axis_44k = np.arange(len(data_44k)) / fs_44k
#time_axis_*: thời điểm tương ứng với từng biên độ data_* => trục x 
#Gỉa sử máy thu âm lấy mẫu 8 lần (f) trong 1 giây, => 0.125s nó lại ghi nhận 1 giá trị
plt.figure(figsize=(10,8)) #Tạo 1 hình vẽ với chiều rộng 10 inch, chiều cao 8 inch

plt.subplot(3, 1, 1) #(số hàng, số cột, vị trí)
#Chia hình thành 1 lưới 3 hàng 1 cột, chọn ô thứ nhất để vẽ đồ thị 
plt.plot(time_axis_44k, data_44k, 'b-', linewidth = 0.5)
#Vẽ đồ thị đường với x: time_axits, y: data, định dạng: b là màu xanh lam - là nét liền, độ rộng 0.5
plt.title('Tín hiệu giọng nói - Tần số lấy mẫu 44.1 kHz')
plt.ylabel('Biên độ') #Đặt nhãn trục y
plt.grid(True, linestyle='--', alpha=0.7) #Bật lưới

plt.subplot(3, 1, 2)
plt.plot(time_axis_16k, data_16k, 'r-', linewidth=0.5)
plt.title('Tín hiệu giọng nói - Tần số lấy mẫu 16 kHz')
plt.ylabel('Biên độ')
plt.grid(True, linestyle='--', alpha=0.7)

plt.subplot(3, 1, 3)
plt.plot(time_axis_8k, data_8k, 'g-', linewidth=0.5)
plt.title('Tín hiệu giọng nói - Tần số lấy mẫu 8 kHz')
plt.xlabel('Thời gian (giây)') # Chỉ trục x của đồ thị cuối cùng có nhãn
plt.ylabel('Biên độ')
plt.grid(True, linestyle='--', alpha=0.7)

plt.tight_layout() #Điều chỉnh tự động
plt.show() #hiển thị cửa số chứa tất cả các đồ thị đã vẽ

plt.figure(figsize=(12, 6)) #Tạo 1 hình mới 
plt.plot(time_axis_44k, data_44k, 'b-', label='44.1 kHz', linewidth=0.8, alpha=0.8)
plt.plot(time_axis_16k, data_16k, 'r-', label='16 kHz', linewidth=0.8, alpha=0.8)
plt.plot(time_axis_8k, data_8k, 'g-', label='8 kHz', linewidth=1.2) # Tô đậm 8kHz đ
#Vẽ cả 3 đường lên cùng 1 hệ trục tọa độ 
#label='44.1 kHz': gán nhãn cho đường vẽ, nhãn được hiển thị trong chú thích 
#linewidth=1.2: Tô đậm đường 8kHz để nó nổi bật so với hai đường kia, vì nó có ít dữ liệu điểm nhất

plt.title('So sánh 3 tín hiệu giọng nói trên cùng một trục thời gian')
plt.xlabel('Thời gian (giây)')
plt.ylabel('Biên độ')
plt.legend(loc='upper right') # Hiển thị hộp chú thích để phân biệt các đường vẽ dựa trên tham số label đã khai báo 
#loc='upper right': Đặt vị trí của legend ở góc trên bên phải đồ thị
plt.grid(True, linestyle='--', alpha=0.7)
# plt.xlim([0, 1]) # Phóng to một đoạn để thấy rõ sự khác biệt
plt.tight_layout()
plt.show()