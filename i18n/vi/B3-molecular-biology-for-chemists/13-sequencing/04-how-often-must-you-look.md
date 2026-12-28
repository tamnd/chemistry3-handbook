---
title: Phải nhìn bao nhiêu lần?
source: content/B3-molecular-biology-for-chemists/13-sequencing/04-how-often-must-you-look.md
source_hash: e1158c14
translator: agent:vi-2026-12
reviewed_by: ""
---

Phương pháp nào cũng cho những mẩu từ các chỗ ngẫu nhiên, có lỗi trong đó. Từ đây có hai câu hỏi, và cả hai đều là câu hỏi về xác suất. *Bao nhiêu phần của văn bản tôi chưa bao giờ thấy?* Và: *tôi chắc đến mức nào về những gì đã thấy?*

## Mưa trên một đường thẳng {#sec:sqc-rain}

Hãy nghĩ đến một con đường khô mà mưa bắt đầu rơi xuống. Những giọt đầu tiên đều rơi trúng đá khô. Chẳng bao lâu, ngày càng nhiều giọt rơi vào chỗ đã ướt. Khi lượng nước đã rơi vừa bằng lượng làm ướt được cả con đường, vẫn còn nhiều chỗ khô.

::: figure fig:sqc-rain {fig=b3-13-rain-on-a-line width=1 interactive=rain-on-a-line}
Các đoạn đọc rơi ngẫu nhiên lên một văn bản. Mô phỏng với một số khởi đầu cố định. Những khúc màu đỏ của đường thẳng là các chữ chưa ai thấy. Trong hình động, bạn cho các đoạn đọc rơi xuống lần lượt từng đoạn.
:::

::: definition def:sqc-coverage (Độ phủ) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Độ phủ khi giải trình tự** $c$ là số chữ trong mọi đoạn đọc, chia cho số chữ trong văn bản:
$$ c = \frac{N\,l}{L} , $$ {#eq:sqc-coverage}
với $N$ đoạn đọc có độ dài $l$ trên một văn bản có độ dài $L$.
:::

Độ phủ 1 nghĩa là "đọc một lần", như trong điều bạn dự đoán. Nó là một *số trung bình*. Nó không nói rằng mỗi chữ đã được đọc một lần, cũng như sáu lần gieo xúc xắc không cho mỗi mặt một lần.

## Đọc một lần {#sec:sqc-once-over}

Hãy nhìn vào một chữ của văn bản và hỏi những đoạn đọc nào bỏ lỡ nó. Một đoạn đọc chỉ phủ nó nếu đoạn ấy bắt đầu ở chữ này hoặc ở một trong $l - 1$ chữ đứng trước. Với một đoạn đọc từ một chỗ ngẫu nhiên, điều này có xác suất $l/L$. Vậy đoạn đọc ấy bỏ lỡ chữ của ta với xác suất $1 - l/L$, và cả $N$ đoạn đọc bỏ lỡ nó với xác suất
$$ \left(1 - \frac{l}{L}\right)^{N} . $$

Khi các đoạn đọc ngắn so với văn bản, luỹ thừa này gần như bằng $\mathrm{e}^{-Nl/L}$. Và $Nl/L$ chính là độ phủ.

::: law law:sqc-unread (Những chữ chưa ai thấy) {lean="none: được suy ra ở đây cho các chỗ ngẫu nhiên và các đoạn đọc ngắn, với phép gần đúng khi l/L nhỏ"}
Các đoạn đọc rơi lên một văn bản ở những chỗ chỉ do ngẫu nhiên chọn, và chúng ngắn so với văn bản. Khi đó tỉ lệ các chữ mà không đoạn đọc nào gặp là
$$ \frac{\text{unread}}{L} = \mathrm{e}^{-c} . $$ {#eq:sqc-unread}
:::

Vậy câu trả lời cho phần dự đoán là 37 phần trăm, vì $\mathrm{e}^{-1} = 0{,}37$. Hơn một phần ba của văn bản vẫn nằm trong bóng tối sau khi bạn đã đọc số chữ bằng số chữ của nó. Nếu bạn nói "không có", bạn đã nghĩ đến một người đọc bắt đầu từ trang đầu tiên. Nếu bạn nói 14 phần trăm, bạn đã ở độ phủ 2.

::: example ex:sqc-unread (Còn thiếu bao nhiêu?)
Văn bản người có $3{,}055 \times 10^9$ chữ.

Với $c = 1$, tỉ lệ $\mathrm{e}^{-1} = 0{,}37$ chưa được đọc. Đó là 1,1 tỉ chữ.

Với $c = 5$ thì là $\mathrm{e}^{-5} = 0{,}0067$, tức 21 triệu chữ.

Với $c = 10$ thì là $\mathrm{e}^{-10} = 4{,}5 \times 10^{-5}$. Trông như không có gì, thế mà vẫn là 139 000 chữ.

Để còn chưa đến một chữ chưa đọc, bạn cần $\mathrm{e}^{-c} \times 3{,}055 \times 10^9 < 1$. Điều này cho $c > \ln(3{,}055 \times 10^9) = 21{,}8$.
:::

::: figure fig:sqc-unread {fig=b3-13-unread-letters width=1}
Tỉ lệ chưa đọc theo độ phủ. Đường cong là $\mathrm{e}^{-c}$. Các điểm đến từ những đoạn đọc thật của phage lambda [@ena2020lambda], mỗi điểm là trung bình của 35 đến 40 nhóm đoạn đọc.
:::

Điều đó có đúng với các đoạn đọc thật không? Chúng tôi đã lấy 4000 đoạn đọc đầu tiên của một lần chạy với cái lỗ, theo thứ tự chúng đến, và đặt chúng lên văn bản đã biết của phage lambda. Chúng tôi cắt dãy ấy thành những nhóm có độ phủ 1, và mỗi lần hỏi những chữ nào không đoạn đọc nào gặp. Trung bình là 32 phần trăm, không phải 37. Với độ phủ 5 thì là 0,94 phần trăm, không phải 0,67.

*Cả hai chênh lệch đều có lí do.* Ở độ phủ thấp, các đoạn đọc thật làm tốt hơn, vì chúng không ngắn so với văn bản này. Một đoạn đọc 10 000 chữ phủ một phần năm của nó liền một mạch, không chồng lên chính mình. Ở độ phủ cao, chúng làm kém hơn, vì các chỗ không chỉ do ngẫu nhiên quyết định. Hai đầu của văn bản ít được gặp hơn phần giữa, và một chữ khó gặp thì cứ nằm trong bóng tối. Vậy @eq:sqc-unread là một phỏng đoán đầu tiên trung thực, không phải là một lời hứa.

## Hãy cho chúng bỏ phiếu {#sec:sqc-votes}

Độ phủ còn có ích lợi thứ hai. Một chữ được đọc một lần có thể sai. Một chữ được đọc chín lần thì có chín lá phiếu.

::: example ex:sqc-votes (Năm lá phiếu, chín lá phiếu)
Một đoạn đọc sai ở một chữ cho trước với xác suất 0,05, và các đoạn đọc không biết gì về nhau. Bạn có năm đoạn và lấy chữ mà đa số chúng đưa ra. Cuộc bỏ phiếu sai bao nhiêu lần?

Ít nhất ba trong năm đoạn phải sai:
$$ \binom{5}{3}\, \qty{0.05}{}^3 \times \qty{0.95}{}^2 + \binom{5}{4}\, \qty{0.05}{}^4 \times \qty{0.95}{} + \qty{0.05}{}^5 = \qty{0.0012}{} . $$
Vậy cuộc bỏ phiếu sai trong 0,12 phần trăm các trường hợp, còn một đoạn đọc thì sai trong 5 phần trăm. Với chín đoạn đọc, ít nhất năm đoạn phải sai, và cùng phép tính ấy cho $3{,}3 \times 10^{-5}$.
:::

Phép tính này nghiêng về phía thận trọng, vì ba lá phiếu sai thường nêu những chữ khác nhau, và khi đó chúng không thắng. Cái lợi thì lớn. *Chín lá phiếu tồi vẫn hơn một lá phiếu tốt.* Một đoạn đọc loại này có 50 lỗi trong 1000 chữ, còn cuộc bỏ phiếu của chín đoạn có một lỗi trong 30 000 chữ.

::: figure fig:sqc-votes {fig=b3-13-votes width=1}
Một cuộc bỏ phiếu sai bao nhiêu lần, với các đoạn đọc có 1, 5 và 10 phần trăm lỗi. Dành cho những lỗi rơi ngẫu nhiên.
:::

## Khi tất cả mắc cùng một lỗi {#sec:sqc-same-mistake}

Hãy đọc lại ví dụ ấy một lần nữa và tìm chỗ yếu. Nó đây: "các đoạn đọc không biết gì về nhau". Xác suất của một lỗi nhân với xác suất của lỗi kế tiếp, như trong @law:rpl-product-of-errors, chỉ đúng khi các lỗi độc lập với nhau.

Đây là một trường hợp mà chúng không độc lập. Trong văn bản của phage lambda, các chữ từ 24 878 đến 24 885 là AAAAAAAA, tám chữ A liền nhau. Trong 4000 đoạn đọc của chúng tôi có 120 đoạn đi ngang chỗ này và sạch lỗi ở cả hai bên của nó. Mỗi đoạn cho bao nhiêu chữ A?

| Số chữ A | 5 | 6 | 7 | 8 | 9 | nhiều hơn | lỗi khác |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Số đoạn đọc | 8 | 40 | 31 | 26 | 8 | 2 | 5 |

Câu trả lời thường gặp nhất là *sáu*. Sự thật là tám, và chỉ khoảng một trong năm đoạn đọc có nó. 1000 đoạn đọc có giúp được không? Không. Chúng sẽ chỉ làm cho kết quả "sáu" càng chắc hơn. Mọi đoạn đọc ấy đều gặp cùng một khó khăn ở cùng một chỗ: một khoảng lặng dài trong dòng điện (@sec:sqc-silence). *Thêm phiếu thì chống được ngẫu nhiên. Thêm phiếu không chống được một thói quen.*

Cái giúp được là một nhân chứng có thói quen khác: các đoạn đọc của một phương pháp khác, hoặc một chương trình đã học xem một khoảng lặng tám chữ trông ra sao. Trong các dự án lớn của những năm gần đây, hai hoặc ba phương pháp làm việc cạnh nhau vì lí do này [@nurk2022].
