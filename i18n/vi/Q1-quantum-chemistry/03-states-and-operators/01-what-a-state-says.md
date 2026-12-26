---
title: Một trạng thái nói gì
source: content/Q1-quantum-chemistry/03-states-and-operators/01-what-a-state-says.md
source_hash: 3a932700
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một electron ở mức 2 của một cái hộp, và bạn nhìn xem nó ở đâu. Bạn sẽ thấy gì? Một chấm. Chấm ấy có vị trí, và dụng cụ của bạn tốt đến đâu thì vị trí rõ đến đấy. Nhìn lại, với một cái hộp mới được chuẩn bị y như trước, và bạn được một chấm khác ở một chỗ khác.

Hàm sóng không báo trước cho bạn điều gì. Ở cả hai hộp, nó là cùng một hàm. Vậy nó dùng để làm gì?

## Một chấm và nhiều chấm {#sec:ope-one-dot}

@fig:ope-one-dot-many-dots cho thấy một chấm, một trăm chấm và mười nghìn chấm từ cùng một hàm sóng. Riêng một chấm gần như không cho bạn biết gì. Với một trăm chấm, bạn bắt đầu thấy hai đám. Với mười nghìn chấm, bạn có bình phương của hàm sóng.

::: figure fig:ope-one-dot-many-dots {fig=q1-03-one-dot-many-dots width=0.95}
Mức 2 của một cái hộp, nhìn một lần, một trăm lần và mười nghìn lần. Mỗi chấm là một cái hộp mới. Đường cong là $\psi^2$. Các chấm do một chương trình vẽ, và chấm nằm cao hay thấp trong dải thì không có ý nghĩa gì.
:::

Đó là điều đầu tiên cần giữ lấy. Một hàm sóng nói về *nhiều* lần thử. Nó cho xác suất của mỗi kết quả, và im lặng về kết quả kế tiếp. Ở Chương 2, diện tích dưới đường $\psi^2$ giữa hai vị trí là xác suất của đoạn ấy (@def:box-normalized). Hàm sóng biết gì về vị trí thì tất cả nằm trong những diện tích như thế.

::: figure fig:ope-throw-the-electron {fig=q1-03-throw-the-electron width=0.9 interactive=throw-the-electron}
Sáu mươi chấm, chia vào hai mươi dải, đặt cạnh điều mà hàm sóng nói. Trên trang web, bạn ném thêm electron và thấy các cột tiến đến đường cong chậm đến đâu.
:::

Các cột tiến đến đường cong chậm đến đâu? Nếu theo xác suất một dải có 100 chấm thì bạn gặp 100, thêm bớt chừng 10. Đó là quy tắc căn bậc hai, và nó đúng cho cả đồng xu lẫn electron (@sec:cha-one-place trong F1). Muốn hình đẹp hơn mười lần, bạn cần số electron gấp một trăm.

::: figure fig:ope-three-views-one-electron {fig=q1-03-three-views-one-electron width=0.95}
Ba cách nhìn một electron ở sau hai khe: bạn thấy gì, một chấm trên màn; ta tính bằng gì, một sóng có vân sọc trong bình phương của nó; và kí hiệu nói gì, một diện tích là một xác suất.
:::

## Trung bình từ mười dải {#sec:ope-average-strips}

Có nhiều kết quả thì ta muốn lấy trung bình. Hãy lấy nó cho mức 2, theo cách đơn giản nhất. Cắt cái hộp thành mười dải rộng bằng nhau. @eq:box-chance cho xác suất của mỗi dải.

| Dải | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Chỗ giữa dải, $x/L$ | 0,05 | 0,15 | 0,25 | 0,35 | 0,45 | 0,55 | 0,65 | 0,75 | 0,85 | 0,95 |
| Xác suất, % | 2,4 | 12,9 | 19,4 | 12,9 | 2,4 | 2,4 | 12,9 | 19,4 | 12,9 | 2,4 |

Hãy nghĩ đến 1000 electron. Chừng 24 electron ở dải thứ nhất, 129 ở dải thứ hai, và cứ thế. Muốn tìm trung bình, bạn cộng 24 lần 0,05 với 129 lần 0,15 và tất cả các dải còn lại, rồi chia cho 1000. Vậy là bạn nhân mỗi vị trí với xác suất của nó, rồi cộng. Ở đây tổng là 0,500. Không cần máy tính bạn cũng biết được, vì nhìn từ trái hay từ phải thì bảng đều như nhau.

Mười dải thì thô. Hãy lấy một trăm, hay một nghìn. Xác suất của một dải mỏng là độ cao $\psi^2$ nhân với bề rộng $\mathrm{d}x$, và tổng trở thành một diện tích:
$$ \langle x\rangle = \int x\,\psi^2\,\mathrm{d}x. $$ {#eq:ope-mean-place}

Hai dấu ngoặc nhọn nghĩa là "trung bình của". Con số này có tên là **giá trị kì vọng** của vị trí. F1 có cùng công thức ấy cho độ cao trung bình của một đường cong (@def:are-mean). Chỉ có trọng số là mới: vị trí nào có xác suất bao nhiêu thì được tính nặng bấy nhiêu.

::: figure fig:ope-average-is-a-balance {fig=q1-03-average-is-a-balance width=0.9}
Trung bình như một cái cân. Hãy cắt đám mây ra từ bìa cứng và đặt một ngón tay ở dưới. Nó chỉ nằm ngang khi ngón tay ở đúng $\langle x\rangle$.
:::

## Trung bình ở chỗ không có ai {#sec:ope-average-of-nowhere}

::: example ex:ope-average-of-two (Trung bình của mức 2, và ai ở đó)
Hộp dài 1 nm. Với mức 2, vị trí trung bình là 0,500 nm, theo bảng ở trên.

Bạn hay gặp electron ở gần đó, từ 0,45 đến 0,55 nm, đến mức nào? Với @eq:box-chance và $j = 2$, hai hàm sin là sin của 396° và của 324°, tức $0{,}5878$ và $-0{,}5878$:
$$ P = \qty{0.1}{} - \frac{2 \times \qty{0.5878}{}}{4\pi} = \qty{0.0065}{}. $$
Với $j = 1$, đó là sin của 198° và của 162°, tức $-0{,}3090$ và $0{,}3090$:
$$ P = \qty{0.1}{} + \frac{2 \times \qty{0.3090}{}}{2\pi} = \qty{0.198}{}. $$
:::

Vậy trong 1000 electron ở mức 2, bạn chỉ gặp sáu hay bảy electron ở gần vị trí trung bình. Ở mức 1, bạn gặp ở đó 198 electron, mà trung bình thì vẫn thế. Nếu bạn đã dự đoán "0,5" rồi "nhiều", thì nhiều người cũng đoán như bạn. Cái tên *giá trị kì vọng* dễ làm người ta nghĩ như vậy. Thế mà nó lại là giá trị *không* nên kì vọng ở một lần thử (@fig:ope-average-of-nowhere). Các gia đình trong một làng có thể có trung bình 1,7 đứa con, mà không nhà nào có 1,7 đứa.

::: figure fig:ope-average-of-nowhere {fig=q1-03-average-of-nowhere width=0.9}
Mức 1 và mức 2 có cùng vị trí trung bình, ở chính giữa hộp. Ở mức 2, trung bình nằm đúng tại nút. Dải hẹp rộng bằng một phần mười cái hộp.
:::

Trung bình cũng không phải là vị trí hay gặp nhất. Mức 2 có hai vị trí hay gặp nhất, ở một phần tư và ở ba phần tư. Với một đám mây lệch, tất cả những vị trí này nằm ở những chỗ khác nhau. Bạn sẽ gặp một đám mây như thế ở Chương 5: electron của hydrogen hay ở một khoảng cách này nhất, mà trung bình lại ở một khoảng cách khác.

## Đám mây rộng bao nhiêu? {#sec:ope-spread}

Hai đám mây có thể có cùng trung bình, mà một đám thì hẹp, một đám thì rộng (@fig:ope-spread-as-a-width). Ta cần một con số thứ hai. F1 lấy khoảng cách từ mỗi kết quả đến trung bình, bình phương lên, lấy trung bình của các bình phương, rồi khai căn. Đó là độ trải, và ở đây ta làm y như thế.

::: figure fig:ope-spread-as-a-width {fig=q1-03-spread-as-a-width width=0.9}
Hai đám mây có cùng trung bình và độ trải khác nhau. Thanh ngang dài một độ trải về mỗi bên của trung bình.
:::

Trở lại với mười dải. Các dải cách chỗ chính giữa 0,45; 0,35; 0,25; 0,15 và 0,05. Các bình phương, mỗi bình phương nhân với xác suất của nó, cộng lại được 0,0715, và căn bậc hai là 0,267. Vậy độ trải bằng 27 % chiều dài hộp.

::: definition def:ope-spread (Độ trải của vị trí) {lean="none: trung bình của các bình phương, và căn bậc hai của nó"}
*Độ trải* của vị trí trong một trạng thái là $\Delta x$, với
$$ (\Delta x)^2 = \int (x - \langle x\rangle)^2\,\psi^2\,\mathrm{d}x = \langle x^2\rangle - \langle x\rangle^2. $$ {#eq:ope-spread}
:::

Dạng thứ hai tính nhanh hơn: trung bình của bình phương trừ đi bình phương của trung bình. Với cái hộp, diện tích cho
$$ \Delta x = L\sqrt{\frac{1}{12} - \frac{1}{2\pi^2j^2}}. $$ {#eq:ope-spread-of-box}

::: example ex:ope-spread-of-the-box (Độ trải của ba mức)
Với hộp 1 nm và mức 1,
$$ \Delta x = \sqrt{\frac{1}{12} - \frac{1}{2\pi^2}} = \qty{0.181}{}, $$
tính bằng nanômét. Với mức 2, số hạng thứ hai nhỏ đi bốn lần, và độ trải là 0,266 nm. Mười dải cho 0,267. Với mức 3, nó là 0,279 nm.

Một quả bóng lăn qua lăn lại chỉ có số hạng thứ nhất, $1/\sqrt{12} = 0{,}289$ nm. Khi $j$ lớn lên, các mức tiến gần đến số ấy.
:::

Độ trải là một con số của *trạng thái*. Nó không phải là sai số của dụng cụ. Kính hiển vi tốt hơn cho từng chấm rõ hơn, còn các chấm thì vẫn nằm xa nhau như trước.

## Trước khi có chấm thì có gì? {#sec:ope-before-the-dot}

Bây giờ đến câu hỏi mà bạn đã mang theo mấy trang nay. Khi bạn thấy electron ở 0,31 nm, một khoảnh khắc trước đó nó có ở đấy không?

Với đồng xu nằm dưới cái cốc, câu trả lời là có. Nó nằm sấp hay ngửa, chỉ là bạn không biết. Ta dễ muốn nghĩ về electron cũng như vậy: lúc nào nó cũng có vị trí, còn $\psi$ là hiểu biết nghèo nàn của ta. Điều gì chống lại bức tranh đơn giản ấy? Hai cái khe. Nếu mỗi electron đi qua một khe như một quả bóng, thì đóng khe kia lại chỉ có thể làm mất bớt chấm. Trong thực tế, có những chỗ trên màn được *thêm* chấm khi một khe bị đóng, vì ở đó hai phần của sóng không còn triệt tiêu nhau. Đồng xu thì không bận tâm đến cái mặt mà nó không cho thấy.

Vậy hàm sóng không phải là bản kê những điều ta không biết về một quả bóng. Nó thật ra là gì thì đến nay các nhà vật lí vẫn chưa đồng ý với nhau. Cách nói thông dụng là: trước khi nhìn, electron không có vị trí, và chính lần nhìn tạo ra một vị trí. Có một lí thuyết khác, do Louis de Broglie mở đầu và David Bohm hoàn chỉnh. Trong đó, electron lúc nào cũng có vị trí xác định. Nó đi qua một khe, còn sóng dẫn đường cho nó thì đi qua cả hai [@goldstein2025]. Lí thuyết này cho ra cùng những chấm ấy, nên cái màn của ta không phân biệt được hai bên.

Sách này dùng cách nói thông dụng. Khi bạn đọc "electron không có vị trí xác định", hãy tự dịch sang điều mà cả hai bên đều kí tên: *không có trạng thái nào mà mọi chấm đều rơi vào một chỗ và cứ ở đó mãi*. Mọi con số trong tập này dựa trên điều ấy.

::: check chk:ope-average
1. @fig:ope-check-average vẽ một đám mây lệch với ba dấu. Dấu nào là vị trí hay gặp nhất, và dấu nào là trung bình?
2. Các dải từ 1 đến 5 trong bảng ở trên cộng lại được 50 %. Vì sao phải như thế, không cần tính gì cả?
3. Một electron ở mức 1 của cái hộp 4 nm: vị trí trung bình và độ trải của nó là bao nhiêu?
4. Một người bạn đo một electron, thấy nó ở 0,23 nm, và nói: "Vậy hộp này không ở mức 1. Trung bình của mức 1 là 0,5 mà." Bạn trả lời thế nào?
:::

::: figure fig:ope-check-average {fig=q1-03-check-average width=0.75}
Cho câu hỏi thứ nhất. Một đám mây có cái đuôi dài ở bên phải, và ba dấu A, B và C.
:::
