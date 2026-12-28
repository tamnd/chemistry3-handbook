---
title: Bài tập
source: content/E3-food-chemistry/14-food-and-health/exercises.md
source_hash: 3f84b99a
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một bảng. Ba sao có thể mất cả buổi tối, và bài nào trong số đó cũng có gợi ý ở phần lời giải. Hãy đoán đáp số trước khi tính, và viết điều bạn đoán ra. Mọi thức ăn, mọi người và mọi nghiên cứu trong các bài tập này đều là tự nghĩ ra, trừ khi có một nguồn đứng bên cạnh. Tất cả đều làm trên giấy, và không ai ăn gì cho các bài này.

## Những bước đầu tiên

::: exercise exr:trl-pickled-plums {level=1 kind=computation}
Một nghiên cứu thuần tập theo dõi 1900 người trong mười năm. Trong 400 người ăn mận muối hằng ngày, 24 người mắc một bệnh nhất định. Trong 1500 người không bao giờ ăn mận muối, 45 người mắc bệnh ấy.

- *(a)* Tính nguy cơ ở mỗi nhóm, bằng số người trong 100 người.
- *(b)* Nguy cơ tương đối là bao nhiêu, và hiệu tuyệt đối là bao nhiêu?
- *(c)* Trong bao nhiêu người ăn mận thì có thêm một người mắc bệnh?
- *(d)* Chữ nào không được có trong câu của bạn về mận và bệnh ấy?
:::

::: exercise exr:trl-which-kind {level=1 kind=context}
Đó là loại nghiên cứu nào: tế bào, động vật, thuần tập, hay thử nghiệm có bốc thăm? Với mỗi loại, hãy nói nó cho thấy được điều gì về con người.

- *(a)* "Chiết xuất trà xanh làm giảm một nửa sự phát triển của tế bào khối u."
- *(b)* "Y tá ăn hạt thì ít bị nhồi máu cơ tim hơn. 80 000 y tá được theo dõi trong 14 năm."
- *(c)* "Một đồng xu quyết định 60 sinh viên nhận đồ uống có caffeine (cafein) hay không có."
- *(d)* "Chuột ăn thức ăn có quế chạy lâu hơn trong bánh xe."
:::

::: exercise exr:trl-forty-tests {level=1 kind=computation}
Một nhóm thử 40 gia vị với một bệnh, mỗi thứ với giới hạn 0,05. Không gia vị nào gây ra gì.

- *(a)* Trung bình có bao nhiêu lần trúng giả?
- *(b)* Xác suất có ít nhất một lần là bao nhiêu?
- *(c)* Nhóm ấy siết giới hạn chặt hơn, $0{,}05/40$. Bây giờ xác suất có một lần trúng giả là bao nhiêu?
:::

::: exercise exr:trl-iron-is-none {level=1 kind=context views=true}
Cơ thể cần sắt với lượng nhỏ, và không tự làm ra được nó. Cơ thể cũng cần vitamin C với lượng nhỏ. Vì sao sắt đứng trong danh sách khoáng chất mà không đứng trong danh sách vitamin? Hãy kể từ ba phía. Người thiếu một trong hai thứ ấy lâu ngày nhận thấy điều gì? Hai hạt ấy là gì, và trong một cái nồi nóng thì điều gì có thể xảy ra với mỗi hạt? Ta viết chúng thế nào, và cách viết cho thấy ngay điều gì?
:::

## Hai ý cùng một lúc

::: exercise exr:trl-two-illnesses {level=2 kind=computation views=true}
Một viên thuốc làm giảm hai nguy cơ theo cùng một tỉ số, $RR = 0{,}80$, trong mười năm. Không dùng thuốc thì 10 trong 100 người mắc bệnh A, và 2 trong 10 000 người mắc bệnh B.

- *(a)* Khi dùng thuốc, bao nhiêu trong 10 000 người mắc mỗi bệnh?
- *(b)* Bao nhiêu người phải dùng thuốc trong mười năm thì một người tránh được A? Còn B?
- *(c)* Hãy kể kết quả cho B bằng ba cách: bằng lời của một quảng cáo, bằng một hình vẽ có người, và bằng một công thức. Bạn sẽ đưa cách nào trong ba cách ấy cho người phải quyết định?
:::

::: exercise exr:trl-hidden-by-age {level=2 kind=data}
Ở @fig:trl-problem-study, một thức ăn trông như thể bảo vệ. Danh sách của nghiên cứu còn có tuổi của những người tham gia.

| | Số người | mắc bệnh |
| ------------------------ | -----------: | -----------: |
| ăn thức ăn ấy, dưới 60 | 900 | 18 |
| ăn thức ăn ấy, trên 60 | 100 | 20 |
| không ăn, dưới 60 | 200 | 2 |
| không ăn, trên 60 | 800 | 80 |

- *(a)* Tính nguy cơ tương đối cho tất cả mọi người gộp lại.
- *(b)* Tính nó cho người trẻ và cho người già.
- *(c)* Làm sao mà cái toàn thể lại nói ngược với cả hai phần?
- *(d)* Ở đây, việc bốc thăm sẽ làm được gì?
:::

::: figure fig:trl-problem-study {fig=e3-14-problem-invented-study width=1}
Dùng cho @exr:trl-hidden-by-age. Nghiên cứu như tờ báo in ra: 1000 người ăn thức ăn ấy và 1000 người không ăn. Một điều đã bị bỏ ra ngoài. Tự nghĩ ra.
:::

::: exercise exr:trl-half-got-nothing {level=2 kind=context}
Trong một thử nghiệm với một viên thuốc, một nửa số người nhận viên thuốc chẳng có gì bên trong. Sau một năm, 30 trong 100 người ở nhóm có thuốc thật thấy khoẻ hơn, và ở nhóm kia là 28 trong 100.

- *(a)* Một phóng viên viết: "Viên thuốc đã giúp 30 trong 100 người." Cô ấy bỏ mất điều gì?
- *(b)* Vì sao 28 người kia thấy khoẻ hơn? Hãy nêu hai lí do.
- *(c)* Một người đọc thấy thật nhẫn tâm khi một nửa số người chẳng nhận được gì. Khi nào ông ấy đúng, và khi nào ông ấy sai?
- *(d)* Người ta định làm cùng thử nghiệm ấy cho một món súp. Điều gì khó hơn?
:::

::: exercise exr:trl-eight-studies {level=2 kind=data}
Tám nghiên cứu hỏi cùng một câu về một thức ăn và một bệnh. @fig:trl-problem-forest cho thấy chúng.

- *(a)* Nghiên cứu nào nếu đứng một mình thì đã thành một dòng tít, và dòng tít ấy nói gì?
- *(b)* Hai nghiên cứu nào có nhiều người nhất? Bạn nhìn vào đâu mà biết?
- *(c)* Vạch ở dưới cùng nói gì? Nó có cho thấy rằng thức ăn ấy chẳng gây ra gì không?
- *(d)* Giả sử không thức ăn nào có tác động. Xác suất để ít nhất một trong tám nghiên cứu có một khoảng không chạm vào 1 là bao nhiêu?
:::

::: figure fig:trl-problem-forest {fig=e3-14-problem-forest width=1}
Dùng cho @exr:trl-eight-studies. Tám nghiên cứu tự nghĩ ra, mỗi nghiên cứu một vạch: dấu là nguy cơ tương đối, và chiều dài của vạch là khoảng 95 phần trăm. Thang có những bước bằng nhau cho những hệ số bằng nhau. Ở dưới cùng là tất cả gộp lại.
:::

::: exercise exr:trl-what-changed {level=2 kind=context}
Trước thử nghiệm ở @sec:trl-beta-carotene, nhiều người nghĩ rằng beta-carotene bảo vệ khỏi ung thư. Hãy đi qua bốn câu này. Thử nghiệm đã thay đổi câu nào, và để nguyên câu nào?

- *(a)* "Người có thức ăn nhiều beta-carotene thì ít bị ung thư hơn."
- *(b)* "Beta-carotene là lí do của điều đó."
- *(c)* "Trong một cái cốc, beta-carotene phản ứng với các gốc tự do."
- *(d)* "Một viên thuốc có chất ấy không thể gây hại, vì nó đến từ cà rốt."
:::

::: exercise exr:trl-a-chemist-proved {level=2 kind=context}
**Kiểm tra một câu.** Một quảng cáo do chúng tôi nghĩ ra nói: "Một nhà hoá học đã chứng minh nước quả mọng của chúng tôi tốt cho sức khoẻ. Nó có nhiều chất chống oxy hoá gấp 40 lần nước táo."

- *(a)* Phần nào trong câu này nhà hoá học đo được? Nhà hoá học ấy phải nói gì về con số 40 thì đó mới là một kết quả đầy đủ?
- *(b)* Giữa con số 40 và chữ *tốt cho sức khoẻ* còn thiếu những bước nào?
- *(c)* Viết một câu đúng để in lên chai.
:::

## Một buổi tối dài

::: exercise exr:trl-derive-the-hit {level=3 kind=derivation views=true}
- *(a)* Suy ra @eq:trl-many cho hai phép thử bằng một bảng bốn ô: trúng hay không trúng ở phép thử thứ nhất, trúng hay không trúng ở phép thử thứ hai. Rồi đi từ hai đến $n$.
- *(b)* Cho thấy rằng khi $n\alpha$ nhỏ thì xác suất ấy gần bằng $n\alpha$, và rằng nó không bao giờ lớn hơn $n\alpha$.
- *(c)* Mỗi phép thử phải có giới hạn $\alpha_1$ nào thì xác suất có một lần trúng giả nào đó trong $n$ phép thử bằng 0,05? So với $0{,}05/n$ khi $n = 20$.
- *(d)* Một nghiên cứu thuần tập thử vẫn những người ấy với "táo", "trái cây" và "vitamin C". Vì sao ở đây @eq:trl-many cho con số quá lớn?
- *(e)* Hãy kể kết quả của (a) từ ba phía: một người đọc báo thấy gì trong một năm, điều gì xảy ra trong từng nghiên cứu, và công thức nói gì.
:::

::: exercise exr:trl-how-many-people {level=3 kind=estimation}
Một nghiên cứu với hai nhóm bằng nhau cần tìm ra một chênh lệch thật giữa hai nguy cơ $p_1$ và $p_2$ trong 8 của 10 lần thử, với giới hạn quen thuộc 0,05. Một công thức của thống kê cho số người trong mỗi nhóm:

$$n = \qty{7.84}{}\,\frac{p_1(1-p_1) + p_2(1-p_2)}{(p_1-p_2)^2}.$$

- *(a)* Tính $n$ cho 5 so với 10 trong 100, và cho 5 so với 5,9 trong 100.
- *(b)* Tính nó cho một bệnh hiếm, 5 so với 5,9 trong 10 000.
- *(c)* Chênh lệch nhỏ đi một nửa, còn các nguy cơ gần như giữ nguyên. Điều gì xảy ra với $n$? Hãy chỉ ra điều ấy trên @fig:trl-problem-people.
- *(d)* Mỗi năm một nghiên cứu thuần tập mất một phần số người, và phần lớn những người còn lại vẫn khoẻ. Hãy ước lượng điều đó có nghĩa gì cho (b), nếu bạn phải tìm, hỏi và theo dõi tất cả những người ấy trong mười năm. Vì sao có ít nghiên cứu tốt về các bệnh hiếm đến vậy?
:::

::: figure fig:trl-problem-people {fig=e3-14-problem-how-many-people width=1}
Dùng cho @exr:trl-how-many-people. Số người mỗi nhóm cần có theo độ lớn của chênh lệch, khi không ăn thức ăn ấy thì 5 trong 100 người mắc bệnh. Cả hai thang đi theo luỹ thừa của mười. Tính ra.
:::

::: exercise exr:trl-who-paid {level=3 kind=context}
Một nhà sản xuất sữa chua trả tiền cho một trường đại học làm thử nghiệm. Có bốc thăm, 300 người tham gia, và thử nghiệm tìm thấy rằng sữa chua làm người ta bớt đầy bụng.

- *(a)* Hãy nêu ba điều bạn kiểm tra được trong bài báo, và với mỗi điều, câu trả lời nào sẽ làm bạn yên tâm.
- *(b)* Có người nói: "Nhà sản xuất đã trả tiền, vậy là sai." Câu này sai ở đâu?
- *(c)* Một người khác nói: "Đã bốc thăm rồi, nên ai trả tiền không quan trọng." Câu này sai ở đâu?
- *(d)* Trong bài tổng quan về các nghiên cứu đồ uống [@lesser2007], không thử nghiệm nào được trả tiền có kết quả xấu. Hãy nghĩ ra hai cách giải thích. Một trong hai cách phải không cần đến người gian dối nào.
:::

::: exercise exr:trl-nova {level=3 kind=context}
Một thành phố muốn đưa "thực phẩm siêu chế biến", theo các nhóm của Nova, ra khỏi các trường học. Người ta nhờ bạn viết một trang.

- *(a)* Tìm hai lí lẽ ủng hộ việc dùng cách xếp loại này và hai lí lẽ phản đối. Hãy lấy chúng từ @sec:trl-two-weeks và @sec:trl-nova.
- *(b)* Một ổ bánh mì của nhà máy có chất nhũ hoá thì rơi vào nhóm cuối cùng. Cũng ổ bánh mì ấy mà không có chất nhũ hoá thì rơi vào nhóm thấp hơn một bậc. Một nhà hoá học nói gì về điều này?
- *(c)* Trong bốn lí lẽ của bạn, một nghiên cứu quyết định được lí lẽ nào, và không quyết định được lí lẽ nào?
- *(d)* Viết câu cuối cùng của trang ấy. Câu này không được nói thành phố nên làm gì.
:::

::: exercise exr:trl-twelve-recipes {level=3 kind=data}
Một công ty muốn có công thức rẻ hơn cho món nước chanh của mình và mong không ai nhận ra. Họ thử mười hai công thức. Với mỗi công thức, 40 người nhận ba cốc, hai cốc giống nhau và một cốc theo công thức mới, rồi tìm cốc khác loại, như ở @lab:nos-odd-one-out. Công ty nói "người ta nhận ra" từ 19 câu trả lời đúng trở lên. May rủi đem lại 19 câu đúng trở lên với xác suất 0,044. @fig:trl-problem-cups cho thấy mười hai kết quả.

- *(a)* Nếu không ai nhận ra gì thì trung bình may rủi cho bao nhiêu câu trả lời đúng?
- *(b)* Công thức nào vượt giới hạn? Xác suất để ít nhất một trong mười hai công thức vượt giới hạn nhờ may rủi là bao nhiêu?
- *(c)* Công ty nên làm gì với công thức này trước khi nói bất cứ điều gì?
- *(d)* Công ty viết: "Không phân biệt được mười một công thức với công thức cũ." Đây là lỗi nào trong @sec:trl-one-study? Với 40 người, phép thử chỉ tìm ra một công thức mà 30 trong 100 người nhận thấy trong 82 của 100 lần thử (@exr:nos-how-many-tasters).
:::

::: figure fig:trl-problem-cups {fig=e3-14-problem-three-cups width=1}
Dùng cho @exr:trl-twelve-recipes. Số câu trả lời đúng của 40 người với mỗi công thức trong mười hai công thức. Vạch là giới hạn của công ty, và dải cho thấy nơi rơi vào hai trong ba kết quả của may rủi thuần tuý. Tự nghĩ ra.
:::
