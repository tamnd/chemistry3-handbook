---
title: Một cặp chất giữ được bao nhiêu
source: content/P7-electrochemistry/13-boxes-of-charge/01-what-a-pair-can-hold.md
source_hash: 00ae8916
translator: agent:vi-2026-12
reviewed_by: ""
---

Cửa hàng không bán vôn theo cân. Họ bán oát giờ, và bạn phải mang chúng đi. Vì thế câu hỏi đầu tiên cho một cặp chất là: mỗi gam đi kèm bao nhiêu điện tích?

## Một lượt của phản ứng {#sec:pwr-one-turn}

Bạn không cần đo gì cho việc này. Phương trình của phản ứng nói có bao nhiêu electron chạy một vòng khi phản ứng xảy ra một lượt.

::: derivation der:pwr-charge-of-a-pair (Điện tích của một cặp chất) {lean="none: một phép đếm electron và một tổng khối lượng"}
*Một lượt.* Phản ứng, đúng như đã viết, đẩy $z$ mol electron qua dây. Đó là điện tích $zF$.

*Khối lượng của nó.* Một lượt cần mọi chất ở vế trái. Khối lượng của chúng là $\sum M$, trong đó mỗi khối lượng mol được lấy đúng số lần mà phương trình nói.

*Chia.*
$$ q = \frac{zF}{\sum M}. $$ {#eq:pwr-charge}

*Năng lượng.* Mỗi culông ra đi với điện áp $E$, nếu pin làm việc chậm. Vì thế một gam cho nhiều nhất là
$$ w = qE = \frac{zFE}{\sum M}. $$ {#eq:pwr-energy}
:::

Hai đơn vị làm các con số dễ cầm hơn. Một [ampe giờ]{.idx} (Ah) là 3600 C, nên $F = \qty{96485}{C/mol}$ là 26,80 Ah/mol. Và một ampe giờ ở một vôn là một [oát giờ]{.idx} (Wh), tức 3600 J.

::: example ex:pwr-on-paper (Bốn cặp chất trên giấy)
Một kilôgam của mỗi cặp chất giữ bao nhiêu oát giờ?

*Ắc quy chì.* $\ce{Pb + PbO2 + 2H2SO4 -> 2PbSO4 + 2H2O}$ có $z = 2$ và $\sum M = \qty{642.6}{g/mol}$. Điện tích là $2\times26{,}80/642{,}6 = 0{,}0834$ Ah/g. Ở 2,05 V, đó là 171 Wh/kg.

*Kẽm và mangan dioxide.* Một kẽm và hai $\ce{MnO2}$ nặng 239,3 g cho hai electron, vậy là 0,224 Ah/g. Ở 1,5 V: 336 Wh/kg.

*Một pin lithium-ion.* Một nửa số lithium của $\ce{LiCoO2}$ sang than chì rồi trở về. Vì thế một electron cần hai $\ce{LiCoO2}$ và sáu nguyên tử carbon, 267,8 g. Đó là 0,100 Ah/g, và ở 3,7 V là 370 Wh/kg.

*Hydrogen và oxygen.* Hai electron cho 18,02 g nước là 2,98 Ah/g. Ở 1,229 V: 3657 Wh/kg.
:::

Ở đây ắc quy chì đứng ở 2,05 V chứ không ở 1,92 V như bảng số của các trạng thái chuẩn cho. Acid của nó đặc hơn 1 mol/L.

::: figure fig:pwr-ideal-energies {fig=p7-13-ideal-energies width=1}
Bốn cặp chất của ví dụ trên hai thang đo. Dọc theo cạnh dưới: điện tích cho mỗi gam. Dọc lên: điện áp. Mọi cặp nằm trên cùng một đường cong có năng lượng bằng nhau cho mỗi kilôgam. Tính từ các công thức.
:::

Hãy nhìn hai trong số các điểm của @fig:pwr-ideal-energies. Cặp lithium có điện áp gấp hơn hai lần cặp kẽm. Vậy mà hai cặp giữ năng lượng gần bằng nhau, 370 và 336 Wh/kg. Điện áp cao với một chất phản ứng nặng chẳng đáng giá hơn điện áp thấp với một chất phản ứng nhẹ.

## Phòng và khách {#sec:pwr-rooms}

Bạn có thể dùng @eq:pwr-charge cho riêng một phía. Việc này có ích khi chất phản ứng ở phía kia có thể thay đổi.

::: example ex:pwr-charge (Điện tích của một phía)
*Than chì* nhận một lithium cho sáu nguyên tử carbon. Vậy một gam carbon giữ $26{,}80/72{,}07 = 0{,}372$ Ah.

*Cobalt oxide* đưa ra một nửa số lithium của nó: $0{,}5\times26{,}80/97{,}87 = 0{,}137$ Ah cho mỗi gam.

*Kim loại lithium* đưa ra tất cả: $26{,}80/6{,}94 = 3{,}86$ Ah cho mỗi gam.

*Chì* đưa ra hai electron: $2\times26{,}80/207{,}2 = 0{,}259$ Ah cho mỗi gam.
:::

Than chì mang ít hơn kim loại lithium mười lần. Nó là khách sạn của lithium, và bạn phải mang theo cả khách sạn. Vì sao lại có người muốn cái khách sạn ấy? @sec:pwr-no-metal có câu trả lời. Còn oxide giữ được ít hơn cả than chì. Cứ mỗi gam carbon chứa đầy, pin cần 2,7 g oxide.

## Trong hộp còn có gì {#sec:pwr-what-else}

Bây giờ ta ra cửa hàng. Bảng dưới đây đặt tờ giấy bên cạnh những thứ bạn cân được.

| Cặp chất | Trên giấy, Wh/kg | Ngoài cửa hàng, Wh/kg | Đã cân thứ gì |
| --- | --- | --- | --- |
| chì | 171 | 35 đến 40 | ắc quy ô tô [@wikipedialeadacid2026] |
| kẽm, $\ce{MnO2}$ | 336 | 108 | viên pin AA, 2,6 Wh trong 24 g [@wikipediaenergydensity2026] |
| lithium-ion | 370 | 100 đến 265 | từng pin một [@wikipediasupercapacitor2026] |
| lithium-ion | 370 | 150 | bộ pin của ô tô [@wikipediateslamodel32026] |

Table: Năng lượng cho mỗi kilôgam. Oxide trong pin ở hai dòng cuối không phải lúc nào cũng là $\ce{LiCoO2}$ của công thức chúng ta dùng.

Không ai gian lận cả. Công thức chỉ đếm những gì phản ứng, còn một chiếc hộp cần nhiều hơn thế (@fig:pwr-what-else-is-in-the-box):

- *Kim loại* gom electron ở mỗi phía và đưa chúng ra ngoài.
- *Chất lỏng* có ion, ở mọi khe giữa các hạt.
- *Một bức tường* giữ hai phía cách nhau và cho ion đi qua.
- *Hơi thừa một phía.* Pin lithium được nhiều than chì hơn mức cần, để không lithium nào gặp cửa đóng.
- *Một cái vỏ*, và trong một bộ pin còn có khung, phần làm mát và phần điện tử.

::: figure fig:pwr-what-else-is-in-the-box {fig=p7-13-what-else-is-in-the-box width=1}
Một lớp của pin lithium-ion, không đúng tỉ lệ. Chỉ những hạt có viền đậm là có mặt trong công thức của cặp chất. Mọi thứ còn lại là khối lượng mà bạn cần, nhưng không cho điện tích nào.
:::

Trong ắc quy chì, acid cần nước của nó. Phần nhiều chì chỉ làm khung, và phần bột cuối cùng không bao giờ được dùng tới. Vì thế ắc quy chì chỉ giữ một phần tư giá trị trên giấy của nó, hoặc ít hơn.

Bạn có thể làm các lớp hạt dày hơn, để kim loại và bức tường chiếm phần nhỏ hơn không? Được, và bạn lợi về khối lượng nhưng thiệt về độ nhanh. Khi ấy ion phải đi xa hơn. Mục sau cho thấy việc này tốn bao nhiêu.

## Không khí không được tính {#sec:pwr-air}

@fig:pwr-air-does-not-count cho thấy một mẹo trong các bảng năng lượng. Hydrogen cùng với oxygen của nó có 3657 Wh/kg. Riêng hydrogen có 32 678 Wh/kg, gấp chín lần, vì tám phần chín khối lượng của nước là oxygen. Một chiếc xe trên đường lấy oxygen từ không khí và trả nước ra ngoài, nên nó không bao giờ mang phần lớn ấy. Xăng cũng chơi đúng cái mẹo này, và người ta quên nói ra.

::: figure fig:pwr-air-does-not-count {fig=p7-13-air-does-not-count width=1}
Một chiếc xe mang những gì cho cùng một điện tích. Bên trái: cả hai chất phản ứng luôn ở trên xe. Bên phải: một chất đến từ không khí, và nước lại đi ra. Diện tích các ô là khối lượng cho hai mol electron. Hình tính ra.
:::

Nhưng hydrogen cần một chiếc bình chịu áp suất cao, và chiếc bình ấy nặng. Trong bình đầy của một chiếc ô tô năm 2014, chỉ 5,7 phần trăm khối lượng là hydrogen [@wikipediahydrogenstorage2026]. Vì thế trên giấy, một kilôgam bình đầy giữ $0{,}057\times32{\,}678 = 1860$ Wh. Pin nhiên liệu biến chừng một nửa số đó thành điện. Phần còn lại vẫn gấp vài lần 150 Wh/kg của một bộ pin. Pin nhiên liệu, động cơ và một bộ pin nhỏ thì phải cộng thêm vào.

Và ai cân chiếc xe ở cuối chuyến đi? Một bộ pin nặng như nhau, dù đầy hay cạn. Một chiếc bình thì nhẹ dần.

::: check chk:what-a-pair-can-hold
1. Có người tìm ra một cặp chất với 4,0 V và 400 g cho mỗi mol electron. Một cặp khác có 1,2 V và 100 g. Cặp nào giữ nhiều năng lượng hơn trong một kilôgam?
2. Phải có bao nhiêu gam kẽm phản ứng để cho 1 Ah? Và bao nhiêu gam $\ce{MnO2}$?
3. Vì sao một pin lithium-ion đầy nặng đúng bằng khi nó cạn, dù nó giữ nhiều năng lượng hơn?
4. Một người bán nói: "Pin dùng không khí của chúng tôi có 1000 Wh/kg trên giấy." Bạn hỏi gì trước tiên?
:::
