---
title: Kết quả là một khoảng
source: content/F3-measurement-and-statistics-for-chemists/01-what-is-a-measurement/05-a-result-is-a-range.md
source_hash: 6c55b289
translator: agent:vi-2026-12
reviewed_by: ""
---

Lớp 24 học sinh phải đưa ra một câu trả lời. Giấy dày bao nhiêu? Một bạn nói 0,0770 mm, một bạn khác nói 0,0797 mm, và có người chỉ vào con số 0,0466 trong danh sách. Họ cãi nhau xem số nào đúng. Lối ra là thôi không đi tìm *một* con số đúng nữa.

## Sai số, độ không đảm bảo đo và lỗi làm nhầm {#sec:val-three-words}

Trong những cuộc cãi nhau như thế, có ba từ hay bị lẫn vào nhau. Chúng chỉ ba điều khác nhau.

::: definition def:val-error (Sai số, độ không đảm bảo đo và lỗi làm nhầm) {lean="none: định nghĩa về từ ngữ, không có gì để chứng minh"}
**Sai số đo** là kết quả trừ đi giá trị thật. Độ không đảm bảo đo cho biết khoảng mà giá trị thật có thể nằm trong đó rộng bao nhiêu, theo những gì ta biết. Lỗi làm nhầm là một việc đã làm không đúng và có thể tránh được.
:::

Hãy trở lại với đồng xu trên cân nhà bếp. Số hiện là 8 g, còn đồng xu có 7,52 g. Vậy sai số là $8 - 7{,}52 = +\qty{0.48}{g}$. Đó là một con số, và nó có dấu. Ta tính được nó chỉ vì ta lấy khối lượng từ một nơi khác. Với đồng xu của chính bạn và chỉ với cái cân này, bạn không biết sai số. Bạn biết rằng nó nằm giữa −0,5 và +0,5 g, và độ lớn điển hình của nó là 0,29 g. Đó là độ không đảm bảo đo. Nó không có dấu, và nó nói về điều bạn biết. @fig:val-error-and-uncertainty vẽ cả hai cho hai đồng xu.

::: figure fig:val-error-and-uncertainty {fig=f3-01-error-and-uncertainty width=0.85}
Hai đồng xu, một số hiện. Sai số là mũi tên từ khối lượng thật đến số hiện, và mỗi đồng xu một khác. Độ không đảm bảo thì như nhau cho cả hai, vì nó tuỳ thuộc vào điều mà số hiện nói cho bạn.
:::

Đồng xu thứ hai trong hình có 7,94 g. Sai số của nó chỉ là 0,06 g. Kết quả cho đồng xu này có tốt hơn không? Nếu bạn chỉ biết số hiện thì bạn không nói được. Một kết quả có thể kém chắc chắn mà vẫn nằm gần sự thật, nhờ may mắn. Đây cũng là lí do không ai ghi được sai số của một phép đo bên cạnh kết quả. Nếu biết nó, ta đã trừ nó đi, và sẽ chẳng còn sai số nào.

Vậy cái cân có làm nhầm không? Không. Nó được chế tạo để làm tròn, và nó đã làm tròn. Phép đo nào cũng có sai số, kể cả phép đo cẩn thận nhất. Từ ấy nghe như lời trách, nhưng không có ý trách ai cả.

## Một con số không thuộc về đây {#sec:val-one-mistake}

@fig:val-mistake-in-the-table có đủ 96 kết quả của lớp. 95 kết quả tụ lại thành một đám từ 0,0655 đến 0,0864 mm, và một kết quả nằm xa tít bên trái.

::: figure fig:val-mistake-in-the-table {fig=f3-01-mistake-in-the-table width=1}
96 kết quả của lớp, mỗi kết quả là một chấm. Các chấm chồng lên nhau khi chúng rơi vào cùng một đoạn 0,0005 mm. Dữ liệu: [@youden1984, Table 2].
:::

Đó là kết quả thứ tư của học sinh U. Ba kết quả đầu của em là 0,0759; 0,0766 và 0,0772 mm, rồi đến 0,0466 mm. Tờ giấy đâu có mỏng đi. Youden viết rằng đây có vẻ là một lỗi làm nhầm, và ông không tính con số ấy vào trung bình [@youden1984, Table 2]. Ông cho rằng em đã đọc nhầm thang đo [@youden1984, page 30]. Ghi nhầm số trang cũng gây ra chuyện như thế, hoặc viết số 4 thay cho số 7, vì 0,0766 thì rất hợp. Ngày nay không ai hỏi học sinh U được nữa.

Lỗi làm nhầm không phải là một phần của độ không đảm bảo đo. Một khoảng bao được mọi lần trượt bút có thể có sẽ rộng đến mức chẳng nói lên điều gì. Bản hướng dẫn quốc tế về độ không đảm bảo đo cũng nói như vậy: độ không đảm bảo không dùng để tính đến các lỗi làm nhầm [@jcgm2008, 3.4.7]. Chống lỗi làm nhầm thì có những cách khác. Hãy ghi lại điều bạn đọc được chứ không chỉ điều bạn tính ra. Đọc mỗi số hai lần. Xem lại các con số khi vật đo còn nằm trên bàn, vì lúc ấy bạn vẫn đo lại được.

Cũng hãy cẩn thận với chiều ngược lại. Một con số không phải là lỗi chỉ vì bạn không thích nó. Con số 0,0466 nằm rất xa mọi số khác, mà ta vẫn chỉ nói được "có vẻ là". Chương 10 sẽ trở lại với câu hỏi khi nào thì được phép bỏ một kết quả.

## Ô thứ năm {#sec:val-the-fifth-box}

Trong @fig:val-parts-of-a-result, ô cuối còn trống. Với B. G. thì ta viết gì vào đó?

Cây thước của em nhiều nhất chỉ chính xác được đến 0,0002 mm, và ta đã thấy con số này quá nhỏ để giải thích bốn kết quả. Vậy độ không đảm bảo phải lấy từ chính các kết quả. Trung bình của chúng là 0,0770 mm. Chương 3 chỉ cách tìm độ không đảm bảo đo chuẩn của một trung bình từ các số đọc, và ở đây nó cho 0,0006 mm. Vậy toàn bộ kết quả là thế này: bề dày của một tờ giấy trong cuốn sách ấy, ép bằng tay, là
$$ \qty{0.0770}{mm} \pm \qty{0.0006}{mm}. $$

Kết quả cần bao nhiêu chữ số? @fig:val-result-as-a-band vẽ nó thành một dải dưới ba độ phóng đại của kính lúp. Độ không đảm bảo nằm ở chữ số thập phân thứ tư, nên viết thêm chữ số thứ năm thì chỉ tốn mực. Còn nếu bạn dừng sau chữ số thập phân thứ hai và viết 0,08 mm, bạn vứt đi một điều mà B. G. biết. Hai quy tắc là đủ:

- viết độ không đảm bảo với một chữ số, hoặc với hai chữ số khi chữ số đầu là 1 hay 2;
- viết giá trị đến cùng hàng thập phân với độ không đảm bảo.

::: figure fig:val-result-as-a-band {fig=f3-01-result-as-a-band width=1 interactive=result-as-a-band}
Một kết quả dưới ba chiếc kính lúp. Nhìn từ xa, nó là một điểm. Dưới chiếc kính mạnh nhất, không còn điểm nào nữa, và kết quả là một dải.
:::

Trong các bảng có một cách viết gọn. Chữ số trong ngoặc là độ không đảm bảo, và nó thuộc về chữ số cuối của giá trị: 0,0770(6) mm.

Bây giờ ta trả lời được câu hỏi ở đầu chương. Trong con số 0,0775 mm, bạn tin được bao nhiêu? Chữ số 7 thứ nhất thì chắc. Chữ số 7 thứ hai có lẽ đúng hoặc lệch một đơn vị, còn chữ số 5 hầu như chẳng nói gì. Như vậy là gần với câu trả lời thứ hai.

## Một khoảng dùng để làm gì {#sec:val-what-a-range-is-good-for}

Với một khoảng, bạn làm được một việc mà với một con số thì không. Bạn nói được hai kết quả có hợp nhau hay không.

Giả sử nhà máy nói rằng giấy dày 0,0762 mm. Trung bình của B. G. cao hơn 0,0008 mm. Như thế là hơn một độ không đảm bảo 0,0006 mm một chút, mà một khoảng cách điển hình thì không phải là lí do để cãi nhau. Nếu em chỉ viết 0,0770, bạn sẽ thấy hai con số khác nhau và không nói được điều đó có nghĩa gì không. (Nhà máy là do chúng tôi đặt ra.) Còn nếu nhà máy nói 0,0700 mm thì khoảng cách gần bằng mười hai lần độ không đảm bảo, và phải có người đi tìm lí do. Có thể là một lỗi làm nhầm, có thể số không bị sai, hoặc em đã ép quá nhẹ.

@fig:val-three-views-of-a-weighing gom cả chương này lại. Bạn thấy một số hiện. Đằng sau nó là vô số thứ đẩy đĩa cân xuống và đẩy lên. Và trên giấy, nó trở thành một khoảng.

::: figure fig:val-three-views-of-a-weighing {fig=f3-01-three-views-of-a-weighing width=1}
Ba cách nhìn một lần cân. (a) Số hiện của cân. (b) Điều mà cân cảm thấy: trọng lượng của các hạt vật được cân và những cú đẩy của không khí. Các hạt được vẽ to hơn thật rất nhiều. (c) Điều ta được phép viết: một khoảng chứ không phải một điểm.
:::

::: check chk:a-result-is-a-range
1. Trên một cái chai ghi 500 mL. Bạn đong bằng ống đong được 497 mL. −3 mL có phải là sai số của phép đo của bạn không?
2. Làm tròn các kết quả sau: 12,3478 g với độ không đảm bảo 0,0312 g, và 250,61 mL với độ không đảm bảo 1,4 mL.
3. 7,521(34) g nghĩa là gì?
4. Một học sinh đọc được 36,2 mL mà ghi vào vở 32,6 mL. Đó là sai số, độ không đảm bảo hay lỗi làm nhầm? Cách nào giúp tránh nó?
:::
