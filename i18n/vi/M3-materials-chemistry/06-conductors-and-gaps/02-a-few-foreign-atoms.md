---
title: Vài nguyên tử lạ
source: content/M3-materials-chemistry/06-conductors-and-gaps/02-a-few-foreign-atoms.md
source_hash: 1c69997d
translator: agent:vi-2026-12
reviewed_by: ""
---
Silicon tinh khiết là một chi tiết tồi. Ở 300 K, đồng dẫn điện tốt hơn nó hơn một trăm tỉ lần [@wikipediaresistivityphysics2026], và trong silicon thì mỗi độ lại làm con số thay đổi. Không ai làm được một chiếc đèn từ một tinh thể gần như không có hạt tải điện. Vậy tinh thể cho một công việc được nhận hạt tải điện *một cách có chủ ý*, nhờ vài nguyên tử của một nguyên tố khác. Ở đây chúng tôi không nói việc ấy làm thế nào. Ta hỏi vài nguyên tử ấy làm gì, và ta đếm.

## Thừa một, thiếu một {#sec:jnc-one-more}

Bạn đã gặp ý này với silicon (@sec:mse-one-more). Mỗi nguyên tử silicon có bốn electron ngoài và dùng chúng để giữ bốn hàng xóm. Một nguyên tử phosphorus vào đúng chỗ ấy thì có năm electron. Bốn đi vào các liên kết, và electron thứ năm thừa ra. Một nguyên tử boron chỉ có ba, nên một liên kết có một chỗ trống (@fig:jnc-one-more).

::: figure fig:jnc-one-more {fig=m3-06-one-more-one-less width=1}
Hai nguyên tử lạ trong silicon, vẽ trải phẳng. Bên trái, phosphorus thừa một electron. Bên phải, boron có một chỗ trống, và đó là một lỗ trống.
:::

::: definition def:jnc-dopant (Chất pha tạp) {concept=dopant lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Chất pha tạp** là nguyên tử lạ mà người ta đưa vào tinh thể một cách có chủ ý, với tỉ lệ nhỏ, vì nó làm thay đổi số hạt tải điện. *Chất cho* đem đến thừa một electron so với số mà các liên kết cần. *Chất nhận* đem đến thiếu một, và như thế nó làm ra một lỗ trống.
:::

Tinh thể mà trong đó electron tải dòng điện gọi là *loại n*, từ chữ "negative", nghĩa là âm. Tinh thể có hạt tải điện là lỗ trống gọi là *loại p*, từ chữ "positive", nghĩa là dương. Hai chữ cái này có mặt trên mọi hình vẽ của điốt. Chúng dễ bị đọc sai. Tinh thể loại n *không* mang điện tích âm. Nguyên tử phosphorus đem đến electron thứ năm thì cũng đem đến proton thứ mười lăm, còn silicon có mười bốn. Đếm từng electron và từng proton thì tinh thể trung hoà. Chữ cái cho bạn biết ai *di chuyển*, và không nói gì về điện tích của cả mẩu.

Electron thứ năm có tự do không? Gần như có. Nó bị giữ bằng vài phần trăm electronvôn, và với nhiệt thì đó là một bước nhỏ. Trong hình vẽ các vùng, chất cho là một mức nằm ngay dưới vùng trên, và chất nhận là một mức nằm ngay trên vùng dưới (@fig:jnc-levels). Với boron trong silicon, bước ấy là 0,045 eV [@wikipediadoping2026].

::: figure fig:jnc-levels {fig=m3-06-levels-of-a-foreign-atom width=1}
Các vùng của một tinh thể loại n và một tinh thể loại p ở nhiệt độ phòng. Các chất cho đã giao electron của mình cho vùng trên. Các chất nhận đã lấy electron ra khỏi vùng dưới.
:::

Quy tắc này không phải của riêng silicon. Hãy nhìn gallium nitride, tinh thể của đèn xanh lam. Gallium đem đến ba electron, nitrogen năm, và cùng nhau chúng lấp đủ bốn liên kết cho mỗi nguyên tử. Bây giờ cho silicon với bốn electron thay chỗ một nguyên tử gallium. Nó có thừa một so với chỗ ấy cần, và nó là chất cho. Cho magnesium với hai electron vào chính chỗ ấy. Nó thiếu một, và nó là chất nhận. Vậy cũng nguyên tử silicon ấy, trong tinh thể này là *chủ nhà*, còn trong tinh thể khác là chất pha tạp. Điều đáng kể là số electron mà chỗ ấy đòi hỏi.

## Đếm chúng {#sec:jnc-count}

Một tỉ lệ nhỏ làm được bao nhiêu? Ta dùng $N_\mathrm{D}$ cho số chất cho và $N_\mathrm{A}$ cho số chất nhận trong một xentimét khối. Bây giờ cần một từ mới. Khi bạn đặt điện áp lên tinh thể, các hạt tải điện trôi đi. Tốc độ của chúng tăng theo điện trường, và tốc độ chia cho điện trường là *độ linh động* $\mu_\mathrm{e}$ của electron. Độ linh động 1000 cm²/(V s) nói rằng: trong điện trường 1 V trên mỗi xentimét, một electron trôi 1000 cm trong một giây. Khi ấy độ dẫn điện là tích của ba thứ: số hạt tải điện, điện tích của mỗi hạt, và độ linh động của chúng,

$$
\kappa = n_\mathrm{e}\,e\,\mu_\mathrm{e} .
$$ {#eq:jnc-conductivity}

::: example ex:jnc-one-in-a-million (Một nguyên tử trong một triệu)
*Trong silicon, cứ một triệu nguyên tử có một nguyên tử phosphorus. Ở 300 K tinh thể dẫn điện tốt đến đâu?*

*Có bao nhiêu nguyên tử lạ?* Một xentimét khối silicon có $4{,}99 \times 10^{22}$ nguyên tử (@ex:mse-foreign). Một phần triệu là $4{,}99 \times 10^{16}$. Ở nhiệt độ phòng, gần như nguyên tử nào cũng đã giao electron của mình, nên $n_\mathrm{e} \approx 5{,}0 \times 10^{16}$ trong một xentimét khối.

*So sánh.* Silicon tinh khiết có khoảng $10^{10}$. Chất pha tạp làm con số ấy lớn gấp năm triệu lần.

*Độ dẫn điện.* Với độ linh động lấy tròn là 1000 cm²/(V s), $\kappa = 5{,}0 \times 10^{16} \times 1{,}602 \times 10^{-19} \times 1000 = 8{,}0$. Đơn vị là A/(V cm), tức là S/cm.

*Nhìn lại.* Độ linh động trong thứ silicon sạch nhất vào khoảng 1400 cm²/(V s), và nguyên tử lạ làm nó nhỏ đi. Một công thức trong bách khoa toàn thư cho 817 với tinh thể này [@wikipediaelectronmobility2026], và khi ấy kết quả là 6,5 S/cm. Vậy "khoảng 8" chỉ đúng ở chữ số đầu. Đồng có $6 \times 10^{5}$ S/cm [@wikipediaresistivityphysics2026]. Tinh thể có nguyên tử lạ còn xa mới bằng một kim loại, vậy mà nó tốt hơn silicon tinh khiết hơn một triệu lần.
:::

::: figure fig:jnc-one-in-a-million {fig=m3-06-one-in-a-million width=1}
Số electron ở vùng trên của silicon ở 300 K theo tỉ lệ chất cho, một mô hình. Cả hai thang đều theo luỹ thừa của mười. Phần phẳng ở bên trái là con số của chính tinh thể.
:::

@fig:jnc-one-in-a-million có một phần phẳng và một sườn dốc. Ở phần phẳng, nguyên tử lạ quá ít, và tinh thể tự cho hạt tải điện. Trên sườn dốc, mỗi nguyên tử lạ cho một electron. Hãy đi theo sườn dốc lên trên. *Số* nguyên tử lạ quyết định độ dẫn điện, và vì thế nhà máy đặt trước được nó. Ai muốn số hạt tải điện nhiều gấp mười thì xin số nguyên tử nhiều gấp mười. Chuyện này có chỗ kết thúc. Một nguyên tử lạ trong mười nghìn đã gọi là pha tạp *mạnh* [@wikipediadoping2026]. Ở đó các mức của những chất cho bắt đầu chập vào nhau, và tinh thể bắt đầu cư xử như một kim loại.

Còn các lỗ trống trong tinh thể này thì sao? Ở một nhiệt độ đã cho, tích của hai con số vẫn như cũ (@sec:mse-count-foreign). Ta viết $n_\mathrm{i}$ cho số electron trong tinh thể tinh khiết, nên

$$
n_\mathrm{e}\,n_\mathrm{h} = n_\mathrm{i}^{2} .
$$ {#eq:jnc-product}

Với $n_\mathrm{e} = 5 \times 10^{16}$ và $n_\mathrm{i} = 10^{10}$ trong silicon, $n_\mathrm{h}$ là $2 \times 10^{3}$. Hai nghìn lỗ trống trong một xentimét khối, giữa $5 \times 10^{16}$ electron! Hãy nhớ cặp số chênh lệch này. Mục sau đặt một tinh thể như thế cạnh một tinh thể mà ở đó mọi thứ ngược lại.

## Chi tiết phải chạy cả mùa hè lẫn mùa đông {#sec:jnc-steady}

Có một lí do thứ hai để dùng nguyên tử lạ, và với một chi tiết thì nó còn quan trọng hơn con số. Đèn xe đạp phải sáng được ở $-10$ và ở $+40$ độ. Trong tinh thể tinh khiết, số hạt tải điện phụ thuộc rất mạnh vào nhiệt độ, vì hạt nào cũng phải được nâng qua vùng cấm. Trong silicon, cứ khoảng mười độ nó lại tăng gấp đôi.

Có chất pha tạp thì con số đứng yên (@fig:jnc-heat). Quanh nhiệt độ phòng, mọi chất cho đều đã cho, và không còn gì để cho nữa. Khi trời lạnh buốt, các electron rơi trở lại chất cho của mình, và con số giảm. Khi đủ nóng, các cặp của chính tinh thể đuổi kịp số chất cho, và con số tăng dốc. Ở giữa là một miền rộng và phẳng, và mọi chi tiết đều sống ở đó.

::: figure fig:jnc-heat {fig=m3-06-pure-or-doped-with-heat width=1}
Số electron trong silicon theo nhiệt độ, một mô hình. Một đường là của tinh thể tinh khiết, đường kia có $10^{16}$ chất cho trong một xentimét khối. Dải màu đánh dấu thời tiết, từ $-10$ đến $+40\ {}^\circ\mathrm{C}$.
:::

Nóng đến đâu là quá nóng? Trong mô hình, con số của chính tinh thể đạt $10^{16}$ ở khoảng 710 K, tức là gần 440 °C. Tinh thể có vùng cấm lớn hơn thì chịu được lâu hơn, vì các cặp của chính nó đắt hơn. Đây là một công việc mà vùng cấm 3,4 eV tốt hơn vùng cấm 1,1.

::: check chk:jnc-dopants
::: figure fig:jnc-check-donor {fig=m3-06-check-donor-or-acceptor width=1}
Bốn nguyên tử lạ và chỗ mà chúng chiếm, với số electron ngoài.
:::

1. Với mỗi hàng của @fig:jnc-check-donor, hãy nói: chất cho, chất nhận, hay không phải cả hai.
2. Một tinh thể silicon có $10^{17}$ chất nhận trong một xentimét khối. Ở 300 K nó có bao nhiêu lỗ trống, và bao nhiêu electron ở vùng trên?
3. Một người bạn nói: "Mẩu loại n mang điện, nên chạm vào nó thì bạn bị giật nhẹ." Bạn trả lời thế nào?
4. Một tinh thể có $3 \times 10^{16}$ chất cho và $1 \times 10^{16}$ chất nhận trong mỗi xentimét khối. Nó có loại hạt tải điện nào, và bao nhiêu?
:::
