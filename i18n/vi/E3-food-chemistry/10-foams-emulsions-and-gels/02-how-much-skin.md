---
title: Cần bao nhiêu vỏ?
source: content/E3-food-chemistry/10-foams-emulsions-and-gels/02-how-much-skin.md
source_hash: 359a1fc0
translator: agent:vi-2026-12
reviewed_by: ""
---

Một lòng đỏ nặng khoảng 17 g. Đó là một quả cầu vàng nhỏ bên cạnh cả một cốc dầu đầy. Nó có đủ vỏ cho từng giọt không? Hãy đoán trước: quá ít, vừa đủ, hay quá nhiều?

Muốn biết, bạn cần diện tích của tất cả các giọt cộng lại.

## Cắt đôi, rồi lại cắt đôi {#sec:yol-cut}

::: figure fig:yol-halve {fig=e3-10-halve-the-drop width=1}
Một giọt, và cũng chỗ dầu ấy trong tám giọt rộng bằng một nửa. Mỗi giọt nhỏ có bề mặt bằng một phần tư, và có tám giọt. Vậy bề mặt đã tăng gấp đôi. Lượng dầu vẫn như cũ.
:::

@fig:yol-halve cho thấy quy tắc. Làm mọi giọt hẹp đi một nửa thì số giọt nhiều gấp tám, và mỗi giọt có bề mặt bằng một phần tư. $8 \times 1/4 = 2$. *Bề rộng một nửa, diện tích gấp đôi.* Cứ mỗi lần cắt lại như thế.

Ta viết được ngay cho mọi cỡ. Quả cầu bán kính $r$ có thể tích $\frac{4}{3}\pi r^3$ và bề mặt $4\pi r^2$. Bề mặt của nó tính trên mỗi phần thể tích là

$$ \frac{4\pi r^2}{\tfrac{4}{3}\pi r^3} = \frac{3}{r} . $$

Số giọt đã biến mất khỏi công thức. Nếu mọi giọt giống nhau, cả chỗ dầu có cùng thương số với một giọt.

::: law law:yol-area (Diện tích của tất cả các giọt) {lean="none: một phép tính ngắn với thể tích và bề mặt của quả cầu"}
Một thể tích dầu $V$ chia thành những giọt bằng nhau có bán kính $r$ thì có diện tích
$$ A = \frac{3V}{r} . $$ {#eq:yol-area}
Với đường kính $d = 2r$, công thức này là $A = 6V/d$.
:::

Nếu các giọt không giống nhau, người ta lấy một giá trị trung bình sao cho giọt lớn có đúng trọng số của nó. Vì thế các bài báo về nhũ tương in một giá trị trung bình có hai con số nhỏ, chẳng hạn $D_{3,2}$. Đó là đường kính của những giọt bằng nhau có cùng thể tích và cùng diện tích.

::: example ex:yol-area (Một mặt sàn bằng dầu)
Cắt 100 mL dầu thành những giọt có đường kính 10, 3 hoặc 1 µm. Diện tích lớn bao nhiêu? Cần bao nhiêu chất nhũ hoá để phủ hết?

*Đoán trước đã.* Lớn bằng một cái bàn, một căn phòng, hay một nhà thi đấu?

*Diện tích.* 100 mL là $1{,}0\times10^{-4}$ m³. Với $d = 3$ µm
$$ A = \frac{6V}{d} = \frac{6\times\qty{1.0e-4}{}\ \text{m}^3}{3\times10^{-6}\ \text{m}} = 200\ \text{m}^2 . $$

*Lớp vỏ.* Lấy một lớp vỏ dày 2 nm, bằng một chất có khoảng 1 g/mL. Một mét vuông của nó có $1\ \text{m}^2 \times 2\times10^{-9}\ \text{m} = 2\times10^{-9}$ m³, tức 0,002 mL, và nặng 2 mg. Vậy 200 m² cần 0,4 g.

| Đường kính | Diện tích của 100 mL dầu | Vỏ, với 2 mg/m² |
| --- | --- | --- |
| 10 µm | 60 m² | 0,12 g |
| 3 µm | 200 m² | 0,4 g |
| 1 µm | 600 m² | 1,2 g |

*Điều này nghĩa là gì.* Dầu trong một cốc nhỏ có diện tích của cả một căn hộ, và chỉ một nhúm chất là phủ hết. Nếu 100 mL ấy là một quả cầu lớn duy nhất thì nó có 0,010 m², bằng một phần sáu tờ giấy. Vậy cái phới đã làm ranh giới rộng ra 20 000 lần.

*Con số 2 mg đáng tin đến đâu?* Đó là con số tròn của chúng tôi cho một lớp. Trong một mẫu kem sữa đã đo thì có ít protein hơn, từ 0,3 đến 0,8 mg trên mỗi mét vuông trước khi đánh bông [@zeng2022]. Vậy số gam ở đây chỉ đúng trong phạm vi hai hoặc ba lần.
:::

::: figure fig:yol-area-size {fig=e3-10-area-against-size width=1}
Diện tích của 100 mL dầu theo đường kính của các giọt, tính bằng @eq:yol-area. Cả hai thang đều đi từng bước mười lần, nên đồ thị là một đường thẳng: nhỏ đi mười lần thì diện tích gấp mười.
:::

::: example ex:yol-count (Bao nhiêu giọt?)
Trong 100 mL có bao nhiêu giọt 3 µm?

Một giọt có thể tích $\pi d^3/6 = \pi (3\times10^{-6}\ \text{m})^3/6 = 1{,}4\times10^{-17}$ m³. Vậy có
$$ \frac{\qty{1.0e-4}{}}{\qty{1.4e-17}{}} = 7\times10^{12} $$
giọt. Như thế là khoảng chín trăm giọt cho mỗi người trên trái đất, trong nửa cốc dầu.
:::

## Một lòng đỏ có đủ không? {#sec:yol-enough}

Bây giờ đến cả cốc. 200 mL ở dạng giọt 3 µm có 400 m² và cần 0,8 g vỏ. Một lòng đỏ 17 g có khoảng 2,7 g protein và 1,5 g lecithin, cộng lại là 4,2 g [@wikipediaeggyolk2026]. Đó là *gấp năm lần* lượng cần dùng.

Vậy ai đoán "quá ít" là đoán sai. Một lòng đỏ phủ được cả cốc dầu, kể cả khi các giọt chỉ còn 0,6 µm. Cái phới không làm ra được những giọt nhỏ như thế. Lớp vỏ không phải là thứ hết trước.

Vậy thì là thứ gì? Hãy nhìn sang phía bên kia của lớp vỏ: nhìn vào nước. Lòng đỏ đem theo 8 hoặc 9 g nước, và vài thìa giấm thêm vào một ít nữa. Tất cả các giọt phải nằm vừa trong lượng nước ít ỏi này. Đó mới là giới hạn thật, và @sec:yol-more-oil nói về nó.

Một phép thử cũng cho thấy điều ấy. Trong một nhũ tương có 70 phần trăm dầu, 1 phần trăm một loại protein của sữa đã đủ phủ hết các giọt. Thêm nữa cũng không làm các giọt nhỏ đi [@pei2023]. Phần protein dư ở lại trong nước mà chẳng có việc gì làm.

## Nếu ít quá thì sao? {#sec:yol-too-little}

::: figure fig:yol-enough {fig=e3-10-enough-skin-or-not width=1}
Bên trái: đủ chất nhũ hoá, và cả 27 giọt đều có vỏ kín. Ở giữa: vẫn những giọt ấy, với một phần ba lượng vỏ. Chỗ nào hai mảng trần gặp nhau thì dầu nhập lại. Bên phải: cũng chỗ dầu ấy trong một quả cầu, rộng gấp ba. Bề mặt của nó chỉ bằng một phần ba, nên lượng vỏ đang có là đủ.
:::

Khi có quá ít chất nhũ hoá, các giọt có những mảng trần. Hai mảng trần gặp nhau thì dầu chạm dầu, và các giọt nhập lại. Một cặp đã nhập có ít diện tích hơn hai giọt. Vậy cũng lượng vỏ ấy phủ được một phần lớn hơn. Các giọt cứ nhập lại cho đến khi phần còn lại được phủ kín, rồi dừng (@fig:yol-enough). Vì vậy, nhũ tương thiếu vỏ không có nghĩa là không có nhũ tương. Đó là một nhũ tương thô.

Nhờ đó @eq:yol-area có thêm một công dụng. Đảo nó lại, và nó cho biết với một lượng vỏ cho trước thì các giọt nhỏ nhất có thể là bao nhiêu:

$$ d_\text{min} = \frac{6V}{A} = \frac{6V\,\Gamma}{m} , $$ {#eq:yol-finest}

với $m$ là khối lượng chất nhũ hoá và $\Gamma$ là khối lượng trên mỗi mét vuông, mà chúng ta đã lấy là 2 mg/m².

::: check chk:yol-skin
1. Bạn làm các giọt của một nhũ tương nhỏ đi ba lần. Diện tích thay đổi thế nào, và số giọt thay đổi thế nào?
2. 100 mL dầu chỉ có 0,1 g chất nhũ hoá với $\Gamma = 2$ mg/m². Những giọt nhỏ nhất tồn tại được là bao nhiêu?
3. Một người bạn nói: "Nhũ tương còn thô, vậy tôi phải đánh lâu hơn." Khi nào câu ấy đúng, và khi nào làm thế cũng vô ích?
:::

**Nhìn lại.** Diện tích của tất cả các giọt là $3V/r$. Với một cốc dầu, nó rộng bằng một khu vườn lớn, và một lòng đỏ có lượng vỏ gấp mấy lần mức mà diện tích ấy cần. Vậy các giọt đã được phủ kín. Chúng có ở yên tại chỗ không?
