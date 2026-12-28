---
title: Những nam châm nên quên
source: content/M3-materials-chemistry/08-magnets/06-magnets-that-should-forget.md
source_hash: 2b9ae0f9
translator: agent:vi-2026-12
reviewed_by: ""
---
Cho đến giờ sắt là kẻ thua. Bây giờ công việc đổi khác, và kẻ thua thắng. Giữa nhà máy điện và ổ cắm nhà bạn có nhiều máy biến áp, và trong mỗi máy, sắt đảo chiều độ từ hoá của nó một trăm lần trong một giây. Một vật liệu biết nhớ ở đây sẽ là tai hoạ.

## Một công việc cho sắt {#sec:dom-job-for-iron}

Máy biến áp có hai cuộn dây trên cùng một lõi. Cuộn thứ nhất tạo ra một từ trường tăng giảm theo dòng điện. Lõi khuếch đại nó, vì các moment của lõi đi theo và thêm từ thông của mình vào. Cuộn thứ hai cảm thấy sự thay đổi và cho một dòng điện có điện áp khác.

Công việc này đòi gì? Một $M_\mathrm{s}$ lớn, để một lõi nhỏ mang được nhiều từ thông. Một lực kháng từ gần 0, để mỗi lần đảo chiều tốn ít. Cả hai điểm đều là sắt. Phần lớn các lõi được làm bằng loại thép có khoảng ba phần trăm silicon. Lực kháng từ của nó là 0,03 đến 0,07 kA/m [@wikipediacoercivity2026], nhỏ hơn mười nghìn lần so với một nam châm vĩnh cửu tốt.

Cũng công việc ấy, trong bộ áo khác, có mặt trong mọi bộ sạc, trong các cuộn dây nhỏ của điện thoại, và trong đầu ghi của ổ đĩa máy tính. Đầu ghi phải đảo chiều trong chớp mắt. Chiếc đĩa ở dưới nó phải nhớ trong nhiều năm. Vậy một thiết bị cần một nam châm mềm và một nam châm cứng ở cạnh nhau, cách nhau chưa đến một sợi tóc.

## Mỗi lần đảo chiều tốn bao nhiêu {#sec:dom-what-a-turn-costs}

Đi một vòng quanh vòng kín thì diện tích của nó thành nhiệt. Năm mươi vòng trong một giây biến năm mươi diện tích thành nhiệt, suốt ngày suốt đêm.

::: example ex:dom-loss (Hai cái lõi sau ổ cắm)
*Câu hỏi.* Một cái lõi 10 kg có vòng kín 100 J/m³ và làm việc ở 50 Hz. Nó toả bao nhiêu nhiệt? Một cái lõi bằng nam châm cứng thì toả bao nhiêu?

*Lõi mềm.* Thép có 7650 kg/m³ [@wikipediaelectricalsteel2026]. Vậy lõi có $10/7650 = \qty{1.31e-3}{m^3}$, và
$$ P = 100 \times \qty{1.31e-3}{} \times 50 = \qty{6.5}{} \ \text{W}. $$

*Lõi cứng.* Hãy lấy một vòng kín gần như hình chữ nhật, có 1,2 T và 900 kA/m về cả hai phía. Diện tích của nó là $4 \times 1{,}2 \times 900\,000 = \qty{4.3e6}{J/m^3}$, tức là gấp 43 000 lần.

*Nhìn lại.* Lõi mềm ấm lên. Trong lõi cứng, chỉ một vòng đã đưa vào mỗi xentimét khối 4,3 J, đủ để nóng thêm hơn một độ. Với 50 vòng trong một giây thì khỏi cần nghĩ tiếp. Mọi con số trừ khối lượng riêng đều do chúng tôi tự chọn.
:::

::: figure fig:dom-loss-in-a-core {fig=m3-08-loss-in-a-core width=1}
Nhiệt của một cái lõi 10 kg theo diện tích vòng kín của nó, với 50 và với 60 vòng trong một giây. Điểm đánh dấu là ví dụ của chúng ta.
:::

## Những lá thép mỏng {#sec:dom-thin-sheets}

Có một lượng nhiệt thứ hai mà không vòng kín nào cho thấy. Từ trường thay đổi thì gây ra dòng điện, không chỉ trong cuộn dây thứ hai. Nó cũng gây ra dòng điện trong lõi, vì sắt là kim loại. Những dòng điện này chạy vòng tròn bên trong sắt và làm nó ấm lên. Người ta gọi chúng là dòng điện xoáy.

Bạn cắt được đường đi của chúng. Hãy nhìn một cái lõi từ trên xuống. Trong một khối dày, các vòng tròn rộng. Cắt khối ấy thành những lá mỏng có lớp phủ không dẫn điện, và mỗi vòng tròn phải nằm gọn trong một lá. Nhiệt của một lá mỏng giảm theo bình phương bề dày [@wikipediaeddycurrent2026]. Mỏng đi một nửa thì nhiệt còn một phần tư.

::: figure fig:dom-thin-sheets {fig=m3-08-thin-sheets width=1}
Một khối, và cũng lượng sắt ấy cắt thành lá, nhìn dọc theo từ trường. Các dòng điện chạy vòng tròn. Trong các lá, mỗi vòng đều hẹp, và chỉ còn lại ít nhiệt.
:::

Silicon trong thép cũng làm việc ấy theo cách khác. Nó làm điện trở suất lớn gấp khoảng năm lần so với sắt tinh khiết [@wikipediaelectricalsteel2026], nên các dòng điện yếu hơn. Nó lấy đi một ít $M_\mathrm{s}$, và đổi như thế là đáng. Đây là một ví dụ hay về một tính chất được mua bằng một tính chất khác.

Trong một bộ sạc nhỏ, từ trường không đi năm mươi vòng trong một giây mà đi một trăm nghìn vòng và hơn nữa. Khó có lá thép nào đủ mỏng cho việc này. Ở đây các ferrite trở lại, lần này là loại mềm có ô mạng lập phương, họ hàng của magnetite. Chúng là oxide và hầu như không dẫn điện. $M_\mathrm{s}$ của chúng nhỏ, nhưng với từng ấy vòng thì lõi cũng có thể nhỏ.

Vậy họ ferrite có thành viên ở cả hai đầu. Loại cứng có ô mạng với một trục dài, loại mềm có ô mạng lập phương. Các nguyên tử gần như giống nhau. Tinh thể quyết định chúng hợp với việc gì.

## Ai nhận việc nào {#sec:dom-who-gets-which-job}

Đặt hai danh sách cạnh nhau thì chọn rất dễ.

| | biết nhớ: cứng | biết quên: mềm |
| --- | --- | --- |
| Lực kháng từ | trên 100 kA/m | dưới 1 kA/m |
| Vòng kín | rộng | hẹp |
| Ô mạng | một trục dễ | lập phương, nhiều hướng như nhau |
| Hạt và khuyết tật | hạt nhỏ, vách bị giữ lại | hạt lớn, ít khuyết tật |
| Công việc | loa, động cơ, chốt cửa | máy biến áp, cuộn dây, đầu ghi |

Cũng một khuyết tật ấy, ở cột trái là điều quý, ở cột phải là lỗi. Vì thế, "chất lượng tốt" không nói gì về một nam châm khi bạn chưa biết công việc của nó.

::: check chk:magnets-that-should-forget
1. Lõi của một máy biến áp kêu ù ù và ấm lên. Hãy kể hai nguồn nhiệt của nó, và một cách chữa cho mỗi nguồn.
2. Nam châm điện trên một cần cẩu nhấc một chiếc xe khỏi đống sắt vụn rồi thả nó vào máy ép. Lõi của nó cần loại sắt nào trong hai loại, và với loại kia thì chuyện gì xảy ra?
3. Cũng cái lõi ấy chạy ở 60 Hz thay cho 50 Hz, với cùng một vòng kín. Nhiệt của vòng kín thay đổi ra sao?
:::
