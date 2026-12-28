---
title: Ba bước, ba lượng nhiệt
source: content/T4-industrial-chemistry/06-sulfuric-acid/02-three-steps-three-heats.md
source_hash: d062e9fc
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nhà máy làm 2000 tấn acid mỗi ngày thì đốt 650 tấn lưu huỳnh. Một nhà máy nhiệt điện chạy than hẳn sẽ mừng nếu có ngọn lửa như thế. Nhà máy acid làm gì với chừng ấy nhiệt?

## Dây chuyền {#sec:cnt-the-line}

Lưu huỳnh nóng chảy ở trên nhiệt độ sôi của nước một chút, nên nó đến nhà máy dưới dạng chất lỏng. Người ta đốt nó trong không khí khô. Khí rời ngọn lửa với khoảng 10 phần trăm sulfur dioxide, và trong khí vẫn còn một ít oxygen. Rồi nó chạy qua chất xúc tác, và dioxide thành *sulfur trioxide* (lưu huỳnh trioxit). Ở bước cuối, trioxide gặp nước và thành acid. Cả ba chất đều nguy hiểm: dioxide làm hại đường thở, trioxide và acid làm bỏng da và mắt [@epaso22026; @njsulfurtrioxide2008; @njsulfuricacid2016].

::: figure fig:cnt-three-steps {fig=t4-06-three-steps width=1}
Dây chuyền với ba bước của nó. Dưới mỗi bước là lượng nhiệt đi ra cho một mol lưu huỳnh. Lưu huỳnh, không khí và nước đi vào. Acid, nhiệt và một dòng khí gần như sạch đi ra.
:::

::: definition def:cnt-contact-process (Quá trình tiếp xúc) {lean="none: đây là tên gọi một cách làm ra một chất"}
**Quá trình tiếp xúc** làm ra sulfuric acid qua ba bước. Sulfur dioxide được làm ra, nó nhận thêm một nguyên tử oxygen khi tiếp xúc với một chất xúc tác rắn, rồi trioxide cùng với nước đi vào acid.
:::

Bước thứ nhất chỉ cần khi nhà máy bắt đầu từ lưu huỳnh. Ở phía sau một lò luyện đồng thì đã có sẵn dioxide. Khi ấy phải làm sạch bụi và arsenic cho nó, pha nó với không khí theo đúng tỉ lệ, và thiếu mất một phần nhiệt của ngọn lửa.

Ba bước này có gì chung? Không bước nào phải đẩy. Không bước nào cần nhiên liệu hay dòng điện, và không có sản phẩm phụ. Toàn bộ lưu huỳnh phải nằm lại trong acid. Nói theo Tập T3 thì hiệu suất nguyên tử là 100 phần trăm. Trông nó như quá trình dễ nhất của cả tập này. Vậy vì sao nó cần một cái tháp cao và một dãy thiết bị làm mát? Lí do là nhiệt.

## Đếm số nhiệt {#sec:cnt-count-the-heat}

::: example ex:cnt-heat (Bao nhiêu nhiệt đi kèm một tấn acid?)
Lấy 32 kg lưu huỳnh, tức một kilômol. Các lượng nhiệt của @eq:sul-road tính cho một mol, nên tính theo megajun cho một kilômol thì chúng có cùng những con số ấy.

| Bước | Nhiệt, MJ | Phần |
| :-- | --: | --: |
| lưu huỳnh cháy thành dioxide | 297 | 56 % |
| dioxide thành trioxide | 99 | 19 % |
| trioxide gặp nước | 132 | 25 % |
| cộng lại | 528 | 100 % |

*Một tấn acid* là 10,2 kmol. Nó đem đến $528\times10{,}2 = 5390$ MJ, tức 5,4 GJ.

*Một nhà máy 2000 tấn mỗi ngày* cho $2000\times5{,}4 = 10{\,}800$ GJ trong một ngày. Một ngày có 86 400 giây, vậy đó là 125 MW.

*Nhìn lại.* Một ấm đun nước bằng điện lấy 2 kW. Nhà máy cho lượng nhiệt bằng 60 000 cái ấm không bao giờ tắt. Và nó không cần nhiên liệu nào cho việc ấy, vì chính lưu huỳnh là nhiên liệu.
:::

5,4 GJ bằng lượng nhiệt mà 120 kg xăng cho. Vậy mỗi tấn acid đi kèm với nhiệt của ba bình xăng xe hơi. Số nhiệt này phải đi đâu đó, từng giây một, nếu không nhà máy cứ nóng lên cho đến khi có thứ gì đó hỏng. Đó là việc thứ nhất của một thiết bị làm mát ở đây. Việc thứ hai thú vị hơn, và nó đến ở @sec:cnt-beds-and-coolers.

::: figure fig:cnt-check-which-step {fig=t4-06-check-which-step width=1}
Cho câu hỏi thứ nhất ở dưới. Ba cái nồi, và nhiệt của một tấn acid. Nồi nào là của bước nào?
:::

## Khí nóng thì chưa phải là chuyện phiền {#sec:cnt-hot-gas}

Khí nóng đến bao nhiêu? Hãy hỏi như bạn đã hỏi với một ngọn lửa (@def:enr-flame-temperature). Toàn bộ nhiệt ở lại trong khí, mà khí phần lớn là nitơ của không khí. Một mol dioxide nằm trong 10 mol khí, và một mol khí này nhận khoảng 33 J cho mỗi kelvin. Vậy khí ấm thêm
$$ \frac{\qty{296800}{J}}{10\times\qty{33}{J/K}} = \qty{900}{K} . $$
Nó rời ngọn lửa ở trên 900 °C. Nếu ít không khí hơn thì còn nóng hơn nữa.

Giờ hãy nhìn bước tiếp theo. Nó cũng toả nhiệt, bằng một phần ba của bước đầu. Cứ thế mà cho khí đi tiếp thì nó đến nơi nóng quá mức. Bước ấy không được phép chạy ở 900 °C, mà cũng không chạy nổi. Mục sau cho thấy vì sao. Bởi thế, giữa ngọn lửa và chất xúc tác có một nồi hơi. Khí trao nhiệt của mình cho nước, và đến chất xúc tác ở 420 °C. Nhà máy chưa làm ra giọt acid nào mà đã làm ra hơi nước.

::: check chk:three-steps-three-heats
1. Trong @fig:cnt-check-which-step, nồi nào là của ngọn lửa, nồi nào của chất xúc tác và nồi nào của nước?
2. Một nhà máy luyện đồng gửi sulfur dioxide sang nhà máy acid của mình. Nhà máy acid thiếu phần nào trong 5,4 GJ, và phần ấy đã đi đâu?
3. Ngọn lửa nhận gấp đôi không khí, còn lưu huỳnh giữ nguyên. Nhiệt độ của khí thay đổi ra sao, và nhiệt của nó thay đổi ra sao?
:::
