---
title: Một dây chuyền trong ống
source: content/T4-industrial-chemistry/09-cracking/01-a-chain-in-a-tube.md
source_hash: ee71841b
translator: agent:vi-2026-12
reviewed_by: ""
---

Ethane (etan) là một phân tử tẻ nhạt. Nó có hai nguyên tử carbon và sáu nguyên tử hydrogen (hiđro), và không chỗ nào của nó mời gọi ai phản ứng. Trong lò cracking hơi nước không có chất xúc tác nào giúp sức, và trong ống không có không khí. Chỉ có nhiệt. Nhiệt làm được gì với một phân tử chẳng có ai để trò chuyện?

## Liên kết nào chịu thua trước? {#sec:crk-weak-bond}

Nhiệt có thể lắc phân tử cho đến khi một liên kết đứt. Ethane có hai loại liên kết, và giá của chúng không bằng nhau.

| Liên kết | Năng lượng để cắt đồng đều, kJ/mol |
| --- | ---: |
| $\ce{H3C-CH3}$ trong ethane | 377 |
| $\ce{C2H5-H}$ trong ethane | 423 |
| $\ce{CH3-H}$ trong methane (metan) | 439 |
| $\ce{H-H}$ trong hydrogen | 436 |

Các con số ứng với 25 °C [@blanksby2003]. Trong ethane, liên kết rẻ nhất là liên kết giữa hai nguyên tử carbon. Vậy phân tử *không* bắt đầu bằng việc mất hydrogen, dù phương trình của nhà máy trông như thế. Nó đứt ở giữa (@fig:crk-ethane-breaks).

::: figure fig:crk-ethane-breaks {fig=t4-09-ethane-breaks width=1}
Khởi đầu. Liên kết 377 kJ/mol đứt đồng đều, và mỗi nguyên tử carbon giữ một electron của cặp. Hai mũi tên nửa đầu chỉ hai electron ấy.
:::

Hai gốc methyl văng ra xa nhau. Đó là một sự đứt đồng đều như trong Tập O1 (@def:rad-homolysis), chỉ khác là ở đấy ánh sáng làm việc này, còn ở đây là nhiệt.

377 kJ/mol là một cái giá cao. Ở 25 °C hầu như không phân tử nào trả nổi. Ở 850 °C, thỉnh thoảng có vài phân tử trả được, và vài phân tử là đủ. Bước tiếp theo cho biết vì sao.

## Một vòng, một ethene {#sec:crk-chain}

Gốc methyl thiếu một electron, và quanh nó toàn là ethane. Vì thế nó lấy một nguyên tử hydrogen của phân tử ethane bên cạnh. Nó đi ra dưới dạng methane, và một gốc ethyl ở lại:

$$\ce{CH3^. + C2H6 -> CH4 + C2H5^.}$$

Mỗi gốc methyl chỉ làm việc này một lần. Bây giờ gốc ethyl mở đầu phần đáng kể nhất (@fig:crk-chain-of-ethane).

::: figure fig:crk-chain-of-ethane {fig=t4-09-chain-of-ethane width=1 interactive=chain-step-by-step}
Hai bước lặp đi lặp lại. Ở bước 1, gốc ethyl cắt một liên kết nằm *cạnh* nguyên tử carbon có electron độc thân, và ethene ra đời. Ở bước 2, nguyên tử hydrogen lấy một hydrogen của một phân tử ethane mới, và gốc ethyl trở lại.
:::

*Bước 1.* Gốc ethyl buông một nguyên tử hydrogen. Nó không mất nguyên tử ấy ở carbon có electron độc thân, mà ở carbon bên cạnh:

$$\ce{C2H5^. -> C2H4 + H^.}$$

Một electron của liên kết C−H ghép đôi với electron độc thân, và thế là có liên kết thứ hai của ethene (etilen). Electron kia ra đi cùng nguyên tử hydrogen. Hãy nhìn ba mũi tên nửa đầu trong hình, và kiểm tra xem ở bên phải bạn có tìm lại được đủ ba electron không.

*Bước 2.* Nguyên tử hydrogen nhỏ, nhanh và không có bạn ghép đôi. Nó lấy một hydrogen của phân tử ethane bên cạnh:

$$\ce{H^. + C2H6 -> H2 + C2H5^.}$$

Thế là lại có một gốc ethyl. Hãy cộng hai bước lại, và gạch đi những gì có mặt ở cả hai vế. Phần còn lại chính là phương trình của nhà máy: một ethane đã thành một ethene và một hydrogen. Trong vòng này không có liên kết nào giữa hai nguyên tử *carbon* bị đứt. Việc đó chỉ xảy ra một lần, lúc khởi đầu.

> **Đứt ở bên cạnh, không đứt ngay tại chỗ.** Một gốc carbon cắt liên kết nằm cách electron độc thân của nó một chỗ. Việc ấy cho một liên kết đôi và một gốc nhỏ hơn. Chỉ một quy tắc này giải thích được phần lớn các sản phẩm của lò cracking.

::: example ex:crk-the-hills (Mỗi bước tốn bao nhiêu?)
*Câu hỏi.* Bảng các liên kết cho ta năng lượng của từng bước. Bước nào là bước khó? Cộng các bước lại có ra nhiệt của phản ứng, 136,9 kJ/mol, hay không?

*Kế hoạch.* Năng lượng của một bước bằng phần nó cắt trừ đi phần nó tạo ra.

*Bước 2.* Bước này cắt một liên kết C−H của ethane và tạo một liên kết H−H: $423 - 436 = -13$ kJ/mol. Việc này dễ.

*Gốc methyl.* Nó cắt cùng liên kết C−H ấy và tạo một liên kết trong methane: $423 - 439 = -16$ kJ/mol. Việc này cũng dễ.

*Bước 1.* Chúng ta không có năng lượng liên kết cho nguyên tử hydrogen rời khỏi một *gốc ethyl*. Nhưng cả vòng phải cho ra 137, dù đi đường nào. Vậy bước 1 tốn $137 - (-13) = 150$ kJ/mol.

*Nhìn lại.* Lúc khởi đầu tốn 377, còn bước khó của vòng chỉ tốn 150. Lấy hydrogen của ethane tốn 423, lấy hydrogen của gốc ethyl tốn 150, dù cả hai đều là liên kết C−H. Phần chênh lệch là liên kết thứ hai của ethene, được tạo ra trong cùng khoảnh khắc ấy. Mọi con số ở đây đều ứng với 25 °C.
:::

Vậy dây chuyền là một con đường đi *vòng quanh* ngọn đồi. Muốn xé ethane liền một lúc thì phải trả giá cho cả những liên kết trọn vẹn. Dây chuyền trả 377 một lần, rồi sau đó trả 150 cho mỗi ethene.

> **Tên gọi của toàn bộ việc này.** Hydrocarbon nặng hoặc nhẹ, một ít hơi nước, nhiệt độ cao, thời gian ngắn và không có chất xúc tác: đó là cracking hơi nước.

::: definition def:crk-steam-cracking (Cracking hơi nước) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Cracking hơi nước** là việc dùng nhiệt, không có chất xúc tác, để bẻ các hydrocarbon thành những phân tử nhỏ hơn có liên kết đôi, trong một khí được làm loãng bằng hơi nước. Khí đi qua các ống trong một lò ở khoảng 750 đến 900 °C, và được làm nguội lại sau một phần của giây. Các bước của nó là những dây chuyền gốc tự do.
:::

## Hai gốc tự do gặp nhau {#sec:crk-ends}

Một dây chuyền chạy cho đến khi hai gốc tự do gặp nhau. Lúc đó hai electron độc thân của chúng thành một cặp. @fig:crk-ways-to-end có ba cuộc gặp quan trọng nhất.

::: figure fig:crk-ways-to-end {fig=t4-09-ways-to-end width=1}
Ba cách kết thúc. Hai gốc ethyl nối thành butane (butan). Một gốc methyl và một gốc ethyl nối thành propane (propan). Hoặc một gốc ethyl lấy một nguyên tử hydrogen của gốc kia, và cả hai thành phân tử thường.
:::

Cách thứ ba có một chỗ lạ. Ở đó không có gì nối với nhau. Một gốc lấy của gốc kia thứ nó cần, và ra ngoài là ethane và ethene. Với dây chuyền thì cũng như nhau: mất hai gốc tự do.

Một dây chuyền quay bao nhiêu vòng trước khi kết thúc? Một bảng sản phẩm cho ta gợi ý.

::: example ex:crk-turns-for-a-start (Một lần khởi đầu cho bao nhiêu ethene?)
*Câu hỏi.* Từ 100 g ethane, một nhà máy cuối cùng được 76 g ethene và 6 g methane [@doeethylene2000]. Điều này nói gì về độ dài của dây chuyền?

*Kế hoạch.* Mỗi lần khởi đầu cho hai gốc methyl, và phần lớn các gốc này đi ra dưới dạng methane. Vậy methane đếm số lần khởi đầu, còn ethene đếm số vòng.

*Các con số.* 76 g ethene là $76/28{,}05 = 2{,}71$ mol. 6 g methane là $6/16{,}04 = 0{,}37$ mol. Nếu mọi methane đều từ các lần khởi đầu mà ra thì có $0{,}37/2 = 0{,}19$ mol lần khởi đầu.

*Câu trả lời.* $2{,}71/0{,}19 = 14$. Với mỗi lần khởi đầu có ít nhất khoảng 14 vòng.

*Nhìn lại.* Vì sao "ít nhất"? Những phân tử lớn hơn trong khí cũng bị cracking, và chúng cho methane mà không cần một lần khởi đầu kiểu này. Khi ấy ít lần khởi đầu hơn đã làm ra nhiều vòng hơn, và dây chuyền dài hơn. Tập P4 gọi con số này là *độ dài dây chuyền* (@def:whl-chain-length).
:::

Cũng ý ấy giải thích điều bất ngờ đầu tiên của bảng: vì sao ethane lại cho ra methane? Methane là phần còn lại của các *lần khởi đầu*. Nó là tờ biên lai cho những liên kết giữa hai nguyên tử carbon đã đứt.

::: figure fig:crk-check-which-bond {fig=t4-09-check-which-bond width=0.92}
Cho câu hỏi 3. Butane với ba liên kết giữa các nguyên tử carbon.
:::

::: check chk:a-chain-in-a-tube
1. Ethene được tạo ra ở bước nào, và bước ấy còn cho ra gì nữa?
2. Có người nói: "Ethane mất hai nguyên tử hydrogen, vậy một liên kết C−H đứt trước." Sai ở đâu?
3. Butane nóng lên (@fig:crk-check-which-bond). Liên kết C−C hay liên kết C−H đứt trước? Liên kết ở giữa cho ra hai gốc nào, và một liên kết ở đầu mạch cho ra hai gốc nào?
4. Một gốc propyl có electron độc thân ở carbon *đầu mạch*: $\ce{CH3-CH2-CH2^.}$. Liên kết nào nằm cách electron ấy một chỗ, và khi nó đứt thì hai sản phẩm là gì?
:::
