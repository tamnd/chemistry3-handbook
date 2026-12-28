---
title: Từ độ chắn đến độ chuyển dịch
source: content/Q2-computational-chemistry/10-spectra-from-a-file/04-a-shift-from-a-shielding.md
source_hash: "a18ee9ee"
translator: agent:vi-2026-12
reviewed_by: ""
---

Ánh sáng hồng ngoại đã gắn lại các nhãn. Một thiết bị thứ hai sẽ phân xử tốt hơn, vì nó cho một vạch cho mỗi loại nguyên tử carbon. Nhưng nếu bạn hỏi một chương trình về *độ chuyển dịch* của một nguyên tử carbon thì nó không biết từ này. Nó đưa cho bạn cái gì thay vào đó?

## Chương trình tính ra cái gì {#sec:irn-sigma}

Một phân tử đứng trong một nam châm mạnh. Các electron của nó bắt đầu chạy vòng quanh, và mỗi vòng là một dòng điện nhỏ. Dòng điện tạo ra một từ trường riêng, và ở chỗ hạt nhân thì từ trường này phần lớn chỉ ngược chiều với từ trường của nam châm (@fig:irn-cloud-turns). Vì vậy hạt nhân cảm thấy ít đi một chút.

::: figure fig:irn-cloud-turns {fig=q2-10-cloud-turns-in-a-field width=1}
Một đám mây lớp đầy trong một nam châm mạnh, hình vẽ. Các electron chạy vòng quanh (xanh), và từ trường riêng của chúng (đỏ) chỉ ngược chiều với từ trường của nam châm ở chỗ hạt nhân.
:::

::: definition def:irn-shielding (Độ chắn từ) {concept=chemical-shielding lean="none: một cái tên"}
**Độ chắn từ** $\sigma$ là phần từ trường của nam châm mà các electron giữ cho không đến được hạt nhân. Nó được cho bằng ppm, tức là phần triệu của từ trường này.
:::

Đây chính là sự chắn ở @def:shi-nuclear-shielding, giờ là một con số từ một chương trình. Chương trình cần đám mây, và cần cả câu trả lời của đám mây trước một từ trường yếu. Với một nguyên tử tròn có các lớp đầy, các electron chỉ chắn. Trong một phân tử còn có phần thứ hai, và nó làm điều ngược lại: ở chỗ một orbital trống nằm ngay trên một orbital đầy, từ trường trộn được hai orbital ấy, và hạt nhân cảm thấy *nhiều hơn*. Carbon trong một liên kết C=O có một cặp orbital như thế. $\sigma$ của nó thậm chí có thể nhỏ hơn không.

Nhưng một thiết bị thì cho bạn các độ chuyển dịch, từ 0 đến khoảng 220 ppm với carbon. Hai thang chạy ngược chiều nhau và có số không ở hai chỗ khác nhau. Độ chắn lớn là độ chuyển dịch nhỏ.

::: remark rem:irn-shifts-to-come (Những con số còn chưa đến)
Chưa lần chạy nào của chúng tôi cho các độ chắn kết thúc: mười phân tử hoặc hình dạng với một phương pháp, và hai trong số đó với một phương pháp thứ hai và một bộ hàm lớn hơn. Khi chúng xong, mục này sẽ cho thấy độ chuyển dịch tính được của mười ba nguyên tử carbon cạnh các độ chuyển dịch đo được, theo cả hai cách sẽ kể sau đây. Cho đến lúc đó, trong chương này bạn không tìm thấy độ chắn nào của chúng tôi. Chúng tôi để trống những chỗ ấy và không đặt gì vào. Các độ chuyển dịch đo được có ghi nguồn bên cạnh.
:::

## Cách thứ nhất: trừ đi một chất chuẩn {#sec:irn-reference}

Một thiết bị so mỗi vạch với vạch của tetramethylsilane (@sec:cnm-zero). Máy tính cũng làm được như thế. Nó tính cả tetramethylsilane, bằng cùng một phương pháp.

::: law law:irn-reference (Độ chuyển dịch từ một chất chuẩn) {evidence=xp:irn-thirteen-carbons lean="none: định nghĩa của độ chuyển dịch, đã bỏ đi một con số nhỏ"}
Với cùng phương pháp và cùng bộ hàm cho cả hai phân tử,
$$ \delta \approx \sigma_\mathrm{ref} - \sigma . $$ {#eq:irn-reference}
:::

A2 có dạng chính xác của quy tắc này (@eq:shi-shift-from-shielding). Phần chúng tôi bỏ đi làm độ chuyển dịch thay đổi ít hơn một phần năm nghìn.

Bạn chờ đợi gì ở ethanol? Nguyên tử oxygen kéo các electron ra khỏi hàng xóm của nó. Vì vậy carbon của CH₂ có độ chắn nhỏ hơn, và theo quy tắc thì có độ chuyển dịch lớn hơn. Các vạch đo được đứng ở 18,41 ppm cho CH₃ và ở 58,28 cho CH₂ [@fulmer2010]. Thứ tự ấy đúng, và chẳng cần đến máy tính nào. Một chương trình phải làm được nhiều hơn là thứ tự.

Chất chuẩn có làm gì nhiều hơn việc đặt số không không? Giả sử một phương pháp làm độ chắn của *mọi* nguyên tử carbon nhỏ đi 8 ppm. Khi ấy cả $\sigma_\mathrm{ref}$ lẫn $\sigma$ đều nhỏ đi 8, và độ chuyển dịch vẫn đúng.

Quy tắc đứng sau việc này là một người quen cũ từ Chương 2: sai số nào nằm trong cả hai con số thì biến mất khỏi hiệu. Điều đó đúng chừng nào hai nguyên tử còn giống nhau. *Tetramethylsilane và một nhóm CH₃ thì giống nhau. Tetramethylsilane và một nguyên tử carbon của C=O thì không.*

## Bảy phân tử, mười ba vạch {#sec:irn-thirteen}

::: experiment xp:irn-thirteen-carbons (Mười ba vạch đo được)
Fulmer và các đồng tác giả đo các vạch của nhiều phân tử nhỏ trong cùng một dung môi, chloroform có hydrogen nặng [@fulmer2010]. Bảy phân tử trong số đó có mười ba loại nguyên tử carbon. Các vạch đứng ở những độ chuyển dịch sau, tính bằng ppm:

- ethane 6,89; propane 16,37 và 16,63; ethanol 18,41 và 58,28; methanol 50,41;
- propene 19,50, 115,74 và 133,91;
- acetic acid 20,81 và 175,99; acetone 30,92 và 207,07.
:::

(Ethane, propane và propene là các chất khí dễ bắt lửa, và hơi của tetramethylsilane cũng vậy. Acetic acid nguyên chất làm bỏng da và mắt [@pubchem2026].)

Mười ba vạch này là phép thử cho cách thứ nhất. Với mỗi nguyên tử, chúng tôi sẽ tính $\sigma_\mathrm{ref}-\sigma$ và đặt nó cạnh độ chuyển dịch đo được. Các độ chắn của chính chúng tôi còn chưa đến (@rem:irn-shifts-to-come), nên ở đây chúng tôi không đưa ra được các độ lệch. Nhưng ngay bây giờ bạn đã nói được phải nhìn vào đâu. Các vạch trải ra hơn 200 ppm, nên trên một đồ thị nhìn từ cuối phòng thì một phương pháp kém cũng trông đẹp. Hãy nhìn độ lệch của từng nguyên tử một, và trước hết nhìn các nguyên tử C=O, là những nguyên tử ít giống chất chuẩn nhất.

## Cách thứ hai: một đường thẳng qua các phân tử đã biết {#sec:irn-line}

Ở Mục 2 các độ lệch có quy luật: con số càng lớn thì sai số càng lớn. Một hệ số đã làm xong việc. Giả sử các độ chuyển dịch cũng có một quy luật như thế. Khi ấy ta sửa chúng được theo cùng cách. Ở đây cần hai con số, một độ dốc và một điểm bắt đầu, vì hai thang có số không khác nhau.

::: law law:irn-line (Độ chuyển dịch từ một đường thẳng qua các phân tử đã biết) {evidence=xp:irn-thirteen-carbons lean="none: một phép khớp với các độ chuyển dịch đo được"}
Lấy những phân tử có độ chuyển dịch đo được, tính các độ chắn của chúng, rồi vẽ đường thẳng tốt nhất
<!-- chb:allow U003 shifts and shieldings are in ppm here, so a is in ppm and b is a plain number -->
$$ \delta = a - b\,\sigma . $$ {#eq:irn-line}
Sau đó đọc độ chuyển dịch của nguyên tử chưa biết trên đường thẳng ấy. Đường thẳng chỉ dùng được cho một phương pháp, một bộ hàm và một dung môi.
:::

Một phương pháp hoàn hảo sẽ cho $b = 1$. Nếu một phương pháp làm mọi khoảng cách giữa hai độ chắn lớn quá cùng một phần, thì $b$ nhỏ hơn 1, và đường thẳng lấy sai số này đi. Phần ở lại là độ phân tán quanh đường thẳng, và cách này không có gì để sửa nó.

Đường thẳng không còn cần tetramethylsilane nữa. Với cách thứ nhất, một kết quả tồi cho chất chuẩn sẽ đi vào mọi độ chuyển dịch, còn với cách thứ hai nó chẳng ảnh hưởng gì. Nhưng đường thẳng cũng có cái giá của nó: phải có người đã đo các phân tử đã biết, và chúng phải cùng loại với phân tử của bạn. Một đường thẳng qua các nhóm CH₃ không nói gì về C=O.

## Cùng nguyên tử ấy với các bộ hàm khác {#sec:irn-sets}

Một độ chắn đòi hỏi ở bộ hàm nhiều hơn một năng lượng. Các dòng điện ở gần hạt nhân phải đúng, và cả các dòng điện trong các liên kết. Vì vậy một bộ lớn hơn làm các con số dời đi, và làm chất chuẩn dời đi nữa. Với acetone, chúng tôi có hai lần chạy đang xếp hàng, một với bộ nhỏ và một với bộ lớn hơn (@rem:irn-shifts-to-come).

Nếu hai con số khác nhau thì bạn sẽ in con số nào? Con số của cách mà bạn đã thử trên những phân tử đã biết. *Một bộ lớn không được thử thì tệ hơn một bộ nhỏ đã được thử.*

::: check chk:irn-sigma-delta
Một tệp có độ chắn của năm nguyên tử carbon và của chất chuẩn.

1. Nguyên tử thứ nhất có con số nhỏ nhất trong năm con số. Bạn biết gì về độ chuyển dịch của nó?
2. Một trong các con số nhỏ hơn không. Tệp có bị hỏng không? Đó có thể là loại nguyên tử carbon nào?
3. Có người lấy chất chuẩn từ một tệp khác, tính với một bộ lớn hơn. Chuyện gì xảy ra với cả năm độ chuyển dịch, và cái gì giữ nguyên?
:::
