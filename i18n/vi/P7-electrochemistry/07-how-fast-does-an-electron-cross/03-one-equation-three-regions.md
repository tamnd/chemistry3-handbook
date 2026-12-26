---
title: Một phương trình, ba vùng
source: content/P7-electrochemistry/07-how-fast-does-an-electron-cross/03-one-equation-three-regions.md
source_hash: 231773f2
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phương trình có hai hàm mũ có thể trông như ba định luật khác nhau. Điều đó tuỳ vào chỗ bạn đứng. Gần lúc nghỉ, nó là một đường thẳng, ở xa nó là một logarit, còn ở giữa thì nó chẳng là cái nào trong hai cái ấy.

## Cả đường cong {#sec:btv-whole-curve}

::: figure fig:btv-whole-equation {fig=p7-07-whole-equation width=1}
Phương trình Butler-Volmer từ −150 đến +150 mV, với $\alpha = 0{,}5$ ở 25 °C. Hai đường mảnh là hai phần, và đường đậm là cái mà đồng hồ cho thấy. Hình tính ra.
:::

Với $\alpha = 0{,}5$, đường cong giống nhau theo cả hai chiều (@fig:btv-whole-equation). Một cái bảng cho biết nó tăng ra sao. Mọi dòng điện được ghi bằng bội số của $j_0$.

| $\eta$, mV | oxi hoá | khử | tổng $j/j_0$ | đường thẳng |
| ------ | ------ | ------ | ------ | ------ |
| 5 | 1,10 | −0,91 | 0,195 | 0,195 |
| 10 | 1,21 | −0,82 | 0,392 | 0,389 |
| 20 | 1,48 | −0,68 | 0,798 | 0,778 |
| 50 | 2,65 | −0,38 | 2,27 | 1,95 |
| 100 | 7,00 | −0,14 | 6,86 | 3,89 |
| 200 | 49,0 | −0,02 | 49,0 | 7,78 |

Hãy đọc bảng theo từng lần gấp đôi. Từ 5 lên 10 mV, dòng điện gấp đôi. Từ 10 lên 20 mV, nó gấp đôi và thêm một chút. Từ 100 lên 200 mV, nó gấp bảy.

::: figure fig:btv-three-regions {fig=p7-07-three-regions width=1}
Một đường cong và ba vùng của nó, trên một trục luỹ thừa của mười. Bên trái, cả đường cong đi theo dạng đường thẳng, bên phải nó đi theo dạng một hàm mũ. Từ 29 đến 78 mV, cả hai dạng sai hơn 5 phần trăm. Tính cho $\alpha = 0{,}5$ ở 25 °C.
:::

## Gần lúc nghỉ: một điện trở {#sec:btv-close-to-rest}

Gần lúc nghỉ, hai số mũ là những số nhỏ, và với $x$ nhỏ thì đường cong $\mathrm{e}^x$ gần như là đường thẳng $1 + x$.

::: derivation der:btv-small (Phần thẳng)
$$ j \approx j_0\left[1 + \frac{(1-\alpha)F\eta}{RT} - 1 + \frac{\alpha F\eta}{RT}\right] = \frac{j_0F}{RT}\,\eta. $$ {#eq:btv-small}
Hai số 1 triệt tiêu nhau, và $\alpha$ cũng vậy.
:::

::: lean der:btv-small
**Máy tính đã kiểm tra điều này.** Lean kiểm tra rằng đường cong Butler-Volmer có độ dốc $j_0F/RT$ tại $\eta = 0$, với mỗi $\alpha$. Vậy đường thẳng chạm vào đường cong ở chỗ nghỉ. Ra xa chỗ nghỉ đến đâu thì đường thẳng còn đủ tốt, chứng minh này không nói. Bảng cho thấy điều đó.
:::

Đây rồi, cái điện trở mà bạn tìm ở trang đầu. Dòng điện đi theo điện áp, như trong một sợi dây. Nhưng nó chỉ có đó khi $\eta$ còn nhỏ.

::: definition def:btv-charge-transfer-resistance (Điện trở chuyển điện tích) {lean="none: một định nghĩa"}
**Điện trở chuyển điện tích** của một điện cực là tỉ số giữa một quá thế nhỏ và mật độ dòng điện mà nó gây ra. Với một electron,
$$ R_\mathrm{ct} = \frac{\eta}{j} = \frac{RT}{Fj_0} \qquad (\eta \to 0). $$ {#eq:btv-resistance}
:::

Nó được tính cho một mét vuông, nên đơn vị của nó là ôm m², hay ôm cm² trong các bảng; 1 ôm cm² là $10^{-4}$ ôm m². Điện cực lớn hơn thì có điện trở nhỏ hơn, nên bạn phải *chia* cho diện tích. Chương 11 đo con số này bằng những sóng nhỏ.

::: figure fig:btv-small-voltage-is-a-resistor {fig=p7-07-small-voltage-is-a-resistor width=1}
Với một thiết bị chỉ lắc nó vài milivôn, một điện cực trông như thế này: một điện trở cho các electron đi qua, bên cạnh một tụ điện cho lớp được nạp, và điện trở của chất lỏng đứng trước cả hai.
:::

::: example ex:btv-ten-millivolts (Ở 10 mV, đường thẳng tốt đến đâu?)
Ở 10 mV và 25 °C, phương trình đầy đủ với $\alpha = 0{,}5$ cho
$$ \mathrm{e}^{\qty{0.1946}{}} - \mathrm{e}^{-\qty{0.1946}{}} = \qty{1.2148}{} - \qty{0.8232}{} = \qty{0.392}{}. $$
Đường thẳng cho $38{,}92 \times 0{,}010 = 0{,}389$. Nó nhỏ hơn chưa đến 1 phần trăm.

Cái may này có cùng lí do như ở Chương 3. Trong hiệu của hai hàm mũ, các bình phương triệt tiêu nhau nếu $\alpha$ bằng một nửa. Với $\alpha = 0{,}3$, chúng không triệt tiêu, và ngay ở 6 mV đường thẳng đã sai 5 phần trăm. Với $\alpha = 0{,}5$ thì phải đến 29 mV nó mới tệ như thế.
:::

::: example ex:btv-resistance-of-a-step (Hai điện trở, một công thức)
Ở 25 °C, điện trở chuyển điện tích bằng bao nhiêu với $j_0 = \qty{1.0}{mA/cm^2}$, và với $j_0 = 10^{-12}$ A/cm²?

*Điện cực nhộn nhịp.* $RT/F = \qty{25.7}{mV}$, nên $R_\mathrm{ct} = 25{,}7\ \text{mV}/(1{,}0\ \text{mA/cm}^2) = 25{,}7$ ôm cm². Một điện cực 2 cm² có 12,8 ôm.

*Điện cực vắng lặng.* $0{,}0257/10^{-12} = 2{,}6\times10^{10}$ ôm cm². Đó là một chất cách điện. Đẩy nó 10 mV, và trên một xentimét vuông bạn được 0,4 phần tỉ của một miliampe.

Công thức vẫn là một, mà giữa hai điện cực là chín luỹ thừa của mười.
:::

Điện cực thứ hai không chết. Nó cần một cái đẩy lớn hơn nhiều, và ở đó thì đường thẳng không còn đúng.

## Xa lúc nghỉ: một logarit {#sec:btv-far-out}

Hãy đi thật xa về một phía. Lấy một sự khử, nên $\eta$ âm. Chiều về, tức là sự oxi hoá, bằng $\mathrm{e}^{F\eta/RT}$ lần chiều đi. Ở −59 mV, nó là một phần mười, ở −118 mV là một phần trăm. Bỏ nó đi, và còn lại một hàm mũ:
$$ j \approx -j_0\,\mathrm{e}^{-\alpha F\eta/RT}. $$
Lấy logarit của độ lớn dòng điện rồi giải ra $\eta$.

::: law law:btv-tafel (Đường Tafel) {lean="none: định luật Butler-Volmer khi bỏ chiều về"}
Xa lúc nghỉ, quá thế đi theo logarit của dòng điện. Với một sự khử
$$ |\eta| = b\,\lg\frac{|j|}{j_0}, \qquad b = \frac{RT\ln 10}{\alpha F}. $$ {#eq:btv-tafel}
Đây là **phương trình Tafel**. Với một sự oxi hoá, $1-\alpha$ đứng vào chỗ của $\alpha$. $b$ là *độ dốc Tafel*: số vôn phải trả để dòng điện gấp mười.
:::

Với $\alpha = 0{,}5$ ở 25 °C, độ dốc $b$ là 118 mV, gấp hai lần con số 59,16 mV mà bạn biết từ định luật Nernst. Chiều về ở dưới 1 phần trăm ngay khi $|\eta|$ lớn hơn 118 mV, với bất kì $\alpha$ nào.

Vậy chữ của bạn cho câu dự đoán nên là C. Từ 100 lên 200 mV, dòng điện đi từ 6,86 đến 49,0 lần $j_0$, và đó là hệ số 7,1. Từ 5 lên 10 mV, nó đi từ 0,195 đến 0,392, và ở đó "gấp đôi" là đúng. Nếu bạn viết A cho câu đầu với lí do "như ở một điện trở", bạn đã tả đúng vùng gần lúc nghỉ, rồi mang nó đến một chỗ nó không còn đúng.

## Dạng nào dùng ở đâu? {#sec:btv-which-form}

::: figure fig:btv-error-of-the-short-forms {fig=p7-07-error-of-the-short-forms width=1}
Hai dạng ngắn sai bao nhiêu phần trăm, theo quá thế. Đường thẳng vượt quá 5 phần trăm ở 29 mV, và dạng một hàm mũ xuống dưới 5 phần trăm ở 78 mV. Tính cho $\alpha = 0{,}5$ ở 25 °C.
:::

@fig:btv-error-of-the-short-forms cho một quy tắc nhớ nhanh. Dưới khoảng 30 mV, dùng đường thẳng. Trên khoảng 80 mV, dùng logarit. Ở giữa, lấy cả phương trình, hoặc tốt hơn: lúc nào cũng lấy cả phương trình, và dùng các dạng ngắn để *hiểu* nó. Ranh giới bên phải không phụ thuộc $\alpha$. Ranh giới bên trái thì có: nó lại gần lúc nghỉ hơn khi $\alpha$ ở xa một nửa.

Hai con số của điện cực làm gì với đường cong? $j_0$ kéo nó cao lên. $\alpha$ làm nó lệch về một bên.

::: figure fig:btv-turn-the-exchange {fig=p7-07-turn-the-exchange width=1 interactive=p7-turn-the-exchange}
Bên trái: ba dòng trao đổi với cùng một $\alpha$. $j_0$ nhỏ hơn thì có một đoạn phẳng quanh lúc nghỉ, và dòng điện như đang chờ được đẩy. Bên phải: ba giá trị của $\alpha$ với cùng một $j_0$. Mọi đường cong bên phải có cùng độ dốc ở lúc nghỉ. Hình tính ra.
:::

Hãy nhìn đường cong thấp nhất ở bên trái @fig:btv-turn-the-exchange. Trong 100 mV về cả hai phía, dường như không có gì xảy ra, rồi dòng điện vọt lên. Người ta nói đến một điện áp mà ở đó phản ứng "bắt đầu". Trong phương trình không có điện áp nào như thế. Dòng điện đã có đó từ milivôn đầu tiên. Bạn *thấy* nó ở đâu thì tuỳ vào thang của tờ giấy.

::: figure fig:btv-check-which-form {fig=p7-07-check-which-form width=1}
Cho câu hỏi 1. Bốn điện cực, và ba dạng để chọn.
:::

::: check chk:one-equation-three-regions
1. Chọn một dạng cho mỗi hàng của @fig:btv-check-which-form.
2. $\alpha$ biến mất khỏi phần thẳng. Bạn có thể tìm $\alpha$ từ các số đo dưới 5 mV không?
3. Hai điện cực có cùng $j_0$ đứng cạnh nhau trong một chất lỏng, một cái 1 cm² và một cái 4 cm². Cái nào có $R_\mathrm{ct}$ lớn hơn tính theo ôm cm²? Cái nào có điện trở lớn hơn tính theo ôm?
4. "Phản ứng này bắt đầu ở 0,4 V." Với những điều kiện nào thì bạn chấp nhận câu này?
:::
