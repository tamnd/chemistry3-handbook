---
title: Đặt trọng số cho tia và cơ quan
source: content/P10-nuclear-and-radiochemistry/06-what-a-dose-means/02-weighing-rays-and-organs.md
source_hash: 50a2fd1f
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai mẩu mô sống nhận cùng năng lượng trong mỗi kilôgam. Ở mẩu này, năng lượng đến cùng tia X, ở mẩu kia thì cùng các hạt alpha. Nhiều thí nghiệm với tế bào cho biết: mẩu thứ hai bị nặng hơn [@wikipediaequivalentdose2026]. Gray không phân biệt được chúng. Vì thế người ta làm ra một đơn vị thứ hai.

## Sát nhau hay xa nhau {#sec:dse-close-or-far}

Một electron mất năng lượng từng chút một. Các chỗ đứt dọc đường của nó nằm xa nhau. Một hạt alpha mất toàn bộ năng lượng trên một quãng đường ngắn hơn bề dày của lớp ngoài cùng của da. Các chỗ đứt của nó nằm sát nhau, và ở đâu có nhiều chỗ đứt gần nhau thì ở đó việc sửa hay sai hơn.

::: figure fig:dse-same-gray {fig=p10-06-same-gray-other-sievert width=1}
Hai nhân tế bào có số chỗ đứt bằng nhau. Bên trái: ba electron, và các chỗ đứt nằm xa nhau. Bên phải: một hạt alpha, với mọi chỗ đứt trên một đường. Vẽ theo một mẫu tự nghĩ ra.
:::

Vì lí do ấy, mỗi loại tia nhận một *trọng số*, $w_\mathrm{R}$. Trọng số nhân với liều hấp thụ là *liều tương đương* $H$ của một mô:
$$ H = w_\mathrm{R}\,D $$ {#eq:dse-equivalent}
Một trọng số không có đơn vị. Dù vậy, kết quả mang một tên khác, sievert (Sv), để không ai lẫn hai con số với nhau.

::: figure fig:dse-weights-rays {fig=p10-06-weights-for-rays width=1}
Trọng số của một số loại tia, theo quyết định của một uỷ ban quốc tế năm 2007 [@wikipediaequivalentdose2026].
:::

Tia X, tia gamma và electron có trọng số 1, còn hạt alpha có 20. Luật của Mỹ có cùng hai con số này [@cfrrayweights2026]. Với neutron, trọng số phụ thuộc vào năng lượng của chúng.

Hãy để ý các con số này tròn đến mức nào. Chưa ai từng đo được "20". Các thí nghiệm với những tế bào khác nhau và những kiểu hư hại khác nhau cho ra những tỉ số khác nhau, và một uỷ ban gồm các chuyên gia đã chọn một con số đủ tốt để lập kế hoạch. *Trọng số là một quyết định, và quyết định ấy dựa trên thí nghiệm.*

Bên cạnh con số 20 cần có một lời cảnh báo. Hạt alpha không qua được lớp ngoài cùng của da (@sec:dec-inside). Nơi nào nó không đến thì nó không để lại liều, và 20 lần số không vẫn là không.

## Những phần cộng lại thành một {#sec:dse-shares}

Một tấm phim chụp ngực đưa liều cho ngực và gần như không cho bàn chân. Radon (rađon) trong không khí đưa liều cho phổi. Làm sao so sánh một liều như thế với một liều đến khắp cơ thể?

Ý tưởng lại là một trọng số. Hãy tưởng tượng cả cơ thể nhận cùng một liều, và toàn bộ cái hại về sau là một cái bánh. Miếng nào thuộc về phổi, miếng nào thuộc về da? Các miếng ấy là những trọng số $w_\mathrm{T}$ của các cơ quan, và gộp lại chúng bằng một.

::: figure fig:dse-weights-organs {fig=p10-06-weights-for-organs width=1}
Phần của các cơ quan trong bộ số năm 2007. Chúng cộng lại thành 1,00 [@wikipediaeffectivedose2026].
:::

::: definition def:dse-effective-dose (Liều hiệu dụng) {concept=effective-dose lean="none: một định nghĩa, không có gì cần chứng minh"}
**Liều hiệu dụng** $E$ là tổng các liều tương đương của mọi cơ quan, mỗi liều nhân với trọng số của cơ quan ấy:
$$ E = \sum_\mathrm{T} w_\mathrm{T}\,H_\mathrm{T} $$ {#eq:dse-effective}
Đơn vị của nó là sievert. Đó là liều mà *toàn bộ* cơ thể cần nhận để có cùng cái hại về sau, tính trung bình trên nhiều người.
:::

Khi một tờ báo hay một báo cáo nói đến milisievert thì gần như luôn là con số này.

::: example ex:dse-two-organs (Hai cơ quan và cả một cơ thể)
*Câu hỏi.* Một lần chụp X-quang tự nghĩ ra đưa 10 mGy cho phổi và 5 mGy cho dạ dày. Mọi cơ quan khác không nhận gì. *Liều hiệu dụng là bao nhiêu?*

*Trọng số thứ nhất.* Với tia X thì bằng 1. Các liều tương đương là 10 mSv và 5 mSv.

*Trọng số thứ hai.* Phổi và dạ dày đều có 0,12:
$$ E = \qty{0.12}{}\times\qty{10}{mSv} + \qty{0.12}{}\times\qty{5}{mSv} = \qty{1.8}{mSv} $$

*Kiểm tra.* Kết quả nhỏ hơn cả hai liều, và phải như thế: phần còn lại của cơ thể không nhận gì. Nếu mọi cơ quan đều nhận 5 mSv thì các phần sẽ cộng lại thành một, và liều hiệu dụng sẽ là 5 mSv.
:::

## Một con số để lập kế hoạch {#sec:dse-for-planning}

Bây giờ hãy đi cùng hòn đá ở trang đầu qua cả ba câu hỏi.

::: figure fig:dse-one-source {fig=p10-06-one-source-three-numbers interactive=dse-one-source-three-numbers width=1}
Một nguồn, ba câu hỏi. Nó phân rã bao nhiêu lần? Bao nhiêu năng lượng ở lại trong mỗi kilôgam của một người ngồi đó suốt một năm? Năng lượng ấy có trọng số nào? Nguồn này là tự nghĩ ra: mỗi phân rã cho 1 MeV dưới dạng tia gamma, và 5,5 phần trăm số đó ở lại trong 70 kg.
:::

Càng đi từng bước thì càng phải biết nhiều hơn. Becquerel cần một máy đếm. Gray còn cần vị trí, thời gian và khối lượng. Sievert còn cần thêm một bảng trọng số, và bảng ấy được lập cho một người *trung bình*: phụ nữ và đàn ông, trẻ và già gộp làm một. Năm 1977, bảng ghi 0,25 cho các tuyến tạo ra trứng và tinh trùng, và 0,03 cho tuyến giáp [@cfrorganweights2026]. Năm 2007, hai cơ quan ấy có 0,08 và 0,04. Không cơ thể nào thay đổi trong ba mươi năm này. Hiểu biết đã thay đổi, và cách đánh giá cũng thế. Luật của Mỹ vẫn dùng bộ số cũ.

Vậy sievert là một con số để lập kế hoạch. Nó tốt cho câu hỏi "trong hai cách làm, cách nào đưa cho người lao động ít hơn?" Nó không được làm ra cho câu hỏi "chuyện gì sẽ xảy ra với tôi?" Chẳng hạn, trẻ em nhạy hơn mức trung bình [@epafacts2026], và cái bảng không nói điều ấy.

> **Các đơn vị cũ.** Trong sách cũ và ở Mỹ, bạn vẫn còn gặp ba tên khác. Một *curie* là $\qty{3.7e10}{Bq}$, cỡ độ phóng xạ của một gam radium (rađi). Một *rad* là 0,01 Gy, và một *rem* là 0,01 Sv [@epaunits2026]. Vậy 100 milirem là 1 mSv. Cuốn sách này không dùng chúng ở chỗ nào khác.

::: figure fig:dse-check-compare {fig=p10-06-check-gray-to-sievert width=1}
Sáu cặp số. Ở những cặp nào bạn được phép nói số nào lớn hơn?
:::

::: check chk:weighing-rays-and-organs
1. Hãy quyết định cho từng cặp của @fig:dse-check-compare. Ở những chỗ câu trả lời là không, còn thiếu mảnh nào?
2. Một mô nhận 2 mGy từ các hạt alpha. Liều tương đương của nó là bao nhiêu?
3. Trong một trường hợp, phổi nhận 5 mSv, và trong trường hợp khác, da nhận 5 mSv. Trường hợp nào có liều hiệu dụng lớn hơn, và gấp mấy lần?
4. Bạn của bạn hỏi: "Dụng cụ nào chỉ ra liều hiệu dụng của cơ thể tôi?" Bạn trả lời thế nào?
:::
