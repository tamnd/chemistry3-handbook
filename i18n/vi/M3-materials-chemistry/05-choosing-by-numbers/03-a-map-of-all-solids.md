---
title: Bản đồ của mọi chất rắn
source: content/M3-materials-chemistry/05-choosing-by-numbers/03-a-map-of-all-solids.md
source_hash: d91c4bae
translator: agent:vi-2026-12
reviewed_by: ""
---
Một bảng vật liệu thì dài, và bạn đọc nó từ trên xuống dưới. Muốn tìm thứ gì mà làm thế thì thật vất vả. Khi tìm một ngôi làng, bạn đâu có đọc danh sách mọi ngôi làng. Bạn lấy bản đồ.

## Hai con số là một chỗ {#sec:idx-place}

Trong chỉ số có hai con số của vật liệu, môđun và khối lượng riêng. Hai con số là một chỗ trên tờ giấy. Vậy ta hãy cho khối lượng riêng chạy sang phải và môđun chạy lên trên, rồi đặt một chấm cho mỗi chất rắn.

Có một chỗ khó. Một khối xốp có môđun 0,001 GPa, còn kim cương có 1220. Trên một thang bình thường, mọi thứ xốp, cao su và nhựa sẽ dồn thành một chấm to ở đáy. Vì vậy ta lấy giấy có luỹ thừa của mười ở cả hai phía, mỗi bước là nhân với mười (@sec:plt-ticks-log).

::: figure fig:idx-map {fig=m3-05-a-map-of-stiffness width=1}
Môđun và khối lượng riêng của 22 chất rắn. St là thép, Al, Ti và Mg là hợp kim của các kim loại này, Cu đồng, Ao alumina, Gl kính cửa sổ, Co bê tông, Di kim cương, Ba gỗ balsa, Pi gỗ thông, Oa gỗ sồi, CF và GF sợi carbon và sợi thuỷ tinh trong nhựa, PE polyethylene, PC polycarbonate, Ny nylon, PS polystyrene, Ru cao su, F1 và F2 xốp polystyrene, F3 xốp nhôm. Nguồn ghi trong thư mục dữ liệu và trong phần ghi chú.
:::

Hãy nhìn nó một phút rồi mới đọc tiếp. Bạn có thấy các chấm không nằm rải rác khắp nơi không? Chúng ở theo họ. Mỗi họ có một góc riêng, và góc ấy nhỏ.

::: definition def:idx-map (Bản đồ tính chất) {concept=property-map lean="none: định nghĩa của một loại hình vẽ, không có gì để chứng minh"}
**Bản đồ tính chất** là đồ thị vẽ một tính chất của vật liệu theo một tính chất khác, cả hai trên thang luỹ thừa của mười. Mỗi vật liệu là một chấm hoặc một vùng nhỏ, và mỗi họ vật liệu chiếm một miền.
:::

Nhiều người gọi bản đồ như thế là *đồ thị Ashby*, theo tên kĩ sư Michael Ashby [@wikipediamaterialselection2026].

Các họ cho bạn thấy điều mà một danh sách che mất. Kim loại nằm bên phải, và ngay cả kim loại nhẹ nhất trong số đó, magnesium, cũng nặng hơn mọi thứ nhựa đặc. Trên bản đồ của ta, không polymer đặc nào cứng vững hơn 4 GPa, và tất cả có khối lượng riêng gần 1. Gỗ cứng vững bằng các loại nhựa tốt hoặc hơn, mà lại nhẹ hơn nước. Từ các thứ xốp đến gốm là sáu luỹ thừa của mười theo môđun, nhưng chỉ hơn hai một chút theo khối lượng riêng. *Các liên kết khác nhau nhiều hơn các nguyên tử rất nhiều.*

## Một đường cho một công việc {#sec:idx-line}

Bây giờ ta đặt công việc lên bản đồ. Mọi vật liệu cho những cây sào nhẹ như nhau thì có cùng giá trị $M_2$. Chúng nằm ở đâu? Hãy giải chỉ số ra môđun, rồi lấy logarit hai vế:

$$
M_2 = \frac{E^{1/2}}{\rho} \quad\Rightarrow\quad E = M_2^2\,\rho^2 \quad\Rightarrow\quad \log E = 2\log\rho + 2\log M_2
$$ {#eq:idx-line}

Trên thứ giấy này, đó là một đường thẳng, và độ dốc của nó là 2. Giá trị $M_2$ khác thì cho một đường khác, song song với đường đầu. Vậy một cây thước, giữ ở một góc, làm xong tất cả. Đẩy nó lên trên và sang trái thì chỉ số tăng.

::: figure fig:idx-guide {fig=m3-05-pole-on-a-map width=1 interactive=pole-on-a-map}
Ba vị trí của cây thước cho một cây sào. Ở đầu mỗi đường có ghi giá trị $M_2$. Trong hình động, bạn tự đẩy đường ấy, và hình đếm xem còn lại bao nhiêu chất ở phía trên.
:::

Hãy lần theo ở @fig:idx-guide. Bắt đầu với đường đi qua thép, 1,80. Phía trên nó có cả một đám đông: chất rắn nào trên tờ này nằm trên đường ấy cũng cho một cây sào nhẹ hơn. Đẩy thước cho đến khi nó đi qua hợp kim nhôm, 3,05. Kính cửa sổ nằm gần như đúng trên đường này, và ta sẽ còn quay lại cặp đôi kì lạ ấy. Đẩy tiếp, đến gỗ thông, 6,59. Phía trên đường còn ba chấm: sợi carbon trong nhựa, gỗ balsa và kim cương. Đó là câu trả lời của bản đồ.

Bạn có làm sào lều bằng kim cương không? Không, và bản đồ chẳng bận tâm. Nó trả lời đúng một câu hỏi mà bạn đã hỏi.

::: example ex:idx-ruler (Đặt thước qua thép)
*Hãy vẽ đường của cây sào đi qua thép 1025, và nói nylon 66 nằm ở phía nào ($E = 2{,}93$ GPa, $\rho = 1{,}15$ g/cm³ [@wikipediayoungsmodulus2026]).*

*Những gì đã biết.* Độ dốc là 2. Một điểm là $\rho = 7{,}86$, $E = 200$.

*Cách làm.* Một đường thẳng cần điểm thứ hai. Hãy lấy một khối lượng riêng mà ở đó dễ tính môđun.

*Thực hiện.* Từ thép, $M_2^2 = 200/7{,}86^2 = 3{,}24$. Vậy ở $\rho = 1$, đường thẳng đứng ở $E = 3{,}24$ GPa, và ở $\rho = 10$, nó đứng ở 324 GPa. Nối hai điểm ấy lại. Ở khối lượng riêng của nylon, đường thẳng có $3{,}24 \times 1{,}15^2 = 4{,}3$ GPa. Nylon chỉ có 2,93 GPa. Nó nằm phía dưới.

*Nhìn lại.* Cây sào nylon sẽ nặng hơn cây sào thép. "Nhựa thì nhẹ" là đúng với một xentimét khối, và là sai với công việc này. Chỉ số cũng nói thế: 1,49 so với 1,80.
:::

## Ba công việc, ba độ dốc {#sec:idx-slopes}

Với một thanh chịu kéo, $E = M_1\rho$, và độ dốc là 1. Với một tấm, $E = M_3^3\rho^3$, và độ dốc là 3. Quy tắc nằm gọn trong một câu: *bậc của căn trong chỉ số là độ dốc trên bản đồ.*

::: figure fig:idx-three-lines {fig=m3-05-three-slopes-on-a-map width=1}
Ba đường đi qua thép. Chất nào nằm phía trên một đường thì tốt hơn thép cho công việc của đường ấy.
:::

@fig:idx-three-lines cho thấy cả @sec:idx-no-list trong một hình. Đường thoải nhất là chịu kéo. Ba kim loại nhẹ nằm trên đó, còn các loại gỗ nằm thấp hơn một chút. Hãy xoay đường thẳng quanh chấm thép cho dốc hơn, và từng chất nhẹ một đi từ bên phải sang bên trái đường. Đầu tiên là gỗ, rồi đến đường của tấm thì cả nhựa cũng sang. Với độ dốc 3, trong hình này chỉ có đồng là kém thép. (Cao su cũng kém hơn, và chúng tôi đã để nó ra ngoài hình.)

Vậy đường càng dốc thì càng có lợi cho những chất nhẹ. Đó là một lí do tốt để người ta làm kệ bằng gỗ, và để chẳng ai thấy thiếu cái kệ thép.

## Những góc trống {#sec:idx-empty}

Hai góc của bản đồ không có một chấm nào. Chưa ai tìm ở đó chăng?

::: figure fig:idx-empty {fig=m3-05-empty-corners width=1}
Vẫn bản đồ ấy, không có các chấm. Khung nét đứt cho thấy chỗ không có chất rắn nào trong bảng của chúng tôi.
:::

*Góc trên bên trái: nhẹ và cứng vững.* Muốn khối lượng riêng nhỏ thì cần nguyên tử nhẹ, hoặc ít nguyên tử trong khoảng không gian ấy. Muốn môđun lớn thì cần nhiều liên kết mạnh, theo mọi hướng, để cú đẩy từ phía nào cũng gặp một liên kết. Hai mong muốn này tranh nhau cùng một chỗ. Kim cương là cố gắng tốt nhất. Nó có nguyên tử nhẹ và bốn liên kết mạnh ở mỗi nguyên tử, vậy mà nó đã ở 3,53 g/cm³, vì chính các liên kết ấy kéo nguyên tử lại sát nhau. Muốn sang trái thêm nữa thì phải chừa lỗ, mà lỗ thì làm mất độ cứng vững. Ta sẽ gặp chuyện đó ở @sec:idx-foam.

*Góc dưới bên phải: nặng và dễ nhường.* Những nguyên tử nặng giữ nhau yếu thì dễ hình dung thôi. Thuỷ ngân là như thế. Nhưng trong phòng bạn nó là chất lỏng, và chất lỏng không có trên bản đồ của ta. Khi các liên kết yếu đến mức cho một môđun nhỏ như vậy, hơi ấm của căn phòng đã đủ để lay cho phần lớn các chất rắn ấy rã ra. Cao su thoát được, vì ở nó lực yếu chỉ nối các mạch với nhau, còn bên trong mỗi mạch thì bền.

Góc trống có phải là một định luật không? Không. Đó là nơi ta có lí do tốt để nghĩ rằng sẽ chẳng có gì. Sợi carbon trong nhựa đã đứng xa hơn mọi kim loại ở đây. Nó làm được nhờ một mẹo: liên kết mạnh chỉ theo *một* hướng. Theo chiều ngang sợi, cũng mẩu ấy lại kém cứng vững hơn nhiều, và bản đồ của ta không nói cho bạn biết.

## Một cái chấm che mất điều gì {#sec:idx-dot}

Mỗi cái chấm là một giá trị trung bình. Môđun của kính cửa sổ được ghi từ 47,7 đến 83,6 GPa, và chúng tôi đặt chấm ở giữa, tính theo thang luỹ thừa của mười. Trên thứ giấy này, điều đó khó mà nhìn thấy. Trong một lựa chọn thật, nó có thể làm hai chất đứng cạnh nhau đổi chỗ.

Và mỗi cái chấm có một *trạng thái*. "Nhôm" không phải là một cái chấm. Chấm của ta là một hợp kim sau một cách xử lí, gọi là 6061-T6. Với môđun thì điều này hầu như không quan trọng. Với độ bền thì rất quan trọng, như bạn sẽ thấy ở trang sau.

::: check chk:idx-map
::: figure fig:idx-check-map {fig=m3-05-check-read-the-map width=1}
Năm chất rắn do chúng tôi nghĩ ra. Đường liền nét có độ dốc 2, đường đứt nét có độ dốc 1.
:::

1. Hai chất nào tốt ngang nhau cho một cây sào? Ba chất nào tốt ngang nhau cho một thanh bị kéo?
2. Chất nào tốt nhất cho một thanh bị kéo?
3. Chất nào tốt nhất cho một tấm? Bạn có thể tính, hoặc áp vào giấy một cây thước có độ dốc 3.
4. Một người bạn nói: "Z nằm cao nhất, vậy nó tốt nhất." Nếu có, thì điều này đúng cho công việc nào?
:::
