---
title: Một phép cộng không có điểm cuối
source: content/I1-main-group-chemistry/02-why-salts-have-their-formulas/03-a-sum-without-end.md
source_hash: de188aff
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy ngồi lên một ion sodium ở bên trong một hạt muối. Sáu ion chloride kéo bạn, mười hai ion sodium đứng sau chúng đẩy bạn, tám ion chloride nữa kéo, và cứ thế, qua hàng triệu lớp. Tổng cộng là bao nhiêu?

Bạn biết đáp án từ P1: 1,7476 lần lực hút của một láng giềng duy nhất. Bạn cũng biết mẹo, đó là đếm theo những khối lập phương trung hoà (@sec:bon-adding-up). Ở đây chúng ta hỏi điều mà P1 còn để ngỏ. Vì sao phải là khối lập phương trung hoà? Và có một con số riêng cho muối ăn, hay mỗi kiểu tinh thể có một con số?

## Hết lớp này đến lớp khác {#sec:cyc-shells}

@fig:cyc-shells-around-an-ion đếm các láng giềng theo khoảng cách. Mọi khoảng cách đều là khoảng cách ngắn nhất $r_0$ nhân với $\sqrt2$, $\sqrt3$, $\sqrt4$ và cứ thế tiếp tục.

::: figure fig:cyc-shells-around-an-ion {fig=i1-02-shells-around-an-ion width=1}
Năm lớp đầu tiên quanh một ion sodium trong muối ăn. Dưới mỗi lớp: có bao nhiêu ion, cách bao xa, và phần đóng góp của chúng nếu một láng giềng ở khoảng cách ngắn nhất được tính là 1.
:::

Các phần đóng góp là $+6$; $-8{,}49$; $+4{,}62$; $-3$; $+10{,}73$. Chúng không hề nhỏ dần. Số ion trong một lớp tăng theo bình phương khoảng cách, còn lực hút của mỗi ion chỉ giảm theo chính khoảng cách. Vì thế lớp xa lại quan trọng *hơn* lớp gần, và tổng trong @fig:cyc-sum-that-jumps dao động càng lúc càng mạnh. Cho đến mười lần $r_0$, nó chạy trong khoảng từ −10 đến +13.

::: figure fig:cyc-sum-that-jumps {fig=i1-02-sum-that-jumps width=1}
Tổng trên mọi ion nằm trong một quả cầu, với những quả cầu ngày càng lớn. Nó không bao giờ đứng yên. Đường gạch đứt là 1,7476.
:::

Bạn có thể đọc được ở đâu đó rằng tổng này "hội tụ chậm". Không phải vậy, và hình của chúng ta cho thấy mười bước đầu tiên của câu chuyện. Có chuyện gì thế?

Hãy đếm điện tích trong quả cầu. Sau lớp thứ nhất, nó có một ion sodium và sáu ion chloride: điện tích là −5. Sau lớp thứ hai là +7. Một quả cầu cắt ra từ muối hầu như lúc nào cũng mang điện, và điện tích ấy phủ đầy mép của nó. Bạn đang cộng năng lượng của một cục mang điện, mà cục ấy cứ to dần. Không hạt muối nào mang điện như thế.

## Những khối trung hoà {#sec:cyc-neutral-blocks}

Cách chữa là một lời hứa: mỗi bước chỉ thêm vào những khối không mang điện. Trong @fig:cyc-neutral-cubes, các ion nằm trên biên của khối lập phương bị cắt. Ion trên mặt có một nửa nằm bên trong, ion trên cạnh có một phần tư, ion ở đỉnh có một phần tám. Khối nào cũng có điện tích bằng không.

::: figure fig:cyc-neutral-cubes {fig=i1-02-neutral-cubes width=1}
Một khối lập phương quanh một ion, các ion trên biên bị cắt, và khối lớn hơn kế tiếp. Những phần được tính thì vẽ đậm. Bạn đang nhìn lớp ở giữa: góc của hình vuông là một cạnh của khối, còn các phần tám nằm ở những lớp bên trên và bên dưới.
:::

Cắt như vậy thì tổng chịu nghe lời. Những khối có một, hai, ba, bốn và năm bước về mỗi phía cho

$$ \qty{1.4560}{}, \quad \qty{1.7518}{}, \quad \qty{1.7470}{}, \quad \qty{1.7477}{}, \quad \qty{1.7475}{}, $$

và @fig:cyc-sum-that-settles cho thấy đường ấy phẳng ra nhanh đến đâu.

::: figure fig:cyc-sum-that-settles {fig=i1-02-sum-that-settles width=1 interactive=grow-the-cube}
Tổng tính theo các khối lập phương trung hoà. $n$ đếm số bước từ giữa ra đến mặt ngoài. Sau khối thứ ba, bạn không còn thấy thay đổi nào ở tỉ lệ này. Trong khung nhỏ, thang đo mịn hơn một trăm lần.
:::

::: derivation der:cyc-why-cubes-settle (Vì sao một khối trung hoà chóng bị quên) {lean="none: một lập luận về độ lớn của các số hạng, không phải một chứng minh"}
Một khối ở xa tác dụng lên ion ở giữa mạnh đến đâu? Trước hết hãy lấy một khối mang điện tích $q$ ở khoảng cách $R$. Năng lượng của nó thay đổi theo $q/R$.

Bây giờ lấy một khối có một $+$ và một $-$ bên trong, cách nhau một khoảng $a$. Nhìn từ xa, hai điện tích gần như xoá nhau. Còn lại là một hiệu:
$$ \frac1R - \frac1{R+a} \approx \frac{a}{R^2}. $$
Số này nhỏ hơn $1/R$ theo hệ số $a/R$. Và nếu bên cạnh khối ấy có một khối khác xếp ngược lại, thì ngay cả hiệu này cũng gần như bị khối kia xoá đi, và phần còn lại thay đổi theo $a^2/R^3$.

Số khối ở khoảng cách $R$ tăng theo $R^2$. Với những khối mang điện, tổng của mỗi lớp tăng theo $R^2 \times 1/R = R$, và nó chạy mất hút. Với những khối trung hoà, nó thay đổi theo $R^2 \times a^2/R^3 = a^2/R$, nên mỗi lớp thêm vào ít hơn lớp trước. Như thế vẫn chưa đủ, vì $1 + \tfrac12 + \tfrac13 + \dots$ tăng mãi không dừng. Nhưng khối lập phương nhìn từ sáu mặt đều như nhau. Cái mà các khối ở hai mặt đối diện thêm vào thì các khối ở những mặt khác lấy đi, và phần còn lại giảm nhanh hơn nhiều.
:::

Ở đây có một bài học không chỉ dành cho muối. Tổng này có vô số lực hút và vô số lực đẩy, và kết quả phụ thuộc vào thứ tự bạn cộng chúng. Riêng toán học thì không chọn thứ tự. Thứ nằm trên bàn của bạn mới chọn: một hạt muối trung hoà, dù bạn cắt nó kiểu nào.

## Mỗi kiểu mạng một con số {#sec:cyc-one-number}

Hãy xem tổng ấy cần những gì. Nó cần các dấu, và các khoảng cách tính theo $r_0$. Nó không cần đến bản thân độ dài $r_0$, và nó không biết nguyên tố nào ngồi ở đó. Vậy con số thuộc về *kiểu mạng*.

::: definition def:cyc-madelung-constant (Hằng số Madelung) {lean="none: một định nghĩa, không có gì để chứng minh"}
Các ion có điện tích $z_+$ và $z_-$ đứng như những điểm trong một tinh thể có khoảng cách ngắn nhất là $r_0$. Năng lượng của một mol đơn vị công thức, tính từ các ion ở xa nhau, là
$$ E = -M_\mathrm{A}\,\frac{C\,\lvert z_+ z_-\rvert}{r_0}, \qquad C = \frac{N_\mathrm{A}e^2}{4\pi\varepsilon_0} = \qty{138935}{kJ.pm/mol}. $$ {#eq:cyc-madelung}
Con số $M_\mathrm{A}$ là **hằng số Madelung** của kiểu mạng ấy.
:::

Erwin Madelung tìm ra con số đầu tiên thuộc loại này vào năm 1918 [@libretextsionic2026]. @fig:cyc-three-patterns có ba kiểu mạng cùng hằng số của chúng, còn bảng dưới đây có bốn. Hai kiểu sau mang tên của hai khoáng vật: sphalerit (zinc blende) và fluorit (fluorite).

| Kiểu mạng | Láng giềng | $M_\mathrm{A}$ cho mỗi đơn vị công thức |
| --- | --- | --: |
| muối mỏ (rock salt), NaCl | 6 và 6 | 1,7476 |
| caesium chloride, CsCl | 8 và 8 | 1,7627 |
| sphalerit, ZnS | 4 và 4 | 1,6381 |
| fluorit, CaF₂ | 8 và 4 | 2,5194 |

::: figure fig:cyc-three-patterns {fig=i1-02-three-patterns-three-numbers width=1 interactive=turn-three-patterns}
Ba cách xếp các ion. Trong kiểu muối mỏ, mỗi ion có sáu láng giềng, trong kiểu caesium chloride có tám. Trong kiểu fluorit, ion kim loại có tám và ion fluoride có bốn. Ion sodium mang dấu cộng, ion calcium tối một nửa, còn ion fluoride có một vòng tròn.
:::

Có hai điều trong bảng này đáng nhìn lại lần nữa. Thứ nhất, tám láng giềng hầu như không hơn gì sáu: 1,763 so với 1,748, chưa đến một phần trăm. Hai láng giềng thêm vào thì kéo, nhưng các ion cùng dấu cũng lại gần hơn. Thứ hai, $\ce{CaF2}$ có vẻ vượt xa. Nhưng một đơn vị công thức của nó có ba ion chứ không phải hai. Tính cho mỗi ion, bốn kiểu mạng có 0,87; 0,88; 0,82 và 0,84, và đó gần như là một con số. Hãy nhớ điều này cho Mục 2.5.

::: example ex:cyc-pull-of-mgo (Magnesium oxide so với sodium fluoride)
Magnesium oxide (magie oxit) và sodium fluoride (natri florua) cùng có kiểu mạng muối mỏ, và khoảng cách của chúng gần giống nhau: 231,7 pm trong $\ce{NaF}$ và 210,65 pm trong $\ce{MgO}$ [@swanson1953a]. Theo @eq:cyc-madelung, lực hút cho
$$ \ce{NaF}: \quad \qty{1.7476}{} \times \frac{\qty{138935}{}}{\qty{231.7}{}} = \qty{1048}{kJ/mol}, $$
$$ \ce{MgO}: \quad \qty{1.7476}{} \times \frac{\qty{138935}{} \times 4}{\qty{210.65}{}} = \qty{4611}{kJ/mol}. $$
Tỉ số là 4,4. Các điện tích cho 4, vì cả hai đều gấp đôi. Khoảng cách ngắn hơn cho 1,1 còn lại. Chẳng trách $\ce{MgO}$ được dùng để lót lò nung.
:::

## Cái bẫy của caesium {#sec:cyc-caesium-trap}

Khối lập phương trung hoà có vẻ là một công thức nấu ăn chắc chắn. Hãy thử nó với caesium chloride, và @fig:cyc-caesium-trap cho thấy bạn nhận được gì. Tổng có đứng yên, nhưng không ở một giá trị. Nó nhảy qua nhảy lại giữa hai giá trị, mãi mãi.

::: figure fig:cyc-caesium-trap {fig=i1-02-caesium-trap width=1}
Các khối lập phương trung hoà trong caesium chloride. $m$ đếm số nửa ô mạng từ giữa ra đến mặt ngoài. Mỗi khối có mặt ngoài chỉ gồm một loại ion, và tổng nhảy giữa hai giá trị. Trung bình của chúng thì đúng.
:::

Khối nào cũng trung hoà. Nhưng mọi mặt ngoài của nó chỉ gồm một loại ion, lần này là caesium, lần sau là chloride. Khối có caesium ở ngoài thì phần cộng nằm ở ngoài, phần trừ lùi vào trong một bước, trên cả sáu mặt. Lớp vỏ hai tầng ấy không tự xoá. Nó nâng năng lượng của mọi thứ bên trong lên cùng một lượng, dù khối lớn đến đâu. Khi chloride ở ngoài thì ngược lại. Vì vậy trung bình của hai giá trị mới là con số đúng, 1,763.

Bạn không cần nhớ chuyện này. Hãy nhớ câu hỏi đã tìm ra nó: *cái gì nằm trên biên của mảnh tôi đang tính?* Khi bạn cộng những thứ có bạn hàng ở xa, biên cũng là một phần của tổng.

::: figure fig:cyc-check-line-of-ions {fig=i1-02-check-line-of-ions width=1}
Dùng cho phần tự kiểm tra: một hàng ion, với dấu ngoặc ôm lấy đoạn được tính.
:::

::: check chk:a-sum-without-end
1. Trong hàng ion ở @fig:cyc-check-line-of-ions, hai ion ở hai đầu dấu ngoặc bị cắt đôi. Tổng cho ion ở giữa là bao nhiêu? Giá trị của một hàng dài vô tận là 1,386.
2. Potassium chloride (kali clorua) và magnesium oxide có cùng hằng số Madelung. Làm sao có thể như thế, khi một chất khó nóng chảy hơn chất kia nhiều đến vậy?
3. Vì sao tổng theo các quả cầu không tốt lên khi bạn cho quả cầu lớn hơn?
4. Một tinh thể đổi từ kiểu muối mỏ sang kiểu caesium chloride, và $r_0$ giữ nguyên. Lực hút tăng bao nhiêu phần trăm? Nếu cùng lúc đó $r_0$ dài thêm 3 phần trăm thì sao?
:::

Bây giờ chúng ta biến được một độ dài thành một năng lượng: 282,0 pm của muối ăn cho 861 kJ/mol. Chiếc thang nói 787. Và còn một chuyện khác đáng làm bạn lo. Theo công thức của chúng ta, $r_0$ càng nhỏ thì năng lượng càng sâu, không có đáy. Vậy vì sao tinh thể lại dừng ở 282 pm?
