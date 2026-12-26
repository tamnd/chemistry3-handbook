---
title: Khi nào được dừng?
source: content/T1-chemical-engineering-principles/11-the-whole-flow-sheet/03-when-to-stop.md
source_hash: 1c21ca75
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đang chờ một người bạn. Cứ mỗi phút cô ấy nhắn một tin: "Mình đã đến gần hơn 10 mét so với tin trước." Một giờ sau, cô nhắn: "Gần hơn 5 mét." Các tin nhắn báo những bước ngày càng nhỏ. Có phải cô ấy sắp đến nơi rồi không?

Bạn không biết được. Có thể cô ấy đã đứng trước cửa. Cũng có thể cô ấy vẫn còn ở thị trấn bên cạnh và đang đi chậm lại.

Với bảng các vòng cũng vậy. Các con số nhích đi 50, rồi 5, rồi nửa mol. Đến một lúc nào đó bạn hết kiên nhẫn và bảo "thế là được rồi". Nhưng con số bạn nhìn thấy là *mức thay đổi*. Con số bạn cần là *sai số còn lại*.

## Cùng một thay đổi, hai sai số {#sec:wfs-same-change}

Hãy quay lại vòng 20 của ta. Ở đó chất phản ứng thay đổi 0,69 mol, còn argon thay đổi 0,60 mol. Nếu chỉ nhìn các mức thay đổi thì cả hai đều có vẻ gần đến đích, và argon còn gần hơn. Bây giờ hãy nhìn phần còn thiếu. Chất phản ứng còn thiếu 2,4 mol. Argon còn thiếu 23,5 mol.

::: figure fig:wfs-error-left-against-change {fig=t1-11-error-left-against-change width=1}
Ở vòng 20, hai bên thay đổi gần như bằng nhau. Nhưng sai số còn lại của argon lớn gấp mười lần.
:::

Sao cùng một bước nhỏ lại có thể mang hai nghĩa khác nhau đến thế (@fig:wfs-error-left-against-change)? Chất phản ứng đi những bước *lớn*, nên khi bước của nó đã nhỏ thì đường cũng sắp hết. Argon thì đi bước nhỏ ngay từ vòng đầu tiên. Với argon, một bước nhỏ chẳng nói lên điều gì.

Vậy đừng hỏi bước ấy nhỏ thế nào. Hãy hỏi các bước nhỏ đi nhanh thế nào.

::: figure fig:wfs-equal-ratios {fig=t1-11-equal-ratios width=1}
Phần còn thiếu ở mỗi vòng, trên một thang mà mỗi vạch là ít hơn mười lần. Hệ số không đổi thì cho đường thẳng, và độ dốc cho biết bạn phải chờ bao lâu.
:::

Trong @fig:wfs-equal-ratios, mỗi bên có một đường thẳng. Sai số của chất phản ứng giảm còn một phần mười sau khoảng 9 vòng, còn sai số của argon cần 91 vòng cho cùng việc ấy. Hai đường không bao giờ cong. Biết hai điểm là biết hết phần sau.

## Phần còn lại {#sec:wfs-what-is-left}

Nhưng bạn đâu có biết sai số. Nếu biết thì bạn đã ở đích rồi. Bạn chỉ biết các mức thay đổi. Đây là một định luật nhỏ, giúp đi từ cái này sang cái kia.

::: theorem thm:wfs-rest (Phần còn lại sau lần thay đổi cuối) {lean="none: bài tìm ra bằng hai dòng đại số, và một bài tập của chương tìm lại lần nữa bằng một tổng"}
Sau mỗi vòng, sai số bằng $s$ lần sai số trước đó, với $0 < s < 1$. Vòng vừa rồi đã làm con số thay đổi một lượng $d$. Khi đó sai số còn lại là
$$ \text{còn lại} = \frac{s}{1 - s}\; d . $$ {#eq:wfs-rest}
:::

Công thức ấy từ đâu ra? Gọi sai số trước vòng cuối là $e$. Sau vòng ấy, sai số là $s e$. Vậy vòng ấy đã xoá đi $d = e - s e = (1 - s)\,e$. Phần còn lại là $s e$, tức là $s/(1 - s)$ lần $d$.

Còn $s$ thì tìm ở đâu? Nó cũng nằm trong bảng của bạn. Khi sai số nhỏ dần theo hệ số $s$ thì các mức thay đổi cũng nhỏ dần theo đúng hệ số ấy. Vậy hãy chia mức thay đổi cuối cho mức thay đổi ngay trước nó.

| $s$ | $s/(1 - s)$ | Số vòng để còn 1 phần trăm sai số ban đầu |
| ---: | ---: | ---: |
| 0,5 | 1 | 7 |
| 0,7 | 2,3 | 13 |
| 0,78 | 3,5 | 19 |
| 0,9 | 9 | 44 |
| 0,975 | 39 | 182 |

Với $s = 0{,}5$ thì bạn nhàn: phần còn lại bằng đúng bước cuối. Với 0,975 thì phần còn lại gấp 39 lần bước cuối.

::: example ex:wfs-rest (Thay đổi nửa mol)
*Câu hỏi.* Bạn đi vòng và thấy ở vòng cuối argon thay đổi 0,500 mol. Ở vòng trước đó là 0,513 mol. Còn thiếu bao nhiêu?

*Tìm hệ số.* $s = 0{,}500/0{,}513 = 0{,}975$.

*Dùng định luật.* $s/(1 - s) = 0{,}975/0{,}025 = 39$, vậy còn thiếu $39 \times 0{,}500 = 19{,}5$ mol.

*Trả lời.* 19,5 mol, tức là một nửa toàn bộ lượng argon phải có trong dòng tuần hoàn.

*Nhìn lại.* Với chất phản ứng, cùng mức thay đổi 0,500 mol ấy chỉ để lại $3{,}55 \times 0{,}500 = 1{,}8$ mol trong 351 mol. Một quy tắc chung như "dừng khi thay đổi dưới nửa mol" thì tốt cho bên này mà tệ cho bên kia.

*Lưu ý.* Hệ số này đến từ hiệu của hai số gần bằng nhau. Nếu bạn đọc 0,51 thay vì 0,513, bạn sẽ được $s = 0{,}980$ và 25 mol. Vậy hãy giữ trong bảng nhiều chữ số hơn số chữ số bạn cần trong đáp số.
:::

::: remark
**Hãy xem riêng từng chất.** Nếu cộng chất phản ứng với argon rồi chỉ theo dõi tổng, lúc đầu hệ số có vẻ là 0,78. Về sau nó tăng, lên 0,86 ở vòng 20 và 0,95 ở vòng 30. Phần nhanh đã xong, và cuối cùng phần chậm mới lộ ra.
:::

## Hỏi một người ngoài cuộc {#sec:wfs-ask-outside}

Còn một phép kiểm tra thứ hai, và nó hoàn toàn không cần $s$. Mọi vòng của bạn đều đi từ hộp này sang hộp khác. Bạn chưa hề dùng đến phép cân bằng quanh *cả* nhà máy. Vì thế nó phân xử được, giống như một người không dính vào cuộc cãi nhau.

::: figure fig:wfs-test-with-the-large-line {fig=t1-11-test-with-the-large-line width=1}
Bảng số sau 20 vòng, đem so với đường bao lớn. Chất phản ứng gần khớp, còn argon thì không.
:::

Ở vòng 20, khí mới mang vào 1,00 mol argon. Bao nhiêu mol đi ra? Khí sau thiết bị phản ứng có 15,9 mol argon, và cứ 40 phần thì 1 phần ra ngoài: 0,40 mol. Vậy thiếu 0,60 mol (@fig:wfs-test-with-the-large-line). Một nhà máy ở trạng thái dừng không thể như thế. Bạn chưa đến đích, và không mức thay đổi nhỏ nào cãi lại được điều đó.

Bạn có để ý không? 0,60 mol cũng chính là mức thay đổi của argon ở vòng này. Phải như vậy thôi. Thứ đã vào mà không ra thì phải nằm đâu đó, và ở đây nó nằm trong dòng tuần hoàn, dòng này đã tăng đúng bằng lượng ấy.

Vậy đường bao lớn chẳng qua là phép kiểm tra cũ mặc áo mới? Với một bảng không có lỗi thì đúng thế. Nhưng bảng số vẫn hay có lỗi. Ai đó gõ 0,97 thay vì 0,975, và các vòng cứ lặng lẽ chạy tiếp, rồi đứng yên ở một con số sai. Lúc ấy mức thay đổi bằng 0 và mọi thứ trông đều ổn. Chỉ có đường bao lớn nói: 99 mol chất phản ứng đi vào, mà chỉ 97,2 mol được dùng hoặc đi ra. Số còn lại đâu? Bạn sẽ đi tìm lỗi này trong @exr:wfs-steady-and-wrong.

::: remark rem:wfs-check (Hai câu hỏi trước khi dừng)
1. *Các vòng đã đến đích chưa?* Tìm $s$ cho từng chất, rồi tính phần còn lại bằng @eq:wfs-rest.
2. *Đích ấy có đúng không?* Vẽ đường bao quanh cả nhà máy, rồi kiểm tra từng loại nguyên tử bằng một phép cân bằng mà dọc đường bạn chưa dùng.

Câu thứ nhất bắt lỗi thiếu kiên nhẫn, câu thứ hai bắt lỗi tính sai. Bạn cần cả hai.
:::

Máy tính cũng cần hai câu ấy. Nó dừng khi mức thay đổi nhỏ hơn một con số mà ai đó đã gõ vào. Nó không biết ai gõ, và cũng không biết vì sao.

::: figure fig:wfs-check-stop-or-go {fig=t1-11-check-stop-or-go width=1}
Câu hỏi tự kiểm tra. Ba bảng số sau những vòng cuối. Bảng nào đã xong, bảng nào phải đi tiếp, và bảng nào có lỗi?
:::

::: check chk:wfs-stop
1. Trả lời câu hỏi của @fig:wfs-check-stop-or-go.
2. Các mức thay đổi của một bảng là 8,0; 4,0 và 2,0 mol. Còn lại bao nhiêu?
3. Người bạn ở đầu mục này đến gần thêm 10 m, rồi 9 m, rồi 8,1 m. Sau tin nhắn thứ ba, cô ấy còn cách bao xa?
4. Mức thay đổi bằng 0, và đường bao lớn khớp với argon nhưng không khớp với nitơ. Bạn làm gì?
:::
