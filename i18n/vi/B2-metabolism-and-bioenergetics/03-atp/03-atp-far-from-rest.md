---
title: ATP ở xa chỗ nghỉ
source: content/B2-metabolism-and-bioenergetics/03-atp/03-atp-far-from-rest.md
source_hash: c1b65070
translator: agent:vi-2026-12
reviewed_by: ""
---

## Cú rơi sâu và ngọn đồi cao {#sec:adp-deep-and-high}

Trở lại với cốc nước. ATP nằm cao hơn sản phẩm của nó hơn 30 kJ/mol, và nó cứ ở đó. Có lạ không? Hòn đá trên sườn dốc thì lăn xuống.

Đây là hòn đá nằm trong một chỗ trũng, có bức tường ở phía trước. Bốn dấu trừ đẩy ATP tách ra cũng chính là hàng rào. Một phân tử nước đến với cặp electron tự do của oxygen, còn các nguyên tử oxygen của nhóm phosphate đứng quanh phosphorus và đẩy nó ra. Muốn lọt qua thì cần nhiều năng lượng ở cùng một chỗ, và trong nước ở nhiệt độ phòng, điều đó hiếm khi xảy ra (@fig:adp-long-wait).

::: figure fig:adp-long-wait {fig=b2-03-long-wait-low-fall width=1}
Cú rơi cho biết xa bao nhiêu, ngọn đồi cho biết nhanh bao nhiêu. Enzyme hạ thấp ngọn đồi trên con đường sang bạn ghép. Hai đầu vẫn ở nguyên chỗ cũ. Độ cao của các ngọn đồi là hình vẽ, không phải số đo.
:::

Hai con số, hai câu hỏi. $\Delta G$ là hiệu giữa hai đầu. Nó cho biết đi theo chiều nào, và xa bao nhiêu. Ngọn đồi ở giữa cho biết nhanh bao nhiêu (@sec:hil-far-and-fast). Không có gì trong con số thứ nhất nói cho bạn con số thứ hai.

Với một đồng tiền thì không gì tốt bằng. Nếu ngọn đồi thấp, ATP đã hết trước khi đến được bạn ghép. Nếu cú rơi nhỏ, chẳng ai nhận nó. ATP đáng giá nhiều *và* biết đợi, còn enzyme quyết định lúc nào thì thôi đợi. Đồng tiền phải có cả hai điều ấy.

Trong cơ thể nó đợi bao lâu? Một người có tất cả khoảng 0,1 mol ATP, tức là 50 g. Mỗi ngày khoảng 100 mol, hay 50 kg, được làm ra rồi dùng đi [@wikipediaatp2026]. Vậy trong một ngày có 86 400 giây, mỗi phân tử được dùng và lắp lại khoảng 1000 lần. Mỗi vòng là 86 giây, một phút rưỡi. Không ai mang theo 50 kg ATP. Vẫn vài chục gam ấy chạy vòng quanh.

## Nó sẽ nghỉ ở đâu? {#sec:adp-where-rest}

Bạn đã biết con số cho hai đầu khi mọi chất ở 1 mol/L. *Nếu phản ứng được phép chạy cho đến lúc nghỉ, tế bào sẽ trông thế nào?*

::: example ex:adp-how-far (Chỗ nghỉ ở xa bao nhiêu?)
Khi nghỉ, $\Delta G = 0$, và thương số $[\text{ADP}][\text{P}_\mathrm{i}]/[\text{ATP}]$ bằng $K'$. Ở 37 °C nó lớn bao nhiêu, và một tế bào *E. coli* ở cách nó bao xa?

*Ước lượng.* Mỗi hệ số mười là 5,94 kJ/mol. Trong 30,5 có hơn năm lần như thế một chút. Vậy $K'$ lớn hơn $10^5$ một chút.

*Lời giải.* $K' = e^{30{,}5/2{,}579} = 1{,}4 \times 10^5$. Đơn vị là mol/L, vì ở trên có hai nồng độ và ở dưới có một. Trong vi khuẩn này có 9,6 mmol/L ATP, 0,56 mmol/L ADP và 20 mmol/L phosphate:

$$ Q = \frac{(\qty{0.56}{} \times 10^{-3})(20 \times 10^{-3})}{\qty{9.6}{} \times 10^{-3}} = \qty{1.17}{} \times 10^{-3} . $$

Khoảng cách là $K'/Q = 1{,}4 \times 10^5 / 1{,}17 \times 10^{-3} = 1{,}2 \times 10^8$.

*Kiểm tra.* $RT\ln(1{,}2 \times 10^8) = 2{,}579 \times 18{,}6 = 48$ kJ/mol. Đó là độ lớn của $\Delta G$ trong tế bào này, đúng như @eq:fre-distance nói.

*Nếu như* tế bào nằm nghỉ mà vẫn có 20 mmol/L phosphate thì sao? Khi ấy tỉ số của ADP và ATP sẽ là $1{,}4 \times 10^5 / 0{,}020$, tức là bảy triệu trên một. Một vi khuẩn có thể tích một micrômét khối hiện có sáu triệu phân tử ATP. Lúc ấy nó sẽ còn khoảng một phân tử.
:::

Xa chỗ nghỉ một trăm triệu lần: đó là trạng thái của một tế bào sống. Hãy dừng lại một lát với @fig:adp-hundred-million. Số −30,5 chỉ là phần từ chỗ nghỉ đến giữa thang, nơi thương số bằng 1 mol/L. Phần còn lại do chính tế bào thêm vào, khi nó giữ ATP cao và ADP thấp.

::: figure fig:adp-hundred-million {fig=b2-03-a-hundred-million width=1}
Thương số của ATP trên một vạch các luỹ thừa của mười, tính bằng mol/L và ở 37 °C. Chỗ nghỉ ở xa về bên phải. Ba tế bào của @ex:adp-three-cells đứng ở bên trái. Tính từ bảng của ví dụ ấy.
:::

## Ba tế bào {#sec:adp-three-cells}

Bây giờ hãy làm với các con số của nhiều tế bào. $Q$ cần nồng độ tính bằng mol/L, và công thức là công thức của Chương 2 với ATP đặt vào:

$$ \Delta G = \Delta G^{\circ\prime} + RT \ln \frac{[\text{ADP}]\,[\text{P}_\mathrm{i}]}{[\text{ATP}]} . $$ {#eq:adp-cell-gibbs}

Như trước, ta dùng số −30,5 kJ/mol của 25 °C ở 37 °C và chấp nhận một sai số nhỏ.

::: example ex:adp-three-cells (Ba tế bào, ba cái giá)
Hãy tính $\Delta G$ của ATP + H₂O → ADP + P$_\mathrm{i}$ trong từng tế bào. Với vi khuẩn, ATP và ADP đã được đo, còn phosphate lấy từ một công trình cũ hơn [@bennett2009]. Hàng thứ hai lấy từ một bảng về hồng cầu [@wikipediaglycolysis2026]. Tế bào thứ ba là tự đặt ra.

| Tế bào | ATP, mmol/L | ADP, mmol/L | P$_\mathrm{i}$, mmol/L |
| --- | -----: | -----: | -----: |
| *E. coli* trong glucose | 9,6 | 0,56 | 20 |
| hồng cầu | 1,85 | 0,14 | 1,0 |
| tự đặt ra, mệt | 5 | 5 | 5 |

*Ước lượng.* Mọi thương số đều nhỏ hơn 1 rất nhiều, nên cả ba con số đều thấp hơn −30,5.

*Lời giải.* Với hồng cầu: $Q = (0{,}14 \times 10^{-3})(1{,}0 \times 10^{-3})/(1{,}85 \times 10^{-3}) = 7{,}6 \times 10^{-5}$. Khi ấy $2{,}579 \times \ln(7{,}6 \times 10^{-5}) = -24{,}5$, và

$$ \Delta G = \qty{-30.5}{} - \qty{24.5}{} = \qty{-55.0}{kJ/mol}. $$

Cũng như thế, *E. coli* có $-30{,}5 - 17{,}4 = -47{,}9$ kJ/mol, và tế bào mệt có $-30{,}5 - 13{,}7 = -44{,}2$ kJ/mol.

*Kiểm tra.* Trong ba tế bào, hồng cầu có ít ATP nhất mà lại có cú rơi lớn nhất. Trông như sai, cho đến khi bạn nhìn phosphate của nó: thấp hơn trong vi khuẩn hai mươi lần.

*Nếu như* bạn quên thừa số $10^{-3}$ và đặt mmol/L vào thì sao? Khi ấy $Q$ lớn gấp một nghìn lần, và mỗi kết quả lệch 17,8 kJ/mol. Hồng cầu sẽ ra −37,2. Con số ấy trông vô hại, nên chẳng ai để ý.
:::

::: figure fig:adp-three-cells {fig=b2-03-three-cells width=1}
Cú rơi của ATP trong ba tế bào. Phần nhạt ở đâu cũng như nhau, 30,5 kJ/mol. Phần đậm là của riêng tế bào. Các nồng độ của tế bào thứ ba là tự đặt ra.
:::

Hãy nhìn độ lớn của các phần đậm. Giữa một tế bào khoẻ và một tế bào mệt chỉ có bốn đến mười một kilôjun. Tế bào mệt có ADP nhiều bằng ATP, thế mà đồng tiền của nó vẫn trả được 44 kJ/mol! *Vậy sao nó mệt?* Vì một enzyme cần 46 thì bây giờ đứng im. Tế bào không hỏng khi ATP của nó không còn giá trị gì. Nó hỏng khi giá trị ấy kém vài kilôjun so với mức một bước nào đó cần.

::: example ex:adp-double-adp (ADP gấp đôi)
Trong hồng cầu, ADP tăng từ 0,14 lên 0,28 mmol/L, các chất khác giữ nguyên. $\Delta G$ sẽ ra sao?

*Ước lượng.* Một hệ số mười là 5,94 kJ/mol. Hệ số hai chưa bằng một phần ba của một luỹ thừa mười, nên được chưa đến 2 kJ/mol.

*Lời giải.* Chỉ $Q$ thay đổi, và nó gấp đôi. $\Delta G$ tăng $RT \ln 2 = 2{,}579 \times 0{,}693 = 1{,}8$ kJ/mol, từ −55,0 lên −53,2 kJ/mol. Đó là 3 phần trăm.

*Kiểm tra.* Đặt các con số mới vào @eq:adp-cell-gibbs, bạn lại được −53,2 kJ/mol.

*Nếu như* thay vào đó ATP giảm một nửa thì sao? Cũng 1,8 kJ/mol ấy. Logarit không thấy được chất nào trong hai chất đã thay đổi.
:::

Nếu bạn đoán "một nửa" thì bạn đã lấy thương số thay cho logarit của nó. Ai cũng dễ trượt chân ở đây. Ba phần trăm trông như chẳng là gì. Nhưng với các enzyme của tế bào, ADP gấp đôi là một tin rất to. Có những enzyme gắn ADP, và một trong số đó đang đợi nó ở mục sau.

::: law law:adp-far-from-rest (ATP được giữ ở xa chỗ nghỉ) {evidence=lab:adp-three-cells lean="none: một câu về các nồng độ đo được trong tế bào"}
Trong một tế bào sống, thương số $[\text{ADP}][\text{P}_\mathrm{i}]/[\text{ATP}]$ nhỏ hơn nhiều so với khi nghỉ, khoảng $10^8$ lần ở *E. coli* và $10^9$ lần ở hồng cầu. ATP trả được bao nhiêu là do khoảng cách tới chỗ nghỉ,

$$ \Delta G = RT \ln \frac{Q}{K'} , $$

và tế bào phải giữ khoảng cách ấy bằng cách làm ra ATP nhanh như khi dùng.
:::

Định luật này có một mặt khắc nghiệt. Khoảng cách ấy không phải là tính chất của phân tử. Bạn có thể mua ATP tinh khiết trong một cái lọ. Nếu bạn cho một ít vào cốc cùng với ADP và phosphate theo đúng tỉ số khi nghỉ, nó sẽ chẳng trả được gì. Đồng tiền có giá là nhờ tình trạng của ngân hàng.

Hãy tự thay đổi ba con số trong @fig:adp-slide-three.

::: figure fig:adp-slide-three {fig=b2-03-three-cells interactive=slide-three-numbers width=1}
Hãy thay đổi ATP, ADP và phosphate, mỗi chất từ 0,1 đến 30 mmol/L. Đọc thương số, khoảng cách của nó tới chỗ nghỉ và $\Delta G$.
:::

::: check chk:adp-tired-cell
@fig:adp-check-cell có bốn tế bào tự đặt ra, từ A đến D.

1. Tế bào nào có cú rơi của ATP lớn nhất, và tế bào nào nhỏ nhất?
2. Tế bào A và B có ATP bằng nhau. Vì sao hai cột của chúng lại khác nhau?
3. Trong tế bào nào thì một enzyme cần 50 kJ/mol sẽ đứng im?
:::

::: figure fig:adp-check-cell {fig=b2-03-check-tired-cell width=1}
Cho @chk:adp-tired-cell. Nồng độ ATP, ADP và phosphate trong bốn tế bào tự đặt ra. Thang chia theo luỹ thừa của mười.
:::
