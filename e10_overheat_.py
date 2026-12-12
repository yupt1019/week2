# E10【雙模組｜溫度感測器＋LED】電暖器過熱警示
# 生活情境：電暖器太熱會亮警示燈，提醒你離遠一點。
# 學到：先量「基準」、和基準比較、模組之間用變數傳遞資料
# 接線：LED 接 GP15（經 220Ω）；溫度感測器在 Pico W 晶片裡

from machine import Pin, ADC, PWM    # 1. 多匯入 PWM 控制蜂鳴器
import time

sensor = ADC(4)
led = Pin(15, Pin.OUT)
buzzer = PWM(Pin(14))                # 2. 設定蜂鳴器接在 GP14
buzzer.freq(2000)                    # 設定警報音高 2000 Hz

def read_temp():
    v = sensor.read_u16() * 3.3 / 65535
    return 27 - (v - 0.706) / 0.001721

base = sum(read_temp() for i in range(20)) / 20
print("基準溫度 %.1f °C，用手指捏住晶片讓它變熱" % base)

while True:
    t = read_temp()
    if t > base + 2:
        led.on()
        buzzer.duty_u16(20000)       # 3. 過熱時蜂鳴器跟著響起
        print("過熱！ %.1f °C" % t)
    else:
        led.off()
        buzzer.duty_u16(0)           # 4. 溫度恢復正常時靜音
    time.sleep(0.5)
