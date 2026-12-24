---
title: Vòng bị căng
source: content/O1-organic-chemistry-i/05-molecules-that-turn/04-rings-under-strain.md
source_hash: 594db091
translator: agent:vi-2026-12
reviewed_by: ""
---

Một mạch carbon xoay được ở từng liên kết. Chuyện gì xảy ra khi hai đầu của nó nối lại với nhau? Các liên kết của vòng không còn xoay trọn vòng được nữa, vì như thế vòng sẽ đứt. Bây giờ, xoay một liên kết là kéo theo mọi liên kết khác. Trong một vòng nhỏ, ngay cả các góc cũng không còn tự do. Điều đó có tốn gì không, và ta có đo được không?

## Đặt vòng lên cân với mạch {#sec:trn-weigh-a-ring}

Ta cần một phép so sánh công bằng: hai nhóm phân tử có cùng những nguyên tử và cùng những loại liên kết, một nhóm có vòng và một nhóm không. Ba phân tử propane có cùng số nguyên tử với một cyclopropane và ba phân tử ethane. Bên nào cũng có sáu liên kết C-C và 24 liên kết C-H. Nếu một vòng không tốn gì, hai bên sẽ có năng lượng gần như bằng nhau. @fig:trn-loop cho biết các nhiệt đo được nói gì.

::: figure fig:trn-loop {fig=o1-05-strain-by-a-loop width=0.8}
Hai nhóm có cùng những nguyên tử và cùng những liên kết, đặt trên thang của nhiệt tạo thành. Nhóm có vòng đứng cao hơn.
:::

::: definition def:trn-ring-strain (Sức căng vòng) {lean="none: định nghĩa bằng cách so sánh các nhiệt đo được"}
**Sức căng vòng** của một vòng là phần năng lượng mà vòng ấy cao hơn một mạch gồm cùng những nhóm. Các nhóm của mạch có góc quen thuộc và ở dạng xen kẽ. Ta tính nó cho một mol vòng.
:::

::: example ex:trn-strain-of-three (Sức căng của vòng nhỏ nhất)
**Cyclopropane.** *Nhiệt tạo thành của các chất khí ở 25 °C là 53,3 kJ/mol với cyclopropane, −84,0 với ethane và −104,7 với propane [@linstrom2026]. Sức căng vòng trong @fig:trn-loop lớn bao nhiêu?*

*Lời giải.* Một mol cyclopropane và ba mol ethane có tất cả
$$ \qty{53.3}{kJ/mol} + 3 \times (\qty{-84.0}{kJ/mol}) = \qty{-198.7}{kJ/mol}. $$
Ba mol propane có $3 \times (-104{,}7) = -314{,}1$ kJ/mol. Hiệu của chúng là
$$ \qty{-198.7}{kJ/mol} - (\qty{-314.1}{kJ/mol}) = \qty{115.4}{kJ/mol}. $$

*Kiểm tra.* Từ ethane sang propane, mạch dài thêm một nhóm CH₂, và nhiệt tạo thành giảm 20,7 kJ/mol. Ba nhóm như thế mà không bị căng sẽ có −62,1. Cyclopropane có 53,3, tức là nhiều hơn 115,4.
:::

Phần kiểm tra chỉ cho ta lối đi ngắn. Mỗi nhóm CH₂ trong một mạch tự do được tính −20,7 kJ/mol. Với một vòng $n$ nhóm, bạn cộng $20{,}7 \times n$ vào nhiệt tạo thành của nó, và kết quả là sức căng. @fig:trn-strain-bars làm như thế với sáu vòng, rồi chia cho số nhóm.

::: figure fig:trn-strain-bars {fig=o1-05-strain-bars width=0.8}
Sức căng vòng tính cho mỗi nhóm CH₂, từ nhiệt tạo thành của các chất khí [@linstrom2026]. Cả vòng có 115, 109, 27, 1, 27 và 40 kJ/mol, từ ba nguyên tử đến tám nguyên tử.
:::

Vòng sáu hầu như không căng, còn vòng ba và vòng bốn căng nhất. Điểm không của thang này là một quy ước: nếu so với một mạch khác, có bảng ghi cho cyclohexane 5 kJ/mol thay vì 1 [@wikipediaringstrain2026]. Thứ tự của các vòng vẫn như cũ.

## Một ý hay, đúng một nửa {#sec:trn-old-theory}

Vì sao kích cỡ lại quan trọng? Adolf von Baeyer có một câu trả lời dễ vẽ. Bốn liên kết đơn của một nguyên tử carbon thích làm với nhau những góc 109,5°. Giả sử vòng phẳng như một đồng xu. Khi ấy hình học cho biết góc ở mỗi đỉnh, và @fig:trn-flat-angles cho thấy góc ấy sai bao nhiêu.

::: figure fig:trn-flat-angles {fig=o1-05-flat-angles width=1}
Bốn vòng phẳng. Các nét đứt ở đỉnh thấp nhất mở ra một góc 109,5°.
:::

Hình tam giác có góc 60°, sai 49,5°. Hình vuông sai 19,5°, còn hình ngũ giác chỉ sai 1,5°. Đến đây mọi thứ khớp với các thanh. Nhưng ý ấy còn đi tiếp: một vòng sáu phẳng sẽ có góc 120° và quá rộng, và vòng càng lớn càng tệ. Vòng năm phải là vòng tốt nhất. Trong @fig:trn-old-theory, lời đoán ấy ở bên trái.

::: figure fig:trn-old-theory {fig=o1-05-half-the-old-theory width=1}
Bên trái là điều mà các vòng phẳng đoán trước. Bên phải là cách vòng sáu thoát ra.
:::

Thiên nhiên nói không. Cyclohexane *tốt hơn* cyclopentane, và các vòng bảy, vòng tám cũng không tệ. Cái sai nằm ở chữ "phẳng". Năm 1890, Hermann Sachse, một trợ giảng ở Berlin, nhận ra rằng một vòng sáu có thể có góc 109,5° ở mọi đỉnh nếu nó rời khỏi mặt phẳng. Ông gửi kèm ý tưởng những mô hình gấp bằng giấy, và ông mất năm 1893, khi mới có ít người hiểu nó. Năm 1918, Ernst Mohr nhắc lại ý ấy, với cách sắp xếp các nguyên tử carbon trong kim cương ở trước mắt [@wikipediacyclohexaneconformation2026].

Ba nguyên tử carbon lúc nào cũng nằm trên một mặt phẳng, vì ba điểm nào cũng vậy. Mọi vòng lớn hơn chỉ có liên kết đơn đều gấp được, và tất cả đều gấp.

## Hai hoá đơn, một cái bạn đã biết {#sec:trn-two-bills}

Một vòng nhỏ phải trả tiền cho các góc của nó. Trong cyclopropane, các đám mây của liên kết không thể nằm trên đường thẳng nối các nguyên tử. Hai đám mây ở một nguyên tử carbon mở ra khoảng 104°, còn đỉnh của tam giác chỉ có 60° [@wikipediacyclopropane2026]. Vì thế các đám mây gặp nhau ở bên ngoài tam giác, như trong @fig:trn-bent-bonds. Một liên kết như vậy bị *cong*, và nó yếu hơn liên kết thẳng, vì các đám mây của nó xen phủ ít hơn.

::: figure fig:trn-bent-bonds {fig=o1-05-bent-bonds width=1}
Một mô hình của các đám mây. Bên trái là một liên kết C-C thẳng. Bên phải là ba liên kết cong của cyclopropane.
:::

Hoá đơn thứ hai thì bạn đã biết từ ethane. Trong một vòng phẳng, mỗi nhóm CH₂ đứng ngay sau nhóm bên cạnh, nên mọi hydrogen đều che nhau. Mỗi liên kết của vòng có hai cặp che nhau, và một cặp tốn 4,2 kJ/mol. Một cyclopentane phẳng có mười cặp và phải trả 42 kJ/mol cho chúng, dù các góc của nó gần như hoàn hảo.

Nhưng sức căng đo được của cyclopentane chỉ là 27 kJ/mol. Vậy nó không thể phẳng! Nó nhấc một đỉnh ra khỏi mặt phẳng, bớt được một số cặp che nhau, và trả thêm một chút cho các góc. @fig:trn-folds cho thấy điều đó, và cả cyclobutane, vòng này gấp theo một đường chéo khoảng 25° [@wikipediacyclobutane2026].

::: figure fig:trn-folds {fig=o1-05-ring-of-four-folds width=1}
Các nguyên tử carbon của cyclobutane và cyclopentane trong không gian.
:::

Vòng năm có năm đỉnh, và đỉnh nào cũng có thể là đỉnh nhô lên. Chỗ gấp chạy quanh vòng như một con sóng và không bao giờ dừng [@wikipediaringstrain2026].

Ra khỏi bảng số, sức căng có đáng kể gì không? Đó là phần năng lượng được trả lại khi vòng mở ra. Một vòng ba mở ra trong những phản ứng mà vòng sáu chẳng hề hấn gì, và trong một chương sau của tập này, một vòng gồm hai nguyên tử carbon và một nguyên tử oxygen sống nhờ điều đó.

::: check chk:trn-strain
1. @fig:trn-check-heat có bốn vòng và bốn nhiệt đốt cháy, mỗi số tính cho một mol nhóm CH₂. Nhiệt nào là của vòng nào?
2. Cyclopropane và cyclobutane có sức căng tổng cộng gần bằng nhau, 115 và 109 kJ/mol. Vì sao một nhóm CH₂ của cyclobutane vẫn dễ chịu hơn?
3. Một người bạn nói cyclopentane phải phẳng, vì hình ngũ giác có góc gần đúng. Bạn ấy đã bỏ quên điều gì?
4. Sức căng của một vòng bảy nhóm có nhiệt tạo thành −117,9 kJ/mol lớn bao nhiêu?
:::

::: figure fig:trn-check-heat {fig=o1-05-check-which-ring-gives-heat width=0.8}
Bốn vòng, và bốn nhiệt đốt cháy tính bằng kJ cho một mol nhóm CH₂. Các nhiệt xếp theo độ lớn, không theo vòng.
:::
