---
title: Ba con đường của glucose
source: content/O3-physical-organic-chemistry/12-catalysis-by-acids-bases-and-neighbours/08-three-roads-of-glucose.md
source_hash: d374913b
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào thử bài này.** Một chương trình đã tính mọi con số trên trang này từ cùng một bảng. Chưa có người đọc nào làm hết bài.

## Câu hỏi {#sec:nbr-glucose-question}

*Mười ba phép đo cũ biết rõ đến đâu về pH mà ở đó glucose quay chậm nhất?*

Bạn cần một cây bút chì, giấy kẻ ô và một máy tính bỏ túi. Bảng này có từ năm 1907. C. S. Hudson đo glucose trong nước và trong hydrochloric acid ở 24,7 °C, và lấy sáu tốc độ trong base yếu từ một bài báo của Osaka, ở 25 °C [@hudson1907]. Các hằng số tính theo phút, với logarit cơ số mười. Ở đây bạn chỉ đọc các con số. Hydrochloric acid gây bỏng da [@pubchem2026], và không ai cần đến nó cho trang này.

::: lab lab:nbr-glucose-roads (Ba hằng số từ mười ba điểm) {kind=data data=hudson-1907}

| Chất giúp sức | Nồng độ, mol/L | $k$, trên phút |
| --- | --- | --- |
| OH⁻ | 2,2 × 10⁻⁶ | 0,0326 |
| OH⁻ | 3,3 × 10⁻⁶ | 0,0382 |
| OH⁻ | 3,1 × 10⁻⁶ | 0,0446 |
| OH⁻ | 4,4 × 10⁻⁶ | 0,0494 |
| OH⁻ | 5,5 × 10⁻⁶ | 0,0640 |
| OH⁻ | 6,6 × 10⁻⁶ | 0,0705 |
| nước tinh khiết | | 0,0106 |
| H⁺ | 0,001 | 0,0098 |
| H⁺ | 0,005 | 0,0112 |
| H⁺ | 0,01 | 0,0121 |
| H⁺ | 0,03 | 0,0169 |
| H⁺ | 0,06 | 0,0253 |
| H⁺ | 0,1 | 0,0354 |

**1. Con đường acid.** Vẽ $k$ theo $[\mathrm{H}^+]$ cho sáu hàng có acid. Đặt một đường thẳng qua các điểm. Độ dốc của nó là $k_{\mathrm{H}^+}$, và ở chỗ nó gặp trục, bạn đọc được $k_0$.

**2. Con đường base.** Vẽ một đồ thị thứ hai cho sáu hàng có base, với thang riêng. Bạn được $k_{\mathrm{OH}^-}$, và một $k_0$ *thứ hai*.

**3. Vẫn chỗ ấy, hai lần.** Hai đường thẳng phải gặp trục ở cùng một độ cao. Có đúng thế không? Bạn tin giá trị nào hơn, và vì sao?

**4. pH chậm nhất.** Đặt các hằng số của bạn vào @eq:nbr-slowest, với $K_\mathrm{w} = 1{,}0 \times 10^{-14}$.

**5. Chắc đến đâu?** Qua các điểm có base, hãy đặt đường dốc nhất và đường thoải nhất mà bạn còn chấp nhận được. pH của bạn dời đi bao xa?

**6. Nước tinh khiết.** Hàng có nước tinh khiết không nằm trong đồ thị nào. Hãy dự đoán tốc độ của nó ở pH 7 từ ba hằng số của bạn, rồi so sánh.

**7. Con đường ẩn.** Base yếu trong các hàng của Osaka không chỉ là một nguồn OH⁻. Nó còn có thể làm gì, và phép thử nào sẽ cho thấy điều đó? Với bảng này, bạn có làm được phép thử ấy không?

:::

## So sánh {#sec:nbr-glucose-compare}

- *Acid.* Đường thẳng tốt nhất có độ dốc $0{,}258 \pm 0{,}003$ L/(mol phút) và điểm xuất phát $0{,}0096 \pm 0{,}0002$ trên phút, từ sáu điểm.
- *Base.* Độ dốc là $8800 \pm 900$ L/(mol phút) và điểm xuất phát là $0{,}013 \pm 0{,}004$ trên phút, từ sáu điểm.
- *Vẫn chỗ ấy.* Hai điểm xuất phát phù hợp với nhau trong phạm vi sai số. Đường acid biết chỗ ấy rõ hơn hai mươi lần, vì một trong các điểm của nó nằm gần như ngay ở 0. Hudson giữ cố định $k_0$ và được 9750 cho base. Khi giữ cố định 0,0096, phép khớp của chúng tôi cho 9500.
- *pH chậm nhất.* $\tfrac12(14{,}00 + \lg(0{,}258/8800)) = 4{,}73$, và 4,71 với hằng số của Hudson.
- *Chắc đến đâu?* Sai số 10 phần trăm của độ dốc làm pH dời $\tfrac12 \lg 1{,}1 = 0{,}02$. Vậy *công thức* cho một con số sắc nét ngay cả từ những điểm kém. Nhưng tốc độ chỉ cách giá trị thấp nhất trong vòng 1 phần trăm từ pH 3,4 đến pH 6,1. Vị trí thì biết rõ, mà chẳng có ích mấy.
- *Nước tinh khiết.* Ở pH 7 bạn được $0{,}0096 + 0{,}0009 = 0{,}0105$, còn bảng có 0,0106.
- *Con đường ẩn.* Base có thể tự nó lấy một proton, với một số hạng $k_\mathrm{B}[\mathrm{B}]$. Phép thử là Mục 2: một pH, ngày càng nhiều đệm. Bảng không cho lượng base, nên nó không trả lời được. Bạn được viết "phù hợp với ba con đường", nhưng không được viết "chỉ có ba con đường".

**Bạn kết luận được gì?** Ba con đường mô tả mười hai trong mười ba điểm trong vòng 8 phần trăm, còn một điểm lệch 12. Một định luật khớp là lí do để dùng nó. Một con đường thiếu trong định luật thì không phải là lí do để tin rằng nó thiếu trong bình.
