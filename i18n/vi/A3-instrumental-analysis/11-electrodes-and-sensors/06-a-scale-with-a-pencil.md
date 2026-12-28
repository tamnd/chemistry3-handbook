---
title: Một thang đo bằng bút chì
source: content/A3-instrumental-analysis/11-electrodes-and-sensors/06-a-scale-with-a-pencil.md
source_hash: de83fd93
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn cần một cây bút chì, một cái thước và giấy. Máy đo pH và các dung dịch đệm của nó không phải là đồ trong bếp, nên chúng tôi cho bạn các số đọc. Chúng là một mô hình: chúng tôi tự đặt ra, với một cái que đã hơi cũ. **Chưa có người nào làm thử.**

## Hai dung dịch đệm và ba cốc {#sec:sen-pencil}

Mọi cốc đều ở 25 °C. Mỗi số đọc có độ không đảm bảo 1 mV.

| Trong cốc | pH | Số đọc, mV |
| --- | ---: | ---: |
| dung dịch đệm | 7,00 | 3,1 |
| dung dịch đệm | 4,00 | 175,9 |
| nước mưa | ? | xem bước 2 |
| nước chanh | ? | 227,7 |
| muối nở trong nước | ? | −71,8 |

Sau nước chanh, que được tráng rồi nhúng vào nước mưa. Có người ghi lại một con số cứ sau mười giây.

| Giây | 0 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| mV | 227,7 | 131,1 | 99,3 | 88,8 | 85,4 | 84,3 | 83,9 | 83,8 | 83,7 |

::: lab lab:sen-two-buffers (Một thang đo bằng bút chì) {kind=activity materials=none}

1. **Dự đoán.** Bao nhiêu giây sau khi đổi cốc thì bạn tin số đọc? Hãy viết ra một con số.
2. **Chờ.** Vẽ chín số đọc theo thời gian, như ở @fig:sen-lab-readings-in-time. Dùng quy tắc của @sec:sen-wait: hai số đọc cách nhau mười giây khác nhau chưa đến 0,5 mV. Bạn lấy số đọc nào?
3. **Thang đo.** Vẽ cả hai dung dịch đệm vào một đồ thị như @fig:sen-lab-two-buffers, rồi kẻ vạch thẳng qua chúng. Tìm độ dốc từ các con số. Nó bằng bao nhiêu phần trăm của 59,16 mV?
4. **Các cốc.** Đọc cả ba giá trị pH trên vạch bạn đã kẻ. Rồi tính chúng. Bút chì của bạn cách máy tính bao xa?
5. **Sai số.** Tìm vị trí $t$ của mỗi cốc giữa hai dung dịch đệm, và dùng @eq:sen-width.
6. **Ai nằm ngoài?** Đánh dấu mỗi cốc không nằm giữa hai dung dịch đệm. Bạn sẽ mua dung dịch đệm nào cho cốc ấy?
7. **Quá sớm.** Sau 10 s, bạn sẽ ghi pH nào cho cốc nước mưa? Khi ấy lượng acid sai gấp bao nhiêu lần?

:::

::: figure fig:sen-lab-readings-in-time {fig=a3-11-lab-readings-in-time width=1}
Nước mưa sau nước chanh (mô hình). Hai điểm đầu đã được vẽ, và các điểm khác dành cho bạn.
:::

::: figure fig:sen-lab-two-buffers {fig=a3-11-lab-two-buffers width=1}
Đồ thị trống cho thang đo. Hãy chép nó lên giấy kẻ ô, hoặc vẽ thẳng vào trang này.
:::

## So sánh {#sec:sen-pencil-compare}

*Chờ.* Các bước là 96,6; 31,8; 10,5; 3,4; 1,1; 0,4; 0,1 và 0,1 mV. Quy tắc được thoả mãn lần đầu giữa 50 và 60 s. Vậy hãy lấy 83,9 hoặc một số đọc sau đó. Chúng tôi lấy số cuối, 83,7.

*Thang đo.* Độ dốc là $(175{,}9 - 3{,}1)/3{,}00 = 57{,}6$ mV cho một đơn vị pH, bằng 97,4 phần trăm của độ dốc hoàn hảo. Cái que không còn mới, và nó tốt.

| Cốc | pH | $t$ | $u(\text{pH})$ | Nằm giữa hai dung dịch đệm? |
| --- | ---: | ---: | ---: | --- |
| nước mưa | 5,60 | 0,47 | 0,02 | có |
| nước chanh | 3,10 | 1,30 | 0,03 | không, thấp hơn 4 |
| muối nở trong nước | 8,30 | −0,43 | 0,03 | không, cao hơn 7 |

Một đường thẳng kẻ bằng bút chì trên giấy kẻ ô cho pH đúng đến khoảng 0,05. Ở đây sai số lớn nhất là của bút chì, không phải của que.

*Ở ngoài.* Theo @eq:sen-width, sai số của hai cốc nằm ngoài vẫn nhỏ. Nhưng phép tính này tin rằng đường ấy thẳng, và chưa ai kiểm tra điều đó ở chỗ thấp hơn 4 và cao hơn 7. Với nước chanh, một dung dịch đệm thấp hơn 3 sẽ giúp ích, và với muối nở thì một dung dịch đệm pH 10.

*Quá sớm.* Sau 10 s, số đọc là 131,1 mV, và đó là pH 4,78. Nước mưa có vẻ chứa lượng acid gấp $10^{0{,}82} = 6{,}6$ lần lượng thật. Đó là acid của nước chanh.

Điều gì bạn *không* học được ở đây? Các số đọc đi theo định luật của chúng tôi, vì chúng tôi đã tạo ra chúng bằng định luật ấy. Số đọc thật thì nhảy và trôi, và một cái que thật thì chậm trong nước mưa, vì nước này có ít ion.

## Thay đổi một điều {#sec:sen-pencil-change}

Que được tráng không kĩ, và một giọt nước chanh lọt vào nước mưa. Những số đọc nào thay đổi: các số đầu, các số cuối hay cả hai? Làm sao bạn phân biệt một cái que chậm với một cái cốc bẩn? Hãy viết ra việc bạn sẽ làm tiếp theo, trước khi đọc tiếp.

(Một cái que chậm cuối cùng cũng đến giá trị đúng. Một cái cốc bẩn thì đứng lại ở một giá trị sai. Hãy rót một cốc mới của cùng nước mưa ấy và đọc lại.)
