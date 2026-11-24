# جدول تضاعف البكتيريا: تنقسم الخلية كل 20 دقيقة
N0 = 50                                  # العدد الابتدائي
for n in range(0, 7):                    # n عدد الانقسامات
    minutes = 20 * n
    N = N0 * 2 ** n
    print(f"t = {minutes:3d} min   N = {N:5d}")

# كم دقيقة حتى يتجاوز العدد مليون خلية؟
N, t = N0, 0
while N <= 1_000_000:
    N = 2 * N
    t = t + 20
print("time to exceed one million:", t, "minutes")
