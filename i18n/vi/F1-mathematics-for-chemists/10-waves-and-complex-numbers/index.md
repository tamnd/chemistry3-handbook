---
title: Sóng và số phức
source: content/F1-mathematics-for-chemists/10-waves-and-complex-numbers/index.md
source_hash: e4af76c7
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:wav-hum {fig=f1-10-hum width=1}
Tín hiệu của ethanol trong một nam châm mạnh, tính ra cho chương này. (a) Toàn bộ bản ghi dài 3,4 s. (b) 20 ms đầu của nó. Ở đây chỉ hình dạng là đáng kể, nên điện áp không có đơn vị.
:::

Một ống thuỷ tinh mảnh đựng một ít ethanol trong nước nặng đứng ở giữa một nam châm mạnh. Hạt nhân của mỗi nguyên tử hydrogen cũng là một nam châm nhỏ. Một xung sóng vô tuyến ngắn làm các nam châm nhỏ ngả ra. Sau xung ấy, chúng quay quanh hướng của nam châm mạnh, 400 triệu vòng trong một giây, và một cuộn dây quấn quanh ống nhận từ chúng một điện áp [@ernst1992; @wikipediafid2026]. Máy trừ đi một tần số cố định, và phần còn lại chậm đến mức bạn có thể đưa nó ra loa. Bạn sẽ nghe hai nốt cùng một lúc, một nốt 422 lần dao động trong một giây và một nốt 1410 lần, rồi chúng tắt dần trong hai hay ba giây.

@fig:wav-hum vẽ tiếng ngân tắt dần ấy. Đây không phải là một phép đo. Chúng tôi đã tính ra nó, với 16 384 lần đọc trong 3,4 s, từ những con số mà một cơ sở dữ liệu ghi cho ethanol [@bmse000297]. Nó tắt nhanh hay chậm là do chúng tôi chọn.

Trong đường cong này có gì trông giống một phân tử không? Thế mà nhà hoá học cho nó đi qua một phép tính, và @fig:wav-hum-to-lines hiện ra: một nhóm bốn vạch sắc nét và một nhóm ba vạch, giữa chúng là những khoảng dài không có gì. Nhóm ba vạch thuộc về ba nguyên tử hydrogen ở một carbon của ethanol, nhóm bốn vạch thuộc về hai nguyên tử hydrogen ở carbon kia. Ethanol còn một nguyên tử hydrogen thứ sáu, ở oxygen. Hydrogen của nước nặng là deuterium, một nguyên tử nặng hơn, và nguyên tử thứ sáu đổi chỗ với nó. Vì vậy nó không cho vạch nào của riêng mình [@wikipediahnmr2026].

::: figure fig:wav-hum-to-lines {fig=f1-10-hum-to-lines width=1}
Cùng những con số ấy, vẽ hai lần. Trái: tiếng ngân, theo thời gian. Phải: phép tính của chương này biến nó thành gì, theo tần số. Chỗ ngắt trên trục là chỗ không có gì.
:::

Chỉ có một cuộn dây và một điện áp. Làm sao bảy vạch lại đi ra từ đó? Hãy bỏ phiếu:

1. Máy đã nghe bảy lần, mỗi lần tìm một nốt khác.
2. Cả bảy nốt có mặt trong điện áp cùng một lúc, và phép tính tách chúng ra.
3. Phép tính đặt các vạch vào đó. Một phép tính khác sẽ cho những vạch khác.

@sec:a-sum-of-tones có thể phân biệt ba câu này.

Phép tính ấy dùng một con số mà gần bốn trăm năm nay người ta gọi là *ảo*. Cái tên được đặt ra để chê nó [@wikipediaimaginary2026], và đến nay nó vẫn làm người đọc sợ. Trong chương này, nó là một phần tư vòng quay. Bạn có thể làm điều đó với một tờ giấy trên bàn, và nó cũng thật như chính việc quay tờ giấy ấy.

## Mục tiêu

Sau chương này bạn có thể:

- đọc biên độ, tần số và pha của một nốt trên đồ thị, và tìm một hiệu nhỏ giữa hai tần số từ một phách chậm;
- tính với những mũi tên quay, và cộng hai sóng bằng cách cộng hai mũi tên;
- tách một tổng của nhiều nốt, từng nốt một;
- nói vạch của một nốt tắt dần trông thế nào, và rộng bao nhiêu;
- nói độ dài của một bản ghi và thời gian giữa hai lần đọc cho phép điều gì, và một nốt quá nhanh sẽ hiện ra ở đâu.

## Bạn đã sẵn sàng chưa?

1. Với những góc nào từ 0° đến 360° thì cosin bằng không, và với góc nào nó bằng $-1$?
2. Một vòng đầy là 360°. Tính bằng radian thì là bao nhiêu? Tập math3:S19, Chương 6, có radian.
3. Độ dốc của $\mathrm{e}^{kt}$ theo $t$ là gì? @sec:the-rules có câu trả lời.
4. Đường cong $2\,\mathrm{e}^{-t/\tau}$ bắt đầu ở 2 và giảm về không. Toàn bộ diện tích dưới nó là bao nhiêu? @sec:endless-ranges-and-means có diện tích không có điểm cuối.
5. Một mũi tên đi 3 sang phải và 2 lên trên. Nó dài bao nhiêu?

Các câu trả lời là 90° và 270° cho số không, 180° cho $-1$; $2\pi$, khoảng 6,283; $k\,\mathrm{e}^{kt}$; $2\tau$; $\sqrt{13}$, khoảng 3,61.

## Dự đoán

Cùng một tiếng ngân được ghi hai lần. Một bản ghi dài 1 s, còn bản kia dừng sau 0,1 s. Cả hai đi qua cùng một phép tính. Trong phổ nào các vạch hẹp hơn, hay chúng bằng nhau? Hãy viết ra câu trả lời của bạn cùng một lí do. @sec:points-in-time có cả hai phổ.
