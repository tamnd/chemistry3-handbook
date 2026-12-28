---
title: Dựng một máy đo phổ
source: content/A3-instrumental-analysis/04-build-a-spectrometer/index.md
source_hash: f7596d08
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:grt-opening {fig=a3-04-opening-three-lamps width=1}
Một ngọn đèn sau tờ giấy trắng, nhìn qua một tấm phim có 500 khe mảnh trong mỗi milimét. Ngọn đèn đứng ở giữa, và các màu của nó đứng ở bên trái và bên phải. Không bao giờ nhìn mặt trời, tia laser hay hình phản chiếu của chúng, dù bằng mắt, bằng tấm phim hay bằng máy ảnh.
:::

**Không bao giờ nhìn mặt trời, tia laser hay hình phản chiếu của chúng, dù có hay không có tấm phim. Ánh sáng ấy có thể làm hại mắt bạn suốt đời.**

Ngoài trời đã tối. Trên bàn có một ngọn đèn, và trước đèn là một tờ giấy trắng. Bạn giơ một mảnh phim nhỏ trong suốt trước mắt và nhìn vào tờ giấy. Bây giờ có ba ngọn đèn (@fig:grt-opening).

Ngọn ở giữa vẫn trắng như trước. Hai ngọn kia là những dải màu, một dải bên trái và một dải bên phải. Trong cả hai, màu lam ở gần giữa nhất và màu đỏ ở ngoài cùng. Hãy xoay tấm phim như xoay một cái bánh xe, và hai dải ấy đi vòng quanh ngọn đèn.

Tấm phim giá vài đồng xu. Trong nó không có chất màu và không có lăng kính. Nó là một miếng nhựa trong có những vạch được ép vào, mảnh đến mức không nhìn thấy. Ở Tập P1, bạn đã dán một tấm phim như thế vào một đầu của cái hộp giày, đầu kia có khe hở giữa hai miếng bìa, và bạn đọc các màu của một ngọn đèn trên một dải giấy (@lab:lin-spectroscope).

Trong phòng thí nghiệm có một cái máy làm cùng công việc ấy. Ánh sáng vào qua một khe hở, những đường vạch phân loại nó, và có thứ gì đó đọc xem mỗi màu rơi xuống đâu. Cái máy nặng, nó có một cái nắp không ai được mở, và nó đắt hơn nhiều so với một cái hộp, một tấm phim và một chiếc điện thoại.

Cả hai phân loại ánh sáng theo cùng một quy tắc. *Vậy tiền đã mua được gì?*

Nhiều người có ngay câu trả lời: một máy ảnh tốt hơn, có nhiều điểm ảnh hơn. Hãy giữ câu trả lời ấy lại một lúc. Bạn sẽ biến cái hộp của mình thành một máy đo, có thang đo, có sai số và có mẫu trắng. Rồi chính bạn nói được bộ phận nào của cái hộp đặt ra giới hạn cho nó.

::: figure fig:grt-three-views {fig=a3-04-three-views-grating width=1}
Ba cách nhìn một tấm phim có những khe mảnh. Trái: điều bạn thấy. Giữa: các sóng rời nhiều khe và đi đúng nhịp theo một hướng, không đúng tỉ lệ. Phải: quy tắc biến một hướng thành một bước sóng.
:::

## Mục tiêu

Sau chương này bạn có thể:

- tìm ra quy tắc của cách tử từ hai cái khe, và nói một tấm phim cho thấy mỗi màu mấy lần;
- đổi một vị trí trên cây thước ra một bước sóng, và nói sai số lớn bao nhiêu và từ đâu mà ra;
- nói một cái khe làm gì với một vạch sắc nét, với một dải rộng và với ánh sáng;
- tìm ánh sáng lạc của một máy và nói từ độ hấp thụ nào trở lên thì máy không thấy được nữa;
- đọc trang số liệu của một máy mua sẵn, và nói dòng nào trong đó quan trọng với câu hỏi của bạn;
- đo độ hấp thụ ở một bước sóng do bạn chọn bằng một cái hộp, một tấm phim và một chiếc điện thoại.

## Bạn đã sẵn sàng chưa?

Bạn cần dãy khe ở Tập P1 (@eq:lin-grating), độ hấp thụ và ánh sáng lạc ở A1 (@law:bee-beer-lambert, @def:bee-stray-light), và với bài thực hành thì cần các mẫu trắng của hai chương trước (@sec:noi-two-beams, @def:det-quantification).

1. Hai sóng có cùng chiều dài 500 nm. Một sóng đến chậm hơn sóng kia 1000 nm. Chúng cộng lại hay triệt tiêu nhau?
2. Trong một tam giác vuông, một cạnh góc vuông dài 300 mm và cạnh kia dài 85 mm. Góc nào nằm đối diện cạnh 85 mm?
3. Một phần mười ánh sáng đi qua được một cái cốc. Độ hấp thụ là bao nhiêu?
4. Một máy có 1 phần trăm ánh sáng lạc. Độ hấp thụ lớn nhất mà nó cho thấy được là bao nhiêu?

Các câu trả lời là: chúng cộng lại, vì 1000 nm là đúng hai bước sóng; 15,8°, vì tang của góc là 0,283; 1; 2.

## Dự đoán

Bạn nhìn một ngọn đèn chỉ phát ra một màu duy nhất. Qua cái hộp, bạn thấy nó như một vạch đứng. Bây giờ bạn làm khe hở giữa hai miếng bìa hẹp còn một nửa.

- Vạch giữ nguyên bề rộng và yếu đi.
- Vạch hẹp còn một nửa.
- Vạch rộng ra, vì ánh sáng xoè ra ở một khe hở hẹp.

Còn ánh sáng trong vạch thì sao? Hãy viết ra cả hai câu trả lời, kèm một câu nêu lí do. @sec:grt-slit-makes-line cho bạn biết.
