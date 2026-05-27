# (1) PHÂN TÍCH LỖI

# Luồng thực thi if-elif-else:
# Python sẽ kiểm tra điều kiện từ trên xuống dưới.
# Khi gặp điều kiện đúng đầu tiên,
# chương trình sẽ chạy khối đó và bỏ qua các điều kiện còn lại.

# Code cũ:
# if heart_rate > 100:
#     -> TRUE với 135
#
# Vì điều kiện này đúng nên hệ thống lập tức phân loại YELLOW
# và bỏ qua elif heart_rate > 120: dù 135 thuộc mức RED.

# Nguyên nhân lỗi:
# Điều kiện >100 được đặt trước >120.
# Đây là lỗi logic.

# (2) CODE ĐÃ SỬA

print('--- EMERGENCY TRIAGE SYSTEM ---')
heart_rate = int(input("Enter patient's heart rate (bpm): "))
if heart_rate > 120:
    print('Priority: RED - Critical condition! Immediate action required.')
elif heart_rate > 100:
    print('Priority: YELLOW - Abnormal. Monitor closely.')
elif heart_rate < 60:
    print('Priority: BLUE - Bradycardia. Require ultrasound.')
else:
    print('Priority: GREEN - Stable. Please wait in the lobby.')

print('\nTriage process completed.')