---
title: Ống, bơm và tầng hạt cố định
source: content/T2-transport-phenomena-and-unit-operations/06-pipes-pumps-and-packed-beds/index.md
source_hash: 447ff68c
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:pum-opening-tenth-floor {fig=t2-06-opening-tenth-floor width=1}
Một ngôi nhà cắt đôi, tầng nào cũng có một áp kế. Các con số cho biết áp suất trong ống cao hơn không khí bao nhiêu, tính cho một ống 15 mm. Có người ở tầng mười mở vòi, và mọi kim đều nhúc nhích.
:::

Bạn mở vòi ở tầng mười, và nước chảy ra. Nước đã leo lên ba mươi mét. Không ai trong nhà gánh nó lên, và dưới tầng hầm không có bơm. Vậy ai trả tiền cho quãng đường ấy?

Hãy gắn một áp kế vào ống ở mỗi tầng (@fig:pum-opening-tenth-floor). Khi mọi vòi đều đóng, các kim đứng yên, và tầng nào cũng kém tầng dưới một chút. Bây giờ có người ở trên cùng mở vòi sen tắm. Mọi kim tụt xuống cùng một lúc, kim trên cùng tụt nhiều nhất. Khi vòi đóng lại, tất cả trở về chỗ cũ. Vậy là có cái gì đã bị lấy đi, mà không hề bị dùng hết. Cái gì thế?

::: figure fig:pum-three-views-pipe {fig=t2-06-three-views-pipe width=1}
Nước trong ống nhìn theo ba cách: cái ống mà bạn thấy, các xoáy ở thành ống nhám, và áp suất giảm dọc đường. Các xoáy được vẽ để minh hoạ, không phải đo được.
:::

Chương 2 có dòng chảy êm, trong đó lớp này trượt trên lớp kia và từng phân tử mang động lượng đi. Trong ống của một ngôi nhà hay một nhà máy, dòng chảy rối. Từng khối nước lớn chạy đến thành ống và mất tốc độ ở đó (@fig:pum-three-views-pipe). Không còn công thức nào rút ra được từ một lát mỏng nữa. Phải có người đo. Chương này kể người ta đã tìm thấy gì, và đó là một giản đồ duy nhất.

::: figure fig:pum-look-here-first {fig=t2-06-look-here-first width=1}
Hãy nhìn vào đây trước. Một ống, hai áp kế. Trên một ống nằm ngang, độ chênh của hai kim chính là cái giá của quãng đường. Bơm, bộ lọc hay một tầng cát lơ lửng đều là hình này, chỉ có thứ nằm giữa hai áp kế là khác.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- chia áp suất thành độ cao, tốc độ và ma sát, và nói cả ba bằng mét nước;
- đọc hệ số ma sát trên giản đồ, và nói tin nó được đến đâu;
- tìm lưu lượng mà bơm và ống cùng đồng ý, và cái giá của nó;
- nói vì sao không bơm nào hút được nước từ độ sâu mười hai mét;
- tính áp suất mà một tầng hạt lấy đi, và tốc độ làm cho tầng ấy bắt đầu lơ lửng.

## Bạn đã sẵn sàng chưa?

1. Nước 20 °C chảy 0,8 m/s qua một ống 25 mm. Số Reynolds của nó bằng bao nhiêu, và dòng chảy có êm không?
2. Một dòng chảy êm đi qua một ống. Ống hẹp lại còn một nửa mà lưu lượng giữ nguyên. Áp suất phải tăng bao nhiêu lần?
3. Một cái bơm nâng áp suất của 1 m³ nước thêm 1 bar. Việc này cần ít nhất bao nhiêu công?

Đây là câu trả lời. Ở câu 1 là $998\times0{,}8\times0{,}025/0{,}0010 = 20\,000$, nên dòng chảy không êm. Ở câu 2, áp suất lớn gấp 16 lần. Ở câu 3 là $1\ \text{m}^3\times10^5\ \text{Pa} = 100$ kJ. Nếu hai trong ba câu bạn trả lời được ngay, hãy đi tiếp. Nếu không, hãy đọc các khung sau.

> **Êm hay rối.** Số Reynolds là $\mathrm{Re} = \rho\bar ud/\eta$. Dưới khoảng 2300, dòng chảy trong một ống dài đi thành từng lớp, và định luật Hagen-Poiseuille đúng (@sec:vsc-reynolds). Trên khoảng 4000, dòng chảy đầy xoáy, và chúng ta gọi đó là *chảy rối*. Chương 5 là nơi giới thiệu từ này.

> **Ống khi chảy êm.** Với cùng lưu lượng, áp suất tỉ lệ với chiều dài và với nghịch đảo luỹ thừa bốn của bề ngang: $\Delta p = 128\,\eta L\dot V/(\pi d^4)$. Đây là @eq:vsc-pipe-flow với $d = 2R$.

> **Công qua trục quay.** Bơm nâng áp suất của chất lỏng thêm $\Delta p$ thì đưa vào mỗi mét khối ít nhất một công bằng $\Delta p$. Một bar là 100 kJ cho một mét khối (@def:enf-shaft-work).

> **Áp suất hơi của nước.** Nước sôi khi hơi của nó có áp suất bằng áp suất bên ngoài. Áp suất hơi này là 2,3 kPa ở 20 °C, 20 kPa ở 60 °C, 47 kPa ở 80 °C và 101 kPa ở 100 °C.

## Chương này đứng ở đâu

Chương 2 có cái ống chảy êm và một hạt đơn lẻ đang lắng. Ở đây cả hai trở lại, lớn hơn và rối hơn: ống có xoáy, và rất nhiều hạt nằm cạnh nhau. Chương 5 hỏi xoáy làm được gì cho nhiệt và cho phân tử. Cái mà ở đây ta trả cho ma sát thì ở đó mua được một thứ, và Chương 7 đặt cả hai vào cùng một cỗ máy. Tầng hạt sẽ thành bánh lọc ở Chương 11 và bắt giữ phân tử ở Chương 12. Cái bơm nằm ở đâu trong bản tính năng lượng của một nhà máy thì Tập T1 có kể (@sec:enf-shaft).

## Dự đoán

Mỗi giờ có mười mét khối nước đi qua một ống dài. Người ta thay ống bằng một ống *rộng gấp đôi*. Vẫn mười mét khối ấy đi qua. Ma sát giảm còn

- một nửa
- một phần tư
- một phần mười
- một phần ba mươi

Hãy ghi một câu trả lời và một lí do. Lời giải ở @sec:pum-twice-the-width.
