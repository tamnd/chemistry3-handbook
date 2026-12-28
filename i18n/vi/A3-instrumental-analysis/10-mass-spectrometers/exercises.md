---
title: Bài tập
source: content/A3-instrumental-analysis/10-mass-spectrometers/exercises.md
source_hash: 1e5f3dd3
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu. Hai sao cần hai ý, hoặc một ý và số liệu. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao có một gợi ý trong phần lời giải. *Nếu không có chất ấy:* hãy nói con số sẽ là bao nhiêu khi không có chất cần đo. *Hộp nào?* Hãy tìm bộ phận có lỗi của thiết bị. *Bạn sẽ trả tiền cho điều gì?* Hãy chọn kèm lí do, và nói bạn chịu mất điều gì. Số liệu có ghi từ "mô hình" là do chúng tôi đặt ra cho bài tập.

## Những bước đầu

::: exercise exr:msp-two-sugars-run {level=1 kind=computation}
Khi phun, phân tử đường mang theo một ion natri (sodium). Ion của glucose là $\ce{C6H12O6Na+}$ với 203,053, và ion của đường ăn là $\ce{C12H22O11Na+}$ với 365,105. Cú đẩy là 15 000 V, và ống dài 1,500 m.

- *(a)* Tìm tốc độ của mỗi ion.
- *(b)* Tìm cả hai thời gian.
- *(c)* Khối lượng tăng gấp 1,80. Thời gian tăng gấp bao nhiêu?
:::

::: exercise exr:msp-empty-enough {level=1 kind=computation}
Ở $10^5$ Pa và 25 °C, quãng đường tự do trung bình của một phân tử trong không khí là 58 nm.

- *(a)* Tìm quãng đường tự do trung bình ở 0,2 Pa và ở 0,002 Pa.
- *(b)* Một ion phải bay 1,5 m. Ở áp suất nào thì quãng đường tự do trung bình dài đúng bằng thế?
- *(c)* Bạn muốn cứ 10 ion thì có 9 ion đến nơi mà không va chạm. Bây giờ bạn cần áp suất nào?
:::

::: exercise exr:msp-two-charges {level=1 kind=context views=true}
Thỉnh thoảng một phân tử caffeine (194,0804) nhận hai proton thay vì một (mỗi proton 1,0073).

- *(a)* Ion này đứng ở đâu trong phổ?
- *(b)* Ion có một nguyên tử ¹³C đứng ở đâu, và bước giữa hai vạch lớn bao nhiêu?
- *(c)* Sau cùng một cú đẩy, ion nào nhanh hơn, ion mang một proton hay ion mang hai proton?
- *(d)* Hãy vẽ điều ấy theo ba cách: một người thấy gì trên màn hình, hai ion trên đường bay qua ống, và công thức có ghi điện tích.
:::

::: exercise exr:msp-which-room {level=1 kind=context}
*Hộp nào?* Dùng @fig:msp-three-pumps-in-a-row. Một phòng thí nghiệm gửi đến bốn lời than phiền. Với mỗi lời, hãy nêu chỗ bạn xem trước tiên, và cho biết lí do.

- *(a)* Tín hiệu nhỏ đi từng ngày, với mọi chất.
- *(b)* Áp suất trong căn phòng cuối cùng cao gấp mười mức cho phép.
- *(c)* Mọi khối lượng đều lớn hơn mức đúng 0,3, ở dung dịch chuẩn cũng vậy.
- *(d)* Nước tinh khiết cho một vạch caffeine mạnh, ngay sau một mẫu cà phê đậm.
:::

## Hai ý

::: exercise exr:msp-one-hill-two-formulas {level=2 kind=data}
Một mẫu có mùi trái cây cho ngọn đồi trong @fig:msp-problem-two-ions (mô hình). Chỗ giữa của nó ở $131{,}1065 \pm 0{,}0030$. Trong danh sách có ba công thức.

| Ion | $\ce{C6H11O3+}$ | $\ce{C7H15O2+}$ | $\ce{C8H19O+}$ |
| --- | ---: | ---: | ---: |
| $m/z$ chính xác | 131,0703 | 131,1067 | 131,1430 |

- *(a)* Đọc bề rộng của ngọn đồi ở nửa chiều cao, rồi tìm độ phân giải.
- *(b)* Nếu chỉ có một ion thì công thức nào khớp?
- *(c)* Vài phần trăm của ion nhẹ nhất trong ba ion có thể nấp trong ngọn đồi. Đến bao nhiêu phần trăm thì chỗ giữa ra khỏi khoảng sai số?
- *(d)* Cần độ phân giải nào để thấy hai ngọn đồi?
- *(e)* Bây giờ công thức đã chắc chắn. Bạn có biết đó là loại quả nào không?
:::

::: figure fig:msp-problem-two-ions {fig=a3-10-problem-two-ions width=1}
Dùng cho @exr:msp-one-hill-two-formulas. Một ngọn đồi, và ba công thức bên dưới (mô hình).
:::

::: exercise exr:msp-a-scale-from-two {level=2 kind=data}
Nhìn @fig:msp-problem-flight-page. Trang giấy này đến từ một cái ống chưa biết chiều dài, với một cú đẩy chưa biết. Hai ngọn đồi đã biết: một mảnh của caffeine với 110,0712 đến ở 7,460 µs, và caffeine với 195,0877 đến ở 9,912 µs. Thang đo là $\sqrt{m/z} = k\,(t - t_0)$.

- *(a)* Tìm $k$ và $t_0$.
- *(b)* Ngọn đồi thứ ba nằm ở 10,111 µs. Tìm $m/z$ của nó, và sai số nếu thời gian này chính xác đến 0,001 µs.
- *(c)* Nó có thể là ion nào trong @exr:msp-two-sugars-run?
- *(d)* Bạn có dùng thang đo này cho một ion ở 900 không?
:::

::: figure fig:msp-problem-flight-page {fig=a3-10-problem-flight-page width=1}
Dùng cho @exr:msp-a-scale-from-two. Một trang của máy đo thời gian bay (mô hình). Hai ngọn đồi đã biết, và một ngọn thì chưa.
:::

::: exercise exr:msp-blank-after-coffee {level=2 kind=data}
*Nếu không có chất ấy. Hộp nào?* Một thiết bị có một bộ thanh theo dõi 195. Các diện tích là số liệu mô hình.

| Lượt chạy | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Mẫu | nước | cà phê đậm | trà loãng | nước | nước | nước | trà loãng |
| Diện tích | 20 | 100 000 | 5400 | 300 | 60 | 20 | 3900 |

- *(a)* Nếu trà không có caffeine thì con số của nó là bao nhiêu? Hãy cho hai câu trả lời, một cho lượt 3 và một cho lượt 7.
- *(b)* Phần diện tích thừa ở lượt 3 từ đâu ra? Lỗi thuộc về hộp nào trong năm cái hộp?
- *(c)* Có được trừ một con số khỏi lượt 3 rồi giữ kết quả ấy không?
- *(d)* Hãy viết một thứ tự tốt hơn cho các mẫu này.
:::

::: exercise exr:msp-tea-swallows {level=2 kind=data}
Một mẫu trà và một dung dịch chuẩn trong nước nhận cùng một lượng người anh em sinh đôi có ba nguyên tử ¹³C. Các diện tích là số liệu mô hình.

| | caffeine, 195 sang 138 | anh em sinh đôi, 198 sang 140 |
| --- | ---: | ---: |
| dung dịch chuẩn, 1,00 mg/L | 8000 | 10 000 |
| trà, đã pha loãng | 6000 | 5000 |

- *(a)* Trà nuốt mất bao nhiêu phần của tín hiệu?
- *(b)* Không có người anh em sinh đôi thì bạn được kết quả nào, và có nó thì được kết quả nào?
- *(c)* Bạn pha loãng trà thêm mười lần nữa và thêm cùng một lượng người anh em sinh đôi. Bây giờ nó cho 9500. Điều này cho bạn biết gì?
- *(d)* Lần pha loãng này phải trả giá gì?
:::

## Mỗi bài một buổi tối

::: exercise exr:msp-the-push-takes-time {level=3 kind=derivation}
Trong @der:msp-flight, cú đẩy không mất thời gian. Bây giờ ion bắt đầu từ trạng thái nghỉ và bị điện áp $U$ đẩy đều trên một quãng $d$. Sau đó nó bay qua quãng trống dài $L$.

- *(a)* Chứng tỏ rằng thời gian của cú đẩy là $2d/v$, trong đó $v$ là tốc độ ở cuối cú đẩy.
- *(b)* Chứng tỏ rằng $t = (L + 2d)\sqrt{m/2zeU}$.
- *(c)* Với $L = 1{,}000$ m và $d = 0{,}020$ m, chuyến bay dài thêm bao nhiêu? Tính cho caffeine ở @ex:msp-flight-of-caffeine.
- *(d)* Một phòng thí nghiệm lập thang đo bằng hai ion đã biết và chưa bao giờ nghe nói đến $d$. Các khối lượng của họ có sai không?
:::

::: exercise exr:msp-longer-or-stronger {level=3 kind=derivation}
Bạn muốn một cái ống cho độ phân giải tốt hơn, còn đồng hồ vẫn như cũ: hai ion được phân biệt khi thời điểm chúng đến cách nhau $\Delta t$.

- *(a)* Bắt đầu từ $t = L\sqrt{m/2zeU}$ và suy ra $R = t/2\Delta t$ cho những sai khác nhỏ.
- *(b)* Viết $R$ theo $L$, $U$ và $m$. Bạn được lợi bao nhiêu với một cái ống dài gấp đôi, và bao nhiêu với một nửa điện áp?
- *(c)* Theo (b) thì điện áp nhỏ có vẻ tốt nhất. Nhưng không phải ion nào cũng bắt đầu từ trạng thái nghỉ. Năng lượng của chúng khác nhau một khoảng $\delta$. Chứng tỏ rằng độ tản mát này đặt ra một giới hạn: $R \le zeU/\delta$.
- *(d)* Tính cả hai giới hạn cho caffeine với 1,000 m, $\Delta t = 1{,}0$ ns và $\delta = 0{,}5$ eV, ở 20 000 V và ở 2000 V. Bạn chọn cú đẩy nào?
:::

::: exercise exr:msp-how-far-does-it-fall {level=3 kind=estimation}
Trên đường bay, ion nặng có rơi xuống không?

- *(a)* Trong 7,11 µs, một ion rơi được bao xa? So quãng ấy với cỡ của một nguyên tử.
- *(b)* Câu trả lời có tuỳ vào khối lượng không?
- *(c)* Với tốc độ 141 000 m/s, ống phải dài bao nhiêu để ion rơi được 1 mm?
- *(d)* Lúc xuất phát, ion không đứng yên hẳn. Hãy ước lượng trong cùng thời gian ấy, chuyển động nhiệt ở 25 °C đưa nó sang bên bao xa. Trung bình của bình phương tốc độ theo một hướng là $k_\mathrm{B}T/m$. So với câu (a).
- *(e)* Người dựng ống nên lo về điều gì?
:::

::: exercise exr:msp-ten-thousand-waters {level=3 kind=context}
*Bạn sẽ trả tiền cho điều gì?* Nhìn @fig:msp-analysers-side-by-side. Một nhà máy nước muốn biết lượng caffeine trong 10 000 mẫu nước sông mỗi năm, vì caffeine là dấu hiệu của nước thải. Một phòng thí nghiệm thứ hai có 20 mẫu và muốn biết trong đó có *những gì*.

- *(a)* Chọn một thiết bị cho nhà máy nước. Bạn trả tiền cho những tính chất nào của nó, và chịu mất những tính chất nào?
- *(b)* Chọn một thiết bị cho phòng thí nghiệm thứ hai.
- *(c)* Máy chạy 250 ngày, mỗi ngày 20 giờ. Một phần năm số lượt chạy là mẫu trắng và dung dịch chuẩn. Mỗi lượt được phép mất bao nhiêu phút?
- *(d)* Sau một năm, có người hỏi nhà máy nước về một chất thứ hai trong các bản ghi cũ. Thiết bị nào trong hai thiết bị trả lời được?
:::

::: exercise exr:msp-is-the-ratio-right {level=3 kind=data}
Một phòng thí nghiệm theo dõi hai cặp, 195 sang 138 và 195 sang 110. Trong dung dịch chuẩn, cặp thứ hai bằng 0,110 cặp thứ nhất (so với bản ghi trung bình trong @fig:msp-caffeine-breaks). Phòng ấy chấp nhận một mẫu khi tỉ số lệch không quá một phần năm. Sai số của mỗi số đếm là căn bậc hai của chính nó, và nền khoảng 10 số đếm đã được trừ đi. Mọi số đếm của các mẫu là số liệu mô hình.

| Mẫu | 195 sang 138 | 195 sang 110 |
| --- | ---: | ---: |
| A | 5000 | 560 |
| B | 4200 | 1400 |
| C | 90 | 25 |

- *(a)* Tìm ba tỉ số.
- *(b)* Những mẫu nào đạt quy tắc?
- *(c)* Chuyện gì có lẽ đã xảy ra với B? Bao nhiêu phần của lượng caffeine vẫn còn chắc chắn?
- *(d)* Bạn được phép nói gì về C?
- *(e)* Cả ba mẫu đều có đúng thời gian trong cột. Điều này có làm thay đổi câu (c) không?
:::

::: exercise exr:msp-a-leak {level=3 kind=data}
*Hộp nào?* Một thiết bị có nguồn electron chạy mà không có mẫu nào. Các chiều cao là số liệu mô hình.

| $m/z$ | 18 | 28 | 32 | 40 |
| --- | ---: | ---: | ---: | ---: |
| tháng trước | 900 | 40 | 2 | 0 |
| hôm nay | 950 | 3900 | 1050 | 46 |

- *(a)* Sau bốn vạch ấy là những chất nào?
- *(b)* Trừ đi số của tháng trước. Giữa các phần mới của 28, 32 và 40 có những tỉ số nào?
- *(c)* Không khí khô có 78,1 phần trăm nitơ, 20,9 phần trăm oxygen và 0,93 phần trăm argon. Chuyện gì đã xảy ra?
- *(d)* Có người nói "hôm nay bơm quá yếu". Con số nào cho thấy không phải vậy?
- *(e)* Vì sao lúc nào cũng có nước?
- *(f)* Trong @fig:msp-three-pumps-in-a-row, một chỗ rò nhỏ ở đâu thì gây hại nhiều nhất?
:::

::: exercise exr:msp-banana-and-pear {level=3 kind=context views=true}
Hai ester, cùng là $\ce{C7H14O2}$, có mùi chuối và mùi kẹo lê. Ester thứ nhất được tạo từ acetic acid và một alcohol có năm nguyên tử carbon. Ester thứ hai được tạo từ propanoic acid và butanol.

- *(a)* Vẽ cả hai phân tử. Trước khi có gì vỡ ra, một thiết bị có độ phân giải cao cho biết gì về chúng?
- *(b)* Ester hay vỡ ở cạnh nhóm C=O, và phần có C=O giữ điện tích (@sec:frg-oxygen). Với mỗi chất, bạn dự đoán $m/z$ nào?
- *(c)* Ion $\ce{C4H9+}$ có 57,0699. Thiết bị nào phân biệt được nó với mảnh ở câu (b)? Hãy cho biết độ phân giải.
- *(d)* Nêu một bằng chứng thứ hai hoàn toàn không cần đến khối lượng.
- *(e)* Một tờ báo viết: "Máy đã ngửi thấy mùi chuối." Hãy viết một câu tốt hơn.
:::
