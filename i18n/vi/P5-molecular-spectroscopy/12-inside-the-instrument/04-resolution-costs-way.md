---
title: Độ phân giải tốn quãng đường
source: content/P5-molecular-spectroscopy/12-inside-the-instrument/04-resolution-costs-way.md
source_hash: 6dcc9173
translator: agent:vi-2026-12
reviewed_by: ""
---

## Bao lâu thì chúng lệch nhịp? {#sec:ftr-out-of-step}

Hai người cùng xuất phát trên một đường chạy vòng tròn. Một người nhanh hơn một chút. Sau vòng đầu tiên, bạn khó mà thấy khác biệt. Muốn biết *ai* nhanh hơn, và nhanh hơn bao nhiêu, bạn phải để họ chạy thật lâu. Vận tốc của họ càng sát nhau, bạn càng phải đợi lâu.

Hai màu cũng vậy. Cặp sinh đôi của hydrogen chloride ở 2925,91 và 2923,74 cm⁻¹ hơn kém nhau 2,17 sóng trong mỗi xentimét. Sau một phần mười milimét, chúng hầu như vẫn cùng nhịp. Phải đến $1/2{,}17$ = 0,46 cm thì một trong hai mới đi trước được trọn một sóng (@fig:ftr-gain).

::: figure fig:ftr-gain {fig=p5-12-two-lines-go-out-of-step width=1}
Tín hiệu của một cặp sinh đôi của hydrogen chloride gộp lại, theo hiệu đường đi. Các sóng nhanh của 2925 cm⁻¹ quá mịn so với thang này, nên bạn chỉ thấy cái dải mà chúng lấp đầy. Nó hẹp lại ở chỗ hai vạch lệch nhịp. Tính ra từ vị trí đo được [@plyler1960, Table 9].
:::

Bây giờ giả sử gương dừng lại sau 0,1 cm. Khi ấy trong tín hiệu có gì? Một sóng yếu đi tí xíu. Phép cộng không thể biết đã có hai màu tham gia. Nó sẽ cho thấy *một* vạch. Ở đây không ai làm sai. Thông tin ấy chưa bao giờ được ghi lại, vì gương chưa đi đủ xa để cặp sinh đôi cho thấy chúng là hai.

::: law law:ftr-way-and-lines (Quãng đường và các vạch) {evidence=lab:ftr-from-the-raw-signal lean="none: một quy tắc ước lượng, với một thừa số gần bằng 1, tuỳ vào cách tín hiệu kết thúc"}
Muốn tách hai vạch cách nhau $\Delta\tilde\nu$, hiệu đường đi phải đạt đến khoảng
$$ \delta_\text{max} \approx \frac{1}{\Delta\tilde\nu}. $$ {#eq:ftr-way}
Bản thân tấm gương đi một nửa chừng ấy. Khoảng cách nhỏ nhất mà một cái máy tách được với các cài đặt của nó là **độ phân giải phổ** của nó.
:::

Vậy đây là câu trả lời cho câu hỏi ở đầu chương: các răng *cách nhau một nửa* cần một tấm gương đi *xa gấp đôi*. Vận tốc không dính dáng gì đến chuyện này. Một tấm gương chậm cho chính tín hiệu ấy, chỉ là muộn hơn.

Hãy cẩn thận với cách nói. Độ phân giải *cao* ứng với một con số cm⁻¹ *nhỏ*. "Độ phân giải là 0,5" nghĩa là tách được các vạch cách nhau nửa cm⁻¹, và thế thì tốt hơn 4. Hãy nói nó kèm đơn vị, và không ai bị lẫn.

::: example ex:ftr-co-and-its-teeth (Hai chiếc lược)
Trong dải của carbon monoxide, các răng cách nhau 3,8 cm⁻¹, và trong dải của carbon dioxide ở 2349 cm⁻¹ chỉ 1,56 cm⁻¹. (Carbon monoxide không mùi, không màu, và nó giết người. Nhà nào có đốt một thứ gì thì cần có máy báo khí này [@epaco2026]. Ở đây cả hai chất khí chỉ là những con số.) Gương phải đi xa bao nhiêu cho mỗi chiếc lược?

**Lời giải.** Với carbon monoxide
$$ \delta_\text{max} \approx \frac{1}{\qty{3.8}{}\ \mathrm{cm^{-1}}} = \qty{0.26}{}\ \mathrm{cm} = \qty{2.6}{}\ \mathrm{mm}, $$
và với carbon dioxide $1/1{,}56$ cm = 6,4 mm. Gương đi 1,3 mm và 3,2 mm.

*Đó là mức ít nhất.* Đi đúng chừng ấy, bạn chỉ vừa thấy được rằng có răng. Muốn thấy răng cao bao nhiêu và kẽ giữa chúng sâu bao nhiêu, hãy đi xa gấp hai đến bốn lần.
:::

## Hydrogen chloride nhoè đi {#sec:ftr-melts}

Chúng tôi đã tính xem dải phổ ra sao khi gương dừng lại quá sớm. Chất khí lúc nào cũng vẫn thế. Các vạch của nó rộng 0,15 cm⁻¹, và một trong những vạch cao nhất có độ cao thật là 0,81 (@fig:ftr-way-lines).

::: figure fig:ftr-way-lines {fig=p5-12-way-makes-the-lines width=1 interactive=way-makes-the-lines}
Một chiếc răng của hydrogen chloride và vạch sinh đôi của nó, với bốn quãng đường của gương: từ cùng một tín hiệu thô, chỉ khác là dùng đến những điểm khác nhau. Trên trang web, bạn tự chọn quãng đường. Tính ra.
:::

::: example ex:ftr-shorten-it (Vẫn tín hiệu ấy, cắt ngắn hơn)
Tín hiệu thô kéo đến $\delta$ = 4,15 cm. Bạn dùng tất cả, rồi một nửa, một phần tư và một phần tám. Vạch ở 2925,91 và vạch sinh đôi của nó ở 2923,74 thay đổi ra sao?

**Lời giải.** Chương trình của chương này, với một kết thúc êm, cho biết:

| Quãng đường đã dùng, cm | Một chia cho quãng đường, cm⁻¹ | Độ cao của vạch | Độ cao của vạch sinh đôi | Diện tích của cả hai, cm⁻¹ |
| ---: | ---: | ---: | ---: | ---: |
| 4,15 | 0,24 | 0,42 | 0,15 | 0,225 |
| 2,07 | 0,48 | 0,24 | 0,091 | 0,210 |
| 1,04 | 0,96 | 0,13 | 0,051 | 0,198 |
| 0,52 | 1,93 | 0,066 | không có đỉnh riêng | 0,192 |

*Nửa quãng đường, khoảng nửa độ cao.* Vạch không yếu đi. Nó rộng ra, và ánh sáng mà nó lấy đi trải ra trên nhiều màu hơn. Hãy so cột cuối cùng: trong khi độ cao tụt xuống còn một phần sáu, diện tích chỉ mất 15 phần trăm. Bạn đã biết điều này từ Chương 10, nơi một cửa sổ cùn cũng làm như vậy.

Ở hàng cuối cùng, vạch sinh đôi đã biến mất. Nó đã nhoè vào chân của láng giềng. Theo quy tắc, 0,52 cm phải đủ cho một cặp sinh đôi cách nhau 2,17. Nhưng nó *vừa vặn* không đủ, vì một trong hai cao gấp ba lần vạch kia, và vì kết thúc êm (@sec:ftr-windows). Chữ "khoảng" trong quy tắc có nghĩa là như thế.
:::

Ngay cả 4,15 cm cũng không cho thấy độ cao thật là 0,81. Muốn thế, cái máy phải sắc hơn bề rộng của vạch rất nhiều, và gương phải đi chừng mười xentimét. Có đáng không? Điều đó tuỳ vào câu hỏi của bạn. Để nói "đây là hydrogen chloride", 0,52 cm là quá đủ. Để thấy chlorine có hai loại nguyên tử, bạn cần 1 cm. Để đo áp suất từ bề rộng, bạn cần tất cả những gì cái máy có.

::: figure fig:ftr-job {fig=p5-12-length-for-the-job width=1}
Bốn công việc, độ phân giải mà mỗi việc cần, và cái giá của nó tính bằng quãng đường và số lần đọc, với mỗi sóng đỏ một lần đọc. Với các răng và cặp sinh đôi, đây là quãng đường thoải mái, khoảng bốn lần quãng ít nhất, để các thung lũng giữa các vạch sâu xuống. Tính ra.
:::

Chuyện này cũng có giới hạn. Khi cái máy đã sắc hơn chính vạch phổ, một quãng đường dài hơn không cho thấy gì mới. Một dải trong chất lỏng rộng mười cm⁻¹ vì các phân tử làm nó như thế (Chương 10). Không tấm gương nào trên đời tìm được răng trong đó.

## Cắt phăng, hay để nó tắt dần {#sec:ftr-windows}

Còn một lựa chọn nữa. Gương dừng ở đâu đó, và tín hiệu kết thúc ở đấy, dù các sóng của những vạch mảnh đáng lẽ còn đi tiếp. Phép cộng làm gì với cái kết thúc đột ngột này?

Nó tin. Người ta bảo nó dựng một tín hiệu đứt ngang, và nó dựng đúng như thế, với những *cái tai* ở hai bên mỗi vạch: các gợn sóng nhỏ lên lên xuống xuống, có chỗ còn xuống dưới 0 (@fig:ftr-windows). Ánh sáng dưới 0! Chưa đầu dò nào từng thấy thứ ấy. Những cái tai đến từ vết cắt, không từ đâu khác.

::: figure fig:ftr-windows {fig=p5-12-windows width=1}
Một vạch mảnh và hai cách kết thúc tín hiệu của nó. Bên trái, tín hiệu dừng lại ngay lập tức. Vạch hẹp và có tai. Bên phải, tín hiệu tắt dần êm ả. Những cái tai biến mất, và vạch rộng hơn. Tính ra cho quãng đường 2 cm.
:::

Cách chữa là vặn nhỏ tín hiệu từ từ trước khi nó kết thúc, như một bài hát trên đài. F5 Chương 7 cho biết làm thế nào. Nó có cái giá của nó: các số đo cuối cùng được tính nhẹ hơn, nên quãng đường trên thực tế ngắn đi, và vạch rộng ra, với kết thúc êm thường dùng là 1,7 lần. Bạn trả bằng bề rộng để có những cái chân yên. Không có cách nào được cả hai.

Nên chọn cách nào? Nếu bạn tìm một vạch *nhỏ* bên cạnh một vạch lớn, hãy dùng kết thúc êm, vì một cái tai của vạch lớn có thể trông giống vạch nhỏ của bạn. Nếu hai vạch cao gần bằng nhau không chịu tách ra, bạn có thể thử kết thúc cụt, và bạn nói điều đó trong chú thích.

::: remark rem:ftr-zeros (Nhiều điểm hơn không phải là nhiều thông tin hơn)
Nhiều chương trình nối thêm các số 0 vào cuối tín hiệu. Khi ấy phổ có nhiều điểm hơn, và trông trơn hơn. Nhưng gương không đi xa thêm chút nào. Các số 0 thêm điểm vào *giữa* những điểm cũ, trên cùng một đường cong. Chúng không tách được gì.
:::

::: check chk:ftr-choose-the-way
@fig:ftr-check-way có bốn câu hỏi mà một người muốn trả lời bằng một phổ.

1. Với mỗi câu hỏi, hãy chọn quãng ngắn nhất đủ dùng trong năm quãng đường.
2. Với câu hỏi nào thì một quãng đường dài hơn hoàn toàn vô ích? Vì sao?
3. Một cái máy đi được đến $\delta$ = 2 cm. Với câu hỏi nào trong bốn câu thì nó là cái máy không hợp?
:::

::: figure fig:ftr-check-way {fig=p5-12-check-choose-the-way width=1}
Bốn câu hỏi và năm quãng đường. Hãy đánh một dấu nhân vào mỗi hàng.
:::
