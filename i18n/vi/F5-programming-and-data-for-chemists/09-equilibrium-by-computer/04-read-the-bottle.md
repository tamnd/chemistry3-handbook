---
title: Đọc cái chai
source: content/F5-programming-and-data-for-chemists/09-equilibrium-by-computer/04-read-the-bottle.md
source_hash: c8086efd
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ máy tính được làm việc. Ta đưa cho nó công thức pha của @ex:eqc-recipe, và nó trả lời bằng một trang đầy số. Một trang đầy số thì chưa phải là câu trả lời. Mục này biến nó thành ba câu nói.

## Mười lăm lượng {#sec:eqc-read}

```text
$ go run ./F5/cmd/09-well
stone   put in, mmol/L
H+           4.7
Ca+2         2.0
CO3-2        4.2
PO4-3        0.1
NH3          0.2

pH 7.60 after 14 steps
H+        2.51e-05 mmol/L
Ca+2          1.84 mmol/L
CO3-2      0.00723 mmol/L
PO4-3     7.45e-07 mmol/L
NH3        0.00437 mmol/L
OH-       0.000399 mmol/L
HCO3-         3.86 mmol/L
CO2          0.218 mmol/L
HPO4-2      0.0414 mmol/L
H2PO4-      0.0167 mmol/L
H3PO4     6.16e-08 mmol/L
NH4+         0.196 mmol/L
CaHCO3+     0.0909 mmol/L
CaCO3       0.0223 mmol/L
CaHPO4      0.0419 mmol/L

calcium with a partner: 7.8 percent
ionic strength: 5.87 mmol/L
sum of the charges: 0.0000 mmol/L
```

(Chương trình còn in phần còn lệch sau mỗi bước, điều bạn đã biết từ @fig:eqc-steps.)

::: example ex:eqc-well (Trong nước giếng có gì?)
Hãy đi qua trang số theo một thứ tự nói lên được điều gì đó.

*Thứ nhất, có thể như thế không?* Mọi lượng đều lớn hơn 0. Các viên gạch cộng lại vừa khớp: với calcium, $1{,}845 + 0{,}091 + 0{,}022 + 0{,}042 = 2{,}000$. Các điện tích cộng lại bằng 0.

*Thứ hai, pH.* Nó là 7,60. Nước hơi có tính base.

*Thứ ba, những lượng lớn.* $\ce{HCO3-}$ chiếm 3,86 trong 4,2 mmol/L của toàn bộ carbonate, tức là 92 phần trăm. $\ce{CO2}$ có 0,218, khoảng 5 phần trăm. Còn chính $\ce{CO3^{2-}}$ chỉ có 0,007 mmol/L. Vậy "carbonate" là tên của cả họ, còn ion mang cái tên ấy thì ở đây lại hiếm.

*Thứ tư, calcium.* 1,845 trong 2,0 mmol/L là tự do. 7,8 phần trăm còn lại có bạn đi cùng.

*Thứ năm, ammonium.* Gần như toàn bộ là $\ce{NH4+}$. $\ce{NH3}$, thứ mà mũi bạn ngửi thấy được, chỉ có 0,0044 trong 0,2 mmol/L, khoảng 2 phần trăm. Trong nước có pH cao hơn thì sẽ nhiều hơn.
:::

::: figure fig:eqc-fifteen {fig=f5-09-fifteen-bars width=0.95}
15 lượng trên trục logarit, đã xếp thứ tự. Lượng lớn nhất gấp sáu mươi triệu lần lượng nhỏ nhất. Trên trục thường, bạn sẽ chỉ thấy bốn trong số đó.
:::

Các lượng trải ra trên gần tám luỹ thừa của mười. Trong hoá học, chuyện này rất thường gặp, và đó là một lí do nữa để logarit là thang đo thích hợp. Nó còn là một lời cảnh báo. Một dạng có lượng nhỏ vẫn có thể quan trọng. $\ce{H+}$ đứng thứ ba từ dưới lên, vậy mà pH được làm từ nó và chỉ từ nó.

::: figure fig:eqc-three-sentences {fig=f5-09-three-sentences width=1}
Câu trả lời, theo cách người này nói cho người kia nghe. Ba câu nói lên nhiều hơn 15 con số.
:::

## Hai phosphate và một cây bút chì {#sec:eqc-two-phosphates}

Trước khi tin một chương trình có 15 dạng, hãy cho nó một bài mà bạn đã biết đáp án.

::: example ex:eqc-phosphate (Hai muối của một acid)
(a) Một dung dịch có 25 mmol/L $\ce{NaH2PO4}$ và 25 mmol/L $\ce{Na2HPO4}$. (b) Một dung dịch khác chỉ có 50 mmol/L $\ce{NaH2PO4}$. pH của chúng là bao nhiêu?

(a) Tính tay: phản ứng giữa hai chất là $\ce{H+ + HPO4^{2-} <=> H2PO4-}$, và theo bảng của ta, hằng số của nó là $19{,}553 - 12{,}346 = 7{,}207$. Nếu hai lượng bằng nhau thì pH là 7,207. Chương trình, với hai viên gạch $\ce{H+}$ và $\ce{PO4^{3-}}$ và hai tổng 75 và 50 mmol/L, nói đúng con số 7,21.

(b) Tính tay thì khó hơn. $\ce{H2PO4-}$ có thể cho đi một $\ce{H+}$ hoặc nhận thêm một. Điểm giữa của hai hằng số là $(2{,}168 + 7{,}207)/2 = 4{,}69$. Chương trình nói 4,72. Quy tắc điểm giữa hơi lệch, vì một phần $\ce{H+}$ là tự do mà quy tắc thì quên mất phần ấy.
:::

(Con số 2,168 là $21{,}721 - 19{,}553$, hằng số của $\ce{H3PO4}$.) Một bài thử như thế chỉ mất một phút. Nó sẽ tìm ra một dấu sai, một hằng số sai, và một chương trình gọi nhầm viên gạch khác là $\ce{H+}$.

::: figure fig:eqc-phosphate-shares {fig=f5-09-phosphate-shares width=0.95}
Bốn phosphate theo pH, mỗi dạng tính bằng phần của nó trong toàn bộ phosphate, từ các hằng số của bảng. Ở chỗ hai dạng cạnh nhau cắt nhau, chúng bằng nhau, và pH ở đó là hằng số giữa hai dạng. Các giá trị được tính ra.
:::

## Nhỏ acid vào {#sec:eqc-drip}

Có chương trình rồi, bạn hỏi được những câu bắt đầu bằng *nếu như*. Hãy để chương trình rót một ít acid vào nước giếng. Mỗi milimol $\ce{HCl}$ thêm một milimol vào tổng của $\ce{H+}$. Chloride không làm gì khác ngoài mang điện tích. Vậy chỉ cần đổi một con số, giải lại, và làm thế với mười hay hai mươi lượng acid.

::: figure fig:eqc-drip {fig=f5-09-drip-the-acid interactive=drip-the-acid width=1}
Nước giếng với ngày càng nhiều acid. Lúc đầu pH giảm chậm, vì HCO₃⁻ lấy H⁺ và thành CO₂. Khi HCO₃⁻ đã hết, ở hơn 4 mmol/L một chút, pH giảm nhanh. Trong bản web, bạn tự mình thêm acid. Các giá trị được tính ra, cho một chai kín không để khí nào thoát ra.
:::

Ở 2 mmol/L acid, pH vẫn còn 6,33. Ở 4 mmol/L, nó là 4,79, và ở 4,5 mmol/L là 3,40. Vậy nước này chống đỡ được rất lâu, rồi bỗng không chống đỡ được nữa. Hồ trên đá vôi và hồ trên đá granite khác nhau ở chính điểm này. Cơn mưa làm hại hồ này thì hồ kia hầu như không nhận ra.

Và hãy xem chuyện gì đã xảy ra với các cặp có calcium. Chúng tan rã, từ 7,8 phần trăm xuống gần như không còn gì, dù chẳng ai đụng đến calcium. Acid đã lấy mất bạn của chúng.

::: figure fig:eqc-check-read {fig=f5-09-check-read width=0.9}
Dùng cho phần tự kiểm tra: sáu lượng của một cái chai khác, trên trục logarit. Các con số là bịa ra.
:::

::: check chk:read-the-bottle
1. Trong @fig:eqc-check-read, dạng nào nhiều thứ ba, và dạng nhiều nhất gấp nó bao nhiêu lần?
2. pH của nước giếng tăng lên 8,6 còn tổng của $\ce{NH3}$ giữ nguyên. Khi ấy có khoảng bao nhiêu $\ce{NH3}$?
3. Có người đọc trang số rồi nói: "Trong nước không có $\ce{H3PO4}$." Nói thế có đúng không?
4. Tổng của $\ce{H+}$ thay đổi thế nào khi bạn thêm 1 mmol/L $\ce{NaOH}$ vào nước giếng? Và pH đổi nhiều hơn hay ít hơn so với trong nước tinh khiết?
:::
