name=input('mời nhập tên bệnh nhân : ')
age =int(input('mời nhập tuổi bệnh nhân'))
SpO2=int(input('mời nhập nồng độ oxy bênh nhân'))
heart_rate =int(input('mời nhập nhịp tim bệnh nhân'))
medical=input('bênh nhân có bảo hiểm ý tế không (yes/no)')

if SpO2<90 or heart_rate >120:
    print('Báo động ĐỎ (Cấp cứu khẩn)')
elif (SpO2>=90 and SpO2<=95) or (heart_rate>=100 and heart_rate<120):
    print('Báo động VÀNG (Theo dõi sát)')
else:
    print('XANH (Khám thường)')

if age >0 and age < 6 and age >=80:
    print('Miễn phí khám cơ bản ')
elif medical =='yes':
    print('giảm 50% phí khám cơ bản')
else :
    print('không giảm phí khám cơ bản')
'''
Lập bảng thiết kế dữ liệu :
name:tên bênh nhân
age: tuổi bênh nhân
SpO2:nồng độ oxy bênh nhân
heart_rate:nhịp tim bệnh nhân
medical:thẻ bhyt bênh nhân
Thiết kế luồng chương trình : nhập dữ liệu - xử lý dữ liệu - phân luồng sức khoẻ - 
phân luồng phí khám - in phiếu
Thiết kế các câu hỏi input(): tên bạn là gì , bạn bao nhiêu tuổi, 
nồng độ oxy hiện tại bạn bao nhiêu, nhịp tim hiện tại bạn bao nhiêu , 
bạn có bhyt không.

'''
