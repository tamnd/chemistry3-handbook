---
title: Phân tử dao động
source: content/P6-statistical-thermodynamics/05-spinning-and-shaking/04-a-molecule-that-shakes.md
source_hash: 546884fc
translator: agent:vi-2026-12
reviewed_by: ""
---

Bậc cầu thang thứ ba là dao động. Cái tổng của nó ngắn nhất trong tất cả, và bạn đã có nó từ Chương 3.

## Cái thang của một liên kết {#sec:stp-ladder}

Một liên kết dao động có các mức với bậc đều nhau (@law:vib-ladder). Ta tính từ mức thấp nhất của nó. Khi ấy các năng lượng là 0, $k\theta_\mathrm{v}$, $2k\theta_\mathrm{v}$ và cứ thế, mỗi mức một trạng thái. @ex:bol-iodine đã xếp phân tử lên cái thang này cho iodine: ở 25 °C, trong một nghìn phân tử có 643 phân tử ở nấc thấp nhất (@fig:stp-iodine).

::: figure fig:stp-iodine {fig=p6-05-ladder-of-iodine width=1}
Một nghìn phân tử trên các cái thang của chúng ở 25 °C: iodine, chlorine và nitơ. Mỗi chấm thay cho mười phân tử, còn các con số thì đúng đến từng phân tử. Các bậc được vẽ cùng một tỉ lệ.
:::

::: law law:stp-vibration (Một liên kết dao động) {lean="none: tổng của một dãy có thừa số cố định, đã chỉ ra ở Chương 3"}
Một chuyển động có các bậc đều nhau $k\theta_\mathrm{v}$ thì có tổng
$$ q_\mathrm{vib} = \frac{1}{1-\mathrm{e}^{-\theta_\mathrm{v}/T}}. $$ {#eq:stp-vib}
Với $x = \theta_\mathrm{v}/T$, chuyển động ấy nhận nhiệt
$$ C_\mathrm{vib} = R\,\frac{x^2\,\mathrm{e}^x}{(\mathrm{e}^x-1)^2}. $$ {#eq:stp-vib-heat}
:::

Đây chính là @eq:prt-ladder-heat, chỉ khác là tính cho một mol và dùng tên mới của cái bậc. Mọi liên kết trên đời dùng chung một đường cong. @fig:stp-shaking-heat vẽ đường cong ấy theo $T/\theta_\mathrm{v}$.

::: figure fig:stp-shaking-heat {fig=p6-05-heat-of-shaking width=1}
Nhiệt dung của một cái thang có bậc đều. Các dấu là chín liên kết ở 25 °C. Mỗi liên kết có chỗ riêng trên cùng một đường cong, vì mỗi liên kết có $\theta_\mathrm{v}$ riêng.
:::

Ba điểm của đường cong này đáng nhớ trong đầu. Ở một phần mười của $\theta_\mathrm{v}$, dao động nhận 0,5 % của $R$, vậy là nó ngủ. Ở một phần ba, nó thức được một nửa, với 0,50 $R$. Ở $T = \theta_\mathrm{v}$, nó có 0,92 $R$, và từ đó nó nhích dần lên một $R$.

| Liên kết | $\theta_\mathrm{v}$, K | 298 K | 500 K | 1000 K | 3000 K |
| -------- | ------: | ------: | ------: | ------: | ------: |
| $\ce{H2}$ | 5983 | 0,000 | 0,001 | 0,091 | 0,725 |
| $\ce{N2}$ | 3352 | 0,002 | 0,055 | 0,422 | 0,902 |
| $\ce{HI}$ | 3208 | 0,002 | 0,068 | 0,452 | 0,910 |
| $\ce{CO}$ | 3084 | 0,003 | 0,080 | 0,478 | 0,916 |
| $\ce{O2}$ | 2239 | 0,031 | 0,233 | 0,669 | 0,955 |
| $\ce{Cl2}$ | 798 | 0,568 | 0,812 | 0,949 | 0,994 |
| $\ce{I2}$ | 307 | 0,916 | 0,969 | 0,992 | 0,999 |

Table: Phần nhiệt dung của dao động, tính theo $R$, ở bốn nhiệt độ, từ @eq:stp-vib-heat.

Vậy chlorine ngồi giữa hai bậc cầu thang vì 298 K nằm giữa một phần ba của 798 K và cả con số ấy. Còn iodine thì gần đến đỉnh.

::: check chk:stp-half-awake
@fig:stp-check-half vẽ phần nhiệt dung của dao động cho iodine, chlorine và oxygen, không ghi tên. Đường cong nào là chlorine? Ở nhiệt độ nào nó thức được một nửa?
:::

::: figure fig:stp-check-half {fig=p6-05-check-half-awake width=1}
Phần nhiệt dung của dao động cho ba khí, theo nhiệt độ. Đường gạch là một nửa của $R$.
:::

## Mỗi bình phương nửa kT {#sec:stp-squares}

Hãy nhìn các bậc cầu thang một lần nữa: $\tfrac32R$, rồi $R$, rồi $R$. Khi một chuyển động đã thức hẳn, phần nhiệt dung của nó không phụ thuộc vào khối lượng, vào chiều dài hay vào độ cứng của lò xo. Phải có một lí do đơn giản.

Năng lượng bay theo một hướng là $\tfrac12mv^2$. Đó là một con số nhân với *bình phương* của tốc độ. Năng lượng của một lò xo bị kéo dãn là một con số nhân với bình phương của độ dãn. Bây giờ hãy lấy bất kì năng lượng nào có dạng $aX^2$, trong đó $X$ nhận được mọi giá trị, và các bậc nhỏ đến nỗi ta không cần nhìn thấy.

::: derivation der:stp-half-kt (Một bình phương tốn bao nhiêu) {lean="none: diện tích dưới một đường cong hình chuông, đã chỉ ra ở Chương 4"}
1. Cái tổng theo mọi $X$ tỉ lệ với diện tích dưới $\mathrm{e}^{-aX^2/(kT)}$. Đó là một quả chuông.
2. Diện tích của quả chuông tỉ lệ với độ rộng, và độ rộng đi theo $\sqrt{kT/a}$ (@eq:mon-bell). Vậy $q = \text{con số}\times\sqrt T$.
3. Khi ấy $\ln q = \tfrac12\ln T$ cộng một con số không có $T$. Độ dốc của nó là $1/(2T)$.
4. Năng lượng là $kT^2$ nhân với độ dốc: $\tfrac12kT$. Con số $a$ đã biến mất.
:::

::: law law:stp-equipartition (Mỗi bình phương nửa $kT$) {lean="none: suy ra từ diện tích của quả chuông; bài nói khi nào nó sai"}
Khi mọi bậc của một chuyển động nhỏ hơn $kT$ rất nhiều, mỗi bình phương trong năng lượng của nó giữ trung bình $\tfrac12kT$, và góp $\tfrac12R$ vào nhiệt dung của một mol.
:::

Đó là định luật về **sự phân bố đều năng lượng**: mọi bình phương được phần bằng nhau. Nhờ định luật này, bạn tìm được đỉnh của mỗi bậc cầu thang chỉ bằng cách đếm. Chuyển động bay có ba bình phương, mỗi hướng một tốc độ. Phân tử thẳng quay được quanh hai trục, thành hai bình phương. Một dao động có hai: một cho tốc độ và một cho độ dãn. Tất cả là $3 + 2 + 2 = 7$ nửa (@fig:stp-squares).

::: figure fig:stp-squares {fig=p6-05-half-kt-for-each-square width=1}
Các bình phương trong năng lượng của một phân tử có hai nguyên tử. Mỗi bình phương đáng giá $\tfrac12R$, nếu chuyển động của nó đang thức.
:::

Iodine có ở $\tfrac72R$ không? Với 3,44 thì gần như thế. Còn nitơ? Đếm bình phương thì được 3,5, mà bảng ghi 2,50. Ở đây định luật sai trọn một $R$, và nó sai vì một lí do mà bạn đã biết. *Định luật ấy không có bậc nào cả.* Nó coi các mức là một sàn nhà phẳng lì. Với dao động của nitơ, bậc đầu tiên cao 11 $kT$.

::: pitfall pit:stp-equipartition (Định luật có điều kiện)
Đừng bao giờ dùng "mỗi bình phương nửa $kT$" khi chưa nhìn $\theta$. Quy tắc này luôn tốt với chuyển động bay. Nó tốt với chuyển động quay của mọi chất khí vào một ngày ấm. Với dao động của một liên kết thì hiếm khi nó tốt.
:::

## Khi nào được quên các bậc? {#sec:stp-classical}

Phép đếm không có bậc gọi là phép đếm cổ điển. @fig:stp-classical cho thấy khi nào được phép dùng nó. Các cột là cái tổng thật theo cái thang, còn diện tích dưới đường cong là cái tổng cổ điển. Khi bậc nhỏ, các cột lấp đầy diện tích. Khi bậc lớn, chỉ có một cột và hầu như không còn gì khác.

::: figure fig:stp-classical {fig=p6-05-classical-as-a-limit width=1}
Cái tổng theo một cái thang, vẽ bằng các cột, và diện tích mà phép đếm không có bậc đặt vào chỗ ấy. Trái: $T = 5\,\theta_\mathrm{v}$. Phải: $T = 0{,}3\,\theta_\mathrm{v}$.
:::

::: example ex:stp-classical (Sàn nhà phẳng sai bao nhiêu?)
Ở $T = 5\,\theta_\mathrm{v}$, diện tích là 5,00, còn cái tổng là $1/(1-\mathrm{e}^{-0{,}2}) = \qty{5.517}{}$. Năng lượng trung bình là $1/(\mathrm{e}^{0{,}2}-1) = 4{,}517$ bậc, mà sàn nhà phẳng nói là 5. *Cả hai lệch chừng một nửa.* Nhưng nhiệt dung là 0,997 $R$, chỉ sai 0,3 %.

*Nhìn lại.* Nửa bậc trong năng lượng là một người bạn cũ. Cái thang bắt đầu cao hơn đáy của lò xo nửa bậc (@def:vib-zero-point-energy), và ta đã gọi nấc đầu tiên của nó là không. Một lượng cố định thì không quan trọng với nhiệt dung.
:::

Vậy phép đếm cổ điển cho *nhiệt dung* đã tốt từ rất lâu trước khi phép đếm *số trạng thái* trở nên tốt. Muốn nhiệt dung đúng đến 1 %, $T$ phải gấp ba lần $\theta_\mathrm{v}$. Với chuyển động quay thì còn nhanh hơn.

## Liên kết thật không phải là cái thang {#sec:stp-shrinking}

Càng lên cao, các bậc của một liên kết thật càng nhỏ (@law:vib-anharmonic). Các nấc cao nằm thấp hơn so với trên cái thang của ta, nên có nhiều phân tử lên đến đó hơn, và chúng giữ nhiều năng lượng hơn. Với chlorine ở 1000 K, ba bậc cầu thang của ta cho $C_p = 4{,}449\,R$, còn bảng ghi 4,503 $R$ [@janaf1998].

::: figure fig:stp-shrinking {fig=p6-05-last-steps-get-smaller width=1}
Các nấc thấp nhất của liên kết trong chlorine. Bên trái là cái thang có bậc đều, bên phải là các mức lấy từ phổ. Ở nấc cách đáy mười bậc, mức thật nằm thấp hơn 0,43 bậc.
:::

Các bậc nhỏ dần (@fig:stp-shrinking) gây ra chừng một nửa khoảng hở 0,054 $R$ này. Phần còn lại chủ yếu là vì liên kết dài ra khi phân tử quay nhanh hoặc dao động. Tất cả chuyện ấy chỉ là một phần trăm, và vào một ngày ấm thì còn ít hơn nhiều. Nhưng khi ai đó đưa cho bạn một nhiệt dung có năm chữ số, hãy hỏi họ đã tính đến những gì.
