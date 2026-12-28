---
title: "title: Hiểu sai về các tổng và về tia laser"
source: content/A3-instrumental-analysis/07-infrared-and-raman-instruments/07-wrong-ideas-about-sums.md
source_hash: 07ddb262
translator: agent:vi-2026-12
reviewed_by: ""
---

Chúng tôi đã tìm các nghiên cứu hỏi người học về ba ý này. Chúng tôi tìm trong Crossref và Europe PMC vào tháng 12 năm 2026, và không thấy nghiên cứu nào. Vì vậy chúng tôi không nói được có bao nhiêu người nghĩ như trên trang này. Chúng tôi viết ra những điều mà chính các máy khiến người ta dễ tin.

::: misconception mis:ift-bad-spectrum (Giao thoa đồ là một phổ xấu)
"Giao thoa đồ là phổ thô, có nhiều nhiễu trong đó. Máy tính làm sạch nó."

Nghe có vẻ đúng, vì một đường cong đi vào máy tính và một đường cong đẹp hơn đi ra. Mà đường cong thô trông đúng là giống một vạch lớn với chút run rẩy ở chân.

Nhưng trục đã là một trục khác. Trong giao thoa đồ, trục là quãng đi của gương, còn trong phổ, trục là số sóng. Không có chỗ nào trong giao thoa đồ thuộc riêng về một dải. Mỗi điểm chứa ánh sáng của *mọi* màu, và mỗi màu ở trong *mọi* điểm (@sec:ift-flash). Bạn thử được điều này. Hãy làm hỏng một số đọc duy nhất, rồi nhìn vào phổ. Nếu ý thứ nhất đúng thì chỉ một chỗ của phổ bị sai. Thật ra cả mặt đất gợn sóng.

::: figure fig:ift-one-point {fig=a3-07-misconception-bad-spectrum width=1}
Hai tổng chỉ khác nhau ở một số đọc duy nhất, và hai phổ làm ra từ chúng. Một mô hình.
:::
:::

::: misconception mis:ift-raman-is-infrared (Raman là hồng ngoại dùng laser)
"Cả hai đều tìm ra dao động, vậy phổ Raman là một phổ hồng ngoại đo bằng một ngọn đèn mạnh hơn."

Nghe có vẻ đúng, vì các vạch của một phân tử đứng trên cùng một trục, và có vạch đứng ở cùng một con số.

Nhưng ánh sáng laser không bị lấy mất gì ở chỗ của một dao động. Với hồng ngoại, một photon có năng lượng đúng bằng năng lượng của dao động thì biến mất. Khi tán xạ Raman, một photon có năng lượng lớn hơn nhiều bị hắt sang bên, và một phần nhỏ năng lượng của nó ở lại (@sec:ift-pays). Vì thế hai bên hỏi phân tử hai câu khác nhau. Hồng ngoại hỏi: điện tích của bạn có dời chỗ không? Laser hỏi: đám mây electron của bạn có đổi cách bám vào ánh sáng không? Benzene trả lời bằng hai danh sách không có vạch nào chung (@sec:ift-two-lights). Một ngọn đèn mạnh hơn không làm được điều đó.
:::

::: misconception mis:ift-more-scans-right (Đo nhiều lượt thì thành đúng)
"Phổ này đã đo một nghìn lần, vậy các con số của nó đúng."

Nghe có vẻ đúng, vì trung bình của nhiều lần tốt hơn một lần, và không ai nghi ngờ điều đó.

Nhưng đo lặp chỉ làm nhỏ đi phần *run*. Một sai số lần nào cũng có thì vẫn lớn như cũ. Nếu nam châm đẩy quá sớm thì vạch chậm bị nhỏ đi trong từng lượt quét, và một nghìn lượt quét cho một diện tích sai trên một mặt đất nhẵn (@sec:ift-wait). Nếu quãng đi của gương quá ngắn thì bao nhiêu lượt quét cũng không tách được hai vạch (@sec:ift-path-and-detail). Trước hết hãy hỏi một lượt quét có đúng được không. Rồi hãy lặp lại nó.
:::
