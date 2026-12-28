---
title: Mặt phẳng mang ba con số
source: content/M2-solid-state-chemistry/01-cubes-from-a-salt-shaker/06-planes-with-three-numbers.md
source_hash: a5b3c21e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một hạt muối có mặt trên, mặt trước và mặt bên. Một tinh thể to bằng bàn tay bạn có thể có ba mươi mặt, và mỗi mặt cần một cái tên mà ai cũng hiểu. Ý tưởng đến từ những bậc thang của Haüy. Một mặt đi qua các điểm mạng, và nó chỉ lên dốc được bằng những bước trọn vẹn. Vậy ba số nguyên là đủ, cho mọi mặt của mọi tinh thể.

## Cắt, đảo ngược, khử mẫu {#sec:cub-cut-turn-clear}

Một mặt phẳng đi qua ô mạng và cắt ba cạnh của nó. Hãy lấy mặt phẳng gần nhất với đỉnh gốc, tức là đỉnh mà từ đó bạn đếm, nhưng không đi qua chính đỉnh ấy.

1. *Cắt.* Ghi lại mặt phẳng cắt các cạnh ở đâu, tính bằng phần của cạnh: chẳng hạn ở $\tfrac12$ của $a$, ở cuối cạnh $b$, và không bao giờ cắt $c$.
2. *Đảo ngược.* Lấy một chia cho từng phần: $2$, $1$ và $0$. Mặt phẳng chạy dọc theo một cạnh thì cắt cạnh ấy "ở xa vô cùng", và một chia cho số ấy là 0.
3. *Khử mẫu.* Nếu còn phân số, nhân cả ba với cùng một số cho đến khi chúng là số nguyên và không còn ước chung.

Mặt phẳng ấy tên là $(210)$, đọc là "hai một không". Trong tên không có dấu phẩy.

::: definition def:cub-miller (Chỉ số Miller) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Chỉ số Miller** $(hkl)$ gọi tên một họ mặt phẳng song song và cách đều nhau. Một mặt phẳng của họ đi qua đỉnh gốc của ô mạng, và mặt phẳng kế tiếp cắt các cạnh ở $a/h$, $b/k$ và $c/l$. Chỉ số 0 nghĩa là các mặt phẳng chạy dọc theo cạnh ấy. Chỉ số âm có một gạch ngang ở trên, như trong $(\bar{1}00)$.
:::

Vì sao phải đảo ngược các con số? Vì như thế cái vô cùng biến mất, và vì ta còn được lợi thêm một điều: chỉ số cho biết các mặt phẳng chia một cạnh thành mấy phần. Các mặt phẳng $(200)$ cắt cạnh $a$ thành hai phần, các mặt phẳng $(300)$ cắt thành ba. Vậy $(100)$ và $(200)$ song song với nhau, nhưng họ thứ hai dày gấp đôi. Với *mặt ngoài* của một hạt thì điều này không khác gì, và ta lấy những số nhỏ nhất. Với *khoảng cách* giữa các lớp thì khác nhau hoàn toàn. Tia X nhìn thấy khoảng cách.

::: figure fig:cub-three-cuts {fig=m2-01-three-cuts-of-an-edge width=1 interactive=three-cuts-of-an-edge}
Một mặt phẳng cắt ba cạnh của khối lập phương ở $\tfrac12$, ở 1 và ở 1. Một chia cho các phần ấy được 2, 1 và 1, và mặt phẳng tên là $(211)$.
:::

Thêm ba kí hiệu nữa là bạn đọc được mọi bài báo về tinh thể.

- $\{100\}$ với dấu ngoặc nhọn chỉ tất cả các mặt phẳng như nhau do tính đối xứng. Ở khối lập phương, đó là sáu mặt: $(100)$, $(010)$, $(001)$ và ba mặt có gạch ngang. Vậy *hạt muối là một tinh thể có các mặt $\{100\}$*, và chỉ một câu ấy là tả đủ hạt muối.
- $[uvw]$ với dấu ngoặc vuông là một *hướng*: đi $u$ cạnh dọc theo $a$, $v$ cạnh dọc theo $b$ và $w$ cạnh dọc theo $c$. Đường chéo xuyên qua lòng khối lập phương là $[111]$. Ở đây không đảo ngược gì cả.
- Trong khối lập phương, hướng $[hkl]$ vuông góc với mặt phẳng $(hkl)$. Ở các ô mạng khác thì nói chung không đúng.

::: figure fig:cub-planes {fig=m2-01-planes-100-110-111 width=1}
Ba họ mặt phẳng trong khối lập phương. $(100)$ chạy dọc theo hai cạnh, $(110)$ dọc theo một cạnh, còn $(111)$ không dọc theo cạnh nào. Bên dưới ghi khoảng cách từ một mặt phẳng đến mặt phẳng kế tiếp, tính bằng phần của cạnh.
:::

## Mặt phẳng kế tiếp cách bao xa? {#sec:cub-how-far}

Với khối lập phương, một công thức dùng được cho mọi họ,
$$ d_{hkl} = \frac{a}{\sqrt{h^2 + k^2 + l^2}}. $$ {#eq:cub-distance}

Hai trường hợp của nó thì thấy được bằng hình học ở trường phổ thông.

::: derivation der:cub-distance (Hai khoảng cách từ một tam giác và một hình chóp)
*Các mặt phẳng (110).* Hãy nhìn khối lập phương từ trên xuống. Mặt phẳng hiện ra như một vạch cắt đi một góc của hình vuông, làm thành tam giác có hai cạnh dài $a$ và cạnh dài nhất là $\sqrt2\,a$. Khoảng cách $d$ mà ta tìm là đường cao của tam giác này. Viết diện tích của nó theo hai cách: $\tfrac12 a \cdot a = \tfrac12 \sqrt2\,a \cdot d$. Vậy
$$ d_{110} = \frac{a}{\sqrt{2}}. $$

*Các mặt phẳng (111).* Bây giờ mặt phẳng cắt ở đỉnh khối lập phương ra một hình chóp nhỏ. Ba cạnh của nó dài $a$ và vuông góc với nhau, nên thể tích là $\tfrac13 \cdot \tfrac12 a^2 \cdot a = \tfrac16 a^3$. Rồi lấy chính mặt cắt làm đáy. Đó là một tam giác có ba cạnh $\sqrt2\,a$ và diện tích $\tfrac{\sqrt3}{4}\,(\sqrt2\,a)^2 = \tfrac{\sqrt3}{2}a^2$. Chiều cao trên đáy này là khoảng cách $d$. Thể tích thì vẫn thế, $\tfrac16 a^3 = \tfrac13 \cdot \tfrac{\sqrt3}{2}a^2 \cdot d$, và do đó
$$ d_{111} = \frac{a}{\sqrt{3}}. $$
:::

Cả hai khớp với @eq:cub-distance. Với các họ khác, cách nghĩ ấy vẫn dùng được, với các chỗ cắt ở $a/h$, $a/k$ và $a/l$; ở đây chúng tôi chỉ nêu kết quả mà không viết các bước. Hãy để ý chiều của nó: chỉ số lớn nghĩa là khoảng cách *nhỏ*. Các mặt phẳng ấy nằm sát nhau, và mỗi mặt có ít điểm.

::: example ex:cub-planes (Hai khoảng cách trong muối)
**Các lớp trong muối.** *Trong muối, các mặt phẳng $(200)$ cách nhau bao xa, và các mặt phẳng $(111)$ cách nhau bao xa?*

*Lời giải.* Cạnh là $a = \qty{564.01}{pm}$. Với $(200)$, căn bậc hai là $\sqrt4 = 2$:
$$ d_{200} = \frac{a}{2} = \qty{282.0}{pm}. $$
Với $(111)$, căn bậc hai là $\sqrt3$:
$$ d_{111} = \frac{a}{\sqrt3} = \qty{325.6}{pm}. $$

*Kiểm tra.* 282,0 pm cũng là khoảng cách từ một ion sodium đến ion chloride kế bên. Phải như vậy, vì mỗi lớp $(200)$ có cả hai loại ion, và hàng xóm ở ngay trên một ion sodium là một ion chloride. Đó là khoảng cách mà bức ảnh tia X đầu tiên của muối đã cho (@law:brg-bragg).
:::

## Trên một mặt phẳng có gì? {#sec:cub-what-sits-on-a-plane}

Bây giờ các cái tên trở nên có ích. Hãy cắt tinh thể muối theo $(100)$ và nhìn mặt mới từ trên xuống. Bạn thấy một bàn cờ sodium và chloride. Cắt theo $(111)$, bạn chỉ thấy một loại ion, xếp thành những tam giác. Lớp ngay bên dưới thì chỉ có loại ion kia.

::: figure fig:cub-face {fig=m2-01-ions-on-a-face width=1}
Hai mặt của muối nhìn từ trên xuống, cùng một tỉ lệ. Bên trái là $(100)$, có cả hai loại ion. Bên phải là $(111)$, chỉ có một loại. Các quả bóng to gần đúng cỡ ion, để thấy chỗ chúng chiếm. Tệp 9003308.
:::

Hãy đếm các ion trên mặt $(100)$. Một hình vuông cạnh $a$ có bốn ion chloride ở bốn góc, mỗi ion tính một phần tư, một ion chloride ở giữa, và bốn ion sodium trên bốn cạnh, mỗi ion tính một nửa. Vậy có hai ion mỗi loại trên diện tích $a^2 = 0{,}318$ nm². Như thế một nanômét vuông có 12,6 ion, một nửa là ion dương. Trên $(111)$, cùng diện tích ấy chỉ có 7,3 ion, và tất cả cùng dấu.

Một mặt lớn, phẳng, mang toàn một dấu là cả một đám đông điện tích cùng dấu đứng cạnh nhau, và điện tích cùng dấu thì đẩy nhau. Đó là một lí do tốt để muối lớn lên và vỡ ra với các mặt $\{100\}$ chứ không phải $\{111\}$. Đó chưa phải là chứng minh đầy đủ, vì một mặt thật có thể thay đổi lớp ngoài cùng của nó. Cuốn sách tra cứu cũng biết những tinh thể muối tự nhiên có dạng bát diện [@handbookhalite], mà hình bát diện thì có các mặt $\{111\}$.

Trong đồng không có điện tích nào làm rối chuyện, và ta hỏi được một câu đơn giản: mặt phẳng nào xếp dày nhất? Trong khối lập phương với mạng F, mỗi điểm có một nguyên tử.

| Mặt phẳng của đồng | Số nguyên tử trên $a^2$ | Số nguyên tử trên một nm² | Khoảng cách đến lớp kế tiếp, pm |
| ------------ | ------------ | ------------ | ------------ |
| $(111)$ | 2,31 | 17,7 | 208,7 |
| $(100)$ | 2,00 | 15,3 | 180,8 |
| $(110)$ | 1,41 | 10,8 | 127,8 |

Những mặt phẳng đông nhất thì nằm xa nhau nhất. Không thể khác được, vì dù bạn cắt theo hướng nào, một nanômét khối vẫn có ngần ấy nguyên tử: số nguyên tử trên lớp chia cho khoảng cách đều là 84,7 cho cả ba. Mặt phẳng $(111)$ thắng. Ở Chương 3 bạn sẽ dựng nó bằng những quả cam, và khi một sợi dây đồng bị uốn cong, các lớp trượt dọc theo đúng những mặt phẳng này.

::: check chk:planes-with-three-numbers
1. Mặt phẳng trong @fig:cub-check-plane tên là gì? Nó cắt $a$ ở chính giữa, chạy dọc theo $b$, và cắt $c$ ở cuối cạnh.
2. Nếu tính $(111)$ và $(\bar1\bar1\bar1)$ là hai mặt thì $\{111\}$ của khối lập phương gồm bao nhiêu mặt?
3. Hãy xếp các khoảng cách này từ lớn đến nhỏ: $d_{220}$, $d_{100}$, $d_{111}$, $d_{311}$.
4. $(110)$ và $[110]$ khác nhau ở chỗ nào?
:::

::: figure fig:cub-check-plane {fig=m2-01-check-name-the-plane width=1}
Cho câu tự kiểm tra 1. Mặt phẳng được tô bóng, và đỉnh gốc, nơi bạn bắt đầu đếm, có dấu.
:::
