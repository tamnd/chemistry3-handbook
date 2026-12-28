---
title: Quên các electron đi
source: content/Q2-computational-chemistry/09-balls-and-springs/01-forget-the-electrons.md
source_hash: "207154e2"
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn muốn biết một giọt argon lỏng trông ra sao từ bên trong. Mười nghìn nguyên tử không phải là nhiều đối với một giọt. Bán kính của nó khoảng năm nanomet. Một chương trình cần bao lâu cho *một* cách xếp của các nguyên tử này, nếu nó tính đến các electron?

## Giá của mười nghìn nguyên tử {#sec:spr-price}

Ta có thể đo giá ở những phân tử nhỏ rồi xem nó tăng thế nào. Chúng tôi lấy các mạch thẳng gồm những nguyên tử carbon cùng hydrogen của chúng: methane, ethane, và cứ thế. Với mỗi mạch chúng tôi hỏi ba chương trình một năng lượng kèm các độ dốc của nó, trên một luồng của một máy chủ bình thường (@fig:spr-price).

::: figure fig:spr-price {fig=q2-09-price-of-ten-thousand width=1}
Thời gian cho một năng lượng kèm các độ dốc, theo số nguyên tử, từ các lần chạy của chúng tôi. Cả hai trục đi theo luỹ thừa của mười. Mỗi đường đi qua các điểm rồi kéo tiếp đến 10 000 nguyên tử. Với GFN2-xTB và MMFF94, nó chỉ dùng các phân tử có từ 50 nguyên tử trở lên. Phần nét đứt của một đường là phỏng đoán, vì chúng tôi không chạy đến đó.
:::

Hãy lấy butane, có 14 nguyên tử. Phiếm hàm mật độ B3LYP với bộ def2-SVP cần khoảng một phút. Phương pháp nhanh GFN2-xTB [@bannwarth2019], mà Chương 7 dùng cho rất nhiều hình dạng, cần chưa đến một phần mười giây. Chương trình thứ ba không có electron. Đó là MMFF94, một tổng của lò xo và cặp [@tosco2014], và nó cần chưa đến một phần mười nghìn giây.

Các mức giá cũng tăng khác nhau. Khi phân tử lớn gấp đôi, B3LYP cần thời gian dài khoảng gấp bốn. Hai chương trình nhanh cũng dốc gần như thế, khi phân tử đã đủ lớn để cho chúng việc làm. Vậy nên quãng đi đến 10 000 nguyên tử thì dài. Đây là điều các đường nói:

| | butane, 14 nguyên tử | 10 000 nguyên tử, theo đường |
| --- | ---: | ---: |
| B3LYP/def2-SVP | 57 s | khoảng một năm |
| GFN2-xTB | 0,06 s | vài giờ |
| MMFF94 | 0,00007 s | vài giây |

Table: Thời gian cho một năng lượng kèm các độ dốc, và điều ba đường suy ra từ đó.

Đừng coi những con số này hơn những gì chúng là. Máy chủ còn có việc khác, các chương trình có thể được thiết lập tốt hơn, và một đường kéo dài thêm 500 lần là người dẫn lối yếu. Nhưng thừa số một triệu thì không biến mất nhờ thiết lập tốt hơn. Mà một cách xếp thì chưa đủ. Để theo dõi các nguyên tử trong mười picô giây, bạn cần khoảng 10 000 cách xếp, cái này sau cái kia. Trường lực làm xong trong một đêm. Với phiếm hàm mật độ thì đừng nghĩ đến.

## Còn lại gì khi các electron đã đi {#sec:spr-survive}

Các electron đã làm gì cho ta trong các Chương 4 đến 7? Với mỗi vị trí của các hạt nhân, chúng cho một con số, là năng lượng. Và năng lượng có một độ dốc, thứ đẩy các hạt nhân đi. *Các hạt nhân chưa bao giờ hỏi con số ấy từ đâu ra.* Nếu ai đó cho bạn một công thức với những con số gần như vậy, các hạt nhân cũng làm gần như vậy.

::: definition def:spr-force-field (Trường lực) {concept=force-field lean="none: một cái tên cho một công thức kèm một bảng"}
**Trường lực** là một công thức cho năng lượng theo vị trí của các nguyên tử, cùng với bảng các hằng số trong đó. Nó không có electron. Các hằng số được khớp với những giá trị đo được, hoặc với những phép tính có electron.
:::

Cái tên không dính dáng gì đến một trường trong không gian. Nó có nghĩa là từ đó bạn lấy được lực lên từng nguyên tử, bằng độ dốc của năng lượng.

Vậy một trường lực có thể trả lời những câu hỏi về vị trí: hình dạng nào, láng giềng nào, đặc đến đâu, thứ gì đi lang thang nhanh ra sao. Nó không thể trả lời một câu hỏi về chính các electron, vì chúng không có trong công thức. @fig:spr-survive xếp vài câu hỏi ra hai bên.

::: figure fig:spr-survive {fig=q2-09-questions-that-survive width=1}
Những câu hỏi ở hai phía của ranh giới. Với các câu bên trái, một công thức cho năng lượng của các vị trí là đủ. Với các câu bên phải, các electron đổi trạng thái hoặc ghép đôi với bạn khác.
:::

Hãy nhìn phía bên phải lần nữa. Lần nào cũng có một liên kết được tạo ra hay bị phá vỡ, hoặc một electron dời sang chỗ khác. *Cứ khi các electron làm điều gì mới, một công thức cố định cho trạng thái cũ trở nên vô dụng.*

::: remark rem:spr-enough (Đủ là một từ yếu)
Phía trái của @fig:spr-survive nói rằng một trường lực *có thể* trả lời. Câu trả lời của nó có tốt không thì tuỳ vào các hằng số, và bạn phải thử nó với một thứ đã đo được. Mục 6 làm việc này cho argon.
:::

::: check chk:spr-electrons
@fig:spr-check-electrons có tám câu hỏi.

1. Với những câu nào thì phải có ai đó tính đến các electron?
2. Chọn một trong những câu còn lại. Trường lực phải được khớp với thứ gì thì bạn mới tin câu trả lời của nó?
:::

::: figure fig:spr-check-electrons {fig=q2-09-check-electrons-needed width=1}
Tám câu hỏi về phân tử và chất lỏng.
:::
