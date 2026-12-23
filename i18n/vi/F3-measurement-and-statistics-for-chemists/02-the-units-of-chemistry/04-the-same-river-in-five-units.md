---
title: Một con sông trong năm đơn vị
source: content/F3-measurement-and-statistics-for-chemists/02-the-units-of-chemistry/04-the-same-river-in-five-units.md
source_hash: bf115561
translator: agent:vi-2026-12
reviewed_by: ""
---

Một lít nước sông Mississippi chứa một ít nitrate, tính trung bình cho năm bắt đầu từ tháng 10 năm 1964 [@hem1985, Table 3]. Đây là lượng ấy, viết năm lần:

| Cách viết | Con số |
| ----------------------------- | ------------- |
| mg/L nitrate | 2,4 |
| ppm theo khối lượng | 2,4 |
| mg/L nitơ | 0,54 |
| mmol/L | 0,039 |
| meq/L | 0,039 |

Con số lớn nhất gấp 60 lần con số nhỏ nhất, mà nước vẫn là nước ấy. @fig:usi-three-views-one-litre vẽ một lít nước, các ion trong đó và các con số. Vì sao hoá học giữ nhiều đơn vị đến thế cho cùng một thứ? Có phải chỉ là thói quen xấu không?

::: figure fig:usi-three-views-one-litre {fig=f3-02-three-views-one-litre width=1}
Một lít nước sông. Khối lập phương ở giữa có cạnh 100 nm. Trong đó có khoảng 23 ion nitrate giữa 33 triệu phân tử nước. Các phân tử nước và các ion khác không được vẽ ra.
:::

Mỗi đơn vị trả lời một câu hỏi mà các đơn vị khác không trả lời. Trong mục này bạn lần lượt gặp từng câu hỏi, và mỗi lần chỉ cần một hệ số là đi được từ đơn vị này sang đơn vị sau.

## Gam hay mol? {#sec:usi-grams-or-moles}

Ở đầu chương, hai máy đo lượng đường trong máu của cùng một ngón tay. Một máy hiện 100, máy kia hiện 5,6. Đến giờ thì bạn biết phải hỏi gì: 100 cái gì, trong bao nhiêu cái gì? Đường ở đây là glucose. Một trang cho người đọc ở Hoa Kỳ ghi theo mg/dL [@niddk2026], một trang cho người đọc ở Vương quốc Anh ghi theo mmol/L [@diabetesuk2026]. Máy thứ nhất cân glucose, máy thứ hai đếm glucose.

Từ một khối lượng đến một số đếm chỉ có một con đường, và nó đi qua khối lượng mol.

::: derivation der:usi-mass-to-amount (Từ mg/L sang mmol/L) {lean="none: đổi đơn vị bằng một phân số bằng một, không còn gì để chứng minh"}
Giả sử một lít chứa $\gamma$ miligam của một chất có khối lượng mol $M$, tính theo g/mol. Trước hết hãy nhìn chính khối lượng mol. Chia cả tử lẫn mẫu cho 1000 thì không có gì thay đổi:
$$ \frac{M\ \text{g}}{\text{1 mol}} = \frac{M\ \text{mg}}{\text{1 mmol}}. $$
Vậy con số mà bạn biết theo g/mol cũng là con số theo mg/mmol. Bây giờ hãy đặt nó vào dòng tính sao cho miligam rời đi:
$$ \frac{\gamma\ \text{mg}}{\text{1 L}}\times\frac{\text{1 mmol}}{M\ \text{mg}} = \frac{\gamma}{M}\ \text{mmol/L}. $$ {#eq:usi-mass-to-amount}
Số miligam trong một lít chia cho khối lượng mol là số milimol trong một lít.
:::

::: example ex:usi-glucose (Hai máy, một ngón tay)
Glucose, $\ce{C6H12O6}$, có 180,16 g/mol. Một đêxilít là một phần mười lít, nên 100 mg/dL cần hai hệ số:
$$ \frac{\qty{100}{mg}}{\text{1 dL}}\times\frac{\text{10 dL}}{\qty{1}{L}}\times\frac{\qty{1}{mmol}}{\qty{180.16}{mg}} = \qty{5.55}{mmol/L}. $$
Màn hình có một chữ số thập phân thì hiện 5,6. Hai giọt ngọt như nhau, và @fig:usi-glucose-two-countries đặt cả hai số hiện trên một thang đo.

**Đi ngược lại để thử.** $5{,}6\times180{,}16/10 = 101$ mg/dL. Không phải 100, vì máy thứ hai đã làm tròn.
:::

::: figure fig:usi-glucose-two-countries {fig=f3-02-glucose-two-countries width=1}
Một thang đo cho glucose trong một lít máu, với hai cây thước. Một bước 18,0 trên thước trên là một bước 1 trên thước dưới.
:::

Hệ số 18,0 là của glucose, không của chất nào khác. Với cholesterol, có 387 g/mol, thì giữa hai đơn vị ấy là hệ số 38,7. Một hệ số giữa mg/dL và mmol/L mà không có tên chất bên cạnh thì cũng nguy hiểm như con số 1,77.

## Ion, hay nitơ trong ion? {#sec:usi-as-nitrogen}

Giới hạn nitrate trong nước máy là 10 mg/L ở Hoa Kỳ [@epadrinking2026] và 50 mg/L ở Anh [@dwi2026]. Có phải nước Anh rộng rãi gấp năm lần không?

Hãy đọc dòng ấy trong bảng của Hoa Kỳ cho đến hết. Ở đó ghi "nitrate (đo theo nitơ)". Phòng thí nghiệm tìm nitrate, nhưng chỉ ghi khối lượng của các nguyên tử nitơ. Oxygen bị bỏ ra ngoài. Khác nhau bao nhiêu? Mỗi ion nitrate có một nguyên tử nitơ, chiếm 14,007 trong 62,004 g/mol của ion (@fig:usi-nitrate-and-its-nitrogen):
$$ \frac{\qty{62.004}{g}\ \text{nitrate}}{\qty{14.007}{g}\ \text{nitơ}} = \qty{4.427}{}. $$

::: figure fig:usi-nitrate-and-its-nitrogen {fig=f3-02-nitrate-and-its-nitrogen width=0.8}
Trong khối lượng của ion nitrate, nitơ chiếm 22,6 phần trăm. Một kết quả "tính theo nitơ" chỉ kể phần này.
:::

::: example ex:usi-nitrate (Hai luật đặt cạnh nhau)
**Giới hạn của Hoa Kỳ, tính theo nitrate.** $\qty{10}{mg/L}\times4{,}427 = \qty{44.3}{mg/L}$ nitrate.

**Giới hạn của Anh, tính theo nitơ.** $\qty{50}{mg/L}/4{,}427 = \qty{11.3}{mg/L}$ nitơ.

Vậy hai giới hạn gần như nhau, 44 và 50. Bây giờ lấy một giếng có 30 mg/L nitrate, tức 6,8 mg/L tính theo nitơ. Nước giếng này nằm dưới cả hai giới hạn. Nhưng nếu báo cáo chỉ ghi "nitrate: 30 mg/L" thì một người đọc đang nghĩ đến số 10 sẽ thấy cao gấp ba lần mức cho phép. Nhầm theo chiều kia còn tệ hơn. Một giếng có 30 mg/L *tính theo nitơ* thì vượt cả hai giới hạn (@fig:usi-same-tap-two-laws), và ai đang nghĩ đến số 50 sẽ cho qua.
:::

::: figure fig:usi-same-tap-two-laws {fig=f3-02-same-tap-two-laws width=1}
Hai giếng và hai giới hạn, tất cả tính theo mg/L nitrate. Cả hai báo cáo đều ghi "30 mg/L". Báo cáo thứ nhất nói về ion, báo cáo thứ hai nói về nitơ trong ion. Các giới hạn: [@epadrinking2026; @dwi2026].
:::

Sao lại có người bỏ oxygen ra ngoài? Vì nitơ thay bạn đồng hành. Trong đất và trong nước, vi khuẩn biến ammonium thành nitrite rồi biến nitrite thành nitrate. Oxygen đến và hydrogen đi, nên khối lượng của các ion thay đổi, còn nitơ vẫn là bấy nhiêu. Ai theo dõi nitơ từ một thửa ruộng ra đến sông có thể cộng các miligam nitơ lại, và tổng ấy có ý nghĩa. "Tính theo nitơ" là một đơn vị tốt với một tật xấu: mấy chữ ấy hay rơi mất dọc đường. Bảng của nước Anh đặt chúng vào ngay trong đơn vị, $\mathrm{mg\,NO_3/L}$, và ở đó thì không thể rơi được.

## Đếm ion hay đếm điện tích? {#sec:usi-ions-or-charges}

Đơn vị cuối của bảng là meq/L, và các bệnh viện, các phòng thí nghiệm nước vẫn dùng. Một [mili đương lượng]{.idx} của một ion là một milimol *điện tích* của ion ấy. Ion nitrate có một điện tích, nên con số bằng con số theo mmol/L. Với ion calcium có hai điện tích thì con số lớn gấp đôi:
$$ \frac{\qty{38}{mg}}{\qty{1}{L}}\times\frac{\qty{1}{mmol}}{\qty{40.08}{mg}}\times\frac{\text{2 meq}}{\text{1 mmol }\ce{Ca^2+}} = \qty{1.90}{}\ \text{meq/L}. $$

Hãy nhìn @fig:usi-mass-to-charge. Ba khối lượng bằng nhau cho ba số ion khác nhau, rồi điện tích lại đổi thứ tự: đếm ion thì natri đứng đầu, đếm điện tích thì calcium đứng đầu.

::: figure fig:usi-mass-to-charge {fig=f3-02-mass-to-charge width=1}
Bốn mươi miligam của ba loại ion. Mỗi đĩa tròn là một phần mười milimol. Natri có nhiều ion nhất, còn calcium có nhiều điện tích nhất.
:::

::: example ex:usi-saline (Ba con số trên một cái túi)
Túi dịch truyền ở @sec:usi-below-the-line có 9,0 g sodium chloride trong một lít, và với 58,44 g/mol ta được
$$ \frac{\qty{9.0}{g/L}}{\qty{58.44}{g/mol}} = \qty{0.154}{mol/L} = \qty{154}{mmol/L}. $$
Nhãn ghi 154 mEq natri, 154 mEq chloride và 308 mOsmol trong một lít [@dailymed2024]. Tất cả đều khớp. Muối tách ra thành hai ion, mỗi ion một điện tích, nên mỗi loại có 154 mili đương lượng. Con số cuối đếm mọi hạt, bất kể là hạt gì, và số hạt là hai lần 154.
:::

## Ba thứ tự {#sec:usi-three-orders}

Ion nào quan trọng nhất trong nước sông Mississippi? @fig:usi-river-in-five-units cho ba câu trả lời.

::: figure fig:usi-river-in-five-units {fig=f3-02-river-in-five-units width=1 interactive=river-in-five-units}
Sáu ion chính trong một lít nước sông Mississippi, (a) theo khối lượng, (b) theo số ion và (c) theo điện tích. Các ion giữ nguyên chỗ, còn các thanh thì thay đổi. Dữ liệu: `data/P2/rivers-hem-1985`, từ [@hem1985, Table 3].
:::

Theo khối lượng thì đó là hydrogencarbonate, với 44 phần trăm của cả sáu ion, và sulfate đứng thứ hai. Đếm số ion thì sulfate tụt xuống thứ năm, vì mỗi ion của nó nặng. Đếm điện tích thì calcium lên đầu, hơn hydrogencarbonate một chút. Trong sông không có gì xảy ra. Ta đã đặt ba câu hỏi.

| Câu hỏi của bạn | Đơn vị |
| ----------------------------------------------- | ------------- |
| Một lít nước mang bao nhiêu gam muối? | mg/L |
| Cái gì có thể phản ứng với cái gì? | mmol/L |
| Trong danh sách có thiếu ion nào không? | meq/L |
| Nitơ đi đâu? | mg/L nitơ |
| Ghi thế nào trong báo cáo về nước uống? | đơn vị của luật, viết đầy đủ |

Dòng thứ ba là phép thử bằng cân bằng điện tích, và trong Tập P2 bạn đã làm cho chính con sông này (@lab:sol-charge-balance). Phép thử ấy chỉ chạy với meq/L, không với đơn vị nào khác, vì chỉ có điện tích dương và điện tích âm là phải bằng nhau. Số miligam của phía dương và phía âm không cần bằng nhau, số ion cũng không cần.

Vậy năm đơn vị ấy không phải là thói quen xấu. Thói quen xấu là đưa ra con số mà giữ câu hỏi cho riêng mình.

::: check chk:the-same-river-in-five-units
1. Nước sông có 24 mg/L chloride, với 35,45 g/mol. Hãy tính ra mmol/L và meq/L.
2. Ammonium có 18,04 g/mol. Phải nhân "ammonium tính theo nitơ" với số nào để được ammonium?
3. Một người bạn đổi 5,0 mmol/L cholesterol ra mg/dL với hệ số 18. Sai ở đâu, và kết quả lệch bao nhiêu?
4. Hai ion đều có một điện tích và có khối lượng mol khác nhau. Giữa hai đơn vị nào trong ba đơn vị mg/L, mmol/L và meq/L thì thứ tự của chúng không bao giờ đổi?
:::
