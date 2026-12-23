---
title: Hai con số cho một phương pháp
source: content/F3-measurement-and-statistics-for-chemists/11-many-laboratories/03-two-numbers-for-a-method.md
source_hash: 1d0d1757
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cửa hàng bán các viên thuốc. Nhãn ghi 140 mg iodine trong 1 kg. Một tạp chí chuyên thử hàng nhờ L115 đo một phần và in: "Chỉ có 123. Quá ít!" Cửa hàng nhờ L118 đo một phần và trả lời: "Có 141." Cả hai đều có báo cáo đóng dấu. Có ai nói dối không?

Bạn cần một cái thước cho khoảng cách giữa hai báo cáo, 18 mg/kg. Một thí nghiệm liên phòng cho bạn cái thước ấy, đúng hơn là hai cái.

::: definition def:man-reproducibility (Độ lặp lại và độ tái lập bằng con số) {lean="none: một định nghĩa, không có gì để chứng minh"}
*Độ lệch chuẩn lặp lại* $s_\mathrm{r}$ là độ phân tán của từng kết quả từ cùng một phòng thí nghiệm: cùng người làm, cùng phương pháp, cùng dụng cụ, và các kết quả chỉ cách nhau một thời gian ngắn.

**Độ tái lập** của một phương pháp là độ chụm của nó khi nơi làm, người làm và dụng cụ đều khác. Con số của nó là $s_\mathrm{R}$, độ phân tán của từng kết quả đến từ các phòng thí nghiệm khác nhau.
:::

Hai chữ cái này dễ lẫn. Chữ r nhỏ là độ phân tán nhỏ, ở bên trong. Chữ R lớn là độ phân tán lớn. Theo @eq:man-both, nó chứa cả phần nhỏ, nên không bao giờ nhỏ hơn phần ấy được.

::: derivation der:man-limit (Hai kết quả được phép cách nhau bao xa?)
Hai kết quả có cùng độ lệch chuẩn $s$, và mỗi kết quả có sai số riêng.

1. Hiệu của chúng có bình phương $s^2 + s^2 = 2s^2$ (@eq:sca-squares-add). Vậy hiệu phân tán $\sqrt{2}\,s$ quanh số 0.
2. Nếu các sai số theo hình chuông thì trong 95 trên 100 trường hợp, một giá trị nằm cách điểm giữa không quá 1,96 độ lệch chuẩn.
3. Vậy trong 95 trên 100 cặp, hai kết quả nằm gần nhau hơn
$$ \qty{1.96}{}\,\sqrt{2}\,s = \qty{2.8}{}\,s. $$ {#eq:man-limit}
4. Với hai kết quả từ một phòng, hãy đặt $s = s_\mathrm{r}$. Với hai phòng, mỗi phòng một kết quả, hãy đặt $s = s_\mathrm{R}$.
:::

::: lean der:man-limit
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra $\sqrt{2}$ của bước 1. Nó cũng đã kiểm tra bước 3 với một hệ số $k$ bất kì ở chỗ của 1,96: phần các cặp nằm gần nhau hơn $k\sqrt{2}\,s$ bằng phần của hình chuông nằm trong $k$ độ lệch chuẩn quanh điểm giữa. Hai điều được đưa vào nguyên như thế: các sai số theo hình chuông, và hai kết quả không phụ thuộc vào nhau. Phần ấy bằng 95 trên 100 khi hệ số là 1,96: đó là một sự kiện về hình chuông mà bạn tìm trong bảng. Nó không nằm trong chứng minh.
:::

Trong @fig:man-where-the-28-comes-from bạn thấy hình chuông của bước 1 rộng ra, và hai giới hạn của bước 3.

::: figure fig:man-where-the-28-comes-from {fig=f3-11-where-the-28-comes-from width=1}
Ở trên là hình chuông của một kết quả. Ở dưới là hình chuông của hiệu hai kết quả. Nó rộng gấp 1,41 lần, nên các giới hạn của nó đứng ở $2{,}8\,s$ chứ không ở $1{,}96\,s$.
:::

::: example ex:man-two-reports (Cửa hàng và tạp chí)
123 và 141 mg/kg có trái nhau không? Mỗi số là một kết quả duy nhất từ một phần bột.

Chúng ta dùng tám phòng thí nghiệm, không có L137. Chúng có $s_\mathrm{r} = 6{,}8$ và $s_\mathrm{R} = 14{,}6$ mg/kg.

*Hai kết quả từ một phòng* có thể cách nhau $2{,}8\times 6{,}8 = 19$ mg/kg.

*Hai kết quả từ hai phòng* có thể cách nhau $2{,}8\times 14{,}6 = 41$ mg/kg.

Hai báo cáo đến từ hai phòng, nên giới hạn thứ hai mới tính. Bạn thấy cả hai giới hạn trong @fig:man-limit-of-two-results. Khoảng cách là 18 mg/kg, chưa đến một nửa giới hạn. Hai báo cáo không trái nhau. Tạp chí chưa chứng tỏ được gì về các viên thuốc, và cửa hàng cũng vậy.

Nếu để L137 trong thí nghiệm, giới hạn sẽ là 79 mg/kg. Khi ấy gần như hai báo cáo nào cũng hợp nhau, mà một giới hạn tha thứ mọi thứ thì chẳng dùng được vào việc gì. Vậy ai dùng một giới hạn như thế phải biết những phòng nào đã góp vào nó.
:::

::: figure fig:man-limit-of-two-results {fig=f3-11-limit-of-two-results width=1}
Hai báo cáo, và hai giới hạn vẽ thành độ dài. Với hai kết quả từ cùng một phòng, khoảng cách này gần sát giới hạn. Với hai phòng thì nó chẳng có gì đặc biệt. Tính từ [@phillips2016, Table 2].
:::

Hình này còn kể nửa kia của câu chuyện. Nếu *một* phòng tìm được 123 rồi 149 trong cùng thứ bột, thì khoảng cách 26 là quá lớn. Khi ấy đã có chuyện, và phòng ấy phải đi tìm. Trong tám phòng, điều này có xảy ra. L123 có 122 và 143 trong ba kết quả của mình, L160 có 138 và 161, và cả hai khoảng cách đều trên 19. Với 24 cặp, bạn chờ đợi một trường hợp như thế. Hai thì chưa có gì đáng trách, nhưng hãy nhớ rằng không phải cả tám phòng đều lặp lại tốt như nhau.

## Độ không đảm bảo trung thực của một báo cáo {#sec:man-one-report}

Phần lớn chúng ta không bao giờ thấy một thí nghiệm liên phòng. Chúng ta thấy một báo cáo, với trung bình của $N$ kết quả và có khi thêm một $s$. Độ không đảm bảo của trung bình này là bao nhiêu? $s/\sqrt{N}$ của Chương 3 chỉ chứa các lần lặp lại. Trong trung bình ấy còn có sai số của phòng, và phòng không biết nó lớn đến đâu. Thí nghiệm liên phòng thì biết. Theo bước 2 của @der:man-two-parts
$$ u = \sqrt{s_\mathrm{L}^2 + \frac{s_\mathrm{r}^2}{N}}. $$ {#eq:man-one-report}

Với L118, ba kết quả của riêng nó cho $1{,}0/\sqrt{3} = 0{,}6$ mg/kg. Với thí nghiệm liên phòng thì được $\sqrt{12{,}9^2 + 6{,}8^2/3} = 13{,}5$ mg/kg, gấp hơn hai mươi lần. Giá trị chứng nhận nằm cách trung bình của nó 10 mg/kg. Đo bằng số 0,6 thì đó là thảm hoạ. Đo bằng số 13,5 thì đó là chuyện thường (@fig:man-honest-bar).

::: figure fig:man-honest-bar {fig=f3-11-honest-bar width=1}
Một trung bình với hai thanh sai số. Mỗi thanh dài một độ không đảm bảo đo chuẩn về mỗi phía, và dải của giá trị chứng nhận cũng vậy. Tính từ [@phillips2016, Table 2 and page 6].
:::

Vậy làm sao biết các con số của một phương pháp khi chính bạn không làm thí nghiệm liên phòng? Những phương pháp viết tốt có sẵn chúng. Đằng sau một phương pháp như vậy đã có một thí nghiệm liên phòng, và ở cuối bạn gặp một dòng kiểu "$s_\mathrm{r} = 0{,}9$ phần trăm, $s_\mathrm{R} = 1{,}6$ phần trăm". Sau hàng nghìn thí nghiệm với thực phẩm và thuốc, còn có một quy tắc ước chừng: độ phân tán trong một phòng thường bằng từ một nửa đến hai phần ba độ phân tán giữa các phòng [@horwitz2006, page 1095]. Trong thí nghiệm của chúng ta, khi không có L137, đó là $6{,}8/14{,}6 = 0{,}47$, ít hơn một nửa một chút.

| Bạn có | Khoảng cách thường gặp đến giá trị thật |
| ------------------------ | ---------------- |
| một kết quả | $s_\mathrm{R}$ |
| trung bình của $N$ kết quả từ một phòng | $\sqrt{s_\mathrm{L}^2 + s_\mathrm{r}^2/N}$, không bao giờ dưới $s_\mathrm{L}$ |
| trung bình của $N$ phòng, mỗi phòng một kết quả | $s_\mathrm{R}/\sqrt{N}$, nếu không có sai số nào chung cho tất cả |

Mấy chữ cuối của bảng là chỗ yếu của nó. Một thí nghiệm liên phòng cho thấy những sai số khác nhau từ nhà này sang nhà khác. Nếu mọi nhà dùng một phương pháp làm mất một phần mười iodine, thì tất cả đều thấp, và không $s$ nào trong phần này biết điều đó. Muốn biết, bạn cần một mẫu mà lượng iodine đã được tìm ra bằng một cách khác.

::: check chk:two-numbers-for-a-method
1. Một phương pháp đo muối trong bánh mì có $s_\mathrm{r} = 0{,}02$ và $s_\mathrm{R} = 0{,}05$ g trong 100 g. Hai phòng báo cáo 1,21 và 1,33. Hai kết quả ấy có trái nhau không?
2. Một phòng tìm được 1,21 rồi 1,29 bằng cùng phương pháp trong cùng một buổi sáng. Phòng ấy nên làm gì?
3. Ở đây cái nào tốt hơn cho độ không đảm bảo: bốn kết quả từ một phòng, hay hai kết quả từ hai phòng? Hãy dùng @eq:man-one-report.
4. Một công ty viết trên trang web: "Độ chụm của chúng tôi là 0,5 phần trăm." Bạn hỏi gì?
:::
