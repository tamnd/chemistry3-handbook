---
title: Một nhà máy điện làm ra acid
source: content/T4-industrial-chemistry/06-sulfuric-acid/06-a-power-station-that-makes-acid.md
source_hash: 2e798d6d
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Pocatello, bang Idaho, có một nhà máy làm sulfuric acid và phosphoric acid (axit photphoric). Từ năm 1987, nó có một tuabin hơi nước 15,9 MW, và mỗi năm nó bán khoảng 72 000 MWh cho lưới điện [@heatispower2026]. Nó không đốt than cho việc này. Trong đó bao nhiêu là may mắn, và bao nhiêu là thứ nhà máy nào cũng có thể có?

## Chừng ấy nhiệt {#sec:cnt-all-that-heat}

::: example ex:cnt-steam (Hơi nước cho một tấn acid)
Một tấn hơi nước cho tuabin cần khoảng 2,8 GJ, từ nước lạnh đến hơi nước ở 250 °C.

*Nếu dùng được toàn bộ nhiệt* thì một tấn acid sẽ đem về $5{,}4/2{,}8 = 1{,}9$ t hơi nước.

*Nhìn lại.* Nhà máy sẽ làm ra nhiều hơi nước hơn acid. Tính theo tấn thì một nhà máy sulfuric acid trước hết là một nhà nồi hơi. Ở đây chữ "nếu" gánh toàn bộ sức nặng.
:::

Có dùng được toàn bộ không? Nhiệt ở 900 °C làm ra được hơi nước cho tuabin. Nhiệt ở 80 °C thì không. Nó sưởi được một ngôi nhà, nếu gần đó có nhà. Vậy câu hỏi đầu tiên dành cho một lượng nhiệt không phải là nó nhiều bao nhiêu. Câu hỏi là *nó nóng đến đâu*.

::: figure fig:cnt-heat-by-temperature {fig=t4-06-heat-by-temperature width=1}
Nhiệt của một tấn acid, xếp theo nhiệt độ của nó. Mỗi thanh là một thiết bị làm mát. Các con số được tính cho bốn tầng của chúng ta, khi khí đến chỗ acid ở 200 °C và acid được làm mát từ 100 xuống 70 °C.
:::

Hãy đi dọc theo dòng khí của nhà máy và dừng lại ở mỗi thiết bị làm mát (@fig:cnt-heat-by-temperature). Từ ngọn lửa đến tầng đầu, khí nguội từ 924 xuống 420 °C và cho 1,7 GJ mỗi tấn. Ba thiết bị làm mát ở giữa các tầng cho 0,9 GJ, còn khí phía sau tầng cuối cho 0,8. Cộng lại là 3,4 GJ, tất cả đều nóng hơn 200 °C. 1,9 GJ còn lại ra ở trong acid của tháp hấp thụ, dưới 100 °C. Vậy khoảng hai phần ba làm ra được hơi nước, 1,2 tấn cho mỗi tấn acid. *Thanh lớn nhất, của nước và trioxide, lại cho nhiệt quá nguội, nên chẳng dùng được bao nhiêu.*

Và giờ thì @sec:cnt-beds-and-coolers trông khác đi. Các thiết bị làm mát ở giữa các tầng có mặt vì độ chuyển hoá. Nhưng chúng trao nhiệt đi ở 440 đến 615 °C, và đó là chỗ nhiệt tốt nhất của nhà máy, chỉ sau ngọn lửa. *Mỗi thiết bị làm mát làm hai việc cùng lúc.* Khí đi xa hơn, và tuabin quay.

## Ai cho ai? {#sec:cnt-who-gives}

Một nhà máy có những dòng phải làm mát và những dòng phải làm ấm. Làm mát các dòng trước bằng nước sông rồi làm ấm các dòng sau bằng ngọn lửa khí đốt thì thật dại.

::: definition def:cnt-heat-integration (Tích hợp nhiệt) {lean="none: đây là tên gọi một cách lập kế hoạch cho một nhà máy"}
**Tích hợp nhiệt** nghĩa là các dòng nóng của một nhà máy làm ấm các dòng lạnh của nó. Người ta chỉ mua nhiên liệu cho phần còn thiếu, và nước làm mát chỉ lấy phần mà không ai dùng được.
:::

Với một nhà máy nhỏ thì hai quy tắc là đủ. Thứ nhất, *nhiệt chỉ chảy xuống dốc*: bên cho phải nóng hơn bên nhận, ở cả hai đầu của thiết bị trao đổi nhiệt, và nóng hơn chừng 20 K, nếu không thiết bị ấy sẽ quá lớn. Thứ hai, *đừng phí độ cao*: hãy đưa nhiệt nóng nhất cho ai cần thứ nóng nhất.

::: figure fig:cnt-match-the-streams {fig=t4-06-match-the-streams width=1}
Sáu dòng của một nhà máy nhỏ làm 200 tấn acid mỗi ngày. Bên trái là ba dòng phải làm mát, bên phải là ba dòng muốn nhận nhiệt. Hãy che các đường nối và tự nối chúng. Các con số lấy từ mô hình của chúng tôi, còn thành phố là tự nghĩ ra.
:::

Hãy thử với @fig:cnt-match-the-streams. Chỉ khí từ ngọn lửa đun sôi được nước ở 250 °C từ đầu đến cuối. Khí phía sau tầng cuối kết thúc ở 200 °C. Nó không làm được việc ấy, nhưng nó làm ấm được nước cho nồi hơi từ 100 lên 250 °C. Acid ở 100 °C không làm được cả hai việc, và nó sưởi ấm được thành phố. Trên giấy thì một cách chọn khác cũng được: khí từ ngọn lửa sưởi ấm thành phố. Khi ấy không còn gì cho nồi hơi, và nhà máy phải mua điện. *Cả hai kế hoạch dùng cùng một lượng nhiệt, và chỉ một kế hoạch dùng độ cao của nó.*

::: figure fig:cnt-slide-one-line {fig=t4-06-slide-one-line width=1 interactive=cnt-slide-one-line}
Mọi dòng nóng của nhà máy nhỏ gộp thành một đường, và nước hoá thành hơi là đường kia. Đường dưới được trượt sang trái và sang phải, nhưng phải luôn nằm dưới đường trên 20 K. Chỗ hai đường gần nhau nhất quyết định cả nhà máy. Trên màn hình, bạn trượt nó. Đây là một mô hình tính ra.
:::

Với nhiều dòng thì không ai nối bằng tay. Người ta vẽ nhiệt độ theo nhiệt, mọi dòng nóng thành một đường và mọi dòng lạnh thành một đường khác (@fig:cnt-slide-one-line). Rồi người ta đẩy hai đường lại với nhau cho đến khi chúng gần chạm nhau. Ở đoạn hai đường chồng lên nhau, nhiệt đi từ đường này sang đường kia. Phần thò ra bên trái đi vào nước làm mát, phần thò ra bên phải thì phải mua. Chỗ hai đường gần chạm nhau gọi là *điểm thắt*, và Tập T8 làm ra cả một phương pháp từ đó. Ở đây nó trả lời một câu hỏi: nhà máy nhỏ này làm ra nhiều nhất là 3,2 kg hơi nước mỗi giây. Thế là 1,4 tấn cho mỗi tấn acid, nhiều hơn một chút so với riêng phần khí cho, vì acid làm ấm được nước lạnh lúc đầu.

## Nhiệt là một sản phẩm {#sec:cnt-heat-as-product}

Nhà máy 2000 tấn mỗi ngày có 125 MW nhiệt, và 80 MW trong đó đủ nóng cho hơi nước. Một tuabin biến một phần tư chỗ này thành điện thì cho 20 MW. Tuabin ở Pocatello có gần 16, vậy phép tính đơn giản của chúng ta đúng cỡ. Một phần tư là số tròn của chúng tôi.

::: figure fig:cnt-one-tonne-of-acid {fig=t4-06-one-tonne-of-acid width=1}
Một tấn sulfuric acid từ lưu huỳnh. Các khối lượng suy ra từ phương trình và độ chuyển hoá 99,8 phần trăm. Nhiệt đứng ở phía các sản phẩm.
:::

Trong khung của @fig:cnt-one-tonne-of-acid, nhiệt đi ra, và điều đó hiếm trong các sản phẩm lớn. Ammonia, ethylene (etilen) và chlorine (clo) đều cần năng lượng, và nhà máy của chúng phải trả tiền. Ở đây năng lượng đi ra, và hoá đơn mang dấu cộng. Thường thì một người hàng xóm lấy nó trước cả tuabin. Ở Pocatello, phần lớn hơi nước sang nhà máy phosphoric acid bên cạnh, nơi phải đun cho nước bay hơi bớt, và chỉ phần còn lại làm ra điện [@heatispower2026].

Vậy hai quy tắc của nhà máy đi cùng một hướng. Hãy làm mát khí, vì nhờ thế nó đi xa hơn. Hãy làm mát nó bằng thứ đang cần nhiệt, vì nhờ thế nó trả lại tiền. Một nhà máy không có thiết bị làm mát sẽ mất cả acid *lẫn* điện.

::: check chk:a-power-station-that-makes-acid
1. Vì sao 1,9 GJ của tháp hấp thụ không làm ra được hơi nước cho tuabin?
2. Trong @fig:cnt-match-the-streams, khí phía sau tầng cuối cho 1,8 MW, còn nước nhận 1,5 MW. Giờ thì khí kết thúc ở đâu, ở 200 °C hay cao hơn?
3. Đẩy đường dưới trong @fig:cnt-slide-one-line sang phải. Thứ gì tăng lên, phần của nước làm mát, phần nhiệt phải mua, hay cả hai?
:::
