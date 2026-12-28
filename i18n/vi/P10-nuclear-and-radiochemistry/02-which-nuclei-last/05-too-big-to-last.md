---
title: Quá lớn để bền
source: content/P10-nuclear-and-radiochemistry/02-which-nuclei-last/05-too-big-to-last.md
source_hash: e110d75d
translator: agent:vi-2026-12
reviewed_by: ""
---

Sau chì, các ô đen dừng lại. Trong cả phần trên bên phải của bản đồ không có nuclit nào bền, và phần lớn các hạt nhân nặng nằm gần dải làm một việc mới. Chúng phóng ra bốn hạt cùng một lúc, lần nào cũng là hai proton và hai neutron. *Vì sao lại là bốn? Vì sao không bao giờ là một proton đơn lẻ, nếu đã thừa proton?*

## Một bảng giá {#sec:nls-price-list}

Trong **phân rã alpha**, một hạt nhân phát ra hạt nhân của một nguyên tử helium (heli):

$$^{238}_{92}\mathrm{U} \longrightarrow {}^{234}_{90}\mathrm{Th} + {}^{4}_{2}\mathrm{He}.$$

Số khối giảm 4 và số proton giảm 2. Trên bản đồ, đó là một cú nhảy xuống dưới và sang trái, hai hàng và hai cột. Bao nhiêu năng lượng toả ra? Bạn biết quy tắc: khối lượng trước, trừ đi các khối lượng sau.

::: example ex:nls-proton-stays (Rời khỏi uranium thì tốn bao nhiêu?)
*Câu hỏi.* Những mảnh nào có thể tự rời khỏi uranium-238 (urani)?

*Kế hoạch.* Với mỗi mảnh, lấy khối lượng của uranium-238, rồi trừ đi mảnh ấy và hạt nhân ở lại [@wang2021b]. Một $Q$ âm là một cái giá.

| Cái rời đi | $Q$, MeV | |
| :--- | ---: | :--- |
| một neutron | −6,15 | phải trả |
| một proton | −7,51 | phải trả |
| hydrogen-2 (hiđro) | −11,16 | phải trả |
| hydrogen-3 | −9,93 | phải trả |
| helium-3 | −11,64 | phải trả |
| **helium-4** | **+4,27** | toả ra |

*Cách thứ hai.* Lấy ra hai proton và hai neutron, lần lượt từng hạt. Các khối lượng cho biết việc này tốn tổng cộng 24,03 MeV. Bây giờ để bốn hạt ghép lại thành helium: việc ấy trả lại 28,30 MeV (@ex:nls-helium). Phần dư là 28,30 − 24,03 = 4,27 MeV.

*Nhìn lại.* Proton đơn lẻ không đi được, dù các proton khác đẩy nó. Lực mạnh của các láng giềng giữ nó lại, với cái giá 7,5 MeV. *Helium tự trả được tiền vé cho mình*, vì bốn hạt của nó liên kết với nhau rất chặt. Không mảnh nhỏ nào khác làm được như vậy.
:::

::: figure fig:nls-helium-leaves {fig=p10-02-helium-leaves width=1}
Năng lượng toả ra hoặc cần có khi một mảnh rời khỏi uranium-238. Chỉ một cột hướng lên trên.
:::

Ở rìa trái ngoài cùng của bản đồ thì khác. Ở đó neutron ít đến nỗi một proton đơn lẻ không còn được giữ nữa. Trong bảng có 65 nuclit phóng ra một proton. Chúng ở xa dải, và không nuclit nào trong số đó có chu kì bán rã ghi trong bảng dài hơn khoảng một phần mười giây.

Vì sao chuyện này bắt đầu từ các hạt nhân nặng? Đường cong ở @sec:nls-curve cho câu trả lời. Trong một hạt nhân nặng, mỗi hạt được giữ kém chặt hơn một chút so với trong một hạt nhân nhẹ hơn. Nếu bốn hạt rời đi, tất cả các hạt còn lại đi lên đường cong một chút. Hạt nhân càng nặng, việc này càng được lợi.

## Ai được phần năng lượng? {#sec:nls-recoil}

Năng lượng $Q$ thuộc về cả hai mảnh. Lúc đầu chúng cùng đứng yên, nên chúng bay ra hai hướng ngược nhau với động lượng bằng nhau. Mảnh nhẹ được phần lớn năng lượng.

Viết $p$ cho động lượng của mỗi mảnh. Động năng là $p^2/2m$. Với cùng một $p$, các năng lượng tỉ lệ nghịch với các khối lượng. Nếu hạt nhân mẹ có số khối $M$, hai mảnh có khoảng 4 và $M-4$. Vậy helium được phần $(M-4)/M$.

::: law law:nls-share-of-alpha (Phần của hạt alpha) {lean="none: suy ra từ động lượng bằng nhau, lấy số khối thay cho khối lượng"}
$$E_\alpha = Q\,\frac{M-4}{M}$$ {#eq:nls-share-of-alpha}
Công thức này đúng khi hạt nhân con được để lại ở trạng thái thấp nhất của nó.
:::

::: example ex:nls-polonium-alpha (Polonium-210 và chì của nó)
*Câu hỏi.* Hạt alpha của polonium-210 (poloni) có bao nhiêu năng lượng, và chì có bao nhiêu?

*Các con số.* Khối lượng nguyên tử tính bằng u: polonium-210 có 209,982874, chì-206 có 205,974465 và helium-4 có 4,002603.

*Các bước.* Khoảng chênh là 0,005806 u, và $0{,}005806 \times 931{,}494 = 5{,}41$ MeV. Hạt alpha được $5{,}41 \times 206/210 = 5{,}30$ MeV. Chì được phần còn lại, 0,10 MeV.

*Nhìn lại.* Hai phần tỉ lệ 206 với 4, khoảng 51 với 1. Chì vẫn được khoảng 25 000 lần năng lượng làm đứt một liên kết hoá học. Một nguyên tử giật lùi như vậy sẽ rời khỏi chỗ của nó trong tinh thể.
:::

::: figure fig:nls-recoil {fig=p10-02-recoil width=1}
Hai mảnh bay ra với động lượng bằng nhau. Các mũi tên cho biết *tốc độ*, không phải động lượng: helium nhanh gấp 51 lần chì.
:::

## Bức tường {#sec:nls-wall}

Nếu uranium-238 có thể được lợi 4,27 MeV, sao chuyện ấy không xảy ra từ lâu rồi? Một nửa lượng uranium mà Trái Đất có lúc bắt đầu vẫn còn ở đây.

Trước hết hãy nghĩ đến một hạt nhân helium đến từ *bên ngoài*. Hạt nhân lớn đẩy nó ra, vì cả hai đều mang điện dương. Ở cách tâm 61 fm, lực đẩy này đã lấy của nó 4,27 MeV. Vào gần hơn thì tốn hơn. Ở 9,6 fm, nơi lực mạnh bắt đầu giữ, sẽ tốn 27 MeV. Vậy quanh hạt nhân có một bức tường, và bức tường ấy cao.

Bây giờ hãy để helium ở *bên trong*. Nó có 4,27 MeV, và bức tường cao gấp sáu lần. Theo các quy tắc của cơ học hằng ngày, nó ở đó mãi mãi.

Nhưng một hạt cũng là một sóng, và một sóng không kết thúc ở bức tường. Nó tắt dần trong tường theo hàm mũ (@law:box-decay). Một phần rất nhỏ của nó đứng ở phía bên kia. Vì vậy mỗi lần gõ vào tường có một xác suất rất nhỏ để ra được bên ngoài. Đó là sự xuyên hầm. Năm 1928 George Gamow, và độc lập với ông là Ronald Gurney và Edward Condon, đã dùng nó để giải thích phân rã alpha [@wikipediaalphadecay2026].

::: figure fig:nls-wall {fig=p10-02-through-the-wall width=1}
Bức tường của hai hạt nhân, một mô hình tính từ điện tích và bán kính 9,6 và 9,3 fm. Với 4,27 MeV helium phải xuyên qua 51 fm, với 7,83 MeV chỉ phải qua 21 fm.
:::

Nhiều năng lượng hơn nghĩa là bức tường ở độ cao ấy mỏng hơn. Helium của polonium-214 có 7,83 MeV và phải xuyên qua 21 fm. Với helium của uranium-238 thì là 51 fm. Và một quy luật hàm mũ biến một khác biệt nhỏ thành một khác biệt lớn.

## Bậc nhỏ về năng lượng, bậc khổng lồ về thời gian {#sec:nls-energy-and-time}

Đây là tám nuclit mà bạn sẽ gặp lại ở Chương 3. Chúng được xếp theo $Q$.

| Nuclit | $Q$, MeV | Chu kì bán rã | $\log_{10}$ của chu kì bán rã tính bằng s |
| :--- | ---: | ---: | ---: |
| uranium-238 | 4,270 | 4,47 tỉ năm | 17,1 |
| thorium-230 (thori) | 4,770 | 75 600 năm | 12,4 |
| uranium-234 | 4,858 | 245 500 năm | 12,9 |
| radium-226 (rađi) | 4,871 | 1600 năm | 10,7 |
| polonium-210 | 5,408 | 138 ngày | 7,1 |
| radon-222 (rađon) | 5,590 | 3,82 ngày | 5,5 |
| polonium-218 | 6,115 | 3,10 phút | 2,3 |
| polonium-214 | 7,834 | 163 µs | −3,8 |

::: figure fig:nls-energy-time {fig=p10-02-energy-and-half-life width=1}
Tám nuclit phát alpha: năng lượng và chu kì bán rã [@wang2021b; @iaealivechart2026]. Mỗi vạch trên thang đứng là mười lần. Đường thẳng được khớp vào các điểm.
:::

Từ dòng đầu đến dòng cuối, năng lượng tăng gấp 1,8 lần. Chu kì bán rã giảm 21 bậc luỹ thừa của mười. Trong hoá học không ở đâu một tốc độ phụ thuộc mạnh như thế vào một năng lượng.

Hans Geiger và John Nuttall tìm ra quy tắc này năm 1911, rất lâu trước khi có người giải thích được [@wikipediageigernuttall2026]. Với đường thẳng ở @fig:nls-energy-time, bạn có thể đoán chu kì bán rã từ năng lượng. Nhưng hãy nhìn các điểm: có điểm nằm cao hơn hoặc thấp hơn đường ấy đến một trăm lần. Số proton cũng quan trọng, và phần bên trong hạt nhân cũng vậy. Quy tắc này tốt nhất cho những hạt nhân có hai số đều chẵn.

## Nhiều loại có thể, ít loại làm {#sec:nls-could}

Đường cong dành cho bạn một bất ngờ. Chì-208 bền, vậy mà các khối lượng nói rằng nó có thể phóng ra helium và được lợi 0,52 MeV. Chúng tôi đã hỏi bảng về mọi trường hợp như vậy. Trong 244 nuclit bền, có 65 nuclit nhiều hơn bốn proton sẽ được lợi năng lượng theo cách này. Chưa ai thấy chúng làm việc đó.

Với năng lượng nhỏ như thế, bức tường dày hàng trăm femtomét. Đường thẳng trong hình sẽ cho những thời gian vượt mọi sức tưởng tượng. Cho đến năm 2003, bismuth-209 (bitmut) là một trong những trường hợp này. Nó có 3,14 MeV, và nó có đi thật (@sec:nls-stable).

Một số ít hạt nhân nặng nhất đi theo lối thứ ba. Chúng tự tách thành hai mảnh lớn. Với 51 nuclit, bảng nêu lối này trước tiên. Chương 11 nói về nó.

::: check chk:nls-too-big
1. Radon-222 phóng ra helium. Nuclit nào ở lại? So với radon, số proton và số neutron của nó thế nào?
2. $Q$ là 5,590 MeV. Hạt alpha được bao nhiêu trong đó?
3. Radium-224 có $Q = 5{,}79$ MeV. Bạn chờ chu kì bán rã của nó nằm giữa hai nuclit nào trong bảng? Hãy cho một luỹ thừa của mười, tính bằng giây.
4. Sau một phân rã alpha, tỉ số neutron trên proton lớn hơn hay nhỏ hơn trước? Hãy thử với uranium-238. Sau vài bước như vậy, một hạt nhân đến bên nào của dải?
:::

*Nhìn lại.* Một proton hay neutron đơn lẻ được giữ với cái giá 6 đến 8 MeV. Helium mang theo 28,3 MeV của riêng nó, nên nó đi được. Một bức tường chắn lối, và bề dày của bức tường biến những khác biệt nhỏ về năng lượng thành những khác biệt khổng lồ về thời gian. Cho đến giờ ta đã hỏi một hạt nhân lớn đến đâu và nằm ở bên nào. Còn một điều nữa có vai trò: các con số của nó là chẵn hay lẻ.
