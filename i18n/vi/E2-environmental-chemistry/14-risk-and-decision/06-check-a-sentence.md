---
title: Kiểm tra một câu
source: content/E2-environmental-chemistry/14-risk-and-decision/06-check-a-sentence.md
source_hash: f041fa40
translator: agent:vi-2026-12
reviewed_by: ""
---

## Bốn câu {#sec:jdg-sentences}

Đây là trang cuối của cuốn sách, và người làm việc ở trang này là bạn. Dưới đây là bốn câu có thể gặp trên một tờ báo hoặc nghe bên bàn ăn. Chúng tôi tự nghĩ ra chúng. Câu nào cũng có một phần đúng, và câu nào cũng có một từ phải mang nhiều hơn sức mình.

::: figure fig:jdg-sentences {fig=e2-14-four-sentences width=1}
Tờ giấy làm việc. Bốn câu, và cạnh mỗi câu là bốn thứ bạn viết: một con số, một phép so sánh, một cuốn sổ, một câu tốt hơn. Hàng cuối để trống. Nó dành cho một câu của chính bạn. Hình vẽ.
:::

Cả bốn phép tính bạn đều đã làm, mỗi phép trong một chương riêng. Điều mới là không ai nói cho bạn biết câu nào cần phép tính nào. Dữ liệu nằm dưới mỗi câu.

::: lab lab:jdg-check-a-sentence (Kiểm tra một câu) {kind=activity kit=kitchen materials="paper 2 pieces"}

**Trước khi bắt đầu.** Hãy lấy một cây bút chì, giấy kẻ ô và một máy tính bỏ túi. Đây là việc trên giấy. Hãy dành cho mình một buổi tối, hoặc bốn buổi ngắn. Bạn có thể xem lại mọi chương.

**Với mỗi câu, bạn viết gì.**

1. Một *con số* có đơn vị, do bạn tự tính.
2. Một *phép so sánh* với một giá trị mà ai đó đã công bố.
3. Một *cuốn sổ* có ba cột, mỗi cột ít nhất một mục: đo được, tính ra, còn tranh luận.
4. Một *câu tốt hơn*. Nó đúng, và dài nhiều nhất gấp đôi câu cũ.

**Câu thứ nhất.**

*"Ánh sáng mặt trời và oxygen giải thích trọn vẹn tầng ozone."*

Hãy tính hai giá trị còn thiếu bằng @law:ozn-chapman-ratio. Oxygen chiếm 0,2095 của không khí. Rồi hãy cộng cả tầng lại: mỗi giá trị đại diện cho một lát không khí dày 4 km, và $2{,}687\times 10^{16}$ phân tử trên một xentimét vuông là một DU.

| Độ cao | Ozone từ bốn phản ứng, trong 1 cm³ |
| ---: | ---: |
| 44 km | $0{,}43\times 10^{12}$ |
| 40 km | $1{,}3\times 10^{12}$ |
| 36 km | $3{,}3\times 10^{12}$ |
| 32 km | $6{,}4\times 10^{12}$ |
| 28 km | ? |
| 24 km | $8{,}8\times 10^{12}$ |
| 20 km | ? |
| 16 km | $5{,}2\times 10^{12}$ |
| 12 km | $2{,}0\times 10^{12}$ |
| 8 km | $0{,}13\times 10^{12}$ |

| Cho hai độ cao ấy | 28 km | 20 km |
| --- | ---: | ---: |
| [M], số phân tử trong 1 cm³ | $5{,}21\times 10^{17}$ | $1{,}85\times 10^{18}$ |
| $J_1$, 1/s | $1{,}49\times 10^{-12}$ | $1{,}94\times 10^{-14}$ |
| $J_3$, 1/s | $2{,}00\times 10^{-4}$ | $1{,}73\times 10^{-4}$ |
| $k_2$, cm⁶/s | $1{,}17\times 10^{-33}$ | $1{,}27\times 10^{-33}$ |
| $k_4$, cm³/s | $8{,}29\times 10^{-16}$ | $5{,}94\times 10^{-16}$ |

Để so sánh: NASA đo được 257 DU trên vùng nhiệt đới [@nasaozonewatch2026], và ngọn đồi của tầng ozone thật nằm ở 26 km [@match2025]. Các giá trị của $J$ không phải là đo được. Chúng tôi tính chúng từ ánh sáng mặt trời ngoài không gian [@wmo1985], từng lát một, như trong @ex:ozn-chapman.

**Câu thứ hai.**

*"Bốn phân tử trong mười nghìn thì không thể thay đổi điều gì."*

Bạn cần @law:ghg-log. Không khí có 278 ppm carbon dioxide vào khoảng năm 1750 và 425,6 ppm vào năm 2025 [@noaaaggi2026]. Để so sánh: chỉ số của NOAA có 2,37 W/m² cho cùng bước ấy, và 240 W/m² là phần ánh sáng mặt trời mà Trái Đất nhận vào, tính trung bình.

**Câu thứ ba.**

*"Ta phải giảm lưu huỳnh và methane; cả hai có tác dụng nhanh như nhau."*

Không khí giữ 5324 Tg methane, và mỗi năm có 575 [553 đến 586] Tg đi vào [@saunois2025]. Sulfate ở lại trong không khí khoảng 4 ngày (@sec:wdg-five-times). Hãy tính xem còn lại bao nhiêu mười ngày sau khi một nguồn sulfate ngừng, và còn lại bao nhiêu mười năm sau khi một nguồn methane ngừng. Để so sánh: các bảng của Chương 1.

**Câu thứ tư.**

*"Mưa ở đây có pH 5,6, vậy không khí của ta bẩn."*

Ở 25 °C, $K_\mathrm{H}$ là 0,0345 mol/(L atm), và $K_\mathrm{a}$ thứ nhất của carbon dioxide hoà tan là $4{,}45\times 10^{-7}$. Không khí có $425{,}6\times 10^{-6}$ atm chất ấy. Để so sánh: @ex:rvr-clean-rain.

**Điểm của bạn.** Năm điểm cho mỗi câu, tất cả là hai mươi.

| Cho điều gì | Điểm | Nếu mất điểm, hãy đọc |
| --- | ---: | --- |
| con số và đơn vị của nó | 2 | @ex:ozn-chapman, @ex:ghg-forcing, @sec:wdg-five-times, @ex:rvr-clean-rain |
| phép so sánh | 1 | @sec:ozn-twice, @law:ghg-log |
| một cuốn sổ không có cột nào trống | 1 | trang cuối của một chương bất kì |
| câu tốt hơn | 1 | @sec:trc-sentence |

**Bạn sẽ thấy gì.** Không câu nào sai ở mọi phần, và trong mỗi câu có một từ nhỏ mang cái sai. Trước hết hãy tìm bốn từ ấy (@chk:jdg-four-words), rồi mới lật đến lời giải.

**Điều nó không cho thấy.** Các câu này đã được chọn sao cho một phép tính giúp ích được. Nhiều câu trên báo nói về điều ai đó *muốn*, và ở đó bạn tính cũng vô ích.

**Ý nghĩ sai nào kết thúc ở đây.** "Tôi phải là chuyên gia mới kiểm tra được điều này." Với bốn câu, bạn chỉ cần mỗi câu bốn dòng.

Chưa có ai làm thử trang này. Mười bạn đọc sẽ làm với một chiếc đồng hồ trước khi cuốn sách ra mắt, và khi ấy trang này sẽ ghi họ mất bao lâu, và họ vấp ở đâu.
:::

::: check chk:jdg-four-words
Hãy lấy tờ giấy của bạn cho @lab:jdg-check-a-sentence.

1. Trong mỗi câu, từ nào nói nhiều hơn điều mà con số của bạn cho phép?
2. Hãy so bốn con số, các cuốn sổ và các câu tốt hơn của bạn với lời giải.
:::

::: figure fig:jdg-chapman {fig=e2-14-milestone-chapman width=1}
Trợ giúp cho câu thứ nhất, không có đáp án. Tám giá trị cho sẵn là các dấu chữ thập, và độ cao đo được của ngọn đồi là một dải. Nếu đường cong có một ngọn đồi thì hai giá trị của bạn phải nằm ở đâu? Tính ra; dải kia là đo được [@match2025].
:::

::: figure fig:jdg-forcing {fig=e2-14-milestone-forcing width=1}
Trợ giúp cho câu thứ hai. Sức đẩy của carbon dioxide theo lượng của nó trong không khí. Đường cong là @eq:ghg-log, và vòng tròn rỗng đợi con số của bạn. Tính ra.
:::

## Câu thứ năm {#sec:jdg-fifth}

Câu cuối không có điểm, và nó là câu quan trọng nhất. Hãy lấy một câu từ một tờ báo, một cuộc trò chuyện hay một tin nhắn của *tuần này*. Câu ấy nên có liên quan đến không khí, nước, đất hoặc một chất. Hãy viết năm dòng.

1. Câu ấy, đúng từng chữ, kèm nơi chốn và ngày tháng.
2. Từ mang nhiều nhất trong câu.
3. Con số còn thiếu, và có thể tìm nó ở đâu.
4. Trong đó điều gì đo được, điều gì tính ra, và điều gì còn tranh luận.
5. Câu ấy, theo cách mà bạn sẽ viết.

*Dữ liệu mở nằm ở đâu?* Cho không khí: Global Monitoring Laboratory của NOAA, và Cơ quan Môi trường châu Âu. Cho ozone: Ozone Watch của NASA. Cho nước uống: báo cáo hằng năm của nhà máy nước nơi bạn ở. Cho từng chất: PubChem, và các bản hồ sơ của cơ quan Hoa Kỳ ATSDR. Trong cuốn sách này, dưới mỗi hình có dữ liệu đều ghi nguồn.

Còn nếu câu ấy hoá ra đúng? Thì bạn đã học được nhiều nhất. Ai chỉ tìm thấy lỗi thì chưa kiểm tra, người ấy đi săn.

## Cuốn sổ {#sec:jdg-ledger}

| Câu hỏi | Đo được | Tính ra | Còn tranh luận |
| --- | --- | --- | --- |
| Một người nhận bao nhiêu arsenic từ một cái cốc? | số micrôgam trong một lít; số lít trong một ngày | 0,37 µg cho mỗi kilôgam trong một ngày (@ex:jdg-two-glasses) | với một người cụ thể, thức ăn mang đến thêm bao nhiêu |
| Từ đâu trở đi thì chì gây hại? | máu và bài kiểm tra của 1333 đứa trẻ (@xp:jdg-lead) | đường cong đi qua chúng, cùng với khoảng của nó | điều gì xảy ra dưới những giá trị thấp nhất đã đo |
| Một giới hạn tránh được bao nhiêu cái chết? | bệnh tật ở nơi nước có nhiều arsenic | 21 đến 30 mỗi năm cho giới hạn 10 µg/L ở Hoa Kỳ | có được kẻ đường ấy xuống đến các liều nhỏ không (chính EPA nêu điều này) |
| Một loại thuốc, một bộ lọc hay một chỗ sang đường có đáng đồng tiền không? | nó tốn bao nhiêu | cứu người kế tiếp tốn bao nhiêu (@sec:jdg-next-life) | *một năm sống được phép tốn bao nhiêu.* Không thiết bị nào trả lời câu này. Mỗi người góp một phần vào câu trả lời |
| Quyết định này có đúng không? | điều người ta biết vào ngày ấy | điều nó có khả năng gây ra | tác hại có tệ hơn cái giá không; quốc hội, hội đồng và toà án phải nói điều đó |

Hãy nhìn hai hàng cuối. Trong mười ba chương kia, mỗi nỗi nghi ngờ có một người chủ: có ai đó đang làm việc với nó, và một ngày kia nó sẽ chuyển sang cột khác. Nỗi nghi ngờ này sẽ không chuyển. Nó không phải là một lỗ hổng của khoa học. Nó là nơi hoá học kết thúc, và là nơi bạn được hỏi, cùng với mọi người khác, như một người đọc được hai cột kia.
