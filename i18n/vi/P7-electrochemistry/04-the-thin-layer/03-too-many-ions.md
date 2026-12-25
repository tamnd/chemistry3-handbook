---
title: Quá nhiều ion
source: content/P7-electrochemistry/04-the-thin-layer/03-too-many-ions.md
source_hash: 6c0948fe
translator: agent:vi-2026-12
reviewed_by: ""
---

Định luật về đám mây phẳng không có giới hạn trên. Đưa 0,5 V vào, và hàm sinh cho một số có bốn chữ số. Chỉ cần ngồi một giờ với máy tính bỏ túi, bạn sẽ thấy có gì đó hỏng từ lâu trước chỗ ấy.

## 240 mol trong một lít {#sec:lay-too-many}

::: example ex:lay-impossible (200 mV sẽ gây ra điều gì)
Một bức tường có $\varphi_0 = \qty{200}{mV}$ trong dung dịch 0,1 mol/L. Ion âm ở sát tường đặc bao nhiêu?

*Lời giải.* Theo @eq:lay-ions, $\mathrm{e}^{38{,}9\times0{,}200} = 2400$. Vậy kết quả là 240 mol/L.

*Điều đó có thể không?* Nước tinh khiết có 55 mol phân tử trong một lít. Ở 240 mol/L, mỗi ion có riêng một khối lập phương cạnh 0,19 nm. Một ion sodium không có chút nước nào đã rộng 0,20 nm.
:::

Không thể được. Thuyết này cho ta các điểm, và các điểm có thể nằm chồng lên nhau. Ion thật thì mặc áo nước. Hãy lấy 0,8 nm làm bề rộng của một ion có thêm một phân tử nước ở mỗi bên. Khi ấy một lít chứa được 3,2 mol ion, xếp khít như những cái hộp. Dung dịch 0,1 mol/L của ta chạm đến giới hạn này ở điện thế 90 mV.

::: figure fig:lay-two-hundred-forty-moles {fig=p7-04-two-hundred-forty-moles width=1}
Hai khối lập phương cạnh 2,4 nm ở sát tường, nhìn từ bên cạnh. Bên trái: ở 200 mV, định luật đòi 2000 điểm, và chúng tôi vẽ một phần mười. Bên phải: những ion mặc áo nước tìm được chỗ. Có 27 ion, ba ion dọc mỗi cạnh.
:::

Bây giờ bạn thấy vì sao nỗi phiền này không xuất hiện ở Chương 3. Ở đó ion ở giữa chỉ có một điện tích, và ta ở cách xa nó. Ở đây điện áp nằm trong tay *chúng ta*. Một ion không chọn được điện thế của mình, còn điện cực thì phải nhận điện thế mà ta đưa cho nó.

## Lớp cứng {#sec:lay-hard-layer}

Một ion mặc áo nước không thể đến gần hơn cỡ của chính nó. Vậy giữa kim loại và những ion đầu tiên có một khoảng không chứa điện tích nào. Năm 1924, Otto Stern ghép hai bức tranh lại với nhau: các ion đứng sát tường thành một tấm, và làn sương ở phía sau chúng [@wikipediadoublelayer2026]. Chúng ta gọi khoảng trống ấy là *lớp cứng*. Nó có bề dày cố định, và nó không để ý có bao nhiêu muối.

::: figure fig:lay-hard-layer {fig=p7-04-hard-layer width=1}
Ranh giới giữa một kim loại và nước muối. Các phân tử nước đứng sát kim loại. Những ion đầu tiên đến gần chừng nào lớp nước của chúng còn cho phép. Sau chúng là chỗ làn sương bắt đầu. Các bề rộng vẽ đúng tỉ lệ cho 0,1 mol/L, và các ion được vẽ thành hình tròn.
:::

Đây là một tụ điện kiểu cũ. Khe của nó là 0,3 nm. Với hằng số điện môi của nước, 78,4, nó sẽ có 230 µF/cm². Sách vở ghi 20 µF/cm², vậy có gì đó lệch mười lần. Khe không thể rộng hơn nhiều đến thế. Vậy hằng số điện môi phải nhỏ hơn. Trong một cốc nước, các phân tử xoay theo điện trường, và con số 78 từ đó mà ra. Ở sát kim loại, chúng bị giữ lại và không xoay tự do được (@fig:lay-water-that-cannot-turn). Chỉ còn lại khoảng 6 [@wikipediadoublelayer2026]:
$$ C_\text{cứng} = \frac{6 \times \qty{8.854e-12}{}}{\qty{0.3e-9}{}} = \qty{0.18}{F/m^2} = 18\ \text{µF/cm}^2. $$ {#eq:lay-hard}

::: figure fig:lay-water-that-cannot-turn {fig=p7-04-water-that-cannot-turn width=1}
Bên trái: các phân tử ở giữa khối nước xoay một chút theo điện trường, và điện trường riêng của chúng làm nó yếu đi. Bên phải: các phân tử ở sát kim loại bị giữ lại. Chúng xoay ít hơn, nên điện trường vẫn mạnh.
:::

Con số này đến từ một độ dài và một hằng số điện môi, và cả hai đều là số thô. Đừng đọc nó như một phép đo. Nó nói rằng 20 là một cỡ hợp lí, và không ai nên đi tìm 200 hay 2.

## Hai cái nối tiếp {#sec:lay-two-in-a-row}

Vậy có hai tụ điện, cái này đứng sau cái kia. Bạn đo được cái nào?

::: figure fig:lay-two-in-series {fig=p7-04-two-in-series width=1}
Lớp cứng và đám mây như hai tụ điện nối tiếp. Trên cả hai có cùng một điện tích. Chúng chia nhau số vôn, và tụ điện nhỏ hơn nhận phần nhiều hơn.
:::

::: derivation der:lay-two-in-series (Cái nhỏ hơn quyết định) {lean="none: tổng của hai điện áp"}
Điện áp qua ranh giới là tổng của hai bậc, $E = \varphi_\text{cứng} + \varphi_0$, cộng thêm một hằng số. Điện tích $\sigma$ trên kim loại là điện tích đứng sau cả hai bậc. Vậy thêm một chút điện tích $\mathrm{d}\sigma$ thì tốn
$$ \mathrm{d}E = \frac{\mathrm{d}\sigma}{C_\text{cứng}} + \frac{\mathrm{d}\sigma}{C_\text{mây}}. $$
Chia cho $\mathrm{d}\sigma$, và dùng @eq:lay-capacitance:
$$ \frac{1}{C_\mathrm{d}} = \frac{1}{C_\text{cứng}} + \frac{1}{C_\text{mây}}. $$ {#eq:lay-series}
Tổng ở vế phải lớn hơn từng phần của nó. Vậy $C_\mathrm{d}$ nhỏ hơn cái nhỏ hơn trong hai cái.
:::

Hãy lấy 20 µF/cm² cho lớp cứng. Ở đáy của chỗ trũng, ta được

| Muối, mol/L | $\lambda_\mathrm{D}$, nm | đám mây, µF/cm² | cả hai nối tiếp, µF/cm² | phần của một điện áp nhỏ nằm trong đám mây |
| --- | --- | --- | --- | --- |
| 0,0001 | 30,4 | 2,3 | 2,0 | 90 phần trăm |
| 0,001 | 9,6 | 7,2 | 5,3 | 73 phần trăm |
| 0,01 | 3,0 | 22,8 | 10,7 | 47 phần trăm |
| 0,1 | 0,96 | 72 | 15,7 | 22 phần trăm |
| 1 | 0,30 | 228 | 18,4 | 8 phần trăm |

Trong muối loãng, đám mây quyết định, còn trong muối đặc thì lớp cứng quyết định. Đó là câu trả lời cho câu hỏi ở đầu chương. Muối nhiều gấp một nghìn lần, từ 0,0001 lên 0,1 mol/L, làm đám mây tốt hơn 32 lần. Đó là câu C, và nó quên mất bạn đồng hành. Hai cái nối tiếp tăng từ 2,05 lên 15,7, tức là 7,6 lần. Câu B đúng.

::: figure fig:lay-series-dial {fig=p7-04-series-dial width=1}
Điện dung của cả hai lớp nối tiếp theo điện áp, cho bốn nồng độ. Lớp cứng đặt một cái trần 20 µF/cm² lên trên tất cả. Trong 0,1 mol/L, chỗ trũng gần như không còn. Hình tính ra.
:::

Bạn đồng hành này cũng cứu đám mây khỏi con số 240 mol/L. Hãy đặt 0,5 V lên ranh giới trong 0,1 mol/L. Đám mây chỉ nhận 80 mV, còn lớp cứng nhận 420 mV kia (@fig:lay-fall-of-the-potential). Khi ấy các ion âm ở mép trong dày gấp 23 lần bình thường, 2,3 mol/L. Như thế là nhiều, nhưng chúng vẫn có chỗ.

::: figure fig:lay-fall-of-the-potential {fig=p7-04-fall-of-the-potential width=1}
Điện thế đi từ kim loại vào nước, cho một bậc 0,2 V ở ba nồng độ. Đoạn thẳng là lớp cứng, đoạn cong là đám mây. Trong muối loãng, phần lớn chỗ giảm nằm xa kim loại. Hình tính ra.
:::

Với Chương 7, hình này là một lời nhắc phải cẩn thận. Một phản ứng ở mặt kim loại chỉ cảm thấy phần điện áp nằm giữa kim loại và chỗ của ion. Trong 0,1 mol/L, đó là gần như toàn bộ. Trong muối loãng, và ở điện áp nhỏ, đó chỉ là một phần nhỏ. Đây là một lí do khiến người ta cho thật nhiều muối vào trước khi đo tốc độ.

::: figure fig:lay-check-who-decides {fig=p7-04-check-who-decides width=1}
Bốn ranh giới cho câu hỏi dưới đây, với lớp cứng và đám mây ghi bằng số. Trong bốn số cho cả hai nối tiếp, có hai số còn thiếu.
:::

::: check chk:too-many-ions
1. Hãy điền hai số còn thiếu trong @fig:lay-check-who-decides. Ở ranh giới nào trong bốn cái, một đám mây tốt hơn sẽ có ích?
2. Lớp cứng dày lên gấp đôi, vì các ion mặc nhiều nước hơn. $C_\mathrm{d}$ thay đổi thế nào trong 0,0001 và trong 1 mol/L?
3. Bạn vẽ $1/C_\mathrm{d}$ ở đáy của chỗ trũng theo $1/C_\text{mây}$ cho nhiều nồng độ. Theo @eq:lay-series, bạn được đường gì? Độ dốc của nó và độ cao của nó ở đầu bên trái bằng bao nhiêu?
4. Vì sao lớp cứng làm chỗ trũng bớt sâu, dù nó không biết gì về muối?
:::
