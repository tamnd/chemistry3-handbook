---
title: Kéo một sợi dây
source: content/M3-materials-chemistry/04-strong-stiff-and-tough/01-pull-on-a-wire.md
source_hash: 9f9b628b
translator: agent:vi-2026-12
reviewed_by: ""
---
Một sợi dây mảnh đứt trong tay bạn. Một sợi dày cùng kim loại thì không. Vậy đồng dày bền hơn đồng mảnh chăng? Ai cũng cảm thấy hỏi thế là sai. Ta bắt đầu bằng cách hỏi cho đúng hơn.

## Chia đều lực {#sec:tou-share-the-force}

Hãy xem sợi dây dày như một bó dây mảnh đặt cạnh nhau. Tải được chia cho chúng. Nếu tiết diện của dây lớn gấp đôi thì trong đó có gấp đôi số dây mảnh, và mỗi sợi nhận một nửa.

Vậy chỉ biết lực thì chưa nói được bao nhiêu. Phải biết mỗi milimét vuông chịu bao nhiêu.

::: definition def:tou-stress (Ứng suất) {lean="none: định nghĩa của một đại lượng đo được"}
Một thanh có tiết diện $A$ bị kéo ở hai đầu bằng lực $F$. **Ứng suất** của nó là
$$ \sigma = \frac{F}{A} . $$ {#eq:tou-stress}
Ta lấy $A$ như lúc chưa kéo. Kéo tính là dương, ép tính là âm.
:::

Đơn vị là pascal, giống như áp suất. Trong chương này ta gặp megapascal suốt, nên có một hình ảnh cho nó thì tiện: *một megapascal là một niutơn trên mỗi milimét vuông*. Một quả táo 100 g treo vào sợi chỉ có tiết diện một milimét vuông tạo ra khoảng 1 MPa.

::: figure fig:tou-force-to-stress {fig=m3-04-force-to-stress width=1 interactive=tou-force-to-stress}
Cùng một tải trên hai sợi dây. Sợi bên phải rộng gấp đôi và có diện tích gấp bốn, nên mỗi milimét vuông chỉ chịu một phần tư. Mỗi chấm xanh ứng với một phần bằng nhau của tiết diện, và chấm to hơn nghĩa là ứng suất lớn hơn. Trên màn hình, bạn đổi được tải và bề rộng của dây.
:::

Bạn có thấy cái bẫy trong @fig:tou-force-to-stress không? Rộng gấp đôi không phải là chịu được gấp đôi. Nó chịu được gấp bốn, vì diện tích tỉ lệ với bình phương của bề rộng.

## Chia đều độ dãn {#sec:tou-share-the-stretch}

Bây giờ đến nửa thứ hai. Bạn treo một tải lên sợi dây, và nó dài ra một chút. Dài ra bao nhiêu? Dây hai mét dãn gấp đôi dây một mét, vì mét nào của nó cũng làm như nhau. Ta lại muốn có một con số không phụ thuộc vào việc dây dài bao nhiêu.

::: definition def:tou-strain (Biến dạng tương đối) {lean="none: định nghĩa của một đại lượng đo được"}
Một thanh dài $L$ dài thêm $\Delta L$. **Biến dạng tương đối** của nó, gọi tắt là biến dạng, là
$$ \varepsilon = \frac{\Delta L}{L} . $$ {#eq:tou-strain}
:::

Biến dạng không có đơn vị. Nó là một tỉ phần, và ta thường viết bằng phần trăm. Biến dạng 1 phần trăm nghe thì nhỏ, nhưng với kim loại là khổng lồ. Bạn sẽ thấy phần lớn kim loại đã qua khỏi đoạn đẹp nhất của đời mình từ lâu trước đó.

## Một đường thẳng {#sec:tou-a-straight-line}

Hãy treo một quả cân lên sợi dây thép, rồi quả thứ hai và quả thứ ba. Quả nào cũng làm dây dài thêm một đoạn như nhau. Lấy chúng xuống thì dây lại ngắn như cũ. Hầu như chất rắn nào cũng thế, chừng nào biến dạng còn nhỏ.

::: law law:tou-hooke (Định luật Hooke) {lean="none: một định luật rút từ các phép đo"}
Khi biến dạng nhỏ, ứng suất tăng tỉ lệ với biến dạng:
$$ \sigma = E\,\varepsilon . $$ {#eq:tou-hooke}
Bỏ tải thì biến dạng cũng mất.
:::

::: definition def:tou-young-modulus (Môđun Young) {lean="none: định nghĩa của một đại lượng đo được"}
Con số $E$ trong @eq:tou-hooke là **môđun Young** của vật liệu. Nó là độ dốc ở đoạn đầu của đường ứng suất theo biến dạng. Vật liệu có $E$ lớn thì *cứng vững*.
:::

Con số ấy nghĩa là gì? Hãy đặt $\varepsilon = 1$ vào phương trình. $E$ là ứng suất làm thanh dài gấp đôi, *nếu* thanh chịu nổi và nếu đường thẳng cứ đi tiếp. Không kim loại nào làm được. Vậy $E$ là một độ dốc chứ không phải một giới hạn, và nó được ghi bằng gigapascal.

::: example ex:tou-wire (Dài thêm bao nhiêu?)
*Câu hỏi.* Một tải 10,0 kg treo trên một sợi dây thép dày 1,00 mm và dài 2,00 m. Môđun của thép vào khoảng 200 GPa [@wikipediayoungsmodulus2026]. Dây dài thêm bao nhiêu?

*Lực.* $F = 10{,}0\times9{,}81 = \qty{98.1}{N}$.

*Ứng suất.* Diện tích là $\tfrac{\pi}{4}\times1{,}00^2 = \qty{0.785}{mm^2}$. Vậy $\sigma = 98{,}1/0{,}785 = \qty{125}{MPa}$.

*Biến dạng.* $\varepsilon = \sigma/E = 125/200\,000 = 0{,}00062$, tức là 0,062 phần trăm.

*Độ dãn.* $\Delta L = 0{,}00062\times\qty{2.00}{m} = \qty{1.25}{mm}$.

*Nhìn lại.* Cả một xô nước đầy treo trên một sợi dây mảnh như ruột bút chì, mà dây chỉ nhượng bộ một milimét. Vì thế không ai để ý thép là một cái lò xo.
:::

## Những lò xo đằng sau cái lò xo {#sec:tou-springs-behind}

$E$ từ đâu ra? Hãy đi xuống tới các nguyên tử. Trong chất rắn, nguyên tử nào cũng nằm ở chỗ mà lực hút và lực đẩy của các hàng xóm cân bằng nhau. Dời nó một chút thì có một lực kéo nó về. Lực này tăng tỉ lệ với đoạn dời, nên mỗi liên kết là một cái lò xo bé xíu (@def:ifr-force-constant).

::: figure fig:tou-springs-between-atoms {fig=m3-04-springs-between-atoms width=1}
Một hàng nguyên tử trước và trong lúc bị kéo. Mô hình. Độ dãn được vẽ lớn gấp một trăm lần. Khe nào cũng mở ra cùng một tỉ phần như cả thanh.
:::

::: derivation der:tou-modulus-from-springs (Môđun từ các lò xo)
Lấy một tinh thể có các nguyên tử nằm ở góc của những hình lập phương cạnh $r_0$. Thanh là một bó gồm nhiều hàng, và mỗi hàng có tiết diện $r_0^2$.

*Độ dãn.* Cho mỗi khe mở thêm $x$. Một hàng có $N$ khe dài thêm $Nx$, mà lúc đầu nó dài $Nr_0$. Vậy biến dạng là $\varepsilon = x/r_0$. Số khe đã biến mất, và vì thế thanh dài và thanh ngắn có cùng biến dạng.

*Lực.* Trong một hàng, các lò xo mắc nối tiếp nhau, nên lò xo nào cũng chịu trọn lực của cả hàng, $k_\mathrm{f}\,x$.

*Ứng suất.* Trên mỗi diện tích $r_0^2$ có một lực như thế:
$$ \sigma = \frac{k_\mathrm{f}\,x}{r_0^2} = \frac{k_\mathrm{f}}{r_0}\cdot\frac{x}{r_0} = \frac{k_\mathrm{f}}{r_0}\,\varepsilon . $$

So với @eq:tou-hooke:
$$ E = \frac{k_\mathrm{f}}{r_0} . $$ {#eq:tou-modulus-from-springs}
:::

*Đọc nó.* Những liên kết cứng nằm sát nhau làm nên một chất rắn cứng vững. Trong phương trình không có gì cho biết khi nào liên kết đứt. Vậy môđun không nói gì về độ bền, và bạn nên nhớ điều này khi hai từ bị dùng lẫn.

Hãy thử đi ngược lại. Trong sắt, các hàng xóm cách nhau 0,25 nm (@ex:ccp-same-atoms-other-stack), và $E$ của thép là 200 GPa. Lò xo giữa hai nguyên tử có khoảng $200\times10^{9}\times0{,}25\times10^{-9} = \qty{50}{N/m}$. Lò xo cỡ ấy dùng được trong một cái cân nhà bếp. Với cao su, phép tính y như thế cho một lò xo yếu hơn hai trăm nghìn lần. Không liên kết hoá học nào mềm đến vậy. Vậy dây thun hoàn toàn không kéo dãn các liên kết của nó. Nó kéo thẳng những cuộn (@sec:hrd-coils-and-knots).

Tinh thể thật không phải là những hình lập phương đơn giản, và nguyên tử còn chịu lực của những hàng xóm thứ hai. @eq:tou-modulus-from-springs cho đúng cỡ lớn, chứ không đúng đến chữ số thứ hai.

## Một cái thang độ cứng vững {#sec:tou-a-ladder}

::: figure fig:tou-ladder-of-moduli {fig=m3-04-ladder-of-moduli width=1}
Môđun Young của mười hai vật liệu. Mỗi bậc sang phải là gấp mười lần. Số liệu lấy từ [@wikipediayoungsmodulus2026], còn với cao su là do chúng tôi tự đọc trên một đường cong đo được [@holthusen2026].
:::

Hãy xem các vị trí trên thang này như một định hướng. Chúng lấy từ một bảng trong một bách khoa toàn thư, và một mẫu khác hay một cách xử lí khác có thể dời một chấm đi chút ít. Với những bậc giữa các nhóm thì điều đó không quan trọng.

@fig:tou-ladder-of-moduli đi từ cao su đến kim cương, và thứ cuối cứng vững hơn thứ đầu một triệu lần. Các nhóm nằm đúng như các liên kết cho phép ta dự đoán. Trong polymer, các mạch chỉ giữ nhau bằng những lực yếu. Kim loại có electron dùng chung. Trong kim cương, mỗi nguyên tử được bốn liên kết mạnh giữ lại.

Có hai cặp hàng xóm trên thang có thể làm bạn ngạc nhiên. Thuỷ tinh cứng vững ngang nhôm. Còn xà cừ, lớp lót trong vỏ sò, cứng vững ngang cả hai. Vậy mà chẳng ai làm búa bằng thuỷ tinh. Điều gì làm nên một cái búa thì điều ấy không nằm trên thang này.

Thêm một điều: cái thang chỉ biết *vật liệu*, và hầu như không cách xử lí nào làm nó thay đổi. Hai thanh thép 4130 của lớp học chịu được 452 và 486 MPa. Sau một cách xử lí nhiệt khác, cũng hợp kim ấy chịu được 1110 MPa [@wikipediatensilestrength2026]. Môđun của nó vẫn ở chỗ cũ, vì các liên kết vẫn thế.

::: figure fig:tou-check-which-wire {fig=m3-04-check-which-wire width=1}
Cho câu tự kiểm tra 1. Ba sợi dây cùng loại thép và dài bằng nhau, cùng với tải của chúng.
:::

::: check chk:tou-pull-on-a-wire
1. Trong @fig:tou-check-which-wire, dây nào có ứng suất lớn nhất, và dây nào dài thêm nhiều nhất?
2. Một sợi dây được thay bằng một sợi khác cùng loại thép. Sợi mới dài gấp đôi và rộng gấp đôi, còn tải vẫn thế. Ứng suất, biến dạng và độ dãn thay đổi bao nhiêu lần?
3. Một người bạn nói: "Thép cứng vững. Vậy treo một cái cốc lên thì dây thép không dài ra." Bạn trả lời thế nào?
:::
