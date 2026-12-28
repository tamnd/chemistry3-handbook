---
title: Cái trục là một chiếc đồng hồ
source: content/P7-electrochemistry/10-the-curve-with-two-peaks/01-an-axis-that-is-a-clock.md
source_hash: 64e4f663
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn trục nằm ngang ở dưới con vịt. Trên đó ghi "điện thế". Điều ấy đúng, nhưng mới chỉ là một nửa sự thật.

## Công thức làm ra nó {#sec:duk-recipe}

Một dụng cụ giữ kim loại ở điện thế $E$ và thay đổi điện thế ấy với tốc độ đều. Nó bắt đầu ở $E_1$. Sau vài giây, nó đến $E_2$ và quay đầu. Rồi nó trở về $E_1$ cũng với tốc độ ấy.

::: figure fig:duk-triangle-of-volts {fig=p7-10-triangle-of-volts width=1}
Việc của dụng cụ: điện thế đi lên rồi trở về. Độ dốc của hai vạch là tốc độ quét, ở đây là 0,1 V trong mỗi giây. Số 0 của thang này là chỗ hai dạng của cặp bằng nhau ở kim loại.
:::

Tốc độ ấy gọi là *tốc độ quét* $v$. Đơn vị của nó là vôn trong một giây, V/s. Lúc quay đầu là $t_\mathrm{turn} = (E_2 - E_1)/v$. Vậy
$$ E = E_1 + vt \quad\text{trên lượt đi}, \qquad E = E_2 - v\,(t - t_\mathrm{turn}) \quad\text{trên lượt về}. $$ {#eq:duk-ramp}

Hãy đọc phương trình này từ phải sang trái. Biết $E$ và biết mình ở nhánh nào của đường cong, bạn biết *thời gian*. Cái trục là một chiếc đồng hồ. Trên lượt đi, nó chạy sang phải, và trên lượt về, nó chạy sang trái.

::: example ex:duk-clock (Trên đường cong là mấy giờ?)
Một lần quét bắt đầu ở 200 mV dưới điểm giữa, đi đến 200 mV trên điểm giữa rồi trở về, với 0,1 V/s. Lúc nào nó đi qua chỗ 50 mV trên điểm giữa?

*Lượt đi.* Từ −200 đến +50 mV là 0,25 V. Với 0,1 V/s thì mất 2,5 s.

*Quay đầu.* 0,40 V mất 4,0 s.

*Lượt về.* Từ +200 đến +50 mV là 0,15 V, tức là thêm 1,5 s. Lúc ấy là 5,5 s.

*Kết quả.* Một chỗ trên trục có hai lúc, 2,5 s và 5,5 s. Giữa hai lúc ấy là ba giây, và trong ba giây kim loại đã dùng hết chất phản ứng cạnh nó và làm ra sản phẩm. Dòng điện không giống nhau thì có gì lạ đâu.
:::

::: definition def:duk-voltammogram (Đường vôn-ampe vòng) {lean="none: một định nghĩa"}
**Đường vôn-ampe vòng** là dòng điện của một điện cực trong chất lỏng đứng yên, vẽ theo điện thế của nó, trong lúc điện thế đi với tốc độ đều đến một chỗ quay đầu rồi trở về. Lượt đi và lượt về vẽ trên cùng một trục.
:::

Trong cái tên có chữ "vôn" và chữ "ampe". Chữ "vòng" nói rằng điện thế trở về nơi nó bắt đầu. Tên tiếng Anh là *cyclic voltammogram*, và phần đuôi *-gram* nghĩa là thứ được viết ra.

## Mở nó ra {#sec:duk-unfold}

Nếu cái trục là một chiếc đồng hồ biết quay đầu, ta có thể mở nó ra. Lấy lượt về và đặt nó sang bên phải lượt đi. Con vịt trở thành một trục thời gian.

::: figure fig:duk-unfold-the-duck {fig=p7-10-unfold-the-duck width=1 interactive=p7-unfold-the-duck}
Cùng một đường cong, vẽ hai lần. Bên trái: gấp lại, theo điện thế. Bên phải: mở ra, theo thời gian. Trong hình động, bạn tự tay kéo đường cong mở ra. Tính cho chất phản ứng của chương này ở 0,1 V/s.
:::

Trong hình đã mở, câu chuyện rất dễ đọc. Trong một giây đầu, chẳng có gì xảy ra. Dòng điện leo lên một cái đỉnh rồi giảm, như sau một bước nhảy ở Chương 9. Rồi dụng cụ quay đầu. Dòng điện cứ giảm tiếp, đi qua 0, làm ra một cái đỉnh trái dấu rồi tắt dần.

Chỉ nhìn đường cong đã mở một lần, bạn đã có một nửa câu trả lời. Ở chỗ đường cong bị gấp, hai khoảnh khắc nằm chồng lên nhau. Khoảnh khắc thứ hai có một quá khứ mà khoảnh khắc thứ nhất không có.

## Lại ba điện cực {#sec:duk-three}

Một mình một kim loại trong cốc thì không có điện thế nào để bạn đọc. Bạn cần một điện cực thứ hai giữ nguyên điện thế của mình, và một điện cực thứ ba để dòng điện chạy qua. Đó là bộ ba ở @sec:sit-three-electrodes. Các sách gọi điện cực đang được nghiên cứu là *điện cực làm việc*.

::: figure fig:duk-three-electrodes-again {fig=p7-10-three-electrodes-again width=1}
Bình đo đã cho ra các đường cong cobalt của @sec:duk-cobalt, vẽ theo lời của bài báo [@sheng2024]. Dòng điện chạy giữa cái đĩa và sợi dây platinum. Điện thế của đĩa đọc so với điện cực bạc. Hình không đúng tỉ lệ.
:::

Cái đĩa trong bình này nhỏ, rộng 3 mm, nên dòng điện của nó chỉ vài phần trăm miliampe. Chất lỏng chứa đầy một muối không phản ứng (@sec:way-extra-salt). Không ai khuấy. Mọi điều này đều có lí do mà bạn biết từ Chương 9: không có trường và không có dòng chảy thì chỉ còn việc tự đi.

## Phía nào là trên? {#sec:duk-which-way}

Các nhà hoá học không thống nhất với nhau về cách vẽ một con vịt. Trong sách này, dòng điện của sự oxi hoá là dương và chĩa lên, còn điện thế tăng về bên phải. Nhiều bài báo vẽ ngược cả hai điều. Khi ấy con vịt lộn đầu xuống và nhìn sang phía kia.

::: figure fig:duk-which-way-is-up {fig=p7-10-which-way-is-up width=1}
Hai thói quen vẽ cùng một phép đo. Hãy nhìn các con số trên trục trước khi đọc một đường cong.
:::

Còn một lí do nữa làm con vịt lộn ngược. Trong các ví dụ của chúng ta, chất phản ứng trong cốc là *dạng khử*, và nó cho electron. Nếu trong cốc là *dạng oxi hoá* thì lần quét bắt đầu ở đầu dương và đi sang trái. Khi ấy đỉnh thứ nhất chĩa xuống. @sec:duk-cobalt có một đường cong như thế.

Vậy bạn hỏi ba câu trước khi nhìn vào chi tiết. Sự oxi hoá mang dấu gì? Các con số tăng về phía nào? Lần quét bắt đầu ở đâu?

::: figure fig:duk-check-fold-it {fig=p7-10-check-fold-it width=1}
Cho câu 1. Năm khoảnh khắc trên trục thời gian, và năm chỗ trên đường cong gấp lại.
:::

::: check chk:an-axis-that-is-a-clock
1. Trong @fig:duk-check-fold-it, chữ nào đi với số nào?
2. Một lần quét đi từ 0,10 V đến 0,70 V rồi trở về với 0,05 V/s. Nó mất bao lâu? Vào hai lúc nào thì điện thế là 0,60 V?
3. Bạn tăng tốc độ quét lên gấp đôi. Hình tam giác của @fig:duk-triangle-of-volts thay đổi thế nào?
4. Trong một bài báo, đỉnh thứ nhất chĩa xuống, và các con số trên trục tăng về bên trái. Một người bạn nói: "Vậy đây là sự khử." Bạn ấy có đúng không?
:::
