# Q02【單一模組｜LED】檯燈五段調光
# 生活情境：觸控檯燈按一下亮一段，共 5 段：0%、25%、50%、75%、100%。
# 要求：
#   1. 用 PWM 控制亮度
#   2. 5 段亮度放在串列裡，每段停 1 秒
#   3. 每段印出「第 n 段：xx%」
# 提示：duty_u16 的最大值是 65535，50% 就是 65535 * 50 // 100。
# 接線：GP15 → 220Ω → LED 長腳，短腳 → GND

from machine import Pin, PWM
import time

led = PWM(Pin(15))
led.freq(1000)
levels = [0, 25, 50, 75, 100]

# TODO：走過 levels，算出 duty 並設定亮度、印出段數
for i in range(len(levels)):
    pct = levels[i]                     # 取出目前的百分比（0, 25, 50, 75, 100）
    duty = 65535 * pct // 100           # 換算成 0~65535 的工作週期整數
    led.duty_u16(duty)                  # 設定 LED 亮度
    print("第", i + 1, "段：", str(pct) + "%")
    time.sleep(1)                       # 每段停 1 秒

led.duty_u16(0)                         # 測試結束後關閉 LED（可選）
