# E05【單一模組｜MPU6050】手機怎麼知道你轉了螢幕？
# 生活情境：手機裡也有加速度計，靠「重力在哪一軸」判斷你直拿或橫拿。
# 學到：import 自己的模組、讀感測器、%.2f 格式化
# 先把 micropython/ 的 mpu6050.py、guardian.py 存進 Pico W。
# 接線：MPU6050 VCC→3V3  GND→GND  SDA→GP4  SCL→GP5

from machine import Pin, I2C
import time
from mpu6050 import MPU6050

i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=400000)
mpu = MPU6050(i2c, g_range=8)

for i in range(50):
    ax, ay, az = mpu.accel()
    
    # 用絕對值 abs() 判斷，這樣不管正立或倒立（+1 或 -1）都能偵測到
    if abs(az) > 0.8:
        print("平放（Z 軸接近 1）")
    elif abs(ay) > 0.8:
        print("立起來（Y 軸接近 1）")
    elif abs(ax) > 0.8:
        print("側放（X 軸接近 1）")
        
    time.sleep(0.1)
# 試試看：把麵包板立起來、側放，哪一軸會變成接近 1？
