---
title: Năm ý nghĩ sai về tính toán
source: content/F1-mathematics-for-chemists/13-when-algebra-fails/07-five-beliefs-about-computing.md
source_hash: a4e262cf
translator: agent:vi-2026-12
reviewed_by: ""
---

Với một số chủ đề của bộ sách này, đã có người đếm xem bao nhiêu người học giữ một niềm tin sai. Với việc tính theo từng bước, chúng tôi không biết con số nào như thế. Năm khung dưới đây là những niềm tin mà chúng tôi đoán là hay gặp, và vài điều trong đó chính chúng tôi đã tin khi viết các chương trình cho chương này. Ở mỗi khung, hãy trả lời câu hỏi trước rồi mới đọc tiếp.

::: misconception mis:num-no-formula (Không có công thức thì không có đáp số)
Phương trình của nước chanh không có nghiệm viết được bằng căn. Có phải vì thế mà pH của nó kém chính xác hơn $\sqrt{2}$?

Không. Bạn có thể tính pH đến mười chữ số, và mười chữ số tiếp theo chỉ tốn thêm khoảng ba mươi lần đoán. Khi bạn bấm phím $\sqrt{2}$ hay $\mathrm{e}^x$, máy tính bỏ túi làm gì? Nó không có danh sách mọi đáp số. Nó tính ra một con số đến đủ số chữ số mà màn hình cần, rồi dừng lại. Một công thức có dấu căn chỉ giao phần việc cuối cùng cho kẻ khác. "Không có công thức" là một câu nói về các kí hiệu của ta, chứ không phải về cái cốc (@sec:too-high-or-too-low).
:::

::: misconception mis:num-program-is-right (Chương trình đưa ra thì phải đúng)
Một chương trình in ra nồng độ oxonium là $-1{,}327$ mmol/L, và không báo lỗi gì. Nó hỏng rồi sao?

Nó đã làm tốt việc của mình. Người ta hỏi nó một con số làm cho một biểu thức bằng không, và con số này làm được thế. Mọi phép tính đều đúng mà vẫn có ba thứ có thể sai: phương trình, một hằng số, và việc chọn nghiệm nào trong nhiều nghiệm. Chương trình không thấy thứ nào trong đó. Hãy tìm một giá trị không thể có, đặt con số trở lại vào phương trình, đổi độ dài bước, và tìm một trường hợp đã biết đáp số (@sec:num-four-tests).
:::

::: misconception mis:num-shorter-is-better (Bước ngắn hơn thì luôn tốt hơn)
Mười bước cho pentoxide để lại sai số 0,017, và một trăm bước để lại 0,0017. Mười triệu bước có tốt hơn mười bước một triệu lần không?

Không, nếu các số bị làm tròn. Trong @fig:num-too-short, mỗi kết quả được giữ đến sáu chữ số thập phân, như các số trong một cái bảng. Cho đến mười nghìn bước, sai số giảm như đã hứa. Rồi nó lại leo lên. Với một triệu bước, phần còn lại hoá ra là 0,556 chứ không phải 0,407, và với hai triệu bước nó đứng mãi ở 1,000. Khi ấy phần mất đi trong một bước nhỏ hơn nửa đơn vị của chữ số cuối. Nó bị làm tròn thành không, và chẳng bao giờ có gì xảy ra. Máy vi tính của bạn giữ khoảng mười sáu chữ số chứ không phải sáu, nên chỗ quay đầu đến muộn hơn nhiều. Nhưng nó vẫn đến. Đó lại là thung lũng ở @sec:apx-valley, một bên là độ cong, bên kia là nhiễu.
:::

::: figure fig:num-too-short {fig=f1-13-too-short width=1}
Sai số của phương pháp Euler cho pentoxide sau mười phút. Cả hai thang đi theo luỹ thừa của mười. Trong các lần tính của đường nét liền, phần mất đi và phần còn lại mới của mỗi bước được làm tròn đến sáu chữ số thập phân.
:::

::: misconception mis:num-tangent-finds-it (Cuối cùng thì tiếp tuyến bao giờ cũng đến nơi)
Bạn thử $x^3 - 2x + 2 = 0$ với điểm xuất phát 0. Tiếp tuyến đầu tiên đáp xuống ở 1. Bạn cần thêm bao nhiêu bước nhảy nữa?

Bao nhiêu bước cũng không đủ. Từ 1, tiếp tuyến dẫn về 0, và từ 0 nó dẫn đến 1. @fig:num-to-and-fro cho thấy hai đường ấy. Bắt đầu ở 0,1 cũng không giúp gì, vì sau vài bước nhảy nó rơi vào đúng cái vòng ấy. Bắt đầu ở $-2$ thì đi đến $-1{,}8$, rồi đến $-1{,}7699$ và đến nghiệm, $-1{,}7693$. Số chữ số tăng gấp đôi là lời hứa cho một điểm xuất phát gần nghiệm, chứ không phải cho mọi điểm xuất phát (@sec:num-jump-to-nowhere). Vậy hãy đếm số bước nhảy, và khi đã quá chừng mười bước thì dừng lại và chia đôi.
:::

::: figure fig:num-to-and-fro {fig=f1-13-to-and-fro width=1}
Đường cong $x^3 - 2x + 2$ với hai tiếp tuyến của nó. Đường này đáp xuống đúng chỗ đường kia xuất phát.
:::

::: misconception mis:num-three-protons-three-steps (Ba proton thì ba bậc)
Citric acid cho ba proton. Trong lúc soda đi vào nước chanh, pH có bao nhiêu bậc?

Một, và nó đến ở cuối. Muốn có một bậc thì phải có khoảng trống: một proton phải đi gần hết trước khi proton tiếp theo bắt đầu đi. Ba giá trị $\mathrm{p}K_\mathrm{a}$ của citric acid gần nhau đến mức lúc nào cũng có hai proton cùng rời đi, và các bậc của chúng hoà thành một con dốc (@sec:num-the-curve). Phosphoric acid cũng có ba proton, và thấy được hai bậc đầu tiên của nó, vì các giá trị của nó nằm cách xa nhau (@sec:buf-many-protons). Số proton không quyết định điều này. Khoảng cách giữa các hằng số mới quyết định, và bạn có thể thử điều đó ngay trong bếp (@lab:num-lemon).
:::

Trong cả năm khung, máy tính được tin quá nhiều hoặc quá ít. Thứ nó đưa cho bạn là câu trả lời cho câu hỏi bạn đã gõ vào. Đó có phải là câu hỏi mà bạn có không?
