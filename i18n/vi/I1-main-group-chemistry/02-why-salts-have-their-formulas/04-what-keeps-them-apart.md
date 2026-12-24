---
title: Cái gì giữ chúng cách nhau
source: content/I1-main-group-chemistry/02-why-salts-have-their-formulas/04-what-keeps-them-apart.md
source_hash: 8cd078c3
translator: agent:vi-2026-12
reviewed_by: ""
---

Những điểm hút nhau thì rơi vào nhau. Nếu chỉ có lực hút của @eq:cyc-madelung, một tinh thể muối sẽ co lại đến không còn gì và toả năng lượng mãi không hết. Thế mà bạn đứng lên nó, nó cũng chẳng co lại. Có cái gì đó đẩy trả.

## Hai đám mây gặp nhau {#sec:cyc-two-clouds}

Lực đẩy bắt đầu ở chỗ đám mây của hai ion gặp nhau. @fig:cyc-two-clouds-meet vẽ cảnh ấy. Cả hai lớp đều đầy. Khi hai đám mây chung nhau một khoảng không gian, các electron của chúng không thể cùng ở lại những trạng thái thấp, vì mỗi trạng thái đã có hai electron chiếm. Một số phải lên cao hơn, và việc ấy tốn năng lượng. Đó chính là lực đẩy mà bạn đã biết giữa hai nguyên tử helium.

::: figure fig:cyc-two-clouds-meet {fig=i1-02-two-clouds-meet width=1}
Hai ion có lớp đầy ở ba khoảng cách. Khi ở xa, chỉ có lực hút. Ở vị trí của chúng trong tinh thể, hai đám mây chạm nhau. Gần hơn nữa thì phần chung của hai đám mây tốn nhiều hơn phần lực hút đem lại. Các đám mây là hình vẽ, không phải kết quả tính.
:::

Một đám mây không có mép rõ, vậy mà lực đẩy lại đến đột ngột. Chỉ gần thêm một chút, nó đã mạnh hơn nhiều. Chúng ta cần một công thức cư xử như thế. Đơn giản nhất là một luỹ thừa cao của khoảng cách: $B/r^n$, với $n$ nằm đâu đó giữa 5 và 12. Dạng này là một lời đoán năm 1918 của Max Born và Alfred Landé, và nó được chọn vì tính toán được với nó [@libretextsbornlande2026]. $B$ nói lực đẩy mạnh bao nhiêu, còn $n$ nói nó đột ngột đến đâu.

Khi đó năng lượng của một mol tinh thể, ở khoảng cách $r$ bất kì giữa hai láng giềng, là

$$ E(r) = -\frac{M_\mathrm{A}\,C\,\lvert z_+z_-\rvert}{r} + \frac{B}{r^n}. $$ {#eq:cyc-pull-and-push}

@fig:cyc-pull-and-push vẽ hai phần và tổng của chúng. Tổng có một thung lũng. Tinh thể đứng ở đó.

::: figure fig:cyc-pull-and-push {fig=i1-02-pull-and-push width=1}
Lực hút, lực đẩy và tổng của chúng trong NaCl, với $n = 8$. Chỗ thấp nhất của tổng nằm ở 282,0 pm. Ở đó phần đẩy cao bằng một phần tám phần hút.
:::

## Năng lượng ở đáy {#sec:cyc-at-the-bottom}

$B$ trông thật phiền, vì chúng ta không biết nó. Nhưng chúng ta biết một điều khác. Tia X cho biết đáy thung lũng ở đâu. Ở đáy thì đường cong nằm ngang, và chỉ riêng điều này đã đủ để loại bỏ $B$.

::: derivation der:cyc-born-lande (Năng lượng ở chỗ độ dốc bằng không) {lean="none: một đạo hàm cho bằng không, một bước của toán phổ thông"}
Hãy viết gọn $A = M_\mathrm{A} C \lvert z_+z_-\rvert$. Độ dốc của $E(r) = -A/r + B/r^n$ là
$$ \frac{\mathrm{d}E}{\mathrm{d}r} = \frac{A}{r^2} - \frac{nB}{r^{n+1}}. $$
Ở $r = r_0$ nó bằng không, nên
$$ \frac{nB}{r_0^{n+1}} = \frac{A}{r_0^2} \qquad\text{và do đó}\qquad \frac{B}{r_0^n} = \frac1n \cdot \frac{A}{r_0}. $$
Ở đáy, phần đẩy bằng một phần $n$ của phần hút. Hãy đưa điều này vào $E$:
$$ E(r_0) = -\frac{A}{r_0} + \frac1n\cdot\frac{A}{r_0} = -\frac{A}{r_0}\left(1 - \frac1n\right). $$
:::

::: model mod:cyc-born-lande (Ước tính của Born và Landé) {lean="none: một mô hình gồm các điện tích điểm và một lực đẩy có dạng được chọn trước"}
Với một tinh thể gồm các ion có lớp đầy, năng lượng phải tốn để tách rời một mol là
$$ E_\mathrm{latt} = \frac{M_\mathrm{A}\,C\,\lvert z_+z_-\rvert}{r_0}\left(1 - \frac1n\right), \qquad C = \qty{138935}{kJ.pm/mol}. $$ {#eq:cyc-born-lande}
Nó cần kiểu mạng, các điện tích, một khoảng cách và số mũ $n$.
:::

::: example ex:cyc-born-lande (Muối ăn từ một độ dài)
Kiểu mạng là muối mỏ, $M_\mathrm{A} = 1{,}7476$, và $r_0 = \qty{282.0}{pm}$ [@swanson1953]. Phần hút là 861,0 kJ/mol. Với số mũ, hãy lấy $n = 8$; mục sau nói vì sao. Khi đó
$$ E_\mathrm{latt} = \qty{861.0}{} \times \left(1 - \tfrac18\right) = \qty{753}{kJ/mol}. $$
Chiếc thang cho 787,4. Chúng ta thấp hơn nó 4,3 phần trăm, chỉ với một độ dài lấy từ ảnh chụp tia X và không cần đến chút nhiệt nào.
:::

Tính gộp lại thì lực đẩy làm được gì? Nó lấy lại một phần tám, tức 108 kJ/mol. Ở đáy, phần hút và phần đẩy *không* bằng nhau. Bằng nhau là độ dốc của chúng. Hai người đẩy một cái tủ từ hai phía với cùng một lực thì chưa chắc đã tốn công như nhau.

## Lực đẩy đột ngột đến đâu? {#sec:cyc-how-sudden}

Số 8 từ đâu ra? Đó là câu hỏi lực đẩy đột ngột đến đâu, và bạn có thể hỏi chính tinh thể: hãy ép nó. @fig:cyc-exponent-makes-the-wall cho thấy ba thung lũng có đáy ở cùng một khoảng cách, từ lực đẩy mềm đến lực đẩy cứng. Lực đẩy càng cứng thì vách bên trái càng dốc. Tinh thể nằm trong thung lũng dốc thì khó ép lún hơn.

::: figure fig:cyc-exponent-makes-the-wall {fig=i1-02-exponent-makes-the-wall width=0.9 interactive=valley-in-a-crystal}
Ba thung lũng của muối ăn với các số mũ 5, 8 và 12. Tất cả có đáy ở 282,0 pm. Số mũ càng lớn thì thung lũng càng sâu và càng hẹp.
:::

@fig:cyc-squeeze-for-exponent cho thấy người ta làm việc này ra sao. Với muối ăn, hai con số của lực đẩy được chỉnh cho khớp với khoảng cách đo được và với độ lún của tinh thể dưới áp suất [@decker1965].

::: figure fig:cyc-squeeze-for-exponent {fig=i1-02-squeeze-for-exponent width=1}
Một tinh thể bị ép cho biết số mũ như thế nào. Tia X đo khoảng cách giữa các ion trong lúc áp suất tăng. Hình vẽ không có con số.
:::

Với nhiều tinh thể, kết quả nằm gần một giá trị chỉ phụ thuộc vào các electron của ion, như trong bảng này [@libretextsursinus2026].

| Ion có các electron của | Ví dụ | $n$ |
| --- | --- | --: |
| helium | $\ce{Li+}$ | 5 |
| neon | $\ce{Na+}$, $\ce{Mg^2+}$, $\ce{F-}$ | 7 |
| argon | $\ce{K+}$, $\ce{Ca^2+}$, $\ce{Cl-}$ | 9 |
| krypton (kripton) | $\ce{Rb+}$, $\ce{Br-}$ | 10 |
| xenon | $\ce{Cs+}$, $\ce{I-}$ | 12 |

Người ta quen lấy trung bình của hai ion: với $\ce{NaCl}$ là $(7 + 9)/2 = 8$. Cùng nguồn ấy ghi 9,1 theo thí nghiệm. Điều đó có quan trọng không? Với $n = 7$, 8 và 9, năng lượng là 738, 753 và 765 kJ/mol. Sai cả một đơn vị ở $n$ chỉ làm kết quả xê dịch chưa đến 2 phần trăm. Phần hút gánh việc chính, còn $n$ chỉ tỉa lại cho gọn.

## Mười ba muối trên một đường thẳng {#sec:cyc-test-the-model}

Một kết quả tốt có thể là may mắn. @fig:cyc-ladder-against-balls so hai con số cho mười ba muối của lithium, natri, kali và rubidium (rubiđi). Chiếc thang đến từ nhiệt và ánh sáng. Ước tính đến từ tia X và các điện tích. Hai bên không hề biết đến nhau. Bảng ghi mười trong số mười ba muối, trừ các muối của rubidium.

::: figure fig:cyc-ladder-against-balls {fig=i1-02-ladder-against-balls width=0.9}
Năng lượng mạng lưới theo chiếc thang, so với ước tính của Born và Landé. Trên đường mảnh thì hai số bằng nhau. Mọi điểm đều nằm lệch một chút về cùng một phía. Số liệu: [@wagman1982; @swanson1953; @swanson1953a; @swanson1954; @swanson1955; @swanson1957].
:::

| Muối | $r_0$ (pm) | Thang | Ước tính | Chênh lệch |
| --- | --: | --: | --: | --: |
| LiF | 201,4 | 1046 | 1005 | −4,0 % |
| LiCl | 257,0 | 861 | 810 | −6,0 % |
| NaF | 231,7 | 928 | 898 | −3,2 % |
| NaCl | 282,0 | 787 | 753 | −4,3 % |
| NaBr | 298,9 | 751 | 717 | −4,6 % |
| NaI | 323,6 | 700 | 671 | −4,1 % |
| KF | 267,4 | 826 | 795 | −3,8 % |
| KCl | 314,7 | 718 | 686 | −4,5 % |
| KBr | 330,0 | 689 | 658 | −4,5 % |
| KI | 353,3 | 645 | 622 | −3,6 % |

Các điểm xếp thành một hàng, và đó là một dấu hiệu mạnh. Những tinh thể này chủ yếu do điện tích giữ lại. Nếu ion của muối chỉ là nửa ion, với nửa điện tích, thì lực hút sẽ chỉ bằng một phần tư số chúng ta tính.

Nhưng hãy nhìn cả cột cuối. Muối nào cũng thiếu từ 3 đến 6 phần trăm, và luôn thiếu về cùng một phía. Một sai số lệch hẳn một bên như thế không phải là ngẫu nhiên. Còn thiếu một thứ nhỏ nào đó cũng biết kéo. Một phần đã rõ: mọi đám mây đều cùng nghiêng đi một chút, như ở @sec:clouds-that-lean, mà công thức của chúng ta không có số hạng nào cho việc này. Ngoài ra, năng lượng khi đứng yên không phải là enthalpy ở 25 °C. Với muối ăn, chênh lệch sau cùng này chỉ vài kJ/mol.

::: remark rem:cyc-ladder-backwards (Một bước mà chỉ tinh thể mới đo được)
Bạn cũng có thể cho cỗ máy chạy ngược. Nếu bạn tin ước tính cho tinh thể thì chiếc thang cho bạn một bước mà không ai đo được. Hai electron trên một nguyên tử oxygen là một trường hợp như vậy: ion tự do $\ce{O^2-}$ ném một electron ra ngoài (@sec:pul-second-electron). Với $\ce{MgO}$, $\ce{CaO}$ và $\ce{SrO}$, ước tính và chiếc thang cùng nhau đặt $\ce{O^2-}$ tự do ở 1002, 972 và 939 kJ/mol phía trên khí oxygen. Đưa ion $\ce{O-}$ từ 102 lên đến đó tốn khoảng 840 đến 900. Các giá trị đã công bố mà P1 dẫn ra là 744 và 844. Kết quả của chúng ta kém chắc hơn vẻ ngoài ba chữ số của nó: tăng số mũ thêm 2 thì nó xê dịch 80 đến 150.
:::

::: figure fig:cyc-check-slope-zero {fig=i1-02-check-slope-zero width=0.8}
Dùng cho phần tự kiểm tra: năng lượng của một tinh thể theo khoảng cách giữa các láng giềng, với bốn điểm được đánh dấu.
:::

::: check chk:what-keeps-them-apart
1. Khi không ai ép, tinh thể đứng ở điểm nào trong bốn điểm của @fig:cyc-check-slope-zero? Khi bị ép mạnh thì ở điểm nào? Điều gì xảy ra ở điểm nằm tít bên phải nếu bạn buông tay?
2. Một bạn cùng lớp nói: "Ở đáy, lực hút và lực đẩy bằng nhau, nên năng lượng ở đó bằng không." Bạn trả lời thế nào?
3. Hãy tính ước tính cho một tinh thể giống $\ce{NaCl}$ với $r_0 = \qty{300}{pm}$ và $n = 10$.
4. Trong @eq:cyc-born-lande, hãy cho $n$ trở nên cực kì lớn. Điều này mô tả các ion như thế nào, và hệ số trong ngoặc trở thành gì?
:::

Ước tính cần bốn thứ, và một trong số đó là ảnh chụp bằng tia X. Một muối chưa ai làm ra thì không có ảnh nào. Liệu chúng ta có làm được mà không cần ảnh?
