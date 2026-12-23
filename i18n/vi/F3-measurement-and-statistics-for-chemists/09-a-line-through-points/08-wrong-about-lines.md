---
title: Bốn ý sai về đường thẳng
source: content/F3-measurement-and-statistics-for-chemists/09-a-line-through-points/08-wrong-about-lines.md
source_hash: 37c68e13
translator: agent:vi-2026-12
reviewed_by: ""
---

Ý nào trong số này nghe cũng hợp lí, và ý nào sớm muộn cũng cho một con số sai. Trong mỗi khung, hãy tự trả lời câu hỏi trước khi đọc tiếp.

::: misconception mis:fit-good-r-means-line (r bình phương đẹp chưa làm nên đường thẳng)
Bạn đo một thứ ở mười một nhiệt độ, và đường thẳng tốt nhất có $r^2 = 0{,}998$. Bạn có được viết rằng nó giảm theo một đường thẳng không?

Đây là số liệu thật. Roger Bates và Gladys Pinching đã đo $\mathrm{p}K_\mathrm{a}$ của ion amoni, con số nói ion ấy nhường một proton dễ đến đâu, từ 0 đến 50 °C [@bates1949, Table 3]. Nhìn bên trái của @fig:fit-ammonia-bow, bạn sẽ kí tên cho đường thẳng. Nhìn bên phải thì không. Đường thẳng sai 0,039 ở cả hai đầu, mà mỗi giá trị tốt đến 0,001. Con số $r^2$ so sánh đường thẳng với trường hợp không có đường nào (@sec:what-r-squared-says). Muốn so sánh nó với một đường cong, bạn cần các phần dư.
:::

::: figure fig:fit-ammonia-bow {fig=f3-09-ammonia-bow width=1}
Ion amoni từ 0 đến 50 °C. Trái: các giá trị và đường thẳng tốt nhất của chúng, với $r^2 = 0{,}998$. Phải: các phần dư của cùng đường thẳng ấy, tính theo phần nghìn. Dữ liệu: [@bates1949, Table 3].
:::

::: misconception mis:fit-must-start-at-zero (Đường thẳng không bắt buộc đi qua số 0)
Không có sulfur dioxide thì không có ánh sáng. Vậy đường thẳng của các khí chuẩn có phải đi qua số 0?

Trong một bài làm ở nghiên cứu của Casey, 8 trong 33 sinh viên bắt đường thẳng của mình đi qua góc đồ thị, và hai người trong số ấy nói rằng đồ thị bắt đầu từ đó [@casey2015]. Nhà hoá học có một lí do tốt hơn, và nó vẫn có thể sai. Một máy đo có thể chỉ một chút khi chẳng có gì, và một đường có thể cong đi trên quãng dài xuống số 0, nơi không có mẫu chuẩn nào. Năm mẫu chuẩn của NIST cho hằng số $-0{,}0068 \pm 0{,}0022$. Con số ấy nằm dưới số 0 ba độ không đảm bảo, và với năm điểm thì ngay cả điều này cũng chưa kết luận được. Nếu bạn ép đường thẳng qua số 0, các phần dư chạy từ $-20$ đến $+14$ theo đơn vị $10^{-4}$, còn đường thẳng tự do chỉ để lại từ $-5$ đến $+10$ (@fig:fit-forced-through-zero). Với C05, ở giữa, đường bị ép cho 49,51 và không gây hại gì. Với một tỉ số 0,8, nó cho 39,94 thay cho 40,01, và đó là gần ba lần độ không đảm bảo của đường thẳng tự do ở đấy (@sec:fit-trumpet).

Nếu bạn biết máy chỉ bao nhiêu khi trong máy chẳng có gì, hãy đo điều này và dùng nó như thêm một điểm. Khi ấy điểm này tự nói cho mình.
:::

::: figure fig:fit-forced-through-zero {fig=f3-09-forced-through-zero width=1}
Các phần dư của năm khí chuẩn, tính theo phần vạn của tỉ số. Trái: đường thẳng tự do không để lại trật tự nào. Phải: đường bị ép không đủ dốc, nên các phần dư của nó tăng từ trái sang phải. Nét gạch: đường thẳng tự do, nhìn từ đường bị ép. Dữ liệu: [@possolo2015, example E18].
:::

::: misconception mis:fit-hit-the-points (Một đường thẳng tốt có thể trượt mọi điểm)
Hai đường thẳng nằm trên cùng năm điểm. Một đường trúng đúng hai điểm, đường kia không trúng điểm nào. Bạn lấy đường nào?

Bạn đã biết câu trả lời cho đồng hồ: đường thẳng tốt nhất không trúng điểm nào, và nó thắng (@sec:fit-three-candidates). Vậy một đường thẳng nên đi gần đến đâu? Mỗi điểm có một thanh sai số, một độ không đảm bảo về mỗi phía. Nếu các thanh trung thực thì đường thẳng thật cắt khoảng hai trong ba thanh, và đường thẳng tốt nhất cắt thêm vài thanh nữa, vì nó được làm ra cho khớp với các điểm này. Ở @fig:fit-sulfur-dioxide-residuals, nó cắt bốn trong năm thanh và đi cách một điểm hai lần độ dài thanh. Một đường thẳng tốt trông như thế. Một đường thẳng cắt mọi thanh ở gần giữa mới đáng lo hơn: khi ấy các thanh quá dài, hoặc có người đã chọn các điểm.
:::

::: figure fig:fit-sulfur-dioxide-residuals {fig=f3-09-sulfur-dioxide-residuals width=0.8}
Năm khí chuẩn lệch khỏi đường thẳng tốt nhất bao xa, tính theo phần vạn của tỉ số. Mỗi thanh là độ lệch chuẩn của mười lần đo, chia cho $\sqrt{10}$. Dữ liệu: [@possolo2015, example E18].
:::

::: misconception mis:fit-goes-on-for-ever (Một đường thẳng không kéo dài mãi)
Một đường thẳng khớp với điện cực bạc từ 0 đến 45 °C, và không phần dư nào lớn hơn 1,0 mV. Nó nói gì về 95 °C, và bạn tin nó đến đâu?

@fig:fit-beyond-the-last-point có câu trả lời. Đường thẳng nói 0,1778 V ở 95 °C, và công thức cho con số này một độ không đảm bảo 1,0 mV. Điện cực chỉ 0,1651 V. Đường thẳng trật 13 mV, gần mười ba lần độ không đảm bảo. Công thức không có lỗi. Nó nói điều gì xảy ra *nếu* đường thẳng cứ thế đi tiếp, và chỉ một điểm ở ngoài ấy mới cho bạn biết có đúng thế không. Ở trong khoảng của các điểm, đường thẳng đã được thử. Ở ngoài điểm cuối, nó là một phỏng đoán (@sec:fit-trumpet).
:::

::: figure fig:fit-beyond-the-last-point {fig=f3-09-beyond-the-last-point width=0.9}
Một đường thẳng qua mười nhiệt độ đến 45 °C, và điều điện cực đã làm sau đó. Dải cho thấy một độ không đảm bảo của đường thẳng về mỗi phía. Dữ liệu: [@bates1954, Table 1].
:::

Bốn ý này có một gốc chung. Đường thẳng tốt nhất trả lời một câu hỏi: trong mọi đường thẳng, đường nào để lại tổng bình phương nhỏ nhất? Nó không trả lời những câu hỏi mà ta muốn nhờ nó trả lời. Đây có phải là đường thẳng không? Nó có bắt đầu từ số 0 không? Nó có đi tiếp như thế không? Những câu ấy bạn phải hỏi từng câu một, và mỗi câu cần một đồ thị hoặc thêm một điểm.
