---
title: Spinel, hai loại chỗ
source: content/M2-solid-state-chemistry/13-perovskite-and-spinel/04-spinel-two-kinds-of-places.md
source_hash: 88bfe95a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai viên đá đỏ trong bộ châu báu của hoàng gia Anh không phải ruby mà là spinel [@wikipediaspinelgem2026]. Bạn đã gặp họ này trong Tập I2, nơi chromium (crom) và nickel (niken) bỏ phiếu chọn chỗ (@def:hmp-spinel). Ở đó, câu hỏi là một ion quyết định ra sao. Bây giờ hãy nhìn cả tinh thể. Làm sao một công thức có thể lấp một chồng theo hai cách, và nhìn từ bên ngoài, làm sao thấy đó là cách nào?

## Đếm các hốc {#sec:pvk-count-holes}

Trong perovskite, ion lớn là một thành viên của chồng. Trong spinel, $\ce{MgAl2O4}$, cả hai kim loại đều nhỏ. Chỉ các ion oxide tạo nên chồng, chồng lập phương, và các kim loại ngồi trong các hốc của nó.

Ô mạng là một khối lập phương có cạnh 808,36 pm [@cod9002044]. Mỗi hướng của nó dài bằng hai chồng oxide, nên nó chứa $8\cdot4 = 32$ ion oxide. Mỗi quả bóng có hai hốc nhỏ và một hốc lớn (@der:hol-two-and-one). Vậy hãy đếm.

::: figure fig:pvk-one-eighth-one-half {fig=m2-13-one-eighth-one-half width=1}
Các hốc mà 32 ion oxide của một ô mạng để ngỏ, và những hốc được lấp. Mỗi ô vuông là một hốc.
:::

| | Hốc nhỏ | Hốc lớn |
| -------------- | -----: | -----: |
| có trong ô mạng | 64 | 32 |
| được lấp | 8 | 16 |
| tỉ lệ | một phần tám | một nửa |

Tám và mười sáu ion cho 32 ion oxide: đó là AB₂O₄, tám lần (@fig:pvk-one-eighth-one-half). Vì sao chỉ ít hốc được lấp như vậy? Vì điện tích đã đủ. Mg²⁺ và hai Al³⁺ mang $2+3+3 = 8$, và bốn ion oxide mang đi 8. Không ion nào vào thêm được nữa.

Một phần tám *nào*, và một nửa nào? Đó là bản vẽ của spinel, và không ai thấy nó ngay từ cái nhìn đầu tiên. Hãy cắt ô mạng thành tám khối lập phương nhỏ (@fig:pvk-spinel-in-eight-blocks). Chỉ có hai loại khối, và chúng nằm xen kẽ như các ô của bàn cờ vua. Ở loại thứ nhất, một hốc nhỏ ở chính giữa được lấp, và bốn ion oxide của nó ngồi xung quanh. Ở loại kia, bốn hốc lớn được lấp, và kim loại với oxygen đứng ở các đỉnh của một khối lập phương bé.

::: figure fig:pvk-spinel-in-eight-blocks {fig=m2-13-spinel-in-eight-blocks width=1}
Ô mạng của spinel gồm tám khối thuộc hai loại. Bên trái: chúng nằm xen kẽ ra sao. Ở giữa: một khối có một hốc nhỏ được lấp. Bên phải: một khối có bốn hốc lớn được lấp.
:::

Hãy đếm lại bằng các khối. Bốn khối loại thứ nhất, mỗi khối có một chỗ nhỏ ở chính giữa. Bốn chỗ nhỏ nữa nằm ở các đỉnh và các mặt của khối lập phương lớn, tám phần tám và sáu nửa. Thế là tám. Bốn khối còn lại, mỗi khối có bốn chỗ lớn, và thế là mười sáu.

## Các ion oxide xê dịch được một chút {#sec:pvk-oxygen-moves}

Trong chồng của Chương 3, không quả bóng nào được chọn. Trong spinel, ion oxide có một lựa chọn. Hãy nhìn một ion: hàng xóm của nó là một kim loại trong hốc nhỏ và ba kim loại trong các hốc lớn. Nó có thể lại gần kim loại thứ nhất và rời xa ba kim loại kia, hoặc ngược lại. Bản vẽ của tinh thể vẫn thế.

Vậy cả tinh thể có hai con số chứ không phải một. Số thứ nhất là cạnh $a$. Số thứ hai cho biết ion oxide ngồi ở đâu trên đường chéo của khối lập phương. Nó được gọi là $u$.

::: derivation der:pvk-two-distances (Hai khoảng cách từ a và u) {lean="none: hai độ dài trong một khối lập phương, theo định lí Pythagoras"}
**Các vị trí.** Đếm dọc theo các cạnh, tính theo phần của $a$. Lấy chỗ nhỏ ở $(\frac18,\frac18,\frac18)$. Một trong các ion oxide của nó ngồi ở $(u,u,u)$, xa hơn một bước trên đường chéo. Một chỗ lớn ở gần đó là $(\frac12,\frac14,\frac14)$.

**Đến chỗ nhỏ.** Bước đi là $u-\frac18$ dọc theo mỗi cạnh trong ba cạnh:
$$ d_4 = \sqrt3\left(u-\tfrac18\right)a . $$ {#eq:pvk-small}

**Đến chỗ lớn.** Bước đi là $\frac12-u$ dọc theo một cạnh và $\frac14-u$ dọc theo hai cạnh kia:
$$ d_6 = a\sqrt{\left(\tfrac12-u\right)^2+2\left(u-\tfrac14\right)^2} . $$ {#eq:pvk-large}

**Chồng hoàn hảo.** Với $u = \frac14$, chúng là $\frac{\sqrt3}{8}a$ và $\frac14a$. Đó là các hốc của một chồng chưa có gì bị đẩy.

**Về phía nào?** Nếu $u$ tăng thì $d_4$ tăng và $d_6$ giảm. Hốc nhỏ rộng ra, và hốc lớn phải chịu phần thiệt. Ở $u = 0{,}2625$ hai khoảng cách bằng nhau.
:::

::: example ex:pvk-spinel (Ba tinh thể, mỗi tinh thể hai khoảng cách)
*Câu hỏi.* Hai loại chỗ rộng bao nhiêu trong spinel, trong magnesium chromite và trong magnetite?

*Spinel* có $a = 808{,}36$ pm và $u = 0{,}2617$ [@cod9002044]. Vậy
$$ d_4 = \qty{1.7321}{}\cdot\qty{0.1367}{}\cdot\qty{808.36}{pm} = \qty{191.4}{pm} , $$
$$ d_6 = \qty{808.36}{pm}\cdot\sqrt{\qty{0.2383}{}^2+2\cdot\qty{0.0117}{}^2} = \qty{193.1}{pm} . $$

*Cả ba.*

| Tinh thể | $a$, pm | $u$ | Chỗ nhỏ, pm | Chỗ lớn, pm |
| ------------------------ | -----: | -----: | -----: | -----: |
| $\ce{MgAl2O4}$ [@cod9002044] | 808,36 | 0,2617 | 191,4 | 193,1 |
| $\ce{MgCr2O4}$ [@cod1543900] | 832,88 | 0,2612 | 196,6 | 199,3 |
| $\ce{Fe3O4}$ [@cod9000926] | 839,58 | 0,2547 | 188,6 | 206,0 |

*So sánh.* Trong một chồng hoàn hảo có cạnh của spinel, chỗ nhỏ sẽ có 175,0 pm. Magnesium (magie) cần $57+138 = 195$ pm ở đó. Vậy các ion oxide đã nhường chỗ cho nó, 16 pm.

*Kết quả nói gì.* Trong magnetite, chỗ nhỏ là chỗ *nhỏ nhất* của cả ba tinh thể, dù ô mạng của nó lớn nhất. Hẳn có thứ gì nhỏ ngồi trong đó. Lát nữa bạn sẽ tìm ra đó là ai.
:::

::: figure fig:pvk-oxygen-has-room {fig=m2-13-oxygen-has-room width=1}
Cả hai khoảng cách theo $u$, vẽ cho cạnh của spinel. Đường nét đứt ở bên trái là chồng hoàn hảo. Các chấm cho thấy tinh thể đo được [@cod9002044].
:::

Một lời cảnh báo về $u$. Vài bài báo đếm từ một đỉnh khác của ô mạng và viết 0,387 ở chỗ chúng tôi viết 0,262. Vẫn là tinh thể ấy. Trước khi so hai giá trị của $u$, hãy hỏi số 0 nằm ở đâu.

## Thuận, đảo và mọi dạng ở giữa {#sec:pvk-normal-inverse}

Cứ mỗi công thức, một spinel có một chỗ nhỏ và hai chỗ lớn. Có ba ion kim loại, A²⁺ và hai B³⁺. Ai ngồi ở đâu?

- *Thuận:* A ở chỗ nhỏ, cả hai B ở các chỗ lớn. Ngoặc vuông đánh dấu các chỗ lớn: $\ce{Mg[Al2]O4}$.
- *Đảo:* một B ở chỗ nhỏ, A và B kia ở các chỗ lớn. Với magnetite, đó là $\ce{Fe^{3+}[Fe^{2+}Fe^{3+}]O4}$.
- *Ở giữa:* một phần số chỗ nhỏ chứa B. Gọi $x$ là phần này. Khi đó $x = 0$ là thuận và $x = 1$ là đảo. Nếu các ion được rải ngẫu nhiên thì một phần ba số ion kim loại là A, vậy một phần ba số chỗ nhỏ chứa A, và $x = \frac23$.

Phần lớn các tinh thể thật nằm ở giữa. Trong spinel của tệp chúng ta dùng, $x = 0{,}22$ ở nhiệt độ phòng. Chính các tác giả ấy nung nó lên rồi đo lại, và ở nhiệt độ cao nhất họ thấy 0,35 [@cod9002044]. Nhiệt mang đến sự mất trật tự, như mọi khi, và nó đẩy về phía hai phần ba.

Bây giờ đến con số $u$. Ion A²⁺ thường lớn hơn B³⁺. Nếu nó ngồi ở chỗ nhỏ, nó đẩy các ion oxide ra, và $u$ lớn. Nếu B³⁺ nhỏ hơn ngồi ở đó, $u$ nhỏ. Vậy $u$ có lẽ phân biệt được hai kiểu sắp xếp (@fig:pvk-normal-to-inverse).

::: figure fig:pvk-normal-to-inverse {fig=m2-13-normal-to-inverse width=1}
Con số $u$ của mười spinel, từ một bảng của O'Neill và Navrotsky [@oneill1983]. Đường nét đứt ở 0,2555 là ranh giới mà họ đưa ra cho các spinel của A²⁺ và B³⁺.
:::

Tám trong mười chất nằm đúng phía của đường ấy. Nickel ferrite (niken ferit) và nickel aluminate (niken aluminat) đứng sai phía: chúng được xếp vào loại đảo, mà $u$ của chúng lại hơi quá lớn. Vậy $u$ là một gợi ý tốt chứ không phải một chứng minh. Muốn chứng minh thì cần một phương pháp nhìn thấy chính các ion. Tia X làm việc này rất kém khi magnesium nằm cạnh nhôm, vì cả hai ion đều có mười electron.

Và vì sao spinel này thuận còn spinel kia đảo? Trong Tập I2, bạn đã thấy rằng các electron d có bỏ phiếu, và lá phiếu ấy thường chưa đủ (@law:hmp-site-preference). Kích thước bỏ phiếu, điện tích bỏ phiếu, và nhiệt làm nhoè kết quả. Không ai có một quy tắc đơn giản mà lúc nào cũng đúng.

::: figure fig:pvk-check-write-the-filling {fig=m2-13-check-write-the-filling width=1}
Dành cho phần tự kiểm tra: ba spinel. Hãy điền vào các ô trống.
:::

::: check chk:spinel-two-kinds-of-places
1. Điền vào bảng của @fig:pvk-check-write-the-filling: những ion nào ngồi ở chỗ nhỏ, và những ion nào ở hai chỗ lớn?
2. Trong một hình vẽ, người ta lỡ lấp hết mọi hốc nhỏ và mọi hốc lớn của ô mạng spinel. Đó sẽ là công thức nào?
3. Trong magnetite, chỗ nhỏ có 188,6 pm. Fe³⁺ với bốn hàng xóm có bán kính 49 pm, Fe²⁺ có 63 pm, và oxide có 138 pm. Ai ngồi ở đó?
:::
