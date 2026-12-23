---
title: Một cuốn sổ
source: content/P3-chemical-thermodynamics/02-where-did-the-energy-go/02-one-account.md
source_hash: de94a635
translator: agent:vi-2026-12
reviewed_by: ""
---

Nước trong hai chiếc cốc có một thứ mà cả hai cách đều làm tăng như nhau. Ta gọi thứ ấy là nội năng, và ta đối xử với nó như với tiền trong một tài khoản. Tài khoản có số dư, có những khoản vào và những khoản ra. Khi một khoản đã vào rồi, không ai chỉ được vào một đồng xu trong số dư mà nói: đồng này đến bằng chuyển khoản.

## Định luật thứ nhất {#sec:acc-first-law}

::: definition def:acc-internal-energy (Nội năng) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Nội năng** $U$ của một hệ là toàn bộ năng lượng nằm bên trong ranh giới của hệ: chuyển động của các hạt, sức hút và sức đẩy giữa chúng, và năng lượng bên trong mỗi hạt. Nội năng không tính chuyển động của cả hệ trong căn phòng, cũng không tính độ cao của hệ so với sàn. Đơn vị là jun.
:::

::: law law:acc-first-law (Định luật thứ nhất của nhiệt động lực học) {lean="none: một định luật của tự nhiên; không logic nào chứng minh được rằng tự nhiên phải tuân theo nó"}
Nội năng là một hàm trạng thái. Trong một hệ kín, nó chỉ thay đổi do những gì đi qua ranh giới, dưới dạng nhiệt $q$ hoặc dưới dạng công $w$:
$$ \Delta U = q + w. $$ {#eq:acc-first-law}
Ở đây $q$ dương khi nhiệt đi vào hệ, và $w$ dương khi hệ nhận công.
:::

Tập P2 đã dùng phương trình này cho một chén trà (@eq:hea-first-law). Bây giờ hãy đọc lại nó bằng con mắt mới, vì nó nói hai điều. Câu thứ hai là cuốn sổ: không có gì mất đi, và không có gì từ hư không mà đến. Câu thứ nhất là phát hiện của Joule. Số dư thuộc về trạng thái. Bạn có thể đưa nước từ 20 °C lên 21 °C bằng cánh khuấy, bằng tấm đế nóng, hoặc mỗi thứ một nửa, và lần nào tổng $q + w$ cũng là 1045 J (@fig:acc-two-doors). Với một chất khí, bạn đã thấy điều này bằng con số ở @ex:zer-two-ways-one-state: 748 J trên cả hai đường.

::: figure fig:acc-two-doors {fig=p3-02-one-stock-two-doors width=0.98}
Một căn phòng có một kho và hai cửa. Thứ nằm trong kho không mang tên cửa nào.
:::

Hai cửa khác nhau ở chỗ nào? Nhiệt đi qua vì có chênh lệch nhiệt độ. Các hạt ở ranh giới xô vào nhau không theo trật tự nào, và năng lượng đi từ phía nóng sang phía lạnh. Công đi qua khi có thứ gì đó bị đẩy theo một hướng: một pit-tông, một cánh khuấy, một sợi dây dẫn đầy electron. Nếu bạn nhìn được ranh giới bằng đôi mắt thấy từng nguyên tử, bạn sẽ thấy hỗn loạn ở cửa này và trật tự ở cửa kia. Vào bên trong rồi thì sự khác nhau ấy không còn.

Định luật này không do logic tìm ra, và nó đã có thể sai. Nó dựa trên kinh nghiệm. Trong hơn 170 năm, chưa ai tìm thấy một cuốn sổ năng lượng nào không khớp. Lần nào sổ có vẻ hụt thì cũng là do có người quên mất một cửa.

::: remark rem:acc-only-changes (Chỉ sự thay đổi mới có con số)
Một cốc nước có bao nhiêu nội năng? Không ai hỏi câu này, và không bảng nào trả lời nó. Định luật thứ nhất chỉ nói về những thay đổi, nên số không đặt ở đâu cũng được. Các bảng số tận dụng sự tự do ấy, và ở Chương 3 chính bạn sẽ chọn số không.
:::

## Dấu cho mười sự việc {#sec:acc-ten-events}

Khoản nào cũng có dấu. Trong sách này, ta đặt dấu bằng cách đứng nhìn từ bên trong hệ: cái gì vào thì dương, cái gì ra thì âm. Nhiệt và công theo cùng một quy tắc. Các sách kĩ thuật cũ tính công mà máy *cho* là dương và viết $\Delta U = q - w$. Vật lí thì vẫn thế. Khi mở một cuốn sách khác, bạn hãy tìm dòng này trước tiên.

Cách làm có ba bước. Vẽ ranh giới. Tìm từng thứ đi qua nó. Viết dấu. Bảng sau làm việc ấy cho mười sự việc.

| Hệ | Chuyện xảy ra | $q$ | $w$ | $\Delta U$ |
| -------------------------- | ---------------------------------- | ------ | ------ | ------ |
| nước trên bếp nóng | nước ấm lên | + | 0 | + |
| nước trong thùng của Joule | cánh khuấy quay | 0 | + | + |
| một chén trà | trà nguội đi trên bàn | − | 0 | − |
| khí sau một pit-tông bị khoá | một bể nước nóng làm khí ấm lên | + | 0 | + |
| khí trong một chiếc bơm | khí bị nén nhanh | 0 | + | + |
| khí sau một pit-tông | khí nở nhanh và đẩy pit-tông | 0 | − | − |
| một viên đá trong đồ uống | đá chảy | + | $\approx 0$ | + |
| viên pin của đèn pin | đèn sáng | − | − | − |
| một người trên cầu thang | người ấy leo lên | − | − | − |
| tủ lạnh đang chạy, kể cả động cơ | tủ giữ lạnh cho sữa | − | + | 0 |

Hãy nhìn dòng cuối. Tủ lạnh lấy công của dòng điện từ ổ cắm và cho căn bếp nhiệt, một jun đổi một jun. Tính trong một giờ thì số dư của chính nó không thay đổi. Nó là một cửa hàng chứ không phải một ngân hàng.

Bảng có một cái bẫy ở hai dòng đầu. Bếp mang đến *nhiệt*, và không ai đẩy cả. Ở dòng thứ hai, nước có thể ấm lên y như thế, mà $q$ bằng không. Vậy câu "nó ấm lên" không bao giờ cho bạn biết năng lượng vào bằng cửa nào. Chỉ ranh giới mới cho biết.

## Ba cuốn sổ {#sec:acc-three-accounts}

**Một viên pin.** Trong đèn pin, viên pin đẩy các electron qua bóng đèn. Đó là công, vì lực đẩy có một hướng. Một viên pin AA mới, khi cho dòng 100 mA, dùng được khoảng 25 giờ [@energizer2018]. Với điện áp trung bình 1,2 V, công điện là
$$ w = -\qty{1.2}{V} \times \qty{0.100}{A} \times \qty{90{,}000}{s} = \qty{-10{,}800}{J}. $$
Viên pin cũng hơi ấm lên. Giả sử 1,2 kJ rời nó dưới dạng nhiệt. Khi ấy $\Delta U = -10{,}8 - 1{,}2 = \qty{-12.0}{kJ}$, như trong @fig:acc-battery. Phản ứng hoá học trong pin trả cho cả hai khoản.

::: figure fig:acc-battery {fig=p3-02-battery-account width=0.96}
Sổ của một viên pin AA trong đèn pin suốt 25 giờ. Công được ước lượng từ một đồ thị của nhà sản xuất, còn 1,2 kJ nhiệt là phỏng đoán.
:::

**Một con người.** Một người nặng 60 kg leo một tầng lầu, 3,0 m. Nâng cơ thể lên cần $60 \times 9{,}81 \times 3{,}0 = \qty{1.77}{kJ}$. Nhưng cơ bắp không hoàn hảo, và ta giả sử chỉ một phần tư những gì chúng tiêu thụ được dùng để nâng. Khi ấy sổ của cơ thể mất 7,1 kJ, trong đó 5,3 kJ ra ngoài dưới dạng nhiệt. Vì thế lên đến tầng bốn là bạn cởi áo khoác (@fig:acc-body). Con người còn thở và ăn, nên đó là một hệ mở. Với một phút trên cầu thang, ta có thể quên chuyện ấy. Với cả một ngày thì không.

::: figure fig:acc-body {fig=p3-02-body-account width=0.96}
Một tầng lầu đối với một người 60 kg. Độ cao được tính là công lên môi trường. Con số một phần tư dùng để nâng là một giả thiết.
:::

**Một chiếc quạt.** Mùa hè, một chiếc quạt chạy trong phòng đóng kín. Nó có làm mát căn phòng không? Hãy vẽ hai ranh giới (@fig:acc-fan). Quanh chiếc quạt: công điện đi vào, rồi luồng gió và động cơ ấm lại đưa nó ra. Quanh cả căn phòng: chỉ có công điện đi qua, và không có gì đi ra. Vậy không khí trong phòng *ấm lên*, bằng đúng toàn bộ điện năng mà quạt lấy. Quạt tốt cho con người, vì gió lấy nhiệt khỏi da nhanh hơn. Với một căn phòng trống thì nó chẳng ích gì.

::: figure fig:acc-fan {fig=p3-02-same-event-two-borders width=1}
Một sự việc và hai ranh giới. Chiếc quạt 40 W lấy 144 kJ trong một giờ. Sổ của chiếc quạt cân bằng chỉ sau một lúc ngắn, còn sổ của căn phòng thì không.
:::

Phần lớn các cuộc cãi nhau về năng lượng chấm dứt khi hai bên cùng vẽ ranh giới của mình ra.

## Một jun lớn đến đâu? {#sec:acc-how-large}

Bây giờ cùng một đơn vị đo được cả chất ngọt, viên pin, nước nóng lẫn việc leo cầu thang. Đó là món quà của Joule cho tất cả những ai thích so sánh. @fig:acc-one-spoon đặt vài lượng năng lượng lên một thang.

::: figure fig:acc-one-spoon {fig=p3-02-energy-of-one-spoon width=0.98}
Năm lượng năng lượng trên một thang logarit. Mỗi bước sang phải là gấp mười. Đường ăn thì được đốt cháy hoặc ăn vào [@nistsucrose2026], còn viên pin là viên pin của @fig:acc-battery.
:::

Một thìa đường, 4 g, cho 66 kJ khi phản ứng với oxygen. Chừng ấy đủ nâng một người 60 kg lên 112 m nếu tất cả biến thành công, và lên 28 m nếu chỉ một phần tư. Nhấc một cuốn sách lên giá tốn mười jun. Một thìa nhỏ nước nóng, 5 g, khi nguội đi 40 °C cho nhiều gấp tám mươi lần. Hoá học và hơi ấm là những khoản lớn, còn nâng đồ là một khoản nhỏ. Vì vậy chẳng lạ gì khi mãi đến những năm 1840 người ta mới thấy rằng cả ba tính được bằng cùng một đơn vị.

::: check chk:one-account
1. Một chất khí nhận 500 J nhiệt và đẩy pit-tông của nó bằng 200 J công. Tìm $q$, $w$ và $\Delta U$.
2. Một chất khí thứ hai cũng có $\Delta U = \qty{+300}{J}$. Bạn có được kết luận rằng nó đã nhận 500 J nhiệt không?
3. Trong mỗi dòng của bảng dưới đây, cửa nào đã được dùng, và với dấu nào?
4. Một chiếc phích đựng trà lạnh bị lắc mạnh một lúc. Hãy cho biết dấu của $q$, $w$ và $\Delta U$.
5. "Tủ lạnh làm ra cái lạnh." Hãy viết lại câu này sao cho khớp sổ.
6. Một chiếc điện thoại đang sạc thì ấm lên. Với chiếc điện thoại, $w$ và $q$ có dấu gì, và cái nào lớn hơn?
:::

| Dùng cho câu 3: hệ | Chuyện xảy ra |
| ---------------------------- | ---------------------------------------- |
| một cái đinh | có người lấy búa đập vào nó, và nó ấm lên |
| một hạt đậu đông lạnh | nó tan đá trong bàn tay |
| không khí trong một quả bóng bay | quả bóng nằm dưới nắng và to ra |
| đường và oxygen trong một bình thép kín của phòng thí nghiệm, có nước bao quanh | đường cháy, và nước ấm lên |

Cuốn sổ đã mở, và khoản nào cũng có dấu. Cho đến giờ, công là do cánh khuấy và dây dẫn làm. Trong hoá học, công thường do một chất khí nở ra hoặc co lại. Chừng ấy là bao nhiêu?
