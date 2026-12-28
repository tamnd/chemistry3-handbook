---
title: Bao nhiêu jun trong một kilôgam
source: content/P10-nuclear-and-radiochemistry/06-what-a-dose-means/01-joules-in-a-kilogram.md
source_hash: f7c05539
translator: agent:vi-2026-12
reviewed_by: ""
---

Một tia đi xuyên qua bạn và ló ra y như lúc đi vào thì chẳng làm gì cả. Chỉ những gì nó để lại mới có thể đáng kể. Vì thế câu hỏi đầu tiên về một liều là một câu hỏi về năng lượng: bao nhiêu năng lượng ở lại?

## Cùng năng lượng, hai cơ thể {#sec:dse-energy-over-mass}

Trong @fig:dse-energy-over-mass, cùng 0,04 J từ các tia ở lại trong hai cơ thể. Ở cơ thể nhỏ có 20 kg chia nhau, ở cơ thể lớn có 80 kg. Mỗi kilôgam của cơ thể nhỏ nhận gấp bốn lần.

::: figure fig:dse-energy-over-mass {fig=p10-06-energy-over-mass width=1}
Cùng năng lượng trong một cơ thể nhỏ và một cơ thể lớn. Liều hỏi xem mỗi kilôgam nhận được bao nhiêu. Hình vẽ minh hoạ.
:::

::: definition def:dse-absorbed-dose (Liều hấp thụ) {concept=absorbed-dose lean="none: một định nghĩa, không có gì cần chứng minh"}
**Liều hấp thụ** $D$ là năng lượng mà các tia để lại trong một mẩu vật chất, chia cho khối lượng của mẩu ấy:
$$ D = \frac{\text{năng lượng ở lại}}{m} \qquad \qty{1}{Gy} = \qty{1}{J/kg} $$ {#eq:dse-gray}
Đơn vị của nó là gray.
:::

Gray không hỏi đó là vật chất nào. Nước, chì và một con người đều có thể có liều 1 Gy. Nó cũng không hỏi mất bao lâu. Vì thế một liều không có thời gian chỉ là nửa câu.

::: example ex:dse-warming (Một gray ấm đến đâu?)
*Câu hỏi.* Một kilôgam nước nhận 1 J từ các tia, tức là nhận 1 Gy. Nhiệt dung của lượng nước này là 4184 J cho mỗi độ. *Nó ấm lên bao nhiêu?*

*Cách làm.* $\qty{1}{J}/(\qty{4184}{J/K}) = \qty{0.00024}{K}$.

*Kiểm tra.* Đó là một phần tư của một phần nghìn độ. Không nhiệt kế đo sốt nào thấy được. Hãy so với một ngụm trà: 20 g trà ở 50 °C nguội xuống 37 °C trong một người nặng 70 kg. Nếu cơ thể ấm lên như nước, nó sẽ ấm thêm $20 \times 13/70\,000 = 0{,}0037$ độ. Một ngụm trà làm bạn ấm lên bằng 16 gray. Điều đó không làm cho 16 gray thành nhỏ. Nó lớn hơn bậc cao nhất của cái thang ở @sec:dse-rungs hơn một trăm lần. Hơi ấm là thước đo sai cho các tia.
:::

::: figure fig:dse-warming {fig=p10-06-warming-that-nobody-feels width=1}
Một cơ thể bằng nước ấm lên bao nhiêu, do một gray và do một ngụm trà cho một người nặng 70 kg. Số tính toán.
:::

Một gray là một đơn vị lớn. Gần như mọi liều trong chương này là phần nghìn của nó (miligray, mGy) hoặc phần triệu (micrôgray, µGy). Thế mà không ai lo về trà, còn về các tia thì ai cũng có quy định. Vậy hơi ấm không thể là điều cốt yếu.

## Vài chỗ đứt ở nơi không nên đứt {#sec:dse-few-breaks}

Nhiệt đẩy *mỗi* phân tử một cái thật nhẹ. Chia 1 Gy cho tất cả các phân tử nước thì mỗi phân tử được khoảng $2\times10^{-7}$ eV. Muốn làm đứt một liên kết thì cần vài electronvôn, nhiều hơn mười triệu lần. Nhiệt cỡ này không làm đứt gì cả.

Một tia thì không chia đều. Electron trung bình của kali-40 mang 0,56 MeV [@iaealivechart2026], và nó trao năng lượng ấy ra trong nhiều cú va riêng lẻ dọc theo một đường ngắn. Cú va trúng vào đâu thì ở đó một electron bị bứt ra hoặc một liên kết bị đứt (@fig:dse-few-breaks). Gần như mọi phân tử không hề hay biết. Vài phân tử thì vỡ.

::: figure fig:dse-few-breaks {fig=p10-06-few-breaks-in-the-wrong-place width=1}
Cùng một năng lượng ở hai dạng. Bên trái: mỗi phân tử rung mạnh thêm một chút. Bên phải: một đường đi với vài chỗ vỡ, và một chỗ nằm trên phân tử dài. Hình vẽ minh hoạ, không theo tỉ lệ.
:::

Một tế bào có rất nhiều nước, và chỉ có hai bản của phần lớn các bản vẽ của nó. Nếu một phân tử nước vỡ thì còn những phân tử khác. Một chỗ đứt trên DNA là chuyện khác, vì bản vẽ bị hỏng. Tế bào giỏi sửa những chỗ ấy. Nhưng khi sửa sai, tế bào có thể chết, hoặc nhiều năm sau có thể thành ung thư [@epafacts2026].

Vậy cái hại do các tia không phải là bỏng do nhiệt. Đó là thông tin bị hỏng, và nó có hai dạng. Khi một liều lớn đến trong thời gian ngắn, nhiều tế bào chết đến mức các cơ quan ngừng làm việc. Các bác sĩ biết nhiều về chuyện này, và cuốn sách này để phần ấy cho họ. Khi liều nhỏ thì gần như luôn luôn không có gì xảy ra sau đó, và thỉnh thoảng có một ca ung thư. Dạng thứ hai này là chuyện của *xác suất*, và phần còn lại của chương nói về nó.

::: remark (Năng lượng định cỡ, còn từng gói mới gây hại)
Một liều đếm số jun trong một kilôgam. Đó là một thước đo tốt, vì mỗi jun mang theo một số cú va nhất định. Nó không phải là thước đo của hơi ấm.
:::

## Từ becquerel đến gray {#sec:dse-becquerel-to-gray}

Làm sao có được một liều khi bạn chỉ biết một nguồn phân rã nhanh đến đâu? Hãy đi theo năng lượng.

::: derivation der:dse-from-activity (Một liều từ một độ phóng xạ) {lean="none: một tích của các số kèm đơn vị"}
*Bao nhiêu phân rã?* Một nguồn có độ phóng xạ $\mathcal{A}$ có $\mathcal{A}\,t$ phân rã trong thời gian $t$, chừng nào độ phóng xạ còn giữ nguyên.

*Bao nhiêu năng lượng?* Từ mỗi phân rã có một phần năng lượng ở lại trong cơ thể. Gọi nó là $q$. Nó không bao giờ lớn hơn năng lượng của phân rã, và thường nhỏ hơn nhiều, vì có những tia bay mất. Tất cả là $\mathcal{A}\,t\,q$.

*Cho bao nhiêu vật chất?* Chia cho khối lượng $m$:
$$ D = \frac{\mathcal{A}\,t\,q}{m} $$ {#eq:dse-from-activity}
:::

Hãy nhìn xem có gì đứng giữa becquerel và gray: một thời gian, một năng lượng và một khối lượng. Ai chỉ biết số becquerel thì còn thiếu ba con số.

::: example ex:dse-own-potassium (Kali trong chính cơ thể bạn)
*Câu hỏi.* Trong một người lớn nặng 70 kg, mỗi giây có khoảng 4400 hạt nhân kali-40 phân rã (@sec:dec-you). *Liều trong một năm lớn bao nhiêu?*

*Năng lượng ở lại.* Trong 89,3 phần trăm số phân rã, một electron bay ra, trung bình mang 0,560 MeV. Nó ở lại trong cơ thể. Trong 10,7 phần trăm thì có một tia gamma 1,461 MeV [@iaealivechart2026]. Một phần các tia này rời cơ thể. Chúng tôi phỏng đoán rằng một nửa năng lượng của chúng ở lại:
$$ q = \qty{0.893}{}\times\qty{0.560}{} + \qty{0.107}{}\times\frac{\qty{1.461}{}}{2} = \qty{0.58}{MeV} = \qty{9.3e-14}{J} $$

*Liều.* Một năm có $\qty{3.16e7}{s}$. Vậy
$$ D = \frac{\qty{4400}{s^{-1}}\times\qty{3.16e7}{s}\times\qty{9.3e-14}{J}}{\qty{70}{kg}} = \qty{1.8e-4}{J/kg} = \qty{0.18}{mGy} $$

*Kiểm tra bằng cách khác.* Uỷ ban của Liên Hợp Quốc về bức xạ cho 0,17 mSv trong một năm đối với kali-40 trong cơ thể [@unscear2024annexb]. Với electron và tia gamma, hai đơn vị có cùng một con số, như bạn sắp thấy. Và phỏng đoán một nửa của chúng tôi không ảnh hưởng nhiều: nếu không có hoặc có toàn bộ năng lượng gamma thì kết quả là 0,16 hoặc 0,21.
:::

Đó là một liều mà không ai bỏ được. Kali có trong mọi tế bào sống, và một người không có kali thì không còn sống.

::: figure fig:dse-check-unit {fig=p10-06-check-which-unit width=1}
Năm câu hỏi. Câu nào cần becquerel, câu nào cần gray và câu nào cần sievert?
:::

::: check chk:joules-in-a-kilogram
1. Hãy điền cột cuối của @fig:dse-check-unit. Với sievert thì đoán là đủ, vì nó đến ở mục sau.
2. Một miếng nhựa nặng 50 g nhận 0,1 J từ một chùm tia. Liều của nó là bao nhiêu?
3. Có người nói: "Các tia làm bạn bỏng từ bên trong, như lò vi sóng." Câu này đúng ở chỗ nào về năng lượng, và sai ở chỗ nào về cái hại?
4. Hai mẫu, mỗi mẫu 1000 Bq. Ở một mẫu, các tia là electron và ở lại trong mẫu; ở mẫu kia, phần lớn các tia là tia gamma và bay mất. Mẫu nào tự đưa cho *chính nó* liều lớn hơn?
:::
