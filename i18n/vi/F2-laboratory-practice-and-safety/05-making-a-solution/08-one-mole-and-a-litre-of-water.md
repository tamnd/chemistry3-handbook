---
title: Một mol và một lít nước
source: content/F2-laboratory-practice-and-safety/05-making-a-solution/08-one-mole-and-a-litre-of-water.md
source_hash: e7b17d6e
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần một máy tính có phần mềm bảng tính, hoặc một cây bút chì và một máy tính bỏ túi. Chưa có người nào làm thử trang này. Các con số ở phần "So sánh" là do một chương trình tính ra.

## Câu hỏi

"Lấy một mol đường và một lít nước." Tập P2 đã tính xem bạn được gì: 0,83 mol/L chứ không phải 1. Ít đường thì sai ít, nhiều đường thì sai nhiều. Sai số lớn lên thế nào? Và có quy tắc nào đủ ngắn để nhớ, để bạn chữa được công thức pha ngay trong đầu không?

::: lab lab:mak-syrup (Một mol và một lít nước) {kind=data data=sugar-densities}

Năm 1914, Cục Tiêu chuẩn Hoa Kỳ in bảng khối lượng riêng của dung dịch đường, cho tất cả những người mua bán đường [@nbs1914, Table 19]. Các con số ấy bắt nguồn từ những phép đo của F. Plato. Đây là mười bốn số trong đó, ở 20 °C. Phần đường tính bằng phần trăm khối lượng.

| Đường, % | Khối lượng riêng, g/mL | Đường, % | Khối lượng riêng, g/mL |
| --- | --- | --- | --- |
| 0 | 0,998234 | 35 | 1,151275 |
| 5 | 1,017854 | 40 | 1,176447 |
| 10 | 1,038143 | 45 | 1,202540 |
| 15 | 1,059165 | 50 | 1,229567 |
| 20 | 1,080959 | 55 | 1,257535 |
| 25 | 1,103557 | 60 | 1,286456 |
| 30 | 1,126984 | 65 | 1,316334 |

Ở nhiệt độ này, một lít nước nặng 998,2 g, và một mol đường là 342,3 g. Thư mục `data/F2/sugar-densities/` của sách này có các con số ấy dưới dạng tệp. Chúng tôi lấy chúng từ trang in theo hai cách, bằng mắt và bằng một chương trình, và đã so bảy số trong đó với một bảng khác của cùng Cục ấy [@snyder1929].

**Việc của bạn.**

1. **Bao nhiêu đường?** Bạn có một lít nước và muốn một dung dịch chứa $w$ phần trăm đường. Hãy chứng tỏ rằng bạn cần khối lượng $m = \qty{998.2}{g} \times w/(100 - w)$. Tính nó cho mọi hàng.
2. **Lớn bao nhiêu?** Tính khối lượng của dung dịch, rồi dùng khối lượng riêng để tính thể tích $V$ của nó.
3. **Hai nồng độ.** Chia lượng đường cho một lít, như công thức pha cẩu thả vẫn làm. Rồi chia nó cho $V$, như định nghĩa nói. Vẽ cả hai theo khối lượng đường.
4. **Sai bao nhiêu?** Dung dịch loãng hơn bao nhiêu phần trăm so với điều mà công thức cẩu thả tưởng? Hãy vẽ con số này theo nồng độ cẩu thả.
5. **Chỗ của một gam.** Ở mỗi hàng, một lít nước đã tăng thêm bao nhiêu mililít? Chia số ấy cho khối lượng đường. Bạn nhận thấy điều gì?
6. **Quy tắc.** Viết $V$ bằng con số bạn tìm được ở bước 5. Phải lấy bao nhiêu nước thay cho một lít, để một mol đường cho đúng 1,00 mol/L?

:::

## So sánh

Hãy tự làm xong phần của bạn trước.

- **Đường và thể tích.** @fig:mak-lab-syrup có đủ các hàng. Dung dịch có khối lượng $m/w \times 100$, và nước trong đó là phần $100 - w$ của nó. Giải ra $m$ thì bạn có công thức. Đây là vài hàng:

| Đường, % | Khối lượng đường, g | Thể tích, mL | Cẩu thả, mol/L | Thật, mol/L |
| --- | --- | --- | --- | --- |
| 5 | 52,5 | 1032 | 0,153 | 0,149 |
| 15 | 176,2 | 1109 | 0,515 | 0,464 |
| 25 | 332,7 | 1206 | 0,972 | 0,806 |
| 35 | 537,5 | 1334 | 1,570 | 1,177 |
| 45 | 816,7 | 1509 | 2,386 | 1,581 |
| 55 | 1220 | 1764 | 3,564 | 2,021 |
| 65 | 1854 | 2167 | 5,416 | 2,500 |

::: figure fig:mak-lab-syrup {fig=f2-05-lab-syrup width=1}
Một lít nước và càng lúc càng nhiều đường. Bên trái: điều công thức cẩu thả tưởng, và điều có thật. Bên phải: dung dịch loãng hơn bao nhiêu. Đường cong là quy tắc của bước 6, và các chấm lấy từ bảng năm 1914. Dấu chữ thập là một mol muối.
:::

- **Sai bao nhiêu.** Sai số bắt đầu ở 3 phần trăm và lên đến 54 phần trăm, ở bên phải của hình. Tỉ số giữa hai nồng độ chính là thể tích tính bằng lít, không có gì khác. Ở hàng cuối, thể tích đã hơn gấp đôi, nên dung dịch chỉ còn chưa đến một nửa độ đặc.
- **Chỗ của một gam.** Một gam đường làm nước tăng thêm 0,616 mL ở hàng đầu và 0,629 mL ở hàng cuối. Đây là điều bất ngờ của bảng này. Từ trà nhạt đến si rô sánh, gam nào cũng chiếm chỗ gần như nhau. Một mol chiếm khoảng 0,21 L.
- **Quy tắc.** Vậy $V \approx \qty{1000}{mL} + \qty{0.62}{mL/g} \times m$. Muốn có đúng một lít, bạn bớt đi lượng nước bằng chỗ mà đường chiếm, $0{,}62 \times 342 = 212$ mL. Như thế còn 788 mL nước. Cái bảng cũng cho đúng con số ấy, nếu bạn tìm hàng mà một lít chứa 342,3 g. Nó nằm giữa 30 và 35 phần trăm.

Với muối thì công thức ấy sai ít hơn. Một mol sodium chloride làm một lít nước tăng thêm 18 mL, nên dung dịch loãng hơn 1,8 phần trăm [@rogers1982, Table A-4]. Một mol muối chỉ nặng bằng một phần sáu một mol đường, và các ion của nó kéo nước lại sát quanh mình.

**Bạn kết luận được gì?** Bạn chữa được công thức nếu biết chất tan chiếm bao nhiêu chỗ. Nhưng với mỗi chất tan mới, bạn lại cần một bảng như bảng này. Chiếc bình với cái vạch của nó thì chẳng cần bảng nào. Nó không hỏi chất tan chiếm bao nhiêu chỗ, và người ta làm ra nó chỉ vì lí do ấy.

## Thay đổi một điều

- Hãy đọc quy tắc theo chiều ngược lại. Một thứ si rô có nồng độ 2,00 mol/L. Trong một lít si rô ấy có bao nhiêu đường, và bao nhiêu nước? Quy tắc cho 685 g và 575 mL.
- Nếu một gam đường chiếm 0,62 mL trong nước thì đường nguyên chất có khối lượng riêng bao nhiêu? Hãy tra khối lượng riêng của tinh thể đường. Đường chiếm nhiều chỗ hơn khi ở trong tinh thể hay khi ở trong nước? Với 1,59 g/mL của PubChem [@pubchem2026], chúng tôi được 0,63 mL trong tinh thể, nên gần như không khác gì nhau.
- Nhà bếp đong bằng cốc. Hãy lấy một cốc đường và một cốc nước, rồi tìm xem bạn cần biết những gì để tính nồng độ. Bao nhiêu điều trong số đó tìm được bằng cân nhà bếp?
