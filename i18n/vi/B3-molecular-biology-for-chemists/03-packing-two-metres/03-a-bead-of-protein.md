---
title: Một hạt protein
source: content/B3-molecular-biology-for-chemists/03-packing-two-metres/03-a-bead-of-protein.md
source_hash: b7d1b815
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy dùng một enzyme cắt sợi của một nhiễm sắc thể ở chỗ này chỗ kia, rồi lấy protein ra. Bạn được gì? Hẳn là những mẩu dài ngắn *đủ cỡ*. Thực ra các mẩu dài khoảng 200 cặp, hoặc 400, hoặc 600. Có thứ gì đó che sợi lại theo từng bước đều nhau. Năm 1974, Roger Kornberg ghép điều này với khối lượng của các protein và viết ra thứ ấy phải là gì: một mẩu lặp lại gồm tám protein và 200 cặp [@kornberg1974]. Cùng năm ấy, Ada và Donald Olins công bố những bức ảnh của nó: những hạt xâu trên một sợi dây [@olins1974].

## Tám protein và một sợi {#sec:pkg-eight}

::: definition def:pkg-histone (Histone) {lean="none: một định nghĩa, không có gì để chứng minh"}
*Histone* là một protein nhỏ có nhiều đơn vị lysine và arginine, và DNA của những tế bào có nhân quấn quanh nó. Có bốn loại làm thành cái hạt: H2A, H2B, H3 và H4.
:::

**Histone** là một người quen cũ của các nhà hoá học. Albrecht Kossel tìm ra chúng năm 1884, rất lâu trước khi có ai biết DNA dùng để làm gì [@wikipediahistone2026]. Mọi loài thực vật, động vật và nấm đều có chúng, và bốn loại ấy khác nhau rất ít từ loài này sang loài kia.

::: definition def:pkg-nucleosome (Nucleosome) {lean="none: một định nghĩa, không có gì để chứng minh"}
*Nucleosome* là mẩu lặp lại của DNA đã xếp gọn: tám histone, mỗi loại trong bốn loại có hai, với khoảng 147 cặp DNA quấn quanh, và đoạn DNA tự do dẫn đến hạt kế tiếp.
:::

::: figure fig:pkg-turn-the-bead {fig=b3-03-turn-the-bead interactive=turn-the-bead width=1}
Đường đi của DNA quanh một nucleosome, dựng từ 292 nguyên tử phosphorus và 974 đơn vị protein của bản ghi 1KX5. Hãy xoay nó, và dùng thanh trượt mà đi theo sợi: sợi đi vòng về bên trái. Nguyên tử: Davey và cộng sự 2002, Protein Data Bank, CC0 1.0. Chúng tôi giữ lại hai loại nguyên tử và dựng thẳng cả khối.
:::

Vậy một **nucleosome** là một ống chỉ với gần hai vòng chỉ. Hãy xoay cái hạt trong @fig:pkg-turn-the-bead cho đến khi bạn nhìn dọc theo trục của nó. Hai vòng DNA nằm cái sau cái trước, cách nhau 2,7 nm. Bây giờ hãy nhìn từ bên cạnh. Bản thân DNA là một cái đinh vít thuận tay phải. Còn đường đi quanh hạt thì về bên *trái*.

::: figure fig:pkg-from-above {fig=b3-03-bead-from-above width=1}
Cái hạt nhìn dọc theo trục của nó. Mỗi con số nhỏ đứng ở một cặp, đếm từ cặp giữa, là 0. Sau 79 cặp thì sợi đi hết một vòng, nên cặp 40 nằm cùng chỗ với cặp −39. Các đuôi của protein không được vẽ. Các vị trí được tính từ bản ghi 1KX5 [@davey2002], CC0 1.0, nhìn dọc theo trục mà chúng tôi đã khớp.
:::

Bức hình rõ nét đầu tiên đến vào năm 1997 [@luger1997], và một bức rõ hơn vào năm 2002 [@davey2002]. Với nó, bạn kiểm tra được từng con số, và @lab:pkg-round-the-bead để cho bạn làm việc ấy.

::: example ex:pkg-round-the-bead (Vòng tròn rộng bao nhiêu?)
**146 cặp đi quanh 1,67 lần. Trục của DNA chạy trên một vòng tròn có bán kính bao nhiêu?** *Trước hết là độ dài, rồi một vòng, rồi bán kính.*

*Độ dài:* $146 \times 0{,}332 = 48{,}5$ nm.

*Một vòng:* $48{,}5/1{,}67 = 29{,}0$ nm.

*Bán kính:* $29{,}0/2\pi = 4{,}6$ nm.

*Hãy so sánh.* Trong bản ghi, điểm giữa của các cặp nằm ở trung bình 4,2 nm. Vì sao ít hơn? Con số 1,67 bỏ qua hai đầu, nơi sợi chạy gần như thẳng. Nếu bạn đếm cả 147 cặp trong bản ghi thì góc là 1,83 vòng, và cũng phép tính ấy cho 4,2 nm.

*Điều đó nghĩa là gì?* Một độ dài giữ hướng, 50 nm, đi quanh gần hai lần. Một mẩu mà ở trong nước sẽ nằm gần như thẳng đã bị uốn thành một vòng tròn chật. Phải có ai đó trả giá cho việc này.
:::

## Dấu cộng và dấu trừ {#sec:pkg-plus-and-minus}

Lúc đầu bạn đã viết ra một con số. Bây giờ hãy đếm.

::: example ex:pkg-charges (Các điện tích của một hạt)
**Tám protein có số dấu cộng nhiều hơn số dấu trừ bao nhiêu, và chúng cân bằng được bao nhiêu phần của DNA?** *Hãy đếm các đơn vị trong danh sách của bản ghi. Ở pH 7, mỗi lysine và arginine là +1, mỗi aspartic acid và glutamic acid là −1.*

*Dấu cộng:* 114 lysine và 106 arginine cho 220.

*Dấu trừ:* 24 aspartic acid và 50 glutamic acid cho 74.

*Còn lại:* $220 - 74 = +146$.

*DNA:* 292 phosphate, vậy là −292. Protein cân bằng *một nửa*. Cả cái hạt có điện tích −146.

*Còn phần kia?* Các ion của nước muối giữ lấy nó: $\ce{Na+}$, $\ce{K+}$, $\ce{Mg^2+}$, thành một đám mây như quanh mọi DNA (@law:dhm-salt).
:::

Có lẽ con số của bạn là 300. Đó là một ý nghĩ hay, và nó sẽ cho một cái hạt không có điện tích nào. Nhưng một cái hạt không điện tích sẽ dính vào mọi hàng xóm, và cả quả cầu sẽ thành một cục. Tế bào cần một sợi đã xếp gọn *mà* vẫn mở ra được.

::: figure fig:pkg-plus-minus {fig=b3-03-plus-and-minus-of-a-bead width=1}
Các điện tích dương của tám protein nằm ở đâu. Gần hai phần năm nằm trên các đuôi, là những đầu lỏng vươn ra ngoài DNA. Chúng tôi lấy 226 trong 980 đơn vị làm đuôi. Đếm từ danh sách các đơn vị của bản ghi 1KX5 [@davey2002].
:::

Các đuôi đáng được nhìn lại lần nữa. Ở đầu mỗi histone, khoảng 15 đến 35 đơn vị không gấp theo dạng cố định nào. Chúng thò ra giữa các vòng DNA vào trong nước, và chúng đầy lysine. Hai mươi đơn vị đầu tiên của H4 có tám điện tích dương và không có điện tích âm nào. Một sợi điện tích dương nằm cạnh những sợi điện tích âm: nó với lấy DNA của chính cái hạt mình và cả của cái hạt bên cạnh.

## Cái giá của chỗ cong {#sec:pkg-price}

::: figure fig:pkg-price {fig=b3-03-price-of-a-bend width=1}
Cái giá để uốn 146 cặp thành một vòng tròn, theo bán kính của nó. Tính từ độ dài giữ hướng 50 nm ở 25 °C. Hai dấu chéo ghi hai bán kính của ví dụ trên.
:::

Một sợi cứng vẫn uốn được, và ta biết cái giá từ độ dài giữ hướng $P$ của nó [@geggier2011]. Với một độ dài $L$ trên một vòng tròn bán kính $r$, cái giá là

$$ E = RT\,\frac{PL}{2r^2} , $$ {#eq:pkg-bend}

và $RT$ là 2,48 kJ/mol ở 25 °C. Một bài tập ở cuối chương dẫn ra công thức này. Với 4,6 nm, cái giá là 142 kJ/mol, và với 4,2 nm là 170 kJ/mol. Đó là khoảng 1 kJ/mol cho mỗi cặp, và bằng khoảng ba ATP mang lại trong tế bào.

Ai trả? Đường đi trong bản ghi cho thấy điều đó. Mỗi lần khung chuỗi của DNA quay mặt trong của nó về phía protein, vài chỗ tiếp xúc hình thành: một lysine hay arginine ở gần một phosphate, và những liên kết hydrogen từ NH của chuỗi protein. Điều đó xảy ra ở 14 chỗ, cách nhau khoảng mười cặp. Nếu cả cái hạt giữ chắc hơn giá của chỗ cong khoảng 150 kJ/mol, thì 14 chỗ ấy cộng lại phải mang đến 300, mỗi chỗ chừng 20. Đây là ước lượng của chúng tôi. Con số 150 dựa trên một giá trị tính được là 159 kJ/mol, với độ không đảm bảo 29 [@fenley2010]. Những con số như thế phụ thuộc nhiều vào lượng muối.

*Hai mươi kilôjun là một liên kết yếu.* Vậy sợi có thể rời ra ở một đầu, hết chỗ này đến chỗ khác, rồi lại nằm xuống. Cả cái hạt thì chắc, còn từng chỗ thì lỏng. Đó là điều mà một sợi vừa phải xếp gọn vừa phải đọc được cần đến.

Có thể dùng muối để tháo cái hạt ra không? Khi có nhiều muối, các ion thế chỗ các lysine, và các điện tích dương của protein không còn đáng giá bao nhiêu. Khi ấy DNA rời đi, và khi muối đi khỏi thì cái hạt tự trở lại [@yager1989]. Không ai phải gấp nó cả.

## Câu đố về số vòng xoắn còn thiếu {#sec:pkg-riddle}

Một hạt đưa sợi đi quanh gần hai lần, về bên trái. Điều đó phải lấy của một cái vòng bao nhiêu vòng xoắn? Đường đi vòng quanh 1,7 lần, vậy số vòng siêu xoắn phải giảm khoảng 1,7. Nhưng nếu bạn đặt các hạt lên một cái vòng, để một enzyme làm phần còn lại dịu xuống, rồi lấy protein ra, bạn thấy rằng với mỗi hạt chỉ thiếu *một* vòng xoắn, $-1{,}04 \pm 0{,}08$ [@norton1989]. Người ta gọi đó là nghịch lí của số liên kết vòng. Một phần câu trả lời nằm trong @eq:pkg-lk-tw-wr: trên cái hạt, *số vòng xoắn* cũng hơi khác, và số vòng siêu xoắn của một đường đi nghiêng thì nhỏ hơn số lượt nó đi quanh [@finch1976; @wikipedianucleosome2026].

Một vòng xoắn cho mỗi hạt nghĩa là gì? Một hạt có khoảng 200 cặp, tức 19 vòng xoắn. Một phần 19 là 5 phần trăm. Vậy DNA của bạn thiếu vòng xoắn theo tỉ lệ gần bằng DNA của một vi khuẩn. Vi khuẩn giữ chúng dưới dạng sức căng, còn bạn giữ chúng bằng cách quấn quanh các hạt.

::: check chk:pkg-tail-without-plus
::: figure fig:pkg-check-tail {fig=b3-03-check-tail-without-plus width=1}
Bốn cái đuôi bên cạnh một DNA. Mỗi vòng tròn có dấu + là một lysine hay arginine, mỗi vòng tròn rỗng là một đơn vị không có điện tích.
:::

1. Trong @fig:pkg-check-tail, DNA giữ đuôi nào chắc nhất, và đuôi nào lỏng nhất?
2. Trong nước thường có ít muối, nó giữ chắc hơn hay lỏng hơn so với trong tế bào?
3. Cả cái hạt mang −146. Hai hạt hút nhau hay đẩy nhau trong nước không có muối?
4. Một histone mất ba điện tích dương ở đuôi của nó. Cái hạt có tan rã không?
:::
