---
title: Một trăm lần phân tích
source: content/F3-measurement-and-statistics-for-chemists/03-scatter/01-one-hundred-analyses.md
source_hash: dd9b1b39
translator: agent:vi-2026-12
reviewed_by: ""
---

Một bảng 100 con số thì khó nhìn. Bạn đọc vài số, và đến hàng thứ ba đã quên hàng đầu. Vậy hãy làm như với một đống đồng xu: phân loại, rồi xếp những đồng giống nhau thành chồng. @fig:sca-dots-and-bars (a) có một chấm cho mỗi kết quả của thanh kim loại. Các kết quả bằng nhau đứng chồng lên nhau.

::: figure fig:sca-dots-and-bars {fig=f3-03-dots-and-bars width=1}
Cùng 100 kết quả, vẽ hai lần. (a) Mỗi chấm là một lần phân tích. (b) Mỗi cột cao bằng chồng chấm của nó, và con số phía trên là số chấm. Ngăn rộng 0,001 phần trăm. Số liệu: [@youden1984, Table 6].
:::

Bây giờ thì có cái để nhìn. Các kết quả không trải đều từ thấp nhất đến cao nhất. Chúng dồn lại quanh 0,068 phần trăm và thưa dần về hai phía. Một kết quả đứng riêng ra.

Các cột của @fig:sca-dots-and-bars (b) nói đúng điều đó mà tốn ít mực hơn. Một cột rộng bao nhiêu? Nhà hoá học ghi ba chữ số thập phân. Vì vậy kết quả 0,068 có thể là bất cứ giá trị nào từ 0,0675 đến 0,0685 phần trăm, và cột phủ đúng khoảng này. Một khoảng như thế gọi là một [ngăn]{.idx}; sách ở trường gọi là một nhóm. Các ngăn đứng sát nhau, không hở chỗ nào, vì lượng magnesium cũng không có chỗ hở. Chỉ có cách ghi là đi từng bước.

::: definition def:sca-histogram (Biểu đồ tần số) {lean="none: một định nghĩa, không có gì để chứng minh"}
Chia khoảng của các số đọc thành những ngăn sát nhau và không đè lên nhau. Đếm số đọc trong mỗi ngăn. **Biểu đồ tần số** có một cột cho mỗi ngăn. Khi mọi ngăn rộng bằng nhau, chiều cao của cột là số đếm của ngăn.
:::

Định nghĩa nói đến các ngăn rộng bằng nhau. Nếu không bằng nhau, một ngăn rộng sẽ bắt được nhiều số đọc hơn chỉ vì nó rộng, và cột của nó trông quá quan trọng. Trong sách này, mọi ngăn của một hình đều rộng bằng nhau.

## Hình dáng nói lên điều gì {#sec:sca-what-the-shape-tells}

Bạn có thể đếm bằng các cột. Ở @fig:sca-counts-of-magnesium, năm cột sẫm, từ 0,066 đến 0,070 phần trăm, giữ 65 trong 100 kết quả. Bên trái chúng có 21 kết quả, bên phải có 14. Vì mọi cột rộng bằng nhau, phần diện tích sẫm cũng bằng 65 phần trăm toàn bộ diện tích. Trong biểu đồ tần số, tỉ phần của số đọc chính là tỉ phần của diện tích.

::: figure fig:sca-counts-of-magnesium {fig=f3-03-counts-of-magnesium width=0.8}
Hai phần ba số kết quả nằm trong một khoảng hẹp. Năm cột sẫm, từ 0,066 đến 0,070 phần trăm, giữ 65 kết quả. Ngăn rộng 0,001 phần trăm. Số liệu: [@youden1984, Table 6].
:::

Tỉ phần này đáng giá hơn giá trị hay gặp nhất. Giả sử nhà hoá học phân tích thanh này thêm một lần nữa, theo cùng một cách. Không ai nói được kết quả sẽ là bao nhiêu. Nhưng bạn có thể đánh cược: cứ khoảng ba lần thì hai lần kết quả nằm từ 0,066 đến 0,070 phần trăm. Đó là một câu nói về đám đông, và đám đông thì vững, dù từng kết quả thì không.

Cần bao nhiêu kết quả thì đám đông mới hiện ra? @fig:sca-growing-histogram xếp chúng lên lần lượt. Sau mười kết quả hầu như chưa có hình dáng gì. Bốn giá trị dẫn đầu, mỗi giá trị có hai kết quả. Sau 30 kết quả thì có một đống gồ ghề với hai ngọn đồi. Có lẽ bạn sẽ đi tìm lí do cho ngọn đồi thứ hai, ở gần 0,071. Sau 100 kết quả thì ngọn đồi ấy biến mất.

::: figure fig:sca-growing-histogram {fig=f3-03-growing-histogram width=1 interactive=growing-histogram}
Một hình dáng hiện ra từ từ. Các kết quả được thêm vào theo từng điểm, hai kết quả của một điểm đi cùng nhau, và ô nâu đỏ là kết quả vừa đến sau cùng. Thang ở bên cạnh thay đổi từ hình này sang hình khác. Ngăn rộng 0,001 phần trăm. Số liệu: [@youden1984, Table 6].
:::

Hãy nhớ điều này khi bạn nhìn biểu đồ của chính mình. Số đọc ít thì chỗ lồi chỗ lõm tự nhiên mà có. Một ngọn đồi dựng trên năm số đọc có thể biến mất sau năm mươi số đọc tiếp theo.

## Một ngăn giấu đi điều gì {#sec:sca-what-a-bin-hides}

Chia ngăn thế nào là do bạn chọn, và hình phụ thuộc vào lựa chọn ấy. @fig:sca-three-bins vẽ cùng 100 kết quả với ba bề rộng.

::: figure fig:sca-three-bins {fig=f3-03-three-bins width=1}
Một bộ kết quả và ba câu chuyện. (a) Bề rộng bằng chữ số cuối của số đọc. (b) Rộng gấp ba: hai cột cao nhất có 37 kết quả mỗi cột. (c) Rộng gấp mười: 79, 20 và 1. Số liệu: [@youden1984, Table 6].
:::

Ở (c), ngọn đồi đã mất. Bạn thấy phần lớn kết quả nằm dưới 0,0695 phần trăm, và gần như chỉ có thế. Mọi điều xảy ra bên trong một ngăn đều mất, vì cột chỉ đếm rồi quên. Kết quả lẻ loi 0,082 cũng thành một cột nhỏ vô hại ở mép. Ở (b), ngọn đồi còn đó, nhưng đỉnh của nó bằng phẳng. Có thật vậy không? Hãy dời các mép ngăn xuống 0,001 phần trăm và giữ nguyên bề rộng. Bây giờ các số đếm là 6, 28, 45, 15, 4, 1, 0 và 1, và đỉnh nhọn lên. Cái đỉnh phẳng là do các mép ngăn, không phải do kim loại (@fig:sca-shifted-edges).

::: figure fig:sca-shifted-edges {fig=f3-03-shifted-edges width=1}
Cùng các kết quả và cùng bề rộng ngăn, 0,003 phần trăm. Ở (b) mỗi mép thấp hơn ở (a) 0,001 phần trăm, và đỉnh phẳng thành đỉnh nhọn. Số liệu: [@youden1984, Table 6].
:::

Còn nếu ngăn mịn hơn cả số đọc thì sao? Với bề rộng 0,0005 phần trăm, cứ hai ngăn thì một ngăn trống, vì không kết quả nào có chữ số thập phân thứ tư. Hình sẽ trông như cái lược. Nó cho thấy nhà hoá học làm tròn thế nào, và không cho biết gì về thanh kim loại.

Vì vậy, với sách này, ba quy tắc là đủ.

- Không ngăn nào hẹp hơn chữ số cuối của số đọc.
- Thử hai hoặc ba bề rộng, và dời các mép một lần. Chỉ tin cái gì còn lại.
- Ghi bề rộng của ngăn trong lời chú thích hình.

Với thanh kim loại của ta thì cái gì còn lại? Một ngọn đồi, ở gần 0,068 phần trăm. Nó thoải xuống cả hai phía trong khoảng 0,006 phần trăm. Và một kết quả nằm tít ngoài, ở 0,082, dù chia ngăn thế nào. Kết quả kia ở cùng điểm ấy là 0,072, và Youden cho rằng nhà hoá học đọc nhầm máy thì dễ xảy ra hơn là riêng điểm này giàu magnesium [@youden1984, page 43]. Ngày nay không ai kiểm tra được nữa. Chương 10 nói về những giá trị lẻ loi như thế, và cho đến lúc ấy ta giữ nó trong mọi tổng.

::: check chk:one-hundred-analyses
1. Trong 100 kết quả, có bao nhiêu kết quả từ 0,064 phần trăm trở xuống? Dùng các con số trong @fig:sca-dots-and-bars.
2. Một cái cân chỉ hiện số gam nguyên. Bạn cân 40 quả trứng và vẽ các ngăn rộng nửa gam. Hình ấy sai ở đâu?
3. Sau 30 kết quả, @fig:sca-growing-histogram có ngọn đồi thứ hai ở 0,071 phần trăm. Hãy nêu một lí do để không tin nó.
4. Trong một hình, hai ngăn được gộp thành một ngăn rộng gấp đôi, và cột của nó cao bằng tổng hai số đếm. Vì sao mắt bị đánh lừa?
:::

Bạn đã có một bức hình của độ phân tán. Nhưng một bức hình thì không vừa trên cái nhãn, và hai bức hình thì khó so với nhau. Có con số nào nói được ngọn đồi rộng bao nhiêu không?
