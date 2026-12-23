---
title: Số ít có tác dụng
source: content/P4-chemical-kinetics/07-counting-collisions/03-the-few-that-count.md
source_hash: 3510aa61
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai phân tử của một chất khí lao vào nhau với tốc độ hàng trăm mét trên giây, và chẳng có gì xảy ra. Chúng nảy ra rồi bay tiếp. Đó là số phận của gần như mọi cuộc gặp. Số ít có tác dụng thì khác ở chỗ nào?

Nhiều người trả lời "chúng đụng trúng chỗ". Ở mục tiếp theo bạn sẽ thấy rằng chỗ đụng đúng là có quan trọng. Nhưng trước hết hãy nhìn hiệu ứng lớn. Nó lớn đến mức mọi thứ khác trông đều nhỏ khi đứng cạnh nó.

## Một cuộc gặp phải có gì {#sec:hit-threshold}

Để tạo một liên kết mới, hai đám mây electron phải bị ép vào nhau. Việc ấy tốn năng lượng, và năng lượng phải lấy từ chuyển động. Vậy có một *ngưỡng* $E_0$: có ít hơn thế thì hai hạt chậm lại, dừng, rồi bị đẩy ra xa nhau.

Nhưng đó là năng lượng nào? Hãy nghĩ đến hai viên bi trên bàn. Nếu một viên chạy thẳng vào giữa viên kia thì toàn bộ chuyển động dồn vào cú ép. Nếu nó chạy lệch hẳn sang bên thì hai viên chỉ chạm nhẹ vào nhau, và mỗi viên bay tiếp gần như trước. Tốc độ vẫn thế, năng lượng vẫn thế, mà cuộc gặp thì khác.

::: figure fig:hit-side {fig=p4-07-head-on-and-side width=1}
Ba cuộc gặp với cùng một tốc độ. Khoảng cách $b$ cho biết đường đi lệch khỏi tâm bao xa. Khi đụng chính giữa, toàn bộ năng lượng nằm dọc theo đường nối hai tâm. Ở $b = 0{,}5\,d$ còn 75 phần trăm, và ở $b = 0{,}9\,d$ còn 19 phần trăm.
:::

Điều quyết định là năng lượng *dọc theo đường nối hai tâm*, vào lúc chúng chạm nhau. Gọi năng lượng của chuyển động tương đối là $\varepsilon = \tfrac12 m_\mathrm{r}v^2$, và gọi $b$ là khoảng cách mà quả đang bay sẽ lệch khỏi tâm của quả kia. Theo hình vẽ, phần vận tốc dọc theo đường nối tâm là $v\sqrt{1 - b^2/d^2}$. Năng lượng đi theo bình phương, nên
$$ \varepsilon_\text{line} = \varepsilon\left(1 - \frac{b^2}{d^2}\right). $$ {#eq:hit-line-energy}

::: figure fig:hit-aim {fig=p4-07-aim-and-energy width=1 interactive=aim-and-energy}
Hãy chọn năng lượng của cuộc gặp và độ lệch của nó sang bên. Ngưỡng là 50 kJ/mol. Với 100 kJ/mol, bạn được phép lệch khỏi tâm 0,7 lần đường kính. Với 45 thì ngắm kiểu gì cũng vô ích.
:::

Hãy kéo năng lượng đến 55 kJ/mol, và bạn thấy một điều. Chỉ một vết nhỏ ở giữa cái đĩa là tốt. Vậy tiết diện cho một *phản ứng* không phải là $\pi d^2$. Nó là diện tích của vết ấy, và nó lớn lên theo năng lượng.

::: figure fig:hit-growing {fig=p4-07-cross-section-that-grows width=0.85}
Phần của cái đĩa tốt cho một phản ứng, theo năng lượng của cuộc gặp. Dưới ngưỡng, nó bằng 0. Ở hai lần ngưỡng, nó là một nửa. Chỉ cuộc gặp có năng lượng lớn mới được phép chạm ở mép.
:::

Bao nhiêu cuộc gặp có đủ năng lượng dọc theo đường nối tâm? Đây là đường cong.

::: figure fig:hit-few {fig=p4-07-the-few-that-count width=0.85}
Năng lượng dọc theo đường nối tâm trải ra thế nào trên mọi cuộc gặp của hai khí ở 25 °C, với năng lượng tính cho một mol cuộc gặp. Trung bình là $RT$, tức 2,5 kJ/mol. Ngay cả một ngưỡng chỉ 12 kJ/mol cũng để lại chưa đến một cuộc gặp trong một trăm. Ở 50, đường cong vẫn còn đó, nhưng không nét mực nào đủ mảnh để vẽ nó.
:::

Đó là đường cong đơn giản nhất có thể có, một hàm mũ. Cuộc gặp hay có nhất là một cuộc gặp yếu, và cứ thêm một $RT$ dọc theo đường nối tâm thì lại hiếm đi theo cùng một thừa số $\mathrm{e}$. Vậy phần nằm trên $E_0$ là $\mathrm{e}^{-E_0/RT}$. Đó chính là hàm mũ của Arrhenius, và bây giờ nó có một hình ảnh. Phần tiếp theo cho thấy nó từ đâu ra.

## Phép dẫn {#sec:hit-line}

::: law law:hit-line-of-centres (Đường nối hai tâm) {lean="none: một định luật của mô hình; nó được dẫn ra dưới đây từ các quả cầu cứng và phân bố các tốc độ"}
Hai chất khí gồm các quả cầu cứng, và các tốc độ là của một chất khí ở trạng thái cân bằng. Một cuộc gặp là một phản ứng nếu năng lượng dọc theo đường nối hai tâm ít nhất bằng $E_0$. Khi ấy
$$ k = \sigma\,\bar v_\mathrm{r}\,N_\mathrm{A}\,\mathrm{e}^{-E_0/RT}. $$ {#eq:hit-line-of-centres}
:::

::: derivation der:hit-line-of-centres (Vì sao phần ấy là đúng một hàm mũ gọn gàng) {lean="none: một tích phân trên phân bố năng lượng của những cặp gặp nhau"}
*Thứ nhất, vết tốt.* Một cuộc gặp có năng lượng $\varepsilon$ là tốt nếu $\varepsilon(1 - b^2/d^2) \geq \varepsilon_0$. Hãy giải theo $b$: nó phải nhỏ hơn $d\sqrt{1 - \varepsilon_0/\varepsilon}$. Diện tích của cái đĩa ấy là
$$ \sigma_\text{good}(\varepsilon) = \pi d^2\left(1 - \frac{\varepsilon_0}{\varepsilon}\right) \quad\text{với } \varepsilon > \varepsilon_0, $$ {#eq:hit-growing}
và dưới đó thì nó bằng 0.

*Thứ hai, năng lượng của những cặp gặp nhau.* Viết $y = \varepsilon/(k_\mathrm{B}T)$. Trong đường cong Maxwell, phần các cặp có năng lượng $y$ đi theo $\sqrt{y}\,\mathrm{e}^{-y}\,\mathrm{d}y$. Nhưng những cặp nhanh quét một cái ống dài hơn, nên chúng gặp nhau thường xuyên hơn, tỉ lệ với tốc độ của chúng, và đó lại là $\sqrt y$. Vậy trong số các *cuộc gặp*, phần ấy là
$$ y\,\mathrm{e}^{-y}\,\mathrm{d}y. $$
Tổng của nó trên mọi $y$ bằng 1.

*Thứ ba, tổng.* Hãy nhân mỗi năng lượng với phần tốt của cái đĩa, rồi cộng lại, bắt đầu từ $y_0 = \varepsilon_0/(k_\mathrm{B}T)$:
$$ \int_{y_0}^{\infty}\left(1 - \frac{y_0}{y}\right)y\,\mathrm{e}^{-y}\,\mathrm{d}y = \int_{y_0}^{\infty}(y - y_0)\,\mathrm{e}^{-y}\,\mathrm{d}y = \mathrm{e}^{-y_0}. $$

*Thứ tư, mol.* $\varepsilon_0/(k_\mathrm{B}T)$ là cùng một con số với $E_0/(RT)$. Mọi cuộc gặp cho $\sigma\bar v_\mathrm{r}N_\mathrm{A}$ (@eq:hit-k-all), và những cuộc tốt là phần $\mathrm{e}^{-E_0/RT}$ của chúng.
:::

::: figure fig:hit-four-lines {fig=p4-07-from-section-to-exponential width=1}
Phép dẫn bằng hình. Đường trải của năng lượng được nhân với phần tốt của cái đĩa, và diện tích còn lại là phần $\mathrm{e}^{-E_0/RT}$. Ngưỡng được vẽ ở 2 $RT$ để bạn còn nhìn thấy được gì đó.
:::

Vì sao việc này đáng công? Vì câu trả lời lười thì sai. "Phần các cuộc gặp có năng lượng lớn hơn $E_0$" không phải là $\mathrm{e}^{-E_0/RT}$. Nó là $(1 + E_0/RT)\,\mathrm{e}^{-E_0/RT}$, và ở 50 kJ/mol thì con số này lớn gấp 21 lần. Phần lớn những cuộc gặp ấy có đủ năng lượng mà vẫn hỏng, vì chúng mang quá nhiều năng lượng lướt qua bên cạnh. "Đủ nhanh" là chưa đủ.

::: example ex:hit-share (Hiếm là hiếm đến đâu?)
Phần $\mathrm{e}^{-E_0/RT}$ lớn bao nhiêu với các ngưỡng 20, 50, 80 và 100 kJ/mol, ở 25 và ở 35 °C? Và một phân tử sống được bao lâu, nếu nó có $7{,}1 \times 10^9$ cuộc gặp trong một giây và chỉ phần này có tác dụng?

| $E_0$, kJ/mol | Phần ở 25 °C | Phần ở 35 °C | Thừa số | Sống được ở 25 °C |
| --- | --- | --- | --- | --- |
| 20 | $3{,}1 \times 10^{-4}$ | $4{,}1 \times 10^{-4}$ | 1,3 | 0,45 µs |
| 50 | $1{,}7 \times 10^{-9}$ | $3{,}3 \times 10^{-9}$ | 1,9 | 0,08 s |
| 80 | $9{,}7 \times 10^{-15}$ | $2{,}7 \times 10^{-14}$ | 2,8 | 4 giờ |
| 100 | $3{,}0 \times 10^{-18}$ | $1{,}1 \times 10^{-17}$ | 3,7 | 1,5 năm |

Ngưỡng tăng năm lần, và thời gian sống đi từ nửa micrôgiây đến hơn một năm. Không con số nào khác trong chương này có sức mạnh như thế. Và trong cột "Thừa số", bạn gặp lại quy tắc mười độ (P2, Chương 6), bây giờ có kèm lí do.
:::

::: figure fig:hit-ladder {fig=p4-07-share-ladder width=0.85}
Phần các cuộc gặp tốt theo ngưỡng ở 25 °C, trên thang luỹ thừa của mười. Cứ thêm 5,7 kJ/mol thì mất một thừa số mười.
:::

::: figure fig:hit-tail {fig=p4-07-tail-at-two-temperatures width=0.85}
Năng lượng dọc theo đường nối tâm, tính cho một mol cuộc gặp, ở 25 và ở 35 °C. Trong hình lớn, hai đường cong gần như là một. Khung nhỏ cho thấy cái đuôi ở gần 50 kJ/mol, kéo cao lên 200 triệu lần, và ở đó đường ấm cao gấp đôi.
:::

## Một nửa RT {#sec:hit-half}

Mô hình có một ngưỡng $E_0$. Thí nghiệm cho một độ dốc $E_\mathrm{a}$. Chúng có phải là một không? Không hẳn, vì tốc độ $\bar v_\mathrm{r}$ cũng tăng theo nhiệt độ.

::: derivation der:hit-slope-of-the-model (Độ dốc của mô hình) {lean="none: đạo hàm của một lôgarit"}
Độ dốc đo được là $E_\mathrm{a} = RT^2\,\frac{\mathrm{d}\ln k}{\mathrm{d}T}$. Trong @eq:hit-line-of-centres, tốc độ đi theo $\sqrt T$, nên $\ln k = \text{hằng số} + \tfrac12\ln T - \frac{E_0}{RT}$. Đạo hàm là $\frac{1}{2T} + \frac{E_0}{RT^2}$, và
$$ E_\mathrm{a} = E_0 + \tfrac12 RT. $$ {#eq:hit-half-rt}
Hãy đặt nó trở lại vào định luật Arrhenius, $k = A\,\mathrm{e}^{-E_\mathrm{a}/RT}$. Một nửa $RT$ cho thừa số $\mathrm{e}^{-1/2}$, và $A$ phải trả lại nó:
$$ A = \sqrt{\mathrm{e}}\;\sigma\,\bar v_\mathrm{r}\,N_\mathrm{A}. $$ {#eq:hit-factor}
:::

Ở 25 °C, một nửa $RT$ là 1,2 kJ/mol, và $\sqrt{\mathrm{e}}$ là 1,65. Cả hai đều nhỏ so với sai số của hầu hết các phép đo. Với ngưỡng 50 kJ/mol, bạn có thể quên sự khác nhau ấy đi. Với các khí trong không khí, có 5 đến 20 kJ/mol, thì không nên.

::: figure fig:hit-half-rt {fig=p4-07-half-rt width=0.85}
Độ dốc nói gì về ngưỡng trong mô hình này. Độ dốc lớn hơn ngưỡng một nửa $RT$, và phần này tăng theo nhiệt độ: 1,2 kJ/mol trong phòng, và 4,2 ở 1000 K.
:::

Bạn cũng có thể nhìn điều này từ phía các phân tử. Các cuộc gặp tốt có năng lượng trung bình là $E_0 + 2RT$, còn một cặp phân tử bất kì trong chất khí có $\tfrac32RT$. Hiệu của hai trung bình ấy là $E_0 + \tfrac12RT$. Đó là ý nghĩa của một độ dốc: những cặp có phản ứng có nhiều năng lượng hơn những cặp khác bao nhiêu.

::: check chk:the-few-that-count
1. Hai phân tử gặp nhau với 80 kJ/mol. Ngưỡng là 60. Đường đi được phép lệch khỏi tâm bao xa, tính theo phần của $d$?
2. Một hỗn hợp khí bị nén vào một nửa thể tích của nó ở cùng một nhiệt độ. Phần các cuộc gặp tốt thay đổi thế nào?
3. Vì sao "phần các phân tử nhanh hơn một tốc độ nào đó" không phải là thứ mà mục này tính? Hãy nêu hai chỗ khác nhau.
4. Hãy đọc trên @fig:hit-check-share: ngưỡng nào ứng với phần một trên một triệu?
:::

::: figure fig:hit-check-share {fig=p4-07-check-share width=0.85}
Cho câu 4 của phần tự kiểm tra. Cái thang không có các bậc. Chỉ có hai điểm được đánh dấu.
:::

Bây giờ bạn có một công thức trọn vẹn: một kích thước, một tốc độ và một ngưỡng. Không có gì trong đó được làm khớp. Đã đến lúc đặt nó cạnh một phép đo.
