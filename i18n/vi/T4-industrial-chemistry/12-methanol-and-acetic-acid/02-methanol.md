---
title: Methanol
source: content/T4-industrial-chemistry/12-methanol-and-acetic-acid/02-methanol.md
source_hash: 09142fbf
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai bậc bên dưới carbon monoxide (cacbon oxit) là methanol (metanol). Phương trình rất ngắn:

$$ \ce{CO(g) + 2 H2(g) <=> CH3OH(g)}, \qquad \Delta H^\circ = -\qty{90.1}{}\ \text{kJ/mol}. $$ {#eq:mtl-from-monoxide}

Phản ứng toả nhiệt, và ba phân tử trở thành một. Bạn đã biết điều này từ ammonia (amoniac). Vậy bạn đã có thể nói nhà máy muốn gì: nhiệt độ thấp và áp suất cao. Thấp đến đâu, và cao đến đâu?

::: definition def:mtl-methanol-synthesis (Tổng hợp methanol) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
Trong **tổng hợp methanol**, carbon monoxide hoặc carbon dioxide (cacbon đioxit) nhận hydrogen (hiđro) trên một chất xúc tác rắn và trở thành methanol.
:::

## Nó đi được bao xa? {#sec:mtl-how-far}

Với entropy của ba chất khí, phản ứng đổi chiều ở $T_1 = 411$ K, tức 138 °C. Một cái lò nướng để ấm cũng chỉ nóng đến thế. Trên nhiệt độ ấy chiều ngược mạnh hơn, chừng nào mọi khí đều có áp suất 1 bar. Không chất xúc tác nào dùng được cho nhà máy lại làm việc ở 138 °C. Vì vậy ở đây, khác với nhà máy acid (axit), không thể bỏ áp suất.

::: figure fig:mtl-methanol-at-equilibrium {fig=t4-12-methanol-at-equilibrium width=1}
Phần carbon (cacbon) là methanol ở cân bằng, đi từ một phần carbon monoxide và hai phần hydrogen, với bốn áp suất. Tính cho khí lí tưởng.
:::

Để có các đường cong của @fig:mtl-methanol-at-equilibrium, hãy bắt đầu với 1 mol carbon monoxide và 2 mol hydrogen, và cho phần $x$ của carbon phản ứng. Khi ấy có $1 - x$, $2 - 2x$ và $x$ mol, và tất cả là $3 - 2x$. Từ đó

$$ K = \frac{x\,(3-2x)^2}{(1-x)(2-2x)^2}\left(\frac{p^\circ}{p}\right)^2 . $$ {#eq:mtl-share}

Áp suất đứng ở đó với bình phương của nó. Tăng áp suất gấp đôi giúp cho vế phải nhiều bằng một $K$ lớn gấp bốn.

::: example ex:mtl-window (Ba nhiệt độ và hai áp suất)
Chúng tôi giải @eq:mtl-share bằng máy tính để tìm $x$, phần carbon nằm trong methanol.

| | 200 °C | 250 °C | 300 °C |
| :-- | --: | --: | --: |
| 50 bar | 80 % | 52 % | 19 % |
| 100 bar | 88 % | 71 % | 41 % |

*Đọc theo hàng.* Ở 50 bar, cứ thêm 50 K thì mất khoảng 30 phần trăm. *Đọc theo cột.* Tăng áp suất gấp đôi thì mua lại được một phần khá lớn, nhưng không cứu nổi 300 °C.

*Kiểm tra một con số.* Với 250 °C và 50 bar, lấy $x = 0{,}52$. Khi ấy $x(3-2x)^2/((1-x)(2-2x)^2) = 0{,}52\times3{,}84/(0{,}48\times0{,}92) = 4{,}5$. Chia cho $50^2$, bạn có $1{,}8\times10^{-3}$. Giá trị của $K$ ở 250 °C là $1{,}8\times10^{-3}$. Khớp nhau.
:::

::: figure fig:mtl-slide-the-methanol {fig=t4-12-slide-the-methanol width=1 interactive=mtl-slide-the-methanol}
Cũng phần ấy ở 50 bar, từ hai oxide của carbon. Từ dioxide ta được ít hơn, vì có một phân tử nước đi kèm. Trên màn hình, bạn chọn áp suất, nhiệt độ và oxide của carbon. Đây là một mô hình tính toán.
:::

## Hai cửa sổ {#sec:mtl-two-windows}

Nhà máy lớn đầu tiên khởi động năm 1923 ở Leuna, nước Đức. Chất xúc tác của nó là oxide của kẽm và chromium (crom). Nó đòi hơn 300 °C, và ở nhiệt độ ấy đường cong nằm thấp. Vì vậy những người xây nhà máy cần 250 đến 350 atm [@wikipediamethanol2026]. Mười năm trước đó, cũng hãng này đã học được từ ammonia cách làm thiết bị bằng thép cho một áp suất như thế.

::: figure fig:mtl-two-windows {fig=t4-12-two-windows width=1}
Một bản đồ của nhiệt độ và áp suất. Trên mỗi đường, cân bằng cho cùng một phần methanol từ carbon monoxide. Hai khung là cửa sổ của năm 1923 và của năm 1966. Các khung lấy từ nguồn, các đường là tính ra.
:::

Bây giờ hãy tìm khung thứ hai trong @fig:mtl-two-windows. Năm 1966 hãng ICI cho chạy một nhà máy ở 250 °C và 50 đến 100 atm [@wikipediamethanol2026]. Hai khung nằm gần những đường như nhau. *Nhà máy mới không đi xa hơn nhà máy cũ. Nó đi được xa bằng thế với một phần tư áp suất.*

Điều gì đã thay đổi? Chất xúc tác bây giờ là đồng, cùng với kẽm oxide. Đồng làm ra methanol ở nhiệt độ thấp hơn. Nhưng đó không phải là một phát hiện mới. Các nhà hoá học của những năm 1920 đã biết rằng đồng là kim loại tốt hơn. Nó có một điểm yếu là lưu huỳnh, thứ bám vào nó và không chịu rời đi. Khí từ than thì đầy lưu huỳnh. Chỉ khi các nhà máy đã học được cách làm sạch khí đến mức chưa tới một phần lưu huỳnh trong mười triệu thì đồng mới sống được [@wikipediamethanolde2026].

::: figure fig:mtl-why-1966 {fig=t4-12-why-1966 width=1}
Ba điều gắn với nhau. Khí sạch thì đồng sống được, đồng thì làm việc được khi nguội hơn, và khi nguội hơn thì áp suất nhỏ hơn là đủ.
:::

Vậy bước tiến của năm 1966 bắt đầu từ khí sạch hơn, không phải từ một ý tưởng hay hơn về methanol (@fig:mtl-why-1966). Áp suất thấp hơn nghĩa là máy nén nhỏ hơn, thành thiết bị mỏng hơn và ít điện hơn. *Áp suất cao tự nó không phải là điều tốt. Đó là cái giá bạn trả khi chất xúc tác của bạn chậm.*

Còn một điều bất ngờ thứ hai. Methane (metan) ở đây bền hơn nhiều, $\ce{CO + 3 H2 -> CH4 + H2O}$ toả 206 kJ. Vậy mà trong số carbon phản ứng trên đồng, hơn 99,8 phần trăm trở thành methanol [@wikipediamethanol2026]. Phản ứng dừng lại giữa đường, như việc cracking ethane (etan). Đồng để yên liên kết giữa carbon và oxygen (oxi), mà không cắt liên kết ấy thì không có methane. Trên nickel (niken) nó bị cắt, và thứ bạn nhận được là methane.

## Nhiệt đi ra, methanol đi ra {#sec:mtl-heat-out}

Một tấn methanol toả ra 2,8 GJ. Nhà máy làm 3000 t mỗi ngày phải đưa đi gần 100 MW, ngày cũng như đêm. Nếu nhiệt ở lại trong khí thì mỗi phần trăm carbon phản ứng sẽ làm khí nóng thêm khoảng 10 K. Sau 10 phần trăm, khí sẽ nóng hơn 100 K, và đường cong ở đó đã tụt xuống rất thấp.

::: figure fig:mtl-bed-with-cold-gas {fig=t4-12-bed-with-cold-gas width=1}
Hai cách giữ cho tầng xúc tác mát, chỉ vẽ phỏng. Trái: khí lạnh được cho vào giữa các lớp. Phải: chất xúc tác nằm trong các ống, và nước sôi quanh chúng. Hình không cho kích thước nào.
:::

Bạn đã biết cầu thang gồm các tầng xúc tác và các thiết bị làm mát (@sec:cnt-beds-and-coolers). Methanol cũng dùng nó, theo hai dạng ở @fig:mtl-bed-with-cold-gas. Ở dạng thứ nhất, khí mới còn lạnh đi vào giữa các lớp. Nó vừa làm mát vừa là nguyên liệu. Ở dạng thứ hai, các ống đứng trong nước sôi. Nước sôi giữ nguyên nhiệt độ của mình, dù có bao nhiêu nhiệt đi vào. Nhờ thế tầng xúc tác ở gần 250 °C, và hơi nước chạy các máy nén.

Dù vậy, chỉ một phần phản ứng trong một lượt. Làm sao lấy sản phẩm ra khỏi khí? Ở đây methanol dễ tính hơn ammonia. Các phân tử của nó giữ nhau bằng liên kết hydrogen, như trong nước (@fig:mtl-methanol-in-space). Vì thế ở áp suất thường nó là chất lỏng dưới 65 °C, còn hydrogen và carbon monoxide vẫn là khí. Người ta làm lạnh khí, methanol rơi ra như mưa, và phần còn lại đi thêm một vòng.

::: figure fig:mtl-methanol-in-space {fig=t4-12-methanol-in-space width=1 interactive=mtl-methanol-in-space}
Hai phân tử methanol. Nguyên tử hydrogen trên oxygen của phân tử này chỉ vào oxygen của phân tử kia. Mỗi phân tử chỉ có một nguyên tử hydrogen như thế, còn nước có hai. Hình dạng của phân tử là đo được. Vị trí của phân tử thứ hai là một mô hình.
:::

Nếu mỗi lượt có một phần tư carbon phản ứng thì ba phần tư quay về. Cứ một phần khí mới thì có ba phần đi vòng. Cái vòng là một bánh xe quay nhiều khí hơn hẳn lượng sản phẩm nó làm ra, và một máy nén phải giữ cho nó quay. Một bánh xe như thế không bao giờ tự đẩy đi được những thứ không phản ứng, như argon (agon) hay methane từ nguyên liệu. Vì vậy lúc nào người ta cũng cho một dòng nhỏ đi ra, như trong vòng của ammonia.

## Với carbon dioxide {#sec:mtl-from-dioxide}

Có một lối vào thứ hai, cao hơn một bậc trên cái thang:

$$ \ce{CO2(g) + 3 H2(g) <=> CH3OH(g) + H2O(g)}, \qquad \Delta H^\circ = -\qty{49.0}{}\ \text{kJ/mol}. $$ {#eq:mtl-from-dioxide}

Nó cần thêm một phân tử hydrogen, và phân tử này không vào được methanol. Nó đi ra dưới dạng nước. Cân bằng cũng kém hơn. Ở 250 °C và 50 bar nó cho 21 phần trăm chứ không phải 52. Thật ra còn ít hơn một chút, vì cùng lúc đó một phần dioxide trở lại thành monoxide. Ở đây chúng tôi bỏ qua điều này, và sẽ xét đến nó trong các bài tập.

Có thể bạn nghĩ rằng nhà máy tránh carbon dioxide. Nhưng một nhà máy bình thường vẫn có một ít trong khí của nó, và đồng làm việc tốt với nó. Chỉ khi *toàn bộ* carbon là dioxide thì lượng nước lớn mới làm chất xúc tác chậm đi và già trước tuổi [@schueth2026]. Đã có những nhà máy như thế, và @sec:mtl-energy-in hỏi xem chúng tốn bao nhiêu.

::: check chk:methanol
1. Vì sao nhà máy năm 1923 cần nhiều áp suất hơn nhà máy năm 1966? Hãy nói mà không dùng chữ "tốt hơn".
2. Có người tìm ra một chất xúc tác làm việc ở 150 °C. Áp suất nào là đủ cho phần 78 phần trăm? Hãy nhìn @fig:mtl-methanol-at-equilibrium và nghĩ đến nhà máy.
3. Một tấn methanol toả 2,8 GJ trong thiết bị phản ứng, còn một tấn ammonia toả 2,7. Vì sao chất thứ nhất dễ lấy ra khỏi khí hơn?
4. Trong 100 phân tử hydrogen đi vào cùng carbon dioxide, bao nhiêu phân tử vào methanol và bao nhiêu vào nước?
:::
