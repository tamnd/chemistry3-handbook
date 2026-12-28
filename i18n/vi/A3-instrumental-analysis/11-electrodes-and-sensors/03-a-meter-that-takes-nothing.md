---
title: Một cái máy không lấy gì cả
source: content/A3-instrumental-analysis/11-electrodes-and-sensors/03-a-meter-that-takes-nothing.md
source_hash: 72aa436c
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một trăm triệu ôm {#sec:sen-divider}

Hãy lấy một cái vôn kế thường trong ngăn kéo và nối nó với một que đo pH hoàn hảo. Trong dung dịch đệm pH 4, nó phải chỉ 177,5 mV. Nó chỉ 16. Que hỏng rồi sao?

Không. Thuỷ tinh dẫn điện kém, kể cả khi nó mỏng. Thành của một cái bầu có từ 50 đến 500 triệu ôm [@wikipediaglasselectrode2026]. Trong các ví dụ, chúng tôi lấy 100 triệu, tức là $10^8$ Ω. Mà một cái vôn kế cần một chút dòng điện thì mới đọc được. Dòng điện này phải đi qua thuỷ tinh, và ở đó nó dùng hết một phần điện áp.

::: figure fig:sen-voltage-divider {fig=a3-11-voltage-divider width=1}
Một điện áp và hai điện trở trong một mạch kín. Dòng điện ở mọi nơi đều như nhau, nên mỗi điện trở lấy phần của nó. Máy chỉ cho thấy phần nằm trên chính nó.
:::

Cùng một dòng điện $I$ chạy qua thuỷ tinh có điện trở $R_\mathrm{g}$ và qua máy có điện trở $R_\mathrm{m}$. Vậy $I = E/(R_\mathrm{m} + R_\mathrm{g})$, và máy chỉ $R_\mathrm{m}I$:

$$ E_\text{read} = E\,\frac{R_\mathrm{m}}{R_\mathrm{m} + R_\mathrm{g}} . $$ {#eq:sen-divider}

::: example ex:sen-poor-meter (Ba cái máy và một cái que)
Thuỷ tinh có $10^8$ Ω, và điện áp thật trong dung dịch đệm pH 4,00 là 177,5 mV.

*Cái máy trong ngăn kéo, $10^7$ Ω.* Phần nó nhận được là $10^7/(1{,}1 \times 10^8) = 0{,}091$. Nó chỉ 16,1 mV, và với độ dốc hoàn hảo thì đó là pH 6,73.

*Một cái tốt hơn, $10^9$ Ω.* Phần ấy là 0,909. Nó chỉ 161,4 mV, và đó là pH 4,27.

*Một máy đo pH, $10^{12}$ Ω.* Phần ấy là 0,9999. Nó mất 0,02 mV, một phần trăm của một phần trăm.
:::

::: figure fig:sen-meter-against-glass {fig=a3-11-meter-against-glass width=1}
Phần điện áp đọc được, khi thuỷ tinh có $10^8$ Ω. Khi máy có cùng điện trở với thuỷ tinh, một nửa bị mất. Khi điện trở của máy lớn gấp mười nghìn lần, phần bị mất nhỏ đến mức không thấy được.
:::

Vậy đầu dò của máy đo này không có *thang đo* tốt hơn cái máy trong ngăn kéo. Nó có một cánh cửa tốt hơn. Nó hỏi thuỷ tinh về điện áp, và hầu như không lấy gì để đổi lấy câu trả lời. Với 177,5 mV trên $10^{12}$ Ω, dòng điện là $1{,}8 \times 10^{-13}$ A. Trong mười giây, đó là điện tích của mười một triệu ion. Trong cốc có gấp một triệu triệu lần số ấy.

## Một mẹo, và chỗ nó thất bại {#sec:sen-poor-meter-trick}

Có lẽ bạn đã thấy một lối thoát. Cái máy kém làm mất 9,1 phần trăm của *mọi* điện áp. Nếu bạn chỉnh nó bằng hai dung dịch đệm, nó tìm ra độ dốc 53,8 mV thay cho 59,2 và làm việc với con số ấy. Phần mất đi không còn ảnh hưởng nữa!

Điều này đúng, và vào một ngày đẹp trời thì nó dùng được. Nhưng điện trở của thuỷ tinh không phải là hằng số. Khi lạnh, nó khác, và ở cái que kế tiếp, nó cũng khác. Độ dốc sẽ đi theo từng thay đổi ấy, và không ai thấy được. Với $10^{12}$ Ω, điện trở của thuỷ tinh có thể thay đổi tuỳ thích từ 50 đến 500 triệu: phần mất đi vẫn không quá 0,05 phần trăm.

Đó là một cách nghĩ tốt về từng cái hộp của một máy đo. Một mất mát đã biết thì hiệu chỉnh được. Một mất mát tự nó thay đổi thì không. Vậy hãy dựng cái hộp sao cho mất mát ấy nhỏ.

Một cái phích cắm bẩn có thể làm hỏng tất cả. Một chút muối và nước giữa hai chân cắm là con đường thứ hai cho dòng điện, bên cạnh cái máy. Nếu con đường ấy có $10^9$ Ω thì cái máy $10^{12}$ Ω của bạn làm việc như cái máy $10^9$ Ω. Trên màn hình không ai thấy điều đó, nhưng độ dốc giữa hai dung dịch đệm cho bạn biết: 91 phần trăm.

## Một sợi dây là một cái ăng-ten {#sec:sen-cable}

Phía sau một trăm triệu ôm, chỉ một ít điện tích cũng đã là một điện áp. Có người đi ngang qua, một ống tay áo len cử động, cái đèn kêu rì rì. Một sợi dây trần giữa que và máy cảm thấy hết những thứ ấy, còn điện tích thì không có đường nào để thoát đi nhanh.

::: figure fig:sen-shake-the-cable {fig=a3-11-shake-the-cable width=1}
Cùng một số đọc với một sợi dây trần và với một sợi dây nằm trong lưới kim loại, một mô hình. Một bàn tay cử động gần sợi dây ba lần. Giá trị trung bình thì như nhau.
:::

Cách chữa là một tấm lưới kim loại bọc quanh sợi dây. Lưới bắt lấy các điện tích, và sợi dây bên trong được yên. Đây chính là ý ở Chương 2: trước hết ngăn không cho nhiễu lọt vào, sau đó mới lấy trung bình. Vì lí do này, sợi cáp của que đo pH thì to, và nó ngắn.

## Hãy chờ {#sec:sen-wait}

Hãy trở lại trang đầu của chương này. Cái que ra khỏi cốc này và vào cốc kế tiếp. Con số chạy, chậm dần rồi đứng lại. Vì sao nó cần thời gian?

Phần điện thì nhanh. Thuỷ tinh và sợi cáp cùng nhau chứa một ít điện tích, và với $10^8$ Ω thì điện tích ấy thoát đi trong vài phần trăm giây. Phần chậm là nước. Một màng nước mỏng của cốc trước còn bám trên thuỷ tinh và trong cái lỗ nhỏ, và các ion phải đi lang thang xuyên qua nó.

::: figure fig:sen-drift-to-the-value {fig=a3-11-drift-to-the-value width=1}
Một cái que đi từ dung dịch đệm pH 4 vào nước máy pH 7, một mô hình với thời gian đặc trưng 8 s. Ba người đọc nó ở ba thời điểm và ghi ba con số.
:::

Trong mô hình, khoảng cách đến giá trị thật cứ mỗi giây lại giảm theo cùng một hệ số. Sau 10 s que chỉ 6,14, sau 20 s chỉ 6,75 và sau 40 s chỉ 6,98. Không ai làm sai điều gì với máy. Hai người đầu đã đọc cả cốc trước đó.

Khi nào thì được đọc? Không phải "khi con số trông có vẻ yên". Hãy đặt một quy tắc trước khi bắt đầu: hai số đọc cách nhau mười giây khác nhau chưa đến 0,5 mV. Rồi ghi lại con số *và* quy tắc ấy. Giữa hai cốc, que được tráng, và trong dung dịch loãng, nó cần nhiều thời gian hơn trong dung dịch đặc.

::: check chk:sen-poor-meter
Dùng @fig:sen-check-poor-meter. Bốn người đo cùng những dung dịch đệm bằng cùng một cái que, và mỗi người có một cái máy khác nhau.

1. Ai có cái máy rẻ nhất? Bạn thấy điều đó ở đâu?
2. Máy của ai dùng được sau khi lập thang đo bằng hai dung dịch đệm? Có mối nguy nào?
3. Một đường có độ dốc đúng nhưng nằm quá cao. Bạn xem cái hộp nào?
4. Con số cứ giảm chậm, suốt mười phút. Đó là do máy, do thuỷ tinh hay do cái cốc? Làm sao bạn tìm ra?
:::

::: figure fig:sen-check-poor-meter {fig=a3-11-check-poor-meter width=1}
Dùng cho @chk:sen-poor-meter. Bốn cái máy nối với một cái que, một mô hình.
:::
