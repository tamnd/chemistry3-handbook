---
title: Cân một quả cầu bằng đám đông của nó
source: content/P8-surface-and-colloid-chemistry/10-small-things-fall-slowly/09-weigh-a-ball-by-its-crowd.md
source_hash: e206c859
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Bài thực hành này cần một cây bút chì hoặc một bảng tính. Chúng tôi đã làm các phép tính, nhưng chưa lớp học nào làm.

Perrin đã cân một hạt bằng hình dạng đám đông của nó. Bạn có thể làm như thế với một đám đông mà chưa ai nhìn thấy. Năm 2026, hai nhà nghiên cứu cho các quả cầu cứng rơi trong máy tính, trong một cái hộp cao đến mức đám đông có đáy dày đặc và phần trên thưa thớt, rồi họ cho mọi người các con số của mình [@macdowellnoya2026]. Các quả cầu loại này không hút nhau và không mang điện. Chỉ có điều chúng không đi xuyên qua nhau được.

::: lab lab:stl-crowded-bottom (Một quả cầu nặng bao nhiêu?) {kind=data data=hard-ball-sediment materials=none}

Độ cao tính bằng đường kính quả cầu, $d$. Cột thứ hai là số quả cầu trung bình trong một khối lập phương cạnh $d$, lấy trên một lát dày một đường kính. Bạn cần khoảng 40 phút.

| Giữa lát, theo $d$ | Số quả cầu trong một khối $d^3$ | Phần của thể tích | Độ dài tại chỗ, theo $d$ |
| ---: | ---: | ---: | ---: |
| 21,5 | 0,575 | | |
| 22,5 | 0,447 | | |
| 23,5 | 0,283 | | |
| 24,5 | 0,115 | | |
| 25,5 | 0,0253 | | |
| 26,5 | 0,0041 | | |

: Các trung bình của số liệu mở cho những quả cầu nặng hơn, `gravity` 2.0 và `method` MC trong tệp.

1. *Đoán trước.* Bạn thấy sáu con số giảm từ 0,575 đến 0,0041. Chúng có giảm cùng một số lần ở mỗi bước không?
2. Điền cột thứ ba. Một quả cầu đường kính $d$ có thể tích $\pi d^3/6$.
3. *Độ dài tại chỗ* của hai dòng cạnh nhau trong bảng là $\ell = d/\ln(n_1/n_2)$. Trong định luật đơn giản, nó sẽ bằng $l_\mathrm{g}$ ở mọi nơi. Hãy viết nó cho mỗi cặp.
4. Bạn tin những cặp nào để tìm $l_\mathrm{g}$, và vì sao là những cặp ấy? Hãy viết ra giá trị của bạn.
5. Bây giờ hãy cân. Giả sử các quả cầu rộng 1,0 µm và nước ở 25 °C. Trọng lượng của một quả cầu trong nước, $F = k_\mathrm{B}T/l_\mathrm{g}$, là bao nhiêu? Khối lượng riêng của chất ấy lớn hơn của nước bao nhiêu?
6. Mở tệp và làm như thế cho `gravity` 1.0. Trong phần thưa ở trên, hãy lấy các lát dày nửa đường kính. Bạn tìm được độ dài nào?
7. Một người bạn vẽ một đường thẳng qua cả sáu điểm trên giấy logarit và được một độ dài khoảng một đường kính. Bây giờ trọng lượng của quả cầu sai bao nhiêu, và sai về phía nào?

:::

## Đám đông nói gì {#sec:stl-what-the-crowd-says}

| Cặp | Phần của thể tích, ở giữa hai lát | Độ dài tại chỗ, theo $d$ |
| --- | ---: | ---: |
| 21,5 đến 22,5 | 0,27 | 4,0 |
| 22,5 đến 23,5 | 0,19 | 2,2 |
| 23,5 đến 24,5 | 0,09 | 1,1 |
| 24,5 đến 25,5 | 0,03 | 0,66 |
| 25,5 đến 26,5 | 0,005 | 0,55 |

Càng lên cao độ dài càng co lại, và cuối cùng dừng ở gần một phần hai. Trọng lượng đưa vào máy tính nói đúng 0,5. Vậy phần thưa ở trên nói sự thật, với sai số khoảng 10 phần trăm. Ở giữa, vẫn công thức ấy cho kết quả gấp 8 lần.

Với `gravity` 1.0, độ dài trong máy tính là 1,0. Các lát dày nửa đường kính trong phần thưa cho 1,3 ở độ cao 34 và 1,05 ở độ cao 35. Hãy bỏ các điểm cao hơn 36,2: ở đó một tấm phẳng đóng cái hộp lại, và đám đông hết đột ngột.

Vì sao ở chỗ dày đặc đám đông lại đứng *cao* hơn? Mỗi quả cầu lấy mất chỗ của những quả khác. Đi xuống một nơi đã đầy thì tốn nhiều hơn phần mà trọng lượng trả lại. Một đám đông dày đặc đẩy lại mạnh hơn cũng những quả cầu ấy nếu chúng không chiếm chỗ. Khi các quả cầu chiếm một phần trăm thể tích, điều này đã làm nên 8 phần trăm.

Với 0,5 µm cho $l_\mathrm{g}$, một quả cầu trong nước nặng $8{,}2\times10^{-15}$ N, và chất của nó có khối lượng riêng lớn hơn của nước 1600 kg/m³. Nó có thể là thạch anh.

::: check chk:stl-crowd (Tự kiểm tra)
1. Vì sao không được lấy các điểm *cuối cùng* của một tệp như thế, nơi chỉ có một hai quả cầu?
2. Người bạn ở câu 7 tìm được một độ dài quá lớn. Quả cầu của bạn ấy quá nặng hay quá nhẹ?
3. Perrin làm việc với những đám đông thưa và nhìn một độ cao nhỏ. Nhờ thế ông tránh được sai sót nào của bài này?
:::
