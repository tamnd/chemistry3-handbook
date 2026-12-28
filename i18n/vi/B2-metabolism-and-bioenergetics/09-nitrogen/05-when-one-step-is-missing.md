---
title: Khi thiếu một bước
source: content/B2-metabolism-and-bioenergetics/09-nitrogen/05-when-one-step-is-missing.md
source_hash: c12f6c26
translator: agent:vi-2026-12
reviewed_by: ""
---

## Mức ở trước bước ấy {#sec:ure-level-rises}

Con đường chuyển hoá là một hàng enzyme. Bây giờ một enzyme trong hàng làm việc chậm, hoặc thiếu từ lúc mới sinh. Chuyện gì xảy ra với các phân tử trong hàng?

Hãy nghĩ đến một con đường có một chỗ hẹp. Xe cộ dồn lại ở *trước* chỗ ấy. Sau nó thì thưa. Trong con đường chuyển hoá, tự đám đông ấy chưa phải là một điều hại. Nó còn làm một việc có ích: trước một enzyme càng có nhiều phân tử thì enzyme ấy càng làm nhanh, cho đến khi mọi chỗ của nó đều có người ngồi (@eq:mmk-law).

::: figure fig:ure-closed-step {fig=b2-09-closed-step width=1}
Bốn mức trong một hàng, tự đặt ra cho trang này. Bên trái, mọi enzyme đều làm việc tốt. Bên phải, enzyme thứ ba chỉ còn một phần năm sức. Dòng chảy qua cả hàng ở hai hình là như nhau.
:::

Hãy tính xem mức ấy lên đến đâu.

::: derivation der:ure-level (Mức ở trước một bước chậm) {lean="none: biến đổi đại số với định luật tốc độ của một enzyme"}
Các phân tử đến một enzyme với dòng chảy $J$. Enzyme làm việc với tốc độ $v = fV_\mathrm{max}[\mathrm{S}]/(K_\mathrm{m} + [\mathrm{S}])$. Ở đây $f$ là phần sức còn lại của nó: 1 cho một enzyme khoẻ, 0 cho một enzyme không có.

Mức đứng yên khi số đi bằng số đến: $v = J$. Khi đó

$$ fV_\mathrm{max}[\mathrm{S}] = J\,(K_\mathrm{m} + [\mathrm{S}]) . $$

Đưa $[\mathrm{S}]$ về một bên:

$$ [\mathrm{S}] = \frac{J\,K_\mathrm{m}}{f\,V_\mathrm{max} - J} . $$ {#eq:ure-level}

Công thức này chỉ có nghĩa khi $fV_\mathrm{max} > J$. Với $f$ nhỏ hơn, không có mức nào để dòng chảy đi qua được. Mức cứ lên, giờ này sang giờ khác, cho đến khi một thứ khác phải nhường.
:::

Hãy thay số vào. Cho dòng chảy bằng một phần mười $V_\mathrm{max}$.

| Phần sức còn lại, $f$ | 1 | 0,5 | 0,2 | 0,12 | 0,11 | 0,10 hay ít hơn |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| mức ở trước bước ấy, tính theo $K_\mathrm{m}$ | 0,11 | 0,25 | 1,0 | 5,0 | 10 | không có điểm dừng |

Hãy đọc bảng từ trái sang phải. Mất một nửa enzyme mà mức chỉ lên gấp đôi. Sẽ không ai nhận thấy. Ở một phần năm thì mức cao gấp chín lần, và dòng chảy vẫn như cũ. Rồi chỉ trong vài phần trăm, nó vọt đi mất.

Đó là một lí do vì sao nhiều lỗi di truyền không lộ ra ở cha mẹ. Phần lớn các gene chúng ta đều có hai bản sao. Một người cha hay người mẹ có một bản tốt thì có khoảng một nửa enzyme, và một nửa là đủ. Một đứa con có hai bản lỗi thì có thể hầu như không có chút nào.

Còn ở *sau* bước ấy? Chừng nào dòng chảy còn đi qua được, các mức ở đó vẫn như cũ. Khi bước ấy đóng lại, không có gì đến nữa, và chúng tụt xuống.

::: figure fig:ure-check-which-rises {fig=b2-09-check-which-rises width=1}
Cho câu hỏi bên dưới. Mức của ba phân tử trong chu trình urea, tự đặt ra. Đường nét đứt là mức khoẻ mạnh.
:::

::: check chk:ure-rises
@fig:ure-check-which-rises cho thấy các mức của một chu trình thiếu một enzyme.

1. Phân tử nào ở mức cao, và những phân tử nào ở mức thấp?
2. Bước nào bị thiếu: citrulline thành argininosuccinate, argininosuccinate thành arginine, hay arginine thành ornithine?
3. Trong một cái vòng, phân tử đứng sau bước ấy, đi thêm vài bước, cũng là phân tử đứng trước nó. Vì sao ammonia cũng tăng?
4. Hình có khác đi không nếu enzyme còn một nửa sức?
:::

## Không phải một mức, mà cả một hàng {#sec:ure-row}

Với chu trình urea, quy tắc này là một dụng cụ. Nếu thiếu bước đi từ citrulline thì citrulline trong máu cao [@wikipediacitrullinemia2026]. Nếu thiếu bước kế tiếp thì chất cao là argininosuccinate. Trước mỗi cánh cửa đóng là một đám đông riêng. Và đằng sau tất cả là ammonium, vì cánh cửa nào cũng nằm trên lối ra của nó.

Quy tắc ấy cũng đúng cho các con đường khác của amino acid. Phenylalanine thành tyrosine nhờ một enzyme. Nếu thiếu enzyme này thì phenylalanine tăng [@wikipediaphenylketonuria2026]. Đó là lỗi đầu tiên mà nhiều trẻ sơ sinh được xét nghiệm để tìm, vào những năm 1960 [@wikipedianewbornscreening2026].

## Một giọt máu trên giấy {#sec:ure-drop}

Một đứa trẻ sơ sinh có lỗi như thế lúc đầu thường trông khoẻ mạnh, và xét nghiệm có thể tìm ra lỗi trước khi bệnh lộ ra [@medlineplusnewborn2026]. Bạn hiểu được vì sao còn thời gian: mức ở trước bước bị đóng phải mất một lúc mới lên cao.

Vì vậy ở nhiều nước, y tá lấy vài giọt máu ở gót chân của mỗi trẻ sơ sinh, thấm lên một tấm thẻ bằng giấy lọc. Tấm thẻ khô đi rồi được gửi đến một phòng xét nghiệm. Ở đó một thiết bị cân các phân tử, và một giọt cho biết mức của nhiều amino acid cùng một lúc [@wikipedianewbornscreening2026].

::: figure fig:ure-drop-of-blood-on-paper {fig=b2-09-drop-of-blood-on-paper width=1}
Một tấm thẻ để ngắm. Vài giọt đã khô cho biết mức của nhiều phân tử nhỏ, và mỗi mức chỉ đến một bước. Các con số và tên trên một tấm thẻ như vậy thuộc về một đứa trẻ và phải giữ kín.
:::

Xét nghiệm có một giới hạn mà bây giờ bạn giải thích được. Nó tìm ra lỗi của các bước sau, vì ở đó có một amino acid dồn lại và dễ thấy. Nếu thiếu một trong hai bước đầu, trước bước ấy không có amino acid nào đặc biệt, chỉ có ammonium và glutamine. Trên tấm thẻ, người ta không tìm ra những lỗi này một cách chắc chắn [@wikipedianewbornscreening2026].

> **Trang này là hoá học chứ không phải y học.** Xét nghiệm cho trẻ sơ sinh là việc của các bác sĩ và y tá làm nó. Nó không phải là chẩn đoán: nó cho biết những đứa trẻ nào cần xét nghiệm thêm [@medlineplusnewborn2026]. Các lỗi của chu trình urea hiếm gặp, khoảng một trong 30 000 trẻ sơ sinh, và bác sĩ tìm ra rồi điều trị chúng [@medlineplusureacycle2026]. Nếu bạn lo cho một đứa trẻ, hãy hỏi bác sĩ ngay. Không người đọc nào đổi thức ăn hay thuốc men vì trang này.

::: figure fig:ure-map-nitrogen {fig=b2-09-map-nitrogen width=1}
Tấm bản đồ của tập này với các con phố của chương này. Nitơ đi một lối đến urea, còn phần carbon của các amino acid đi đến pyruvate và đến nhóm acetyl. Một số phần đi thẳng vào chu trình citric acid, và tấm bản đồ bỏ qua các lối ấy.
:::
