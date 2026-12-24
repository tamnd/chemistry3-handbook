---
title: Điều mà tổng này không nói
source: content/Q1-quantum-chemistry/01-why-atoms-do-not-collapse/05-what-this-does-not-tell.md
source_hash: bc97f4c9
translator: agent:vi-2026-12
reviewed_by: ""
---

Một tổng có chữ "chừng" ở trong lại cho một con số đúng đến một phần hai nghìn. Bạn không nên tin ngay, mà nên hỏi vì sao được như thế.

## Hệ số may mắn {#sec:col-lucky-factor}

Trong @eq:col-room-momentum, ta nói rằng ở khoảng cách $r$, sóng đi đúng một vòng. Sao không phải là nửa sóng, từ bên này sang bên kia? Sao không phải là nửa sóng, từ hạt nhân ra đến mép? Những cách chọn ấy cũng hợp lí như cách của ta. Cách nào cũng cho lại cái giá $A/r^2$, với một hệ số $C$ đứng trước:
$$ E(r) = C\,\frac{A}{r^2} - \frac{B}{r}. $$ {#eq:col-with-factor}
Hãy đi lại @der:col-best-size một lần nữa, với $CA$ thay cho $A$. Kích thước là $C\,a_0$, và năng lượng là $-13{,}606\ \text{eV}/C$.

| Sóng dài nhất còn vừa | $C$ | kích thước, pm | năng lượng, eV |
| --- | ---: | ---: | ---: |
| độ trải nhỏ nhất mà Heisenberg cho phép, $p = \hbar/(2r)$ | 1/4 | 13,2 | −54,4 |
| đúng một vòng, $\lambda = 2\pi r$ | 1 | 52,9 | −13,6 |
| nửa sóng từ bên này sang bên kia, $\lambda = 4r$ | $\pi^2/4$ = 2,47 | 130,6 | −5,5 |
| nửa sóng từ hạt nhân ra mép, $\lambda = 2r$ | $\pi^2$ = 9,87 | 522 | −1,4 |

::: figure fig:col-guess-of-the-room {fig=q1-01-guess-of-the-room width=1}
Bốn cách chọn. Mỗi cách cho điểm thấp nhất ở một chỗ khác. Nhưng cách nào cũng có một điểm thấp nhất, và chỉ một.
:::

Vậy con số 13,6 là nhờ chọn may, và ta chọn như thế vì đã biết câu trả lời từ P1. Điều này không có gì đáng xấu hổ, miễn là ta nói ra. Những điều đứng vững mà không cần may mắn là: kích thước bằng vài lần $a_0$ hoặc một phần của nó, năng lượng vào cỡ mười electronvolt, và mọi điều trong @law:col-scaling đều đúng, vì $C$ như nhau cho mọi nguyên tử có một electron. *Tỉ số* giữa $\ce{He+}$ và H là 4 với cả bốn cách chọn. Còn chính hệ số ấy thì phải đến từ một phép tính thật sự, và Chương 5 làm phép tính đó. Ở đấy $C$ ra đúng bằng 1, và không ai phải đoán.

::: remark
Các nhà vật lí gọi một tổng như thế là một *ước lượng*. Bạn giữ lại các luỹ thừa và các hằng số, và chấp nhận bỏ hệ số đứng trước. Đó là một công cụ tốt: chỉ với hai dòng, bạn biết một vật cỡ picômét hay cỡ kilômét. Nhưng nó không dùng được cho chữ số thứ hai.
:::

## Lỗ hổng trong lập luận {#sec:col-hole}

Còn một chỗ hổng lớn hơn, mà ít sách nhắc đến. Ta đã nói: phòng nhỏ thì đắt, nên electron không thể ở gần hạt nhân. Nhưng electron đâu bắt buộc phải ở *một* căn phòng. Cứ để 99 phần trăm sóng của nó ở lại trong một đám mây rộng rãi. Đặt một phần trăm còn lại vào một căn phòng tí hon 0,01 pm. Lực hút ở đó khổng lồ, và một phần trăm của nó vẫn còn
$$ \qty{0.01}{} \times \frac{\qty{1440}{eV.pm}}{\qty{0.01}{pm}} = \qty{1440}{eV}. $$
Việc này tốn bao nhiêu? Quy tắc Heisenberg nói về *độ trải* của electron. Khi 99 phần trăm nằm trong đám mây lớn, độ trải vẫn như trước, nên quy tắc ấy hầu như không đòi thêm gì. Nó sẽ cho phép nguyên tử này xuống đến −1440 eV, và xuống nữa nếu căn phòng còn nhỏ hơn. Vậy chỉ riêng quy tắc Heisenberg thì *không* chứng minh được rằng nguyên tử bền. Nhiều sách nói rằng nó chứng minh được.

::: figure fig:col-what-is-r {fig=q1-01-what-is-r width=1}
Một vòng tròn, một quả cầu và một đám mây. Với hình nào thì bạn nói được $r$ là gì? Hình cuối cùng có một phần nhỏ và dày đặc ở gần hạt nhân. Nếu chỉ dùng một con số cho độ trải thì con số ấy không nhìn thấy phần này.
:::

Cái giá thật thì khác. Mỗi phần của sóng tự trả cho căn phòng của mình, và một phần trăm ở trong căn phòng 0,01 pm phải trả chừng
$$ \qty{0.01}{} \times \frac{\qty{38100}{eV.pm^2}}{(\qty{0.01}{pm})^2} = \qty{3.8e6}{eV}. $$
Số này gấp hai nghìn rưỡi lần phần nó được lợi. Người ta chứng minh được rằng mỗi phần của sóng phải trả ít nhất $\tfrac14 A/r^2$, dù sóng có dạng gì. Phần ghi chú có chứng minh ấy, chỉ dài năm dòng. Khi đó năng lượng không thể xuống dưới dòng đầu của bảng, −54,4 eV. Đó không phải là năng lượng của hydrogen, nhưng đó là một *mức sàn*, mà câu hỏi của chương này chỉ cần một mức sàn. Nguyên tử không thể sụp vào trong.

::: law law:col-floor (Mức sàn cho một electron) {lean="none: chứng minh trong phần ghi chú cho những sóng chỉ phụ thuộc khoảng cách; một chứng minh hình thức cần tích phân trên mọi hàm số"}
Dù sóng của electron có dạng gì, năng lượng của nó trong nguyên tử hydrogen không bao giờ thấp hơn $-\qty{54.4}{eV}$. Giá trị thấp nhất thật sự là $-\qty{13.6}{eV}$.
:::

## Còn thiếu những gì {#sec:col-still-missing}

Tổng của ta chỉ biết một con số, là $r$. Electron thật trong nguyên tử thì trải ra, và ở mỗi chỗ có một xác suất gặp nó. Vậy phải có một hàm số nói ở đâu có bao nhiêu phần của nó, và một phương trình để tìm hàm số ấy. Hai khoản không cho bạn biết:

- *hình dạng của đám mây*, và vì thế không nói gì được về liên kết, vốn dựa vào hình dạng ấy;
- *các mức khác*, và vì thế không nói gì được về các vạch của hydrogen;
- *hai electron làm gì với nhau*, vì chúng đẩy nhau, và như P1 đã nói, chúng không ở chung một trạng thái với cùng một spin.

::: figure fig:col-next-question {fig=q1-01-next-question-two-atoms width=0.9}
Hai nguyên tử trong một cái ghế. Nguyên tử nào cũng có điểm thấp nhất của mình. Vì sao chúng không lún vào nhau?
:::

Điểm cuối cùng không phải chuyện nhỏ. Một viên sỏi ba gam có chừng $10^{24}$ electron. Từng nguyên tử thì an toàn, bạn đã biết rồi. Nhưng vì sao cả viên sỏi không co lại? Vì sao hai viên sỏi chiếm chỗ gấp đôi một viên? Đó là một câu hỏi mới, và hai khoản không trả lời được. Muốn trả lời thì cần nguyên lí Pauli (@law:orb-spin-pair trong P1), và năm 1976 Elliott Lieb đã viết một bài tổng quan về toàn bộ chứng minh [@lieb1976]. Chương 6 có nửa đầu của câu trả lời.

::: check chk:what-this-does-not-tell
1. Trong chương này, những kết quả nào phụ thuộc hệ số $C$, và những kết quả nào không?
2. Có người tìm được điểm thấp nhất của @eq:col-with-factor cho hydrogen ở 60 pm. Khi đó $C$ là bao nhiêu, và năng lượng là bao nhiêu?
3. Vì sao quy tắc Heisenberg không đủ để cấm nguyên tử sụp vào trong?
4. Hãy nêu một điều mà bạn đo được ở hydrogen, nhưng tổng của hai khoản không cho được.
:::

Bạn đã có một kích thước, một năng lượng và một danh sách những thứ còn thiếu. Giờ hãy cầm bút chì lên.
