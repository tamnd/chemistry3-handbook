---
title: Mỗi liên kết đã đi được bao xa?
source: content/S14-bonding-and-structure/07-flat-rings/05-how-far-along.md
source_hash: 9767ffdc
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một cây bút chì, giấy kẻ ô và một máy tính bỏ túi, hoặc một bảng tính. Mọi độ dài đều là số đo được, và phần lớn lấy từ một cơ sở dữ liệu của NIST.

## Câu hỏi

Một liên kết có một cặp rưỡi thì nằm giữa liên kết đơn và liên kết đôi. Nhưng ở chỗ nào của khoảng giữa ấy? Ở chính giữa, như con số nói? Trong bài này bạn hỏi chín liên kết.

Hãy lấy một con đường từ liên kết đơn đến liên kết đôi. Ở liên kết đơn, bạn đã đi được 0 % quãng đường, còn ở liên kết đôi là 100 %. Với hai nguyên tử carbon, con đường bắt đầu ở 153,6 pm và kết thúc ở 133,9 pm, vậy nó dài 19,7 pm. Một liên kết 150 pm đã đi được $153{,}6 - 150 = 3{,}6$ pm. Đó là $3{,}6/19{,}7 = 18$ % quãng đường.

::: lab lab:rng-lengths (Giữa đơn và đôi) {kind=data data=bond-lengths-18}

**Hai đầu của các chặng,** tính bằng picomét.

| Liên kết | Đơn (0 %) | Đôi (100 %) | Độ dài của chặng |
| ---------- | -------------------------- | -------------------------- | ------------ |
| C và C | 153,6 trong $\ce{C2H6}$ | 133,9 trong $\ce{C2H4}$ | 19,7 |
| C và O | 142,7 trong $\ce{CH3OH}$ | 120,5 trong $\ce{CH2O}$ | 22,2 |
| O và O | 145,2 trong $\ce{H2O2}$ | 120,8 trong $\ce{O2}$ | 24,4 |
| N và O | 145,3 trong $\ce{NH2OH}$ | 120,9 trong HNO | 24,4 |

**Chín liên kết.**

| Liên kết | Độ dài (pm) | Số cặp, từ hình vẽ của bạn | Phần đi được theo phép đếm (%) | Phần đi được theo cây thước (%) |
| ------------------------------ | ------------ | ------------ | ------------ | ------------ |
| C-C trong benzene | 139,7 | 1½ | 50 | |
| C-C trong than chì | 142,3 | | | |
| C-O trong ion carbonate | 128,6 | | | |
| O-O trong ozone | 127,8 | | | |
| N-O trong ion nitrate | 124,2 | | | |
| N-O trong $\ce{NO2}$ | 119,3 | | | |
| N-O trong $\ce{N2O}$ | 118,4 | | | |
| C-O trong $\ce{CO2}$ | 116,2 | | | |
| C-C dài trong $\ce{C8H8}$ | 147,0 | 1 | 0 | |

Các độ dài lấy từ [@nistgeometry2022], trừ những số sau: $\ce{H2O2}$ [@herberth2021], than chì [@trucano1975], ion carbonate trong calcite [@graf1961], và ion nitrate trong sodium nitrate [@paul1972].

**Việc của bạn.**

1. **Vẽ.** Với mỗi phân tử, hãy vẽ mọi công thức Lewis tốt mà trong đó chỉ các cặp đổi chỗ. Sau đó lấy trung bình số cặp trong liên kết, như ở @ex:rng-ozone. Trong than chì, mỗi nguyên tử carbon có bốn cặp cho ba hàng xóm. Trong $\ce{N2O}$, các nguyên tử đứng theo thứ tự N-N-O, và có hai hình vẽ tốt. Phân tử $\ce{NO2}$ có 17 electron lớp ngoài cùng, một số lẻ. Vì vậy bốn bước dừng lại ở đó, và một electron ở lại một mình tại N (@sec:shr-odd-number). Nó cũng có hai hình vẽ tốt.
2. **Đoán trước.** Một cặp là 0 % và hai cặp là 100 %. Vậy một cặp rưỡi là 50 %. Hãy điền cột thứ tư.
3. **Đo.** Tính xem mỗi liên kết đã đi được bao xa, và điền cột cuối.
4. **Vẽ đồ thị.** Đặt số theo phép đếm lên trục dưới, và số theo cây thước lên trục bên. Kẻ một vạch thẳng qua những điểm mà hai số bằng nhau. Các điểm của bạn nằm ở đâu?

:::

::: figure fig:rng-lab-plot {fig=s14-07-data-lab-bond-lengths width=1}
Hai trục cho các điểm của bạn. Đường thẳng là chỗ phép đếm và cây thước nói giống nhau. Một điểm đã được vẽ sẵn: cạnh dài trong $\ce{C8H8}$.
:::

## So sánh {#sec:rng-lengths-compare}

Hãy tự làm trước đã.

| Liên kết | Số cặp | Phép đếm (%) | Cây thước (%) |
| ------------------------------ | ------------ | ------------ | ------------ |
| C-C trong benzene | 1½ | 50 | 71 |
| C-C trong than chì | 1⅓ | 33 | 57 |
| C-O trong ion carbonate | 1⅓ | 33 | 64 |
| O-O trong ozone | 1½ | 50 | 71 |
| N-O trong ion nitrate | 1⅓ | 33 | 86 |
| N-O trong $\ce{NO2}$ | 1½ | 50 | 107 |
| N-O trong $\ce{N2O}$ | 1½ | 50 | 110 |
| C-O trong $\ce{CO2}$ | 2 | 100 | 119 |
| C-C dài trong $\ce{C8H8}$ | 1 | 0 | 34 |

- **Ở giữa.** Phép đếm nói "giữa đơn và đôi" cho bảy liên kết. Với năm liên kết trong số đó, cây thước đồng ý: benzene, than chì, ozone, carbonate và nitrate. Trong $\ce{NO2}$ và trong $\ce{N2O}$, liên kết còn ngắn hơn cả liên kết đôi trong HNO.
- **Không bao giờ ở chính giữa.** Cả chín điểm đều nằm phía trên đường thẳng. Một phần của cặp thứ hai làm liên kết ngắn lại nhiều hơn phần đóng góp của nó. Benzene và ozone có những nguyên tử khác nhau, mà cả hai đều đã đi được 71 % quãng đường. Chỉ với hai liên kết như thế, đó có thể là chuyện may rủi.
- **Hãy nhìn hàng cuối.** Liên kết dài trong $\ce{C8H8}$ là một liên kết đơn bình thường trên hình vẽ, vậy mà nó đã đi được một phần ba quãng đường. Một lí do: hai nguyên tử carbon của nó có ba hàng xóm mỗi bên, còn hai nguyên tử của ethane có bốn. Vậy "liên kết đơn" không phải là một độ dài duy nhất. Câu trả lời của bạn tuỳ vào chỗ bạn cho con đường bắt đầu.

Vậy phép đếm có ích gì? Nó cho bạn biết liên kết *nào* giống liên kết nào, và rằng chúng nằm *ở giữa*. Nó không cho bạn biết độ dài.

## Thay đổi một điều

Hãy cho con đường của carbon bắt đầu ở 147,0 pm thay vì 153,6 pm. Bây giờ benzene đã đi được bao xa? Những câu nào của bạn vẫn đứng vững?

Con đường mới dài $147{,}0 - 133{,}9 = 13{,}1$ pm, và benzene đã đi được $147{,}0 - 139{,}7 = 7{,}3$ pm của nó. Đó là 56 %. Than chì đã đi được 36 %, trong khi phép đếm nói 33 %. Vậy với carbon, "không bao giờ ở chính giữa" trở thành "gần như ở chính giữa". Điều vẫn đứng vững là cả hai liên kết nằm giữa liên kết đơn và liên kết đôi.
