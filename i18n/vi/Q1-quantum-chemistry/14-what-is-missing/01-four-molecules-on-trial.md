---
title: Bốn phân tử ra toà
source: content/Q1-quantum-chemistry/14-what-is-missing/01-four-molecules-on-trial.md
source_hash: 9b97a6e6
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phương pháp ra trước toà. Đó là một định thức tốt nhất, phương pháp của Chương 13. Các nhân chứng là bốn phân tử có liên kết đã được đo từ lâu. Ta hỏi mỗi nhân chứng ba điều: liên kết của bạn mạnh bao nhiêu, dài bao nhiêu, và điện tích âm nằm ở phía nào?

## Mạnh bao nhiêu {#sec:mis-how-strong}

::: example ex:mis-four-bonds (Bốn liên kết)
*Câu hỏi.* Theo một định thức, cần bao nhiêu năng lượng để kéo một phân tử ra thành hai nguyên tử của nó?

*Cách làm.* Ta tính năng lượng của phân tử ở độ dài đo được, và năng lượng của hai nguyên tử, tất cả với bộ cc-pVTZ. Trong nguyên tử, các orbital của hai chiều spin được phép khác nhau, vì các electron độc thân của nó cần điều ấy. Lấy năng lượng của các nguyên tử trừ năng lượng của phân tử thì được độ sâu của thung lũng. Với $\ce{N2}$, đó là
$$ 2 \times (-\qty{54.4007}{}) - (-\qty{108.9835}{}) = \qty{0.1821}{}\ E_\mathrm{h} = \qty{5.0}{}\ \text{eV} . $$

| Phân tử | Một định thức | Chùm tương tác | Đo được |
| --- | --- | --- | --- |
| $\ce{N2}$ | 5,0 eV | 9,4 eV | 9,9 eV |
| $\ce{CO}$ | 7,5 eV | 10,9 eV | 11,2 eV |
| $\ce{HF}$ | 4,2 eV | 5,9 eV | 6,1 eV |
| $\ce{F2}$ | −1,6 eV | 1,5 eV | 1,7 eV |

*Hãy nhìn các cột.* Cột thứ nhất ở đâu cũng nhỏ hơn thật rất nhiều, từ 2 đến 5 eV. Cột thứ hai là một phương pháp tốt hơn, với cùng những hàm ấy. Nó lệch vài phần mười electronvolt, và phần lớn chỗ lệch là do bộ hàm.
:::

*Chùm tương tác* (tiếng Anh: coupled cluster) là tên của một phương pháp cho phép các cặp electron tránh nhau. Ở đây nó chỉ làm nhân chứng. Nó làm việc thế nào là chuyện của Tập Q3. Các số đo được là độ sâu của những thung lũng. Để có chúng, chúng tôi lấy năng lượng liên kết đo được trong các bảng nhiệt [@cox1989] rồi cộng thêm dao động nhỏ nhất, thứ mà không phân tử nào bỏ đi được [@huberherzberg2026].

::: figure fig:mis-bonds-on-trial {fig=q1-14-bonds-on-trial width=1}
Vẫn bốn phân tử ấy, mỗi phân tử ba thanh: một định thức, chùm tương tác, đo được. Cả hai phép tính đều dùng bộ cc-pVTZ.
:::

Trong @fig:mis-bonds-on-trial có hai kiểu sai. Với $\ce{N2}$, $\ce{CO}$ và $\ce{HF}$, câu trả lời sai *về độ lớn*. Có một liên kết, và nó quá yếu. Với $\ce{F2}$, câu trả lời sai *về bản chất*. Ta hỏi "phân tử có giữ được nhau không?", và nó trả lời "không". Một độ lớn sai thì chữa được bằng một phép sửa nhỏ. Muốn chữa một câu có hay không bị sai thì phép sửa phải lớn bằng chính điều đang nói đến.

Nhân tiện, phân tử $\ce{F2}$ không phải là một đám mây không có thung lũng nào. Nếu bạn kéo hai hạt nhân ra, lúc đầu năng lượng tăng lên, và có một chỗ thấp nhất ở 133 pm. Nhưng cả thung lũng nằm cao hơn hai nguyên tử tự do. Nó giống một cái bát đặt trên kệ cao: viên bi nằm yên trong bát, mà vẫn cao hơn sàn nhà.

## Dài bao nhiêu {#sec:mis-how-long}

Độ dài thì lại là chuyện khác. Bạn đã thấy bảng ở @sec:scf-molecules. Mọi liên kết đều ra quá ngắn, thiếu từ 1 đến 3 pm, và đó chỉ là một đến ba phần trăm. $\ce{F2}$ ngắn hơn thật 8 pm. Với chùm tương tác, các độ dài đúng đến một picomet (@fig:mis-lengths-on-trial).

::: figure fig:mis-lengths-on-trial {fig=q1-14-lengths-on-trial width=0.9}
Độ dài tính được trừ độ dài đo được, cho năm phân tử. Một định thức luôn nằm về phía ngắn. Chùm tương tác với cùng bộ hàm thì gần bằng không.
:::

Làm sao một phương pháp lại kém về năng lượng mà giỏi về độ dài? Độ dài là *vị trí* của điểm thấp nhất. Để tìm một vị trí, bạn so phân tử với chính nó, khi dài hơn một chút và khi ngắn hơn một chút. Lần nào nó cũng có những cặp electron ấy. Phần mà phương pháp bỏ sót gần như bằng nhau ở cả hai chỗ, nên nó rơi ra khỏi phép so sánh. Nó không rơi ra hết. Liên kết dài hơn thì mất nhiều hơn một chút, vì thế chỗ thấp nhất dời về phía ngắn.

Để tìm độ mạnh, bạn so phân tử với hai nguyên tử. Ở đó có một cặp bị tách ra, và phần sai của cặp ấy không rơi đi đâu cả.

## Về phía nào {#sec:mis-which-side}

Carbon monoxide có một điều bất ngờ nhỏ. Moment lưỡng cực của nó chỉ là 0,11 D, hay 0,12 D nếu hai hạt nhân đứng yên ở khoảng cách tốt nhất. Và đầu âm nằm ở *carbon* [@nistwebbookco2026]. Oxygen kéo electron mạnh hơn, nên nhiều người đoán ngược lại. Một định thức cũng đoán ngược lại (@fig:mis-small-dipole-wrong-sign).

::: figure fig:mis-small-dipole-wrong-sign {fig=q1-14-small-dipole-wrong-sign width=0.95}
Moment lưỡng cực của $\ce{CO}$ theo khoảng cách giữa hai hạt nhân, tính bằng một định thức và bằng chùm tương tác, với bộ aug-cc-pVTZ. Phía trên vạch số không thì đầu âm nằm ở carbon. Chấm tròn là giá trị đo được ở độ dài của liên kết, 0,12 D.
:::

Đó có phải là một thất bại nặng không? Về con số thì không. Sai số chừng 0,4 D, và với một phân tử như $\ce{HF}$, có 1,8 D, sẽ chẳng ai phiền lòng. Ở đây giá trị thật nằm gần số không, và một sai số nhỏ làm đổi dấu. Vậy độ lớn của *đáp số* cũng quan trọng. Một phương pháp có sai số 0,4 D nói được cho bạn đầu nào của $\ce{HF}$ mang điện âm. Với $\ce{CO}$ thì nó không nói được.

::: remark
**Một phiên toà công bằng.** Các nhân chứng nói những điều bất lợi cho phương pháp, vậy mà không ai vứt nó đi. Nó cho độ dài đúng đến vài phần trăm, cho hình dạng, đám mây và dao động, và làm được điều đó cho những phân tử có hàng trăm nguyên tử. Gần như mọi phương pháp tốt hơn đều bắt đầu từ các orbital của nó. Bạn chỉ cần biết nó chịu được những câu hỏi nào.
:::

::: check chk:mis-trial
1. @fig:mis-check-trial có các thanh của ba phân tử không ghi tên. Đó là $\ce{H2}$, $\ce{N2}$ và $\ce{F2}$. Thanh nào của phân tử nào?
2. Độ dài tính được của một liên kết ngắn hơn thật 1 %, còn độ mạnh tính được thì nhỏ hơn thật 50 %. Vì sao hai con số khác nhau nhiều đến thế?
3. Một phép tính với một định thức cho một phân tử moment lưỡng cực 5,1 D. Bạn có tin dấu của nó không? Còn nếu nó cho 0,2 D?
4. Một người bạn nói: "Trong phép tính có thung lũng của $\ce{F2}$, vậy trong đó cũng có phân tử." Câu ấy đúng ở đâu, và sai ở đâu?
:::

::: figure fig:mis-check-trial {fig=q1-14-check-trial width=0.85}
Dành cho câu 1. Một định thức và số đo, cho ba phân tử.
:::
