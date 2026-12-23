---
title: Một công thức và các đại lượng đầu vào
source: content/F3-measurement-and-statistics-for-chemists/05-the-budget/01-a-formula-and-its-inputs.md
source_hash: f3330688
translator: agent:vi-2026-12
reviewed_by: ""
---

Sự không chắc chắn lọt vào kết quả ở chỗ nào? Chỉ ở những chỗ có một con số đi vào. Vậy hãy viết ra kết quả đã được tính như thế nào, rồi xét từng con số trong đó. Với nước trong cốc thì việc này có vẻ ngắn:
$$ \rho = \frac{m}{V}. $$

Hai con số đi vào, khối lượng và thể tích. Nhưng không số nào từ trên trời rơi xuống. Khối lượng đến từ số hiện trên cân, và trước đó đã có người bấm nút về không. Thể tích đến từ năm lần bơm, mỗi lần đến một vạch mà ai đó đã in lên nhựa. Mỗi con số này có một lai lịch, và sự không chắc chắn nằm ở đó.

## Cây nguyên nhân {#sec:bud-tree}

Hãy vẽ nó thành một cái cây, như trong @fig:bud-input-tree. Thân cây là kết quả. Các cành là những đại lượng đầu vào của công thức. Các nhánh con là những thứ có thể làm một đại lượng đầu vào bị sai. Đi dọc từng cành, và ở mỗi nhánh con hãy hỏi một câu: chỗ này có thể đã khác đi mà mình không nhận ra không?

::: figure fig:bud-input-tree {fig=f3-05-input-tree width=1 interactive=input-tree}
Mọi thứ có thể làm lệch khối lượng riêng của nước trong cốc. Thân cây là kết quả, các cành là những đại lượng đầu vào. Không ai đo nhiệt độ, nhưng nó vẫn là một cành.
:::

- **Khối lượng.** Điểm không có đúng không? Với 50 g thật, cân hiện bao nhiêu? Sau chữ số cuối còn giấu bao nhiêu? Không khí nâng lên bao nhiêu?
- **Thể tích.** Vạch 10 mL có nằm đúng chỗ không? Lần nào bạn cũng dừng đúng vạch chứ? Có bọt khí nào dưới pit tông không?
- **Nhiệt độ.** Nó hoàn toàn không có mặt trong công thức. Nhưng con số 0,998 trong bảng là của nước ở 20 °C, và @def:val-measurand đòi ta nói rõ đang nói về nước nào. Nước của bạn có thể đã ở 17 °C hoặc 23 °C.

Nhánh cuối rất dễ quên, vì không công thức nào nhắc bạn. Có một cách để tìm ra những đầu vào như thế. Hãy tưởng tượng bạn đưa báo cáo cho một người lạ ở thành phố khác, và người đó làm lại từ đầu. Ở đó điều gì có thể khác đi mà vẫn đúng với mọi điều bạn đã viết?

@fig:bud-three-views-density cho thấy cùng một phép đo từ ba phía. Mỗi phía có những nguyên nhân riêng, và một cái cây tốt có nhánh từ cả ba phía.

::: figure fig:bud-three-views-density {fig=f3-05-three-views-density width=1}
Ba cách nhìn cùng một chỗ nước. Bạn thấy một ống tiêm và một con số trên cân. Các hạt của nước ấm nằm xa nhau hơn một chút so với các hạt của nước lạnh (ở đây vẽ quá lên rất nhiều). Trong các kí hiệu có chỗ cho cân, cho các vạch và cho nhiệt độ.
:::

## Một chỗ cho điều bạn không biết {#sec:bud-corrections}

Có những nhánh đi kèm một con số dùng được. Không khí nâng nước lên, và ta biết nâng bao nhiêu. Vậy hãy nhân với 1,00105.

Còn cái cân? Nó có thể hiện quá nhiều hoặc quá ít, và bạn không biết là bên nào. Bạn không có giá trị nào tốt hơn số nó hiện. Nhưng nếu không đưa nó vào công thức, bạn sẽ quên nó. Vậy hãy đưa nó vào, với hệ số 1. Nghe như đùa, vì nhân với 1 thì chẳng thay đổi gì. Nhưng đây là chuyện nghiêm túc: *giá trị tốt nhất* của hệ số là 1, còn độ không đảm bảo của nó thì khác không.

::: model mod:bud-inputs (Một kết quả và các đại lượng đầu vào) {lean="none: một cách mô tả phép đo, không có gì để chứng minh"}
Hãy giả thiết ba điều:

- Kết quả là một công thức của các đại lượng đầu vào. Mỗi ảnh hưởng có thể làm kết quả thay đổi đều có một chỗ trong đó.
- Mỗi đại lượng đầu vào có một giá trị tốt nhất và một độ không đảm bảo đo chuẩn. Một ảnh hưởng mà bạn không hiệu chính được cũng là một đại lượng đầu vào. Giá trị tốt nhất của nó là 1 nếu nó được nhân vào, và là 0 nếu nó được cộng vào.
- Không đại lượng nào phụ thuộc vào đại lượng khác. Nếu một nguyên nhân làm lệch hai đại lượng, nó có một chỗ riêng.

Khi đó các giá trị tốt nhất cho kết quả, còn các độ không đảm bảo của đầu vào cho độ không đảm bảo của kết quả.
:::

Với nước trong cốc, gọi $D$ là số hiện trên cân và $V$ là thể tích theo vạch, công thức trở thành
<!-- chb:allow U003 the factors k have no unit -->
$$ \rho = \frac{D}{V}\; k_\mathrm{air}\, k_\mathrm{scale}\, k_\mathrm{step}\, k_\mathrm{marks}\, k_\mathrm{hand}\, k_\mathrm{temp}. $$ {#eq:bud-density}

Các chỉ số dưới lần lượt chỉ không khí (air), cân (scale), bước số, tức độ chia nhỏ nhất của số hiện (step), các vạch (marks), tay (hand) và nhiệt độ (temp). Hệ số của không khí là 1,00105, còn năm hệ số kia bằng 1:
$$ \rho = \frac{\qty{50.7}{g}}{\qty{50}{mL}} \times \qty{1.00105}{} = \qty{1.015}{g/mL}. $$

Con số vẫn như trước. Nhưng bây giờ công thức có năm chỗ còn để mở, và mỗi chỗ hỏi: tôi có thể cách 1 bao xa? Phần còn lại của chương trả lời câu hỏi này năm lần, rồi gộp các câu trả lời lại.

Còn độ không đảm bảo của hệ số không khí? Nó cũng có, vì hôm nay không khí có thể loãng hơn hoặc đặc hơn. Ta biết hệ số này đến khoảng 0,002 phần trăm (@sec:tru-doubt-of-correction). Lát nữa bạn sẽ thấy vì sao không ai cần ghi nó ra.

## Trong "sai số do con người" có gì {#sec:bud-human-error}

Nhiều báo cáo ở trường kết thúc bằng câu "Chênh lệch là do sai số của con người." Nghe khiêm tốn. Nhưng hãy thử dùng nó vào việc gì xem. Bạn sẽ làm lại khâu nào? Sai số lớn bao nhiêu, và nó làm kết quả quá lớn hay quá nhỏ?

Hãy mở chiếc hộp ra, như trong @fig:bud-human-error-opened. Bên trong bao giờ cũng là thứ khác.

::: figure fig:bud-human-error-opened {fig=f3-05-human-error-opened width=0.95}
Những gì có thể giấu trong "sai số do con người" khi ai đó hút đầy ống tiêm 10 mL. Mỗi thứ có một cái tên, một độ lớn tính bằng phần trăm của một lần bơm, và có hướng hoặc không.
:::

Ống tiêm của bạn cứ 0,2 mL có một vạch, và bạn đọc cao hơn nửa khoảng chia. Như thế là 0,1 mL, tức 1 phần trăm của một lần bơm. Một bọt khí rộng 5 mm nằm dưới pit tông. Nó chiếm chỗ của 0,065 mL nước, 0,7 phần trăm, và luôn theo cùng một hướng. Một giọt đọng ở đầu ống mà không rơi: 0,05 mL, 0,5 phần trăm. Mỗi thứ đều có tên và có độ lớn, và với mỗi thứ bạn nghĩ ra được một phép thử hoặc một cách làm tốt hơn.

Trong hộp còn một thứ nữa. Bạn đếm nhầm và chỉ bơm bốn lần. Đó là 20 phần trăm của tất cả, và nó không thuộc về bảng thành phần. Nó là một lỗi làm nhầm, theo nghĩa của @def:val-error. Bảng thành phần liệt kê những điều chưa chắc của một công việc đã làm đúng như mô tả. Bản hướng dẫn quốc tế về độ không đảm bảo đo cũng nói như vậy về các lỗi thô: độ không đảm bảo không dùng để tính đến chúng [@jcgm2008, 3.4.7]. Gặp lỗi làm nhầm thì bạn làm lại.

Vậy đây là một quy tắc cho báo cáo của bạn. Đừng viết nguyên nhân mà không có độ lớn, và đừng viết độ lớn mà không có nguyên nhân. "Sai số do con người" chẳng có nguyên nhân, cũng chẳng có độ lớn.

::: check chk:a-formula-and-its-inputs
1. Bạn tìm độ dày của một tờ giấy từ một xấp 100 tờ và một cái thước. Hãy viết công thức và kể tên ba nhánh con.
2. Bạn đo nhiệt độ sôi của nước bằng một nhiệt kế tốt và được 98,3 °C. Báo cáo còn thiếu đại lượng đầu vào nào?
3. Vì sao công thức ở @eq:bud-density có một hệ số cho các vạch của ống tiêm, dù ta thay nó bằng 1?
4. Những thứ nào sau đây thuộc về bảng thành phần: một cái cân có thể hiện dư 1 phần trăm; một con số gõ nhầm; chữ số cuối của số hiện; một mẫu bị lẫn với mẫu khác?
:::
