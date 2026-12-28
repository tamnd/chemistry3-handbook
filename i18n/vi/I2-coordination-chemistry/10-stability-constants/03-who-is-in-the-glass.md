---
title: Trong cốc có những ai
source: content/I2-coordination-chemistry/10-stability-constants/03-who-is-in-the-glass.md
source_hash: 0ba7d6fa
translator: agent:vi-2026-12
reviewed_by: ""
---

Sáu hằng số là một danh sách. Một cốc dung dịch là một hỗn hợp. Làm sao đi từ cái này sang cái kia? Bằng một đoạn đại số, và lần nào cũng chính là đoạn ấy.

## Phần của từng ion {#sec:stb-shares}

::: derivation der:stb-share-of-each (Phần của từng ion) {lean="none: một tổng các số hạng, và từng số hạng chia cho tổng"}
Ta biết $\beta_1, \beta_2, \dots$ và lượng phối tử tự do $[\ce{L}]$.

*Mọi ion tính qua một ion.* Từ định nghĩa của $\beta_n$: $[\ce{ML_n}] = \beta_n\,[\ce{L}]^n\,[\ce{M}]$. Vậy chỉ cần biết lượng ion trần là biết lượng của từng ion.

*Tất cả gộp lại.* Kim loại phải nằm ở đâu đó: $c_\mathrm{M} = [\ce{M}]\,(1 + \beta_1[\ce{L}] + \beta_2[\ce{L}]^2 + \dots)$.

*Phần.* Chia ra, và $[\ce{M}]$ triệt tiêu:

$$\alpha_n = \frac{[\ce{ML_n}]}{c_\mathrm{M}} = \frac{\beta_n[\ce{L}]^n}{\sum_j \beta_j[\ce{L}]^j} \qquad \text{với } \beta_0 = 1$$

*Kết quả này nói gì?* Các phần chỉ phụ thuộc vào phối tử tự do, ngoài ra không phụ thuộc gì khác. Trong cốc có nhiều hay ít kim loại đều không quan trọng.
:::

::: example ex:stb-shares-at-one-hundredth (Nickel với 0,010 mol/L ammonia tự do)
*Câu hỏi.* Có những ion nào, và mỗi loại bao nhiêu?

*Các số hạng.* $\beta_n[\ce{L}]^n$ với $[\ce{L}] = 0{,}010$, nên mỗi logarit là $\log\beta_n - 2n$:

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\log\beta_n$ | 0 | 2,795 | 5,035 | 6,765 | 7,955 | 8,705 | 8,735 |
| $\beta_n[\ce{L}]^n$ | 1 | 6,24 | 10,84 | 5,82 | 0,90 | 0,05 | 0,0005 |
| phần | 4,0 % | 25,1 % | 43,6 % | 23,4 % | 3,6 % | 0,2 % | 0,0 % |

*Tổng* của các số hạng là 24,85. Mỗi phần là số hạng của nó chia cho tổng này.

*Thử lại.* Các phần cộng lại được 99,9 phần trăm, chỗ còn thiếu là do làm tròn. Hai láng giềng: $43{,}6/25{,}1 = 1{,}74$, và $K_2[\ce{L}] = 173{,}8 \times 0{,}010 = 1{,}74$.

*Kết quả này nói gì?* Trong cốc có bảy loại ion. Loại đông nhất cũng chưa được một nửa.
:::

Hãy làm như vậy cho nhiều nồng độ rồi vẽ ra.

::: figure fig:stb-shares {fig=i2-10-shares-against-free-ammonia width=1 interactive=shares-against-free-ammonia}
Phần của các ion mang 0 đến 6 ammonia, theo lượng ammonia tự do. Trục dưới đi theo luỹ thừa của mười. Trên màn hình, bạn có thể chọn một trong bốn kim loại và kéo lượng ammonia. Đây là số liệu để đọc, không phải dung dịch để pha. Nickel(II), cobalt(II) và kẽm(II) trong 2 mol/L một muối ammonium ở 30 °C, đồng(II) ở 18 °C [@bjerrum1931; @bjerrum1945].
:::

::: figure fig:stb-cut {fig=i2-10-cut-through-the-curves width=1}
Năm lát cắt qua các đường cong của nickel. Từ trái sang phải, mỗi lần ammonia tự do tăng chừng ba lần. Ở lát cắt nào cũng có ba hoặc bốn loại ion thường gặp.
:::

Hãy đọc bức hình từ trái sang phải. Ion chỉ có nước dần biến mất. Hết quả đồi này đến quả đồi khác nhô lên rồi hạ xuống. Chỗ nào các quả đồi cũng chồng lên nhau. Còn ở đầu bên phải, ammonia thứ sáu đến rất chậm. Ở 1 mol/L ammonia tự do, chỉ 47 phần trăm số ion nickel có đủ sáu, và 44 phần trăm có năm.

## Con số trung bình {#sec:stb-mean}

::: definition def:stb-mean-number (Số phối tử trung bình) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Số phối tử trung bình** $\bar n$ cho biết trung bình một ion kim loại giữ mấy phối tử:

$$\bar n = \sum_n n\,\alpha_n = \frac{\text{phối tử bị giữ}}{\text{toàn bộ kim loại}} = \frac{c_\mathrm{L} - [\ce{L}]}{c_\mathrm{M}}$$

$c_\mathrm{L}$ và $c_\mathrm{M}$ là toàn bộ phối tử và toàn bộ kim loại trong dung dịch.
:::

Dạng đầu dành cho người có các hằng số. Dạng cuối dành cho người có một dung dịch mà không có hằng số nào. Nó chỉ cần biết đã cho vào bao nhiêu và còn tự do bao nhiêu. Bjerrum đã đi vào bằng lối này. Ông đo ammonia tự do, tính $\bar n$, rồi từ đó đi đến các hằng số. Ở @sec:stb-glasses-question, bạn sẽ làm đúng như vậy với các con số của ông.

::: figure fig:stb-mean-climbs {fig=i2-10-mean-number-climbs width=1}
Số ammonia trung bình trên nickel(II), cobalt(II), đồng(II) và kẽm(II), theo lượng ammonia tự do. Các đường đi lên mà không có bậc. Đồng dừng lại một lúc ở số bốn.
:::

::: example ex:stb-mean-two-ways (Số trung bình ở 0,010 mol/L)
*Từ các phần.* $0{,}251 + 2 \times 0{,}436 + 3 \times 0{,}234 + 4 \times 0{,}036 + 5 \times 0{,}002 = 1{,}98$.

*Đi ngược lại.* Giả sử toàn bộ nickel là 0,010 mol/L và người ta đã cho vào 0,0298 mol/L ammonia. Khi ấy có 0,0198 bị giữ, và $\bar n = 0{,}0198/0{,}010 = 1{,}98$.

*Kết quả này nói gì?* Trung bình là "hai", và 43,6 phần trăm có hai. Còn 56 phần trăm kia thì không.
:::

## Mười ion nickel {#sec:stb-ten-ions}

Hãy lấy ra bảy con số bạn viết ở đầu chương. Mười ion nickel giữ ba mươi phân tử ammonia, nên $\bar n = 3$. Điều này xảy ra khi có 0,034 mol/L ammonia tự do. Trong 100 ion, đây là số ion mang từ 0 đến 6 phân tử:

<!-- chb:allow I001 các số thập phân có dấu phẩy, bảy số giống hệt bản tiếng Anh -->
$$0{,}2 \quad 4{,}0 \quad 24{,}0 \quad 43{,}9 \quad 23{,}2 \quad 4{,}5 \quad 0{,}2$$

Vậy trong mười ion nickel, chừng bốn ion có đúng ba.

::: figure fig:stb-ten-nickel {fig=i2-10-ten-nickel-in-a-box width=1 interactive=ten-nickel-in-a-box}
Mười ion nickel cùng nhau giữ mười, hai mươi, ba mươi, bốn mươi hoặc năm mươi phân tử ammonia. Mỗi phân tử là một chấm ở một trong sáu chỗ. Số ion mỗi loại là những số nguyên gần các phần tính được nhất mà vẫn giữ đúng tổng số phân tử. Đây là mô hình dựng từ các con số, để ngắm và để đếm. Nước đã được bỏ đi.
:::

Hãy so với trò chơi miếng giấy. Ở đó, chỉ nhờ ngẫu nhiên, 31 trên 100 có đúng ba. Ở đây là 44. Phần giảm không phải do đếm làm nên khác biệt ấy: khi mỗi ammonia đến sau được giữ lỏng hơn một chút so với chỉ có ngẫu nhiên, thì ion nickel đang có hai sẽ nhận thêm sớm hơn ion đang có ba. Các con số tụ lại gần số trung bình hơn. Nhưng chúng không tụ hẳn vào đó.

::: figure fig:stb-no-pure {fig=i2-10-no-pure-three width=1}
Phần cao nhất mà mỗi ion của nickel có thể đạt được, ở nồng độ ammonia tự do tốt nhất cho nó. Không ion nào ở giữa vượt quá 52 phần trăm. Còn hai đầu thì muốn gần 100 phần trăm bao nhiêu cũng được, nếu bạn lấy ammonia đi, hoặc nếu có thể thêm ammonia không giới hạn.
:::

Vậy không có dung dịch nào mà mọi ion nickel đều mang ba ammonia. Đây không phải chuyện làm khéo hay cốc sạch. Hỗn hợp *chính là* cân bằng. Giả sử ai đó lấy ra được mọi ion khác và chỉ để lại những ion có ba, thì chúng sẽ chuyền ammonia cho nhau cho đến khi hỗn hợp trở lại như cũ.

::: figure fig:stb-error-three {fig=i2-10-error-all-take-three width=1}
Hai bức vẽ mười ion nickel với ba mươi ammonia. Bức bên trái là bức mà phần lớn chúng ta vẽ đầu tiên. Bức bên phải theo đúng các phần.
:::

Nếu các bước cách nhau xa hơn thì sao? Với en, các hằng số của nickel là 7,66; 6,40 và 4,55. Lúc này ion có hai en lên đến 81 phần trăm, và các quả đồi đứng gần như tách khỏi nhau.

::: figure fig:stb-strong-steps {fig=i2-10-strong-steps-look-different width=1}
Nickel(II) với en, trong 1 mol/L muối kali ở 30 °C [@bjerrum1945]. Các hằng số càng cách xa nhau thì một ion ở giữa càng có thể gần tinh khiết. Hãy nhìn trục dưới: chuyện này xảy ra ở những nồng độ nhỏ hơn với ammonia rất nhiều.
:::

::: check chk:stb-read-curves
@fig:stb-check-curves có các đường cong của một kim loại với ammonia, không ghi tên.

1. Ở lượng ammonia tự do nào thì số ion có hai bằng số ion có một?
2. Ở đường gạch có những ion nào? Đoán phần của chúng rồi cộng lại.
3. Từ các phần của bạn, $\bar n$ ở đường gạch là bao nhiêu?
4. Đó là nickel, cobalt hay kẽm?
:::

::: figure fig:stb-check-curves {fig=i2-10-check-read-the-curves width=1}
Cho @chk:stb-read-curves. Con số ở mỗi đường cong cho biết ion giữ mấy ammonia.
:::

## Ánh sáng làm chứng {#sec:stb-colour-test}

Tất cả những điều trên được tính từ các hằng số, và các hằng số lấy từ lượng ammonia tự do. Chưa ai nhìn thấy một ion mang ba ammonia. Có phép thử nào không dùng gì đến ammonia không?

Có, và bạn nhìn thấy nó: màu. Ion đồng với nước hấp thụ ánh sáng ở tít phía đỏ. Mỗi ammonia đẩy dải hấp thụ vào vùng nhìn thấy thêm một chút. Vậy mỗi ion $\ce{Cu^2+}$, $\ce{[Cu(NH3)]^2+}$, $\ce{[Cu(NH3)2]^2+}$, v.v. có phổ riêng, và hỗn hợp hấp thụ ánh sáng như tổng của các thành phần, mỗi thành phần tính theo phần của nó.

Bjerrum cho ánh sáng đi qua mười hai dung dịch, ở tám hoặc chín bước sóng. Phần của các ion trong từng dung dịch thì ông đã biết từ các hằng số. Giờ ông cần sáu phổ, mỗi ion một phổ, và một bộ sáu phổ phải khớp với cả mười hai hỗn hợp. Nó đã khớp [@bjerrum1932].

::: figure fig:stb-colour-follows {fig=i2-10-colour-follows-shares width=1}
Ánh sáng mà đồng(II) hấp thụ trong bảy trên mười hai dung dịch. Điểm: đo năm 1932. Đường: phổ của từng ion trộn lại, theo các phần tính từ những hằng số năm 1931. Con số ở mỗi đường là số ammonia trung bình.
:::

Hãy thử làm thế với chỉ hai phổ, phổ đầu và phổ cuối. Ở 650 nm, dung dịch có $\bar n = 2{,}45$ hấp thụ bằng ba phần tư dung dịch có $\bar n = 4$, còn ở 546 nm thì chỉ hơn một phần tư một chút. Nếu là hỗn hợp của hai đầu, nó phải hấp thụ gần cùng một tỉ lệ ở cả hai bước sóng. Vậy cốc ở giữa chứa một thứ mà cả hai đầu đều không có. Câu hỏi ở trang đầu đã có câu trả lời.

## Một cú nhảy hay bốn bước {#sec:stb-one-jump}

Trong các con số cũng thấy khác biệt. Trước Bjerrum, nhà hoá học Pháp Job đã đo đồng với ammonia qua màu của nó. Ông giả định đúng điều mà phương trình ngắn gọn nói: có ion trần, có ion mang bốn, và ở giữa không có gì. Ông tìm được $\beta_4$ vào khoảng $2 \times 10^{11}$. Còn từ bốn bước thì ra $2{,}1 \times 10^{13}$ [@bjerrum1932].

Chênh nhau một trăm lần, cho cùng một kim loại và cùng một phối tử. Bjerrum gọi tên nguyên nhân: giả định chỉ có một cú nhảy. Khi *phương trình* sai, đo cẩn thận đến đâu cũng không cứu được.

::: figure fig:stb-one-jump {fig=i2-10-one-jump-or-four width=1}
Phần của đồng mang bốn ammonia, nếu chỉ có một cú nhảy và nếu có bốn bước, cả hai với $\beta_4 = 2{,}1 \times 10^{13}$. Với một cú nhảy, đường cong dốc quá mức và đến quá sớm.
:::

Nếu không biết các bước thì làm sao nhận ra? Hãy lấy cốc thứ hai. Từ *một* cốc thì bao giờ cũng ra một hằng số, dù bạn dùng phương trình nào. Phép tính không biết từ chối. Với phương trình sai, cốc kế tiếp cho một con số khác, và cốc sau nữa cho con số thứ ba. Vậy đừng hỏi có tính được hằng số không. Hãy hỏi nó có giữ nguyên khi bạn đổi các lượng chất không.
