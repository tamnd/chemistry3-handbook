---
title: Cân bằng khi có phản ứng
source: content/T1-chemical-engineering-principles/04-balances-with-reactions/index.md
source_hash: 694f8d38
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:rxb-opening-level-beam {fig=t1-04-opening-level-beam width=1}
Một đòn cân, bên trái là một khối nhiên liệu, bên phải là một đống khói. Đống khói lớn hơn nhiều, mà đòn cân vẫn nằm ngang. Trong hình còn thiếu một thứ.
:::

Một tấn khí thiên nhiên đi vào nồi hơi. Gần ba tấn carbon dioxide đi ra qua ống khói. Sao khói lại nặng hơn nhiên liệu được?

Nghe như một trò đánh lừa. Bạn đã đốt một thứ, mà đốt thì phải ít đi chứ? Khúc củi đến sáng là hết, cây nến cháy thì ngắn dần. Nhưng hãy nhìn @fig:rxb-opening-level-beam. Nếu đòn cân nằm ngang mà một bên trông bé quá, thì hẳn có người đã quên vẽ một khối. Khối nào? Bạn đang hít thở nó đấy.

::: figure fig:rxb-three-views-flame {fig=t1-04-three-views-flame width=1}
Một ngọn lửa khí, nhìn theo ba cách: điều bạn thấy, điều các phân tử làm, và điều ghi trong bảng nguyên tử.
:::

Ở Chương 3 không có gì phản ứng (@sec:mbl-four-terms). Cái gì vào thì ra, và bạn gạch hai số hạng *tạo ra* và *tiêu hao* trước khi bắt đầu. Bây giờ hai số hạng ấy trở lại. Methane đi vào ngọn lửa, mà không có methane nào đi ra. Hơi nước đi ra, mà chẳng có hơi nước nào đi vào (@fig:rxb-three-views-flame). Vậy câu của Chương 3 không còn dùng được ở đây sao? Không phải. Nó vẫn đúng như trước, nếu bạn đem hỏi đúng thứ. Chương này chỉ cho bạn những thứ ấy là gì.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết phép cân bằng của một cái hộp có phản ứng theo hai cách, bằng độ tiến triển và bằng nguyên tử;
- đọc độ chuyển hoá, độ chọn lọc và hiệu suất từ một bảng các dòng, và không bao giờ lẫn chúng với nhau;
- tính lượng không khí mà ngọn lửa cần, và tìm phần không khí dư từ oxygen trong ống khói;
- nói được có bao nhiêu phản ứng là mới, trước khi đếm bất cứ thứ gì;
- tìm lượng carbon dioxide thoát ra từ *đá* trong một nhà máy xi măng, và kiểm tra một lời khẳng định về nó.

## Bạn đã sẵn sàng chưa?

<!-- chb:allow Q002 the reader has to balance this line -->
1. Hãy cân bằng $\ce{C3H8 + O2 -> CO2 + H2O}$. Một mol propane cần bao nhiêu mol oxygen?
2. 6 mol hydrogen gặp 2 mol oxygen và tạo thành nước. Cái gì còn thừa, và có bao nhiêu nước?
3. Một dòng có năm chất, và bạn biết hai con số của nó. Còn thiếu bao nhiêu số?

Sau đây là câu trả lời. Ở câu 1 là $\ce{C3H8 + 5O2 -> 3CO2 + 4H2O}$, vậy cần 5 mol. Ở câu 2, oxygen được dùng hết, 4 mol hydrogen đi cùng với nó, và còn thừa 2 mol hydrogen bên cạnh 4 mol nước. Ở câu 3 còn thiếu ba số, vì một dòng có bao nhiêu chất thì có bấy nhiêu con số. Tập P1 nói về chất phản ứng hết trước (@def:lim-limiting), còn Chương 3 của tập này nói về cách đếm (@sec:mbl-count-the-locks).

> **Độ tiến triển của phản ứng.** Phương trình là một công thức nấu ăn, và độ tiến triển $\xi$ cho biết công thức ấy đã được dùng bao nhiêu lần, tính bằng mol. Với $\ce{N2 + 3H2 -> 2NH3}$ và độ tiến triển 5 mol, 5 mol nitơ và 15 mol hydrogen đã mất đi, và có 10 mol ammonia. Tập P2 định nghĩa nó ở @def:eqp-extent.

> **Bảng nguyên tử.** Hãy viết các chất cạnh nhau, và các nguyên tố cái nọ dưới cái kia. Ở mỗi ô là số nguyên tử: 1 cho carbon của $\ce{CH4}$, và 4 cho hydrogen của nó. Tập F1 gọi bảng này là ma trận nguyên tử (@def:bal-atom-matrix). Ở @sec:rxb-how-many-new bạn cần một con số lấy từ bảng ấy: số hàng nói được điều gì mới.

## Dự đoán

Hôm nay khí trong một ống khói có nhiều oxygen hơn hôm qua, còn nhiên liệu thì vẫn thế. Hôm nay nồi hơi nhận được nhiều không khí hơn, hay ít hơn? Hãy ghi câu trả lời và một lí do. Lời giải ở @ex:rxb-from-oxygen-to-air.
