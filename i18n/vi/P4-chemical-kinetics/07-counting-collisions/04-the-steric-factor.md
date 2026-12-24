---
title: Thừa số không gian
source: content/P4-chemical-kinetics/07-counting-collisions/04-the-steric-factor.md
source_hash: 7a9fe136
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai chất khí trong không khí là một phép thử tốt, vì nhiều nhóm đã đo chúng suốt mấy chục năm. Nitrogen monoxide gặp ozone, và chúng thành nitrogen dioxide và oxygen, $\ce{NO + O3 -> NO2 + O2}$. Bản đánh giá năm 2004 cho $k = 1{,}8 \times 10^{-14}\ \mathrm{cm^3}$ trên phân tử và giây ở 25 °C, và một độ dốc 10,9 kJ/mol [@atkinson2004, trang 1574]. Các quả cầu nói gì?

## Một con số cho khoảng chênh {#sec:hit-gap}

::: example ex:hit-factors-of-the-air (Nitrogen monoxide và ozone)
Khối lượng là 30,0 và 48,0 g/mol, và chúng ta lấy cùng một tiết diện 0,35 nm² cho mọi khí nhỏ trong không khí. Nó nằm giữa hydrogen và nitơ. Hãy tính hằng số của mô hình ở 25 °C.

Khối lượng rút gọn là $\frac{30{,}0 \times 48{,}0}{78{,}0} = 18{,}5$ g/mol, nên @eq:hit-relative-speed cho $\bar v_\mathrm{r} = 585$ m/s. Mọi cuộc gặp cộng lại cho
$$ \sigma\bar v_\mathrm{r} = \qty{0.35}{} \times 10^{-14}\ \mathrm{cm^2} \times \qty{5.85}{} \times 10^{4}\ \mathrm{cm/s} = \qty{2.0}{} \times 10^{-10}\ \mathrm{cm^3\,s^{-1}} $$
với mỗi cặp. Ngưỡng là $10{,}9 - 1{,}2 = 9{,}7$ kJ/mol, và phần có đủ năng lượng là $\mathrm{e}^{-9{,}7/2{,}48} = 0{,}020$. Vậy mô hình nói $4{,}2 \times 10^{-12}\ \mathrm{cm^3}$ trên phân tử và giây.

Đo được là $1{,}8 \times 10^{-14}$. Mô hình nhanh quá 230 lần.
:::

Năng lượng không phải là lí do, vì chúng ta đã lấy độ dốc *đo được*. Kích thước cũng không phải là lí do: chẳng ai làm được một phân tử hẹp hơn 15 lần. Vậy trong tất cả các cuộc gặp có đủ năng lượng dọc theo đường nối tâm, cứ 230 cuộc thì chỉ một cuộc làm nên việc. Những cuộc khác thiếu một thứ mà các quả cầu không có.

::: definition def:hit-steric-factor (Thừa số không gian) {lean="none: định nghĩa một tỉ số giữa hằng số đo được và hằng số tính được"}
**Thừa số không gian** $P$ là hằng số tốc độ đo được chia cho hằng số của đường nối hai tâm, với ngưỡng lấy từ độ dốc đo được:
$$ P = \frac{k}{\sigma\,\bar v_\mathrm{r}\,N_\mathrm{A}\,\mathrm{e}^{-E_0/RT}} = \frac{A}{\sqrt{\mathrm{e}}\;\sigma\,\bar v_\mathrm{r}\,N_\mathrm{A}}. $$ {#eq:hit-steric-factor}
:::

Với nitrogen monoxide và ozone, $P = 0{,}0041$. Nhiều cuốn sách bỏ $\sqrt{\mathrm{e}}$ đi, và khi ấy $P$ của họ lớn hơn 1,65 lần. Hãy xem một cái bảng dùng định nghĩa nào rồi mới so.

Cái tên cho biết lúc đầu người ta đọc con số này thế nào: như phần các cuộc gặp đến từ đúng phía trong không gian. Hãy nhìn hai phân tử. Phân tử mới là $\ce{O-N-O}$, với nitơ ở giữa. Vậy NO phải đến bằng phía *nitơ* của nó, chứ không phải bằng phía oxygen. Ở ozone thì một trong hai nguyên tử ở đầu phải ra đi, chứ không phải nguyên tử ở giữa.

::: figure fig:hit-right-side {fig=p4-07-right-side-first width=1}
Sáu cuộc gặp của nitrogen monoxide với ozone. Chỉ cuộc đầu tiên có thể dẫn ngay đến phân tử mới: phía nitơ đến gần một nguyên tử ở đầu của ozone. Đây là hình vẽ, và các kích thước không chính xác.
:::

::: figure fig:hit-turn {fig=p4-07-turn-the-partner width=1 interactive=turn-the-partner}
Hãy xoay và nghiêng ozone, và nhìn dọc theo đường đi của NO. Từ bao nhiêu hướng thì nitơ nhìn thấy một nguyên tử ở đầu của ozone mà không có gì chắn ở giữa?
:::

Nhưng bây giờ hãy cẩn thận. Hãy lấy con số từ hình ảnh ấy. Trong khoảng một nửa số cuộc gặp, đầu đúng của NO đến trước. Chúng tôi đã xoay một mô hình của ozone theo 400 000 hướng ngẫu nhiên, và trong bốn lần thì ba lần một nguyên tử ở đầu bị chạm trước. Như thế được 0,4, còn đo được là 0,004. Vậy hình ảnh này giải thích một phần của $P$, chứ không phải tất cả. Trong khoảng thời gian ngắn của một cuộc gặp, hai phân tử còn phải xoay, phải uốn và phải trao electron cho nhau. Thừa số không gian gom lại *tất cả* những gì các quả cầu cứng không biết. Nó là một thừa số sửa chữa với một cái tên đẹp.

## Bảy cặp {#sec:hit-seven}

Thừa số 0,004 có bình thường không? Đây là bảy cặp từ cùng bản đánh giá ấy. Trong bài thực hành của chương này, bạn tự tính chúng.

::: figure fig:hit-bars {fig=p4-07-steric-factor-bars width=1}
Từ mọi cuộc gặp đến hằng số đo được, cho bảy cặp khí. Phần đầu của mỗi thanh là cái giá của năng lượng, tính bằng luỹ thừa của mười, và phần thứ hai là cái giá của thừa số không gian. Tiết diện là 0,35 nm² cho tất cả.
:::

Có hai điều nổi lên. Thứ nhất, cả bảy số đều nhỏ hơn 1, và chúng nằm giữa 0,02 và 0,0005. Thứ hai, ở đây hai khoản mất ấy lớn gần như nhau. Với ba trong bảy cặp, $P$ còn đắt hơn cả năng lượng. Điều này có trái với mục trước không? Không. Các cặp này được chọn vì chúng nhanh, với ngưỡng dưới 20 kJ/mol. Một phản ứng mà bạn có thể ngồi xem trong cốc suốt mấy phút có 50 đến 100 kJ/mol. Năng lượng lấy mất của nó 9 đến 18 luỹ thừa của mười, và thừa số không gian lấy thêm hai hay ba. Vậy trong phần lớn hoá học, năng lượng sàng trước, rồi hình dạng sàng sau.

::: figure fig:hit-finder {fig=p4-07-factor-finder width=1 interactive=factor-finder}
Hãy chọn một cặp và kéo tiết diện. Hằng số tính được lớn lên theo diện tích, và $P$ nhỏ đi. Bạn có đưa được cặp nào đến $P = 1$ với một diện tích mà một phân tử có thể có không?
:::

Một con số như thế chắc chắn đến đâu? Tiết diện là do *chọn*, chứ không đo cho cặp này. Nó có thể sai 1,5 lần về mỗi phía. Và $A$ đo được có sai số riêng của nó, một thừa số 2 với phần lớn các cặp, vì nó nằm ở tận đầu xa của một đường thẳng được đo trên một khoảng ngắn.

::: figure fig:hit-weak {fig=p4-07-which-number-is-weak width=1}
Độ không đảm bảo của diện tích và của thừa số đo được đi vào $P$ như thế nào. Với nitrogen monoxide và ozone, con số nằm giữa 0,002 và 0,009. Nó nhỏ, điều đó thì không còn nghi ngờ gì, còn chữ số thứ hai của nó chẳng có nghĩa gì.
:::

## Phản ứng tưởng như đã chứng minh điều đó {#sec:hit-hi}

::: figure fig:hit-story {fig=p4-07-story-of-trautz-and-lewis width=1}
Hai người có cùng một ý tưởng trong những năm Chiến tranh thế giới thứ nhất. Max Trautz công bố trên một tạp chí Đức năm 1916, và William Lewis trên một tạp chí Anh năm 1918. Chúng tôi đã xem tên của cả hai bài báo chứ chưa đọc hai bài ấy.
:::

Max Trautz [@trautz1916] và William Lewis [@lewis1918] đã nối các hằng số tốc độ với kích thước của các phân tử. Bộ số mà ai cũng có thể đem ra so là bộ số của Max Bodenstein từ năm 1899, cho $\ce{H2 + I2 -> 2HI}$ [@bodenstein1899].

::: example ex:hit-hydrogen-iodide (Hydrogen và iodine, 1899)
Ở 700 K, hằng số của năm 1899 là 0,032 L/(mol s) theo đơn vị của cuốn sách này, và độ dốc là 165,5 kJ/mol (các bảng ở Chương 4). Hãy lấy $\sigma = 0{,}40\ \mathrm{nm}^2$. $P$ lớn bao nhiêu?

Khối lượng rút gọn là 2,00 g/mol, vì hydrogen rất nhẹ, và $\bar v_\mathrm{r} = 2720$ m/s. Mọi cuộc gặp cho $6{,}6 \times 10^{11}$ L/(mol s). Một nửa $RT$ ở đây là 2,9 kJ/mol, nên $E_0 = 162{,}6$ kJ/mol, và phần có đủ năng lượng là $7{,}4 \times 10^{-13}$. Mô hình nói 0,48 L/(mol s). Vậy $P = 0{,}032/0{,}48 = 0{,}066$.
:::

Thành công biết bao! Giữa mọi cuộc gặp và hằng số đo được là mười ba luỹ thừa của mười, mà mô hình với một ngưỡng duy nhất của nó chỉ trượt đi hơn một luỹ thừa một chút. Hình ảnh cũng đơn giản. Hai phân tử gặp nhau, bốn nguyên tử đổi bạn, và hai phân tử rời đi.

Nhưng năm 1967, John Sullivan báo cáo rằng giai đoạn này không hề xảy ra [@sullivan1967]. Con đường đi qua các nguyên tử iodine đơn lẻ. Mô hình đã cho một con số tốt cho một chuyện không có thật. Hãy mang theo điều này: một con số khớp là một lí do để tìm tiếp. Nó không cho thấy rằng hình ảnh là đúng.

::: check chk:the-steric-factor
1. Một phản ứng khí có $P = 0{,}5$ với $\sigma = 0{,}35\ \mathrm{nm}^2$. Có người tìm ra rằng 0,70 nm² là một tiết diện tốt hơn. Bây giờ $P$ bằng bao nhiêu?
2. Thừa số không gian $10^{-3}$ nghĩa là mất ba luỹ thừa của mười. Ở 25 °C, tăng ngưỡng thêm bao nhiêu thì cũng mất chừng ấy?
3. Vì sao trong mô hình này $P$ không phụ thuộc nhiều vào nhiệt độ, còn phần có đủ năng lượng thì có?
4. Hãy xếp ba cặp của @fig:hit-check-steric theo thứ tự, từ thừa số không gian lớn nhất đến nhỏ nhất, trước khi nhìn bất kì con số nào.
:::

::: figure fig:hit-check-steric {fig=p4-07-check-steric width=1}
Cho câu 4 của phần tự kiểm tra. Hai nguyên tử, một nguyên tử với một phân tử nhỏ, và hai phân tử mà mỗi bên phải đưa đúng một chỗ của mình vào.
:::

Với mọi cặp ở đây, $P$ nhỏ hơn 1, và bạn kể được một câu chuyện về các phía và các góc. Nó có thể lớn hơn 1 không? Nếu $P$ là một phần của cái gì đó thì không bao giờ.
