---
title: Một cái nhãn sai
source: content/M2-solid-state-chemistry/10-formulas-that-are-not-whole/01-a-label-that-is-wrong.md
source_hash: d8c84ce4
translator: agent:vi-2026-12
reviewed_by: ""
---

Số nguyên là điều đầu tiên bạn học về công thức. Nước là $\ce{H2O}$, và không có $\mathrm{H_{1.9}O}$. Quy tắc này từ đâu mà có? Và nó có đúng cho một tinh thể không?

## Số nguyên thuộc về phân tử {#sec:fex-molecules}

Một phân tử nước có hai nguyên tử hydrogen (hiđro). Nó có thể có một hay ba, và khi ấy nó là một chất khác. Nó không thể có 1,9, vì không ai cắt được một nguyên tử thành từng phần mười. Vậy các số nguyên trong $\ce{H2O}$ đến từ *phân tử*. Hãy lấy một cốc có $10^{25}$ phân tử, và tỉ lệ vẫn là 2 đối 1, vì phân tử nào cũng có tỉ lệ ấy.

Tinh thể sắt oxide không có phân tử. Không ion oxide nào thuộc về một ion sắt nhất định (@sec:hld-belongs-to-the-pattern). Chỉ có một hình mẫu lớn, có những chỗ cho sắt và những chỗ cho oxygen, và hai loại chỗ nhiều bằng nhau. Nhưng một chỗ không phải là một ion. Khi một số chỗ của sắt trống, hình mẫu vẫn là một đối một, còn các *ion* thì không.

Vậy với tinh thể, công thức đếm một thứ khác. Nó là tỉ số của hai số rất lớn, và một tỉ số có thể có giá trị bất kì. Các nguyên tử vẫn nguyên vẹn: một hạt có 9 500 000 ion sắt và 10 000 000 ion oxygen, hơn kém một ion. Không ai cắt nguyên tử nào cả.

Câu hỏi bây giờ không còn là vì sao các con số không nguyên. Câu hỏi là vì sao trong muối chúng gần số nguyên đến thế. Câu trả lời là điện tích. Ion sodium có $+1$ và không có gì khác, vì electron thứ hai của nó nằm quá sâu. Cứ một trăm ion sodium hãy lấy đi một ion, và trong tinh thể không ai bù được điện tích đã mất. Sắt thì khác.

## Một công thức có chữ cái {#sec:fex-x}

::: definition def:fex-nonstoichiometry (Tính không hợp thức) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Tính không hợp thức** là trạng thái của một chất rắn mà các nguyên tố của nó không đứng theo tỉ lệ các số nguyên nhỏ, dù nó là một tinh thể duy nhất với một hình mẫu. Khi ấy công thức có một chữ cái cho phần bị thiếu hoặc được thêm vào, như trong $\mathrm{Fe_{1-x}O}$ hay $\mathrm{CeO_{2-x}}$. Chữ ấy có thể nhận mọi giá trị trong một khoảng.
:::

Hãy đọc $\mathrm{Fe_{1-x}O}$ như sau: "ứng với mỗi ion oxide có một chỗ cho sắt, và một tỉ lệ $x$ của các chỗ ấy không có ion". Với $x = 0{,}05$, đó là $\mathrm{Fe_{0.95}O}$. Có tác giả viết $\mathrm{FeO_{1.053}}$ cho cùng chất rắn này, và tỉ lệ cũng như nhau, $1/0{,}95 = 1{,}053$. Nhưng cách viết thứ hai có thể làm bạn nghĩ rằng oxygen đã được *thêm vào*. Hãy giữ lấy mối nghi ngờ ấy. Mục 10.2 sẽ trả lời nó.

::: figure fig:fex-range {fig=m2-10-range-of-one-phase width=1}
Trong một tinh thể, tỉ lệ oxygen so với kim loại có thể đi xa đến đâu. Các thanh là những khoảng được báo cáo ở các nhiệt độ khác nhau, nên chỉ so sánh được một cách đại khái [@gavarri2018; @stoklosa2012; @reed1972; @wikipediavanadiumii2026; @wikipediaceria2026].
:::

@fig:fex-range cho thấy các oxide khác nhau nhiều đến đâu. Thanh của nickel oxide (niken oxit) mảnh như một nét vẽ. Khuyết tật của oxide này ít hơn trên mười lần so với cobalt oxide (coban oxit) hay manganese oxide (mangan oxit) [@stoklosa2012]. Titanium monoxide (titan monooxit) đi từ 0,8 đến 1,30 oxygen cho một titanium [@reed1972]. Và hãy nhìn sắt: thanh của nó còn không chạm tới số 1. Hợp chất $\ce{FeO}$ với các số nguyên không nằm trong đó.

(Người ta biết các hợp chất của nickel gây ung thư [@ntpnickel2021]. Trong chương này chúng là những cấu trúc trên giấy.)

Hãy coi chừng một lối tắt. Số nguyên không có nghĩa là không thiếu gì. Trong titanium monoxide có số titanium bằng số oxygen, khoảng 15 phần trăm của *cả hai* loại chỗ là chỗ trống [@wikipediatitaniumii2026]. Công thức ghi $\ce{TiO}$, như thể mọi thứ đều ổn.

## Từ cái cân đến chữ cái {#sec:fex-percent}

Một phép phân tích cho lượng sắt theo phần trăm khối lượng. Hãy gọi nó là $w$. Làm sao ra $x$?

Trong 100 g có $w/55{,}845$ mol sắt và $(100-w)/15{,}999$ mol oxygen. Hãy chia số thứ nhất cho số thứ hai, và bạn có số sắt ứng với một oxygen:
$$ 1 - x = \frac{w}{100-w} \times \frac{\qty{15.999}{}}{\qty{55.845}{}} = \qty{0.2865}{}\,\frac{w}{100-w} . $$ {#eq:fex-percent}

Hãy thử với các con số của năm 1933. Sáu mẫu wüstite có từ 76,08 đến 76,72 phần trăm sắt [@jette1933]. Với $w = 76{,}72$, bạn được $1 - x = 0{,}944$, và với $w = 76{,}08$ thì được $0{,}911$. Vậy từ 5,6 đến 8,9 phần trăm số chỗ của sắt là chỗ trống. Một chất rắn có $x = 0$ sẽ có 77,73 phần trăm sắt.

Phần trăm chỉ đổi những bước nhỏ, mà $x$ đổi những bước lớn. Phần trăm sai 0,1 thì $x$ đổi 0,005. Một nhà hoá học tìm được 76,8 thay vì 77,7 phần trăm rất có thể sẽ đổ lỗi cho cái cân.

## Ai đúng? {#sec:fex-proust}

Vào khoảng năm 1800, hai nhà hoá học đã tranh cãi về chuyện này. Joseph Louis Proust nói rằng một hợp chất có các tỉ lệ không đổi. Ông viết điều ấy sau khi nghiên cứu các oxide của sắt và một muối carbonate của đồng [@proust1799; @wikipediaproportions2026]. Claude Louis Berthollet không tin, và cho rằng các tỉ lệ có thể xê dịch tuỳ theo cách hợp chất hình thành [@wikipediaproportions2026]. Proust thắng. Vài năm sau, John Dalton đưa ra lí do: hợp chất làm từ những nguyên tử nguyên vẹn.

::: figure fig:fex-timeline {fig=m2-10-proust-and-berthollet width=1}
Một cuộc cãi nhau dài. Hai cái tên "daltonide" và "berthollide" là của N. S. Kurnakov, cho các hợp chất có số nguyên và các hợp chất có một khoảng thành phần [@wikipedianonstoichiometric2026].
:::

Mà ông lại thắng với chính các oxide của sắt! Các phép phân tích của ông không đủ tinh để cho thấy điều bạn vừa tính [@wikipediaproportions2026]. Vậy ông có sai không? Với mọi chất làm từ phân tử thì ông đúng, và đó là phần lớn những gì một nhà hoá học gặp. Với nhiều tinh thể, ông đúng đến ba hay bốn chữ số. Với wüstite, ý của Berthollet tốt hơn, dù các lí do của ông thì không.

Đây là một bài học về các định luật. Định luật tỉ lệ không đổi chưa bao giờ sai. Nó là một định luật cho *phân tử*, mà người ta tưởng là một định luật cho mọi chất rắn, vì chưa ai cân đủ tốt.

::: figure fig:fex-check-x {fig=m2-10-check-read-the-x width=0.8}
Một dòng của bảng đã được điền. Dòng kia dành cho bạn.
:::

::: check chk:fex-read-the-x
1. Hãy điền ba dấu hỏi trong @fig:fex-check-x cho $x = 0{,}10$. Với dấu hỏi thứ hai, bạn có thể đợi đến Mục 10.2, hoặc đoán.
2. Một sắt oxide có 72,36 phần trăm sắt theo khối lượng. Hãy tính số sắt ứng với một oxygen. Đó là oxide quen thuộc nào?
3. Trong ba chất sau, chất nào có thể có một công thức không tròn số, và vì sao: đường, titanium monoxide, carbon dioxide (cacbon đioxit)?
:::
