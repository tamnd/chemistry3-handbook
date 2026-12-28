---
title: Bột trở thành đá
source: content/M3-materials-chemistry/11-making-it/05-powder-that-becomes-a-stone.md
source_hash: 42178792
translator: agent:vi-2026-12
reviewed_by: ""
---
Alumina không hoá lỏng trong một cái lò thông thường. Và chẳng ai tạc được một chiếc cốc từ tinh thể với giá vài đồng xu. Vậy chiếc cốc trong gói hàng thứ nhất có được hình dạng của nó bằng cách nào?

Nó đã từng là bột. Bột được ép thành hình chiếc cốc, và khối ấy yếu đến mức một ngón tay cái cũng làm nó vỡ. Rồi nó nóng lên, thấp hơn nhiều so với điểm nóng chảy. Nó ra khỏi lò như một hòn đá, nhỏ hơn lúc vào.

## Dính liền mà không hề nóng chảy {#sec:rte-no-melting}

::: definition def:rte-sintering (Sự thiêu kết) {concept=sintering lean="none: một cái tên cho một quá trình, không có gì để chứng minh"}
**Sự thiêu kết** là quá trình trong đó một đống hạt rắn trở thành một miếng rắn duy nhất nhờ nhiệt hoặc nhờ áp suất, mà không nóng chảy [@wikipediasintering2026].
:::

Bạn đã biết một trường hợp như vậy. Tuyết mới thì xốp. Tuyết cũ trong một lớp dày dính liền lại, và cuối cùng nó là băng của một dòng sông băng. Không ai làm nó tan ra. Sức nặng của tuyết ở trên ép nó xuống, và các hạt dính vào nhau.

::: figure fig:rte-sinter-bridges {fig=m3-11-sinter-bridges width=0.65}
Các hạt tròn của một thứ bột kim loại đã dính liền ở những chỗ chúng chạm nhau. Cây cầu giữa hai hạt gọi là *cổ nối*. Ảnh qua kính hiển vi điện tử quét. Ảnh chụp: CarloBurkhardtHSPF, 2013, CC BY-SA 4.0.
:::

Hãy nhìn bức hình một lúc. Các hạt rộng khoảng 14 µm và vẫn tròn, vậy là không có gì đã chảy ra. Nhưng chúng không chỉ chạm nhau. Giữa hai hạt có một cổ nối, rộng chừng một phần ba hạt, và một vạch sẫm trong đó cho thấy chỗ hai hạt gặp nhau. Còn giữa ba hạt có một khe ba góc. Đó là một lỗ rỗng.

## Cái gì trả tiền cho việc ấy {#sec:rte-what-pays}

Không ai dán các hạt lại, và không ai làm chúng nóng chảy. Vậy sao chúng không giữ nguyên như cũ?

Bề mặt tốn năng lượng (@def:dro-surface-energy), và bột thì gần như toàn là bề mặt. Nhiều đến đâu? Một hạt tròn rộng $d$ có bề mặt $\pi d^2$ và thể tích $\pi d^3/6$. Chia cái này cho cái kia, rồi chia cho khối lượng riêng, ta được bề mặt của mỗi gam:
$$ s = \frac{6}{\rho\,d} . $$ {#eq:rte-surface}
Mịn hơn mười lần nghĩa là bề mặt nhiều gấp mười lần.

::: example ex:rte-drive (Có thể thu về bao nhiêu?)
*Cho trước.* Alumina với 3,99 g/cm³ và 101,96 g/mol, một lần là hạt tròn 0,1 µm, một lần là 10 µm. Cứ cho là bề mặt tốn 1 J/m², một con số tròn do chúng tôi chọn. Trong một mol có bao nhiêu năng lượng bề mặt?

*Bột mịn.* $s = 6/(\qty{3.99e6}{g/m^3}\times\qty{1e-7}{m}) = \qty{15.0}{m^2/g}$. Một mol có $15{,}0 \times 101{,}96 = \qty{1533}{m^2}$, bằng mặt sân của sáu sân quần vợt. Chừng ấy tốn 1,5 kJ.

*Bột thô.* Các hạt rộng hơn 100 lần, nên mọi thứ ít hơn 100 lần: 0,15 m² cho mỗi gam và 15 J cho mỗi mol.

*Nhìn lại.* Với nhà hoá học thì 1,5 kJ cho mỗi mol là ít. Phần lớn các phản ứng cho nhiều gấp cả trăm lần. Vì thế sự thiêu kết cần nhiệt và lòng kiên nhẫn: không phải vì nó đi lên dốc, mà vì con dốc quá thoải và các nguyên tử thì nằm quá chắc. Với bột thô, con dốc gần như bằng phẳng.
:::

Nhưng hoá đơn còn có mặt thứ hai. Khi hai hạt dính liền, hai bề mặt của chúng mất đi, và một biên giới xuất hiện. Biên giới cũng tốn một ít. Nó tốn ít hơn hai bề mặt, nếu không thì chẳng có gì dính lại cả.

::: figure fig:rte-surface-goes {fig=m3-11-surface-goes-borders-come width=1}
Bên trái: năng lượng của một mol bột mịn trong lúc biên giới thay chỗ cho bề mặt. Bên phải: cũng mol ấy khi đã hết lỗ rỗng, trong lúc các hạt lớn lên. Tính cho hạt tròn 0,1 µm, với 1 J/m² cho bề mặt và 0,5 J/m² cho biên giới, cả hai đều tự chọn.
:::

Phần bên trái của @fig:rte-surface-goes cho thấy vì sao bột dính liền. Phần bên phải cho thấy câu chuyện chưa dừng ở đó. Dù không còn lỗ rỗng nào, một chất rắn hạt mịn vẫn còn năng lượng để cho đi, vì hạt lớn có ít biên giới hơn hạt nhỏ. Vậy là hạt lớn ăn hạt nhỏ. Điều này gây rắc rối ở chặng cuối.

## Hai con đường cho các nguyên tử {#sec:rte-two-ways}

Cổ nối cần nguyên tử. Lấy ở đâu? Câu trả lời tạo ra khác biệt lớn.

*Từ bề mặt.* Các nguyên tử đi trên mặt ngoài của hạt đến chỗ lõm ở cổ nối. Cổ nối dày lên, và khối bột trở nên bền. Nhưng tâm của hai hạt vẫn ở chỗ cũ. Không có gì co lại. Các lỗ rỗng đổi hình dạng, và chúng không đi đâu cả.

*Từ biên giới.* Các nguyên tử rời khỏi biên giới giữa hai hạt và đi ra ngoài, vào cổ nối. Bây giờ ở giữa hai hạt thiếu đi một ít, và chúng lại gần nhau hơn. Nếu điều này xảy ra ở mọi cổ nối thì cả khối co lại, và các lỗ rỗng được lấp đầy.

::: figure fig:rte-two-grains {fig=m3-11-two-grains-one-neck interactive=rte-two-grains-one-neck width=1}
Hai hạt với một cổ nối rộng như nhau. Bên trái: các nguyên tử đến theo bề mặt, và khoảng cách giữa hai tâm vẫn như cũ. Bên phải: chúng từ biên giới đi ra, và hai tâm gần nhau hơn. Mô hình với các hạt tròn.
:::

Vậy một khối có thể bền mà vẫn đầy lỗ. Với một cái lọc thì bạn cần đúng như thế. Với chiếc cốc, và càng đúng hơn với một tấm trong suốt, bạn cần con đường thứ hai. Tài nghệ của người thợ gốm là giúp con đường thứ hai và làm chậm con đường thứ nhất.

Gần hơn bao nhiêu? Nếu cổ nối có nửa bề rộng $x$ và hạt có bán kính $r$, thì khi chỉ cắt bỏ đi, mỗi hạt mất một chỏm dẹt cao $h \approx x^2/(2r)$. Nhưng vật chất của chỏm đi vào cái vành quanh cổ nối và làm nó rộng ra, nên thật ra chỉ cần một nửa chiều cao ấy: $h \approx x^2/(4r)$. Với $x = r/2$, đó là một phần mười sáu bán kính. Mọi chiều dài của khối ngắn đi 6 phần trăm.

## Ngắn đi bao nhiêu? {#sec:rte-how-much-shorter}

Bạn có thể tính ra kết cục mà không cần biết gì về các nguyên tử. Trước và sau, cân chỉ cùng một khối lượng.

::: derivation der:rte-shrink (Từ khối lượng riêng đến chiều dài) {lean="none: một phép cân bằng khối lượng"}
1. Trước đó, khối có chiều dài $L_0$ và khối lượng riêng $\rho_0$, tính cả mọi lỗ rỗng của nó. Sau đó, nó có $L$ và $\rho$.
2. Nó co như nhau theo mọi hướng, nên mỗi thể tích đi theo lập phương của chiều dài. Đây là một giả thiết.
3. Khối lượng không đổi: $\rho_0 L_0^3 = \rho L^3$.
4. Chia và lấy căn bậc ba:
$$ \frac{L}{L_0} = \left(\frac{\rho_0}{\rho}\right)^{1/3} . $$ {#eq:rte-shrink}
5. *Kiểm tra.* Nếu khối lượng riêng giữ nguyên thì chiều dài giữ nguyên. Nếu khối lượng riêng tăng gấp đôi thì chiều dài còn 0,79 chiều dài cũ, chứ không phải một nửa.
:::

::: example ex:rte-shrink (Khối dài 73,0 mm)
*Cho trước.* Khối bột ép ở trang đầu dài 73,0 mm, và các hạt lấp 55,6 phần trăm của nó. Cuối cùng mọi lỗ rỗng đều biến mất. Nó dài bao nhiêu?

*Tính.* $L = \qty{73.0}{mm}\times 0{,}556^{1/3} = \qty{73.0}{mm}\times 0{,}822 = \qty{60.0}{mm}$.

*Nhìn lại.* Người đoán 73 mm đã quên các lỗ rỗng. Người đoán 67 mm có thấy chúng, nhưng không tin vào một thay đổi lớn đến thế. Trong xưởng, việc này đi theo chiều ngược lại: có người muốn 60 mm, và phải ép 73. Nếu hôm ấy bột được ép kém hơn một chút, chỉ đến 54 phần trăm, thì chiếc cốc ra lò là 59,4 mm. Với một chi tiết phải lắp khít vào chi tiết khác, sai lệch ấy có thể là quá nhiều. Một chi tiết như vậy phải được mài ở bước cuối, và mài một chất rắn mà hầu như không gì làm xước được là một việc chậm chạp.
:::

## Ba chặng {#sec:rte-three-stages}

::: figure fig:rte-density-by-stages {fig=m3-11-density-by-stages width=1}
Khối lượng riêng của một khối trong lúc thiêu kết, và bên trong nó trông thế nào. Một mô hình. Trục thời gian không có con số, vì chúng phụ thuộc vào bột và vào nhiệt.
:::

*Trước hết là các cổ nối.* Những chỗ chạm nhau trở thành cổ nối. Khối bền lên rất sớm, và chỉ co lại vài phần trăm.

*Rồi đến các kênh.* Các lỗ rỗng vẫn là một mạng lưới kênh dẫn ra ngoài. Các kênh hẹp dần. Phần lớn sự co lại diễn ra ở đây.

*Cuối cùng là các bọt.* Khi đạt khoảng chín phần mười khối lượng riêng đầy đủ, các kênh khép lại, và thứ còn lại là những lỗ rỗng riêng lẻ, mỗi lỗ nằm một mình trong chất rắn. Chúng là phần khó. Một lỗ như vậy chỉ mất đi được khi có nguyên tử đến với nó, và nguyên tử thì dễ đến theo các biên giới. Lỗ rỗng nằm trên một biên giới thì nhỏ lại. Lỗ rỗng nằm trong lòng một hạt thì không có đường đến, và nó ở lại.

Đây chính là chỗ các hạt lớn gây rắc rối. Khi một biên giới dịch đi vì hạt này ăn hạt kia, nó có thể chạy khỏi một lỗ rỗng. Khi ấy lỗ rỗng nằm trong lòng một hạt, mãi mãi. Vậy một miếng gốm đặc là người thắng một cuộc đua: các lỗ rỗng phải biến mất trước khi các biên giới chạy đi. Một lượng nhỏ oxide lạ ở biên giới có thể giữ chúng lại, và nhiều loại gốm tốt có một vị khách như thế.

Phải tốt đến đâu? Với một tấm gốm trong suốt, các lỗ rỗng phải gần như hết hẳn, ít hơn một phần trăm thể tích rất nhiều, vì mỗi lỗ đều hắt ánh sáng sang bên [@wikipediatransparentceramics2026]. Với một chiếc cốc cà phê thì không ai để tâm. Trong chiếc cốc ở bếp nhà bạn, một phần bột thậm chí còn nóng chảy, và phần ấy chảy vào giữa các hạt rồi thành thuỷ tinh. Đó là cách nhanh hơn để khép các lỗ rỗng, và cái giá là có thuỷ tinh ở giữa mọi hạt.

## Mịn hơn thì sớm hơn {#sec:rte-finer-is-sooner}

Bây giờ bạn có hai lí do để dùng bột mịn: thu về được nhiều năng lượng hơn, và quãng đường phải đi ngắn hơn. Cộng lại thì chúng cho bao nhiêu?

::: derivation der:rte-scale (Hai thứ bột, một bức hình) {lean="none: một lập luận theo tỉ lệ, với các giả thiết được nêu ra"}
1. Lấy hai thứ bột trông giống nhau dưới hai độ phóng đại. Mọi chiều dài ở thứ hai lớn gấp $\lambda$ lần. Hỏi nó cần thời gian dài hơn bao nhiêu để đến cùng một bức hình.
2. Thể tích phải chuyển đi lớn gấp $\lambda^3$ lần.
3. Sức đẩy đến từ bề mặt cong của cổ nối. Nó đi theo $1/r$ (@eq:crv-kelvin), và nó trải ra trên một quãng đường dài gấp $\lambda$ lần. Vậy độ dốc đẩy mỗi nguyên tử lớn gấp $\lambda^{-2}$ lần.
4. Cho các nguyên tử đi *dọc theo biên giới*. Con đường là một dải mỏng luôn có cùng một bề dày, vài nguyên tử. Bề rộng của nó lớn gấp $\lambda$ lần. Vậy lượng chảy qua trong một giây lớn gấp $\lambda\times\lambda^{-2} = \lambda^{-1}$ lần.
5. Thời gian là thể tích chia cho dòng chảy, $\lambda^3/\lambda^{-1} = \lambda^4$. Với cỡ hạt $d$:
$$ t \propto d^{\,4} \quad\text{(nguyên tử đi dọc biên giới).} $$ {#eq:rte-scale}
6. Nếu các nguyên tử đi *xuyên qua tinh thể*, con đường rộng bằng cổ nối theo cả hai hướng, và nó lớn theo $\lambda^2$. Cũng các bước ấy cho $t \propto d^{\,3}$.
7. *Kiểm tra.* Nếu chỉ là một nguyên tử đi dạo thì ta sẽ được $d^2$. Phần còn lại là do sức đẩy, vốn yếu hơn ở các hạt lớn.
:::

Chúng tôi tìm ra quy luật này bằng lập luận theo tỉ lệ của mình. Nó chỉ đúng khi hai thứ bột thật sự trông giống nhau, và khi chỉ một cách di chuyển làm công việc ấy.

::: figure fig:rte-grain-size {fig=m3-11-grain-size-and-time width=1}
Thời gian cho cùng một thay đổi theo cỡ hạt, tính bằng luỹ thừa của mười. Cả hai đường được đặt bằng một ở hạt 1 µm. Tính từ @eq:rte-scale.
:::

Bột 0,5 µm chỉ cần một phần mười sáu thời gian của bột 1 µm, nếu con đường là biên giới. Bột 0,1 µm cần một phần mười nghìn. Hoặc nó làm xong việc ở nhiệt độ thấp hơn, và khi ấy các hạt của nó cũng ít lớn lên hơn.

Vậy sao không luôn dùng bột mịn nhất? Vì các hạt mịn dính với nhau thành cục. Trong lòng một cục thì mọi thứ đều ổn, còn giữa các cục là những cái lỗ lớn bằng chính các cục ấy. Cái đáng kể là cái lỗ chứ không phải hạt. Bột mịn còn là mối nguy cho phổi, và khi là bụi kim loại thì nó có thể nổ. Vì vậy người ta làm việc với nó trong phòng kín chứ không phải trên bàn bếp.

::: figure fig:rte-check-which-powder {fig=m3-11-check-which-powder width=1}
Cho câu hỏi dưới đây. Bốn thứ bột ép của cùng một oxide, theo cùng một tỉ lệ. Các mô hình.
:::

::: check chk:powder-that-becomes-a-stone
1. Hãy xếp thứ tự bốn thứ bột trong @fig:rte-check-which-powder. Thứ nào đặc lại trước, và những thứ nào giữ lại các lỗ rỗng lớn?
2. Một khối đi từ 60 phần trăm đến 95 phần trăm khối lượng riêng đầy đủ. Chiều dài của nó còn lại bao nhiêu phần?
3. Sau một thời gian trong nhiệt, một khối bền hơn nhiều, mà vẫn dài như trước. Các nguyên tử đã đi con đường nào?
4. Bột 2 µm được thay bằng bột 0,5 µm. Nó đến cùng một bức hình sớm hơn bao nhiêu lần, nếu các nguyên tử đi dọc biên giới?
:::
