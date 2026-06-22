import time

print("Gold EMA Demo Bot Started")

# إعدادات تجريبية
SYMBOL = "XAUUSD"
FAST_EMA = 20
SLOW_EMA = 50

while True:
    print(f"Monitoring {SYMBOL}...")
    print(f"Fast EMA: {FAST_EMA}")
    print(f"Slow EMA: {SLOW_EMA}")

    # هنا يتم لاحقاً جلب الأسعار وحساب EMA
    # إذا EMA20 > EMA50 => إشارة شراء
    # إذا EMA20 < EMA50 => إشارة بيع

    time.sleep(60)
