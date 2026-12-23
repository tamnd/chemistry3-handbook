---
title: Tóm tắt
source: content/F1-mathematics-for-chemists/10-waves-and-complex-numbers/summary.md
source_hash: efa611f4
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cuộn dây, một điện áp, và bảy vạch. Cả bảy nốt có mặt trong điện áp cùng một lúc, và một phép tính tách chúng ra. Phiếu thứ hai của phần mở đầu đã đúng. @fig:wav-chapter-map có bốn bước, mỗi bước đi cùng một câu hỏi giúp bạn tránh lỗi hay gặp nhất.

::: figure fig:wav-chapter-map {fig=f1-10-chapter-map width=1}
Từ một tiếng ngân đến các vạch của nó trong bốn bước, và câu cần hỏi ở mỗi bước.
:::

- *Một nốt* có ba con số: cao bao nhiêu, bao nhiêu lần trong một giây, và đang ở đâu khi đồng hồ bắt đầu chạy.
- *Các tín hiệu cộng với nhau* tại từng thời điểm (@def:wav-superposition). Hai nốt cùng nhịp cho nhiều hơn từng nốt, còn hai nốt ngược nhau có thể không cho gì cả. Nếu hai tần số khác nhau một chút, cả hai điều lần lượt xảy ra, và phách đếm hiệu của chúng.
- *Số* $\mathrm{i}$ là một phần tư vòng. Một số phức là một mũi tên. Trong một tích, các độ dài nhân với nhau và các góc cộng lại.
- *Một mũi tên quay* là $\mathrm{e}^{\mathrm{i}2\pi\nu t}$. Hai cái bóng của nó là cosin và sin, và phải có cả hai mới biết nó quay chiều nào.
- *Cái sàng.* Hãy chạy theo một nốt và lấy trung bình. Nốt ấy đứng yên và ở lại, các nốt khác quay và triệt tiêu.
- *Một nốt tắt dần* cho một vạch có bề rộng. Tắt nhanh thì vạch rộng. Độ cao phụ thuộc vào sự tắt dần, diện tích thì không. Vì vậy diện tích đếm các nguyên tử.
- *Bước giữa hai lần đọc* đặt ra cửa sổ. Một nốt ở ngoài hiện ra ở trong, tại một chỗ giả, và không có gì cảnh báo bạn.
- *Độ dài của bản ghi* quyết định bạn tách được gì. Hai nốt phải có đủ thời gian để trở lại cùng nhịp một lần.
- *Phổ không thêm gì vào.* $N$ lần đọc đi vào, $N$ con số đi ra, và đường về vẫn mở.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $s = s_0\cos(2\pi\nu t + \varphi)$ | @eq:wav-tone | nốt ngân đều |
| tổng của hai nốt viết thành tích | @eq:wav-beats | hai biên độ bằng nhau; bạn thấy phách nếu hiệu nhỏ |
| $\mathrm{e}^{\mathrm{i}\theta} = \cos\theta + \mathrm{i}\sin\theta$ | @eq:wav-euler | luôn luôn, với góc tính bằng radian |
| trung bình của một mũi tên quay | @eq:wav-mean | mũi tên không ngắn đi; bằng không khi quay trọn các vòng |
| $S(\nu) = \int_0^\infty s\,\mathrm{e}^{-\mathrm{i}2\pi\nu t}\,\mathrm{d}t$ | @eq:wav-fourier | tín hiệu bắt đầu ở thời điểm không và tắt dần |
| vạch $s_0\tau/(1 + \mathrm{i}x)$ | @eq:wav-line | nốt tắt dần theo hàm mũ, và bản ghi dài |
| bề rộng $1/(\pi\tau)$ | @eq:wav-width | như trên, ở nửa độ cao của phần thực |
| diện tích $s_0/2$ | @eq:wav-area | pha đúng, và tính cả vạch, kể cả hai chân |
| cửa sổ $\pm 1/(2\,\Delta t)$ | @eq:wav-same-points | các bước đều nhau, và ghi cả hai cái bóng |
| muốn tách $\delta$ thì cần khoảng $1/\delta$ | @sec:wav-length | một quy tắc ước chừng cho phổ thường |

## Các kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $s$, $s_0$ | tín hiệu và biên độ lúc đầu của nó, V hoặc không có đơn vị | @sec:a-tone |
| $\nu$ | tần số, Hz; âm nếu mũi tên quay cùng chiều kim đồng hồ | @sec:a-tone |
| $\varphi$ | pha, tức là góc ở $t = 0$, bằng radian hoặc độ | @sec:a-tone |
| $\mathrm{i}$ | một phần tư vòng, $\mathrm{i}\cdot\mathrm{i} = -1$ | @sec:a-number-that-turns |
| $z$ | một số phức, một mũi tên trong mặt phẳng | @sec:a-number-that-turns |
| $\nu_\mathrm{r}$ | tần số cố định mà máy trừ đi, Hz | @sec:wav-which-way |
| $\tau$ | hằng số thời gian của sự tắt dần, s | @sec:wav-fading |
| $S$ | phổ, V s; ở các chương khác là entropy | @sec:from-hum-to-spectrum |
| $\Delta t$, $t_\mathrm{r}$ | thời gian giữa hai lần đọc, và độ dài của bản ghi, s | @sec:points-in-time |
| $N$, $n$, $k$ | số lần đọc, và các số đếm thời gian và tần số | @sec:wav-in-and-out |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, một ngày sau hôm nay. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Hai nốt cùng ngân, và tiếng to lên bốn lần trong một giây. Bạn biết gì, và không biết gì? (@sec:a-tone)
2. Vì sao nhân với $\mathrm{i}$ là một phần tư vòng? Hãy vẽ $2 + \mathrm{i}$ và tích của nó. (@sec:a-number-that-turns)
3. Bạn tìm một nốt trong tổng của nhiều nốt bằng cách nào, và vì sao các nốt khác không làm phiền bạn? (@sec:a-sum-of-tones)
4. Hai vạch có cùng diện tích, và một vạch rộng gấp ba vạch kia. Bạn biết gì về tiếng ngân của chúng? (@sec:from-hum-to-spectrum)
5. Hãy vẽ một nốt và quá ít lần đọc của nó. Nốt nào khác cũng đi qua các điểm ấy? (@sec:points-in-time)
6. Vạch của hai hạt nhân bên cạnh nhau nhoè thành một. Điều này có thể do hai nguyên nhân nào, và một bản ghi dài hơn chữa được nguyên nhân nào? (@sec:points-in-time)
