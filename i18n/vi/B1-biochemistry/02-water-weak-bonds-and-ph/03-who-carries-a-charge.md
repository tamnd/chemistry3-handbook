---
title: Ai mang điện tích?
source: content/B1-biochemistry/02-water-weak-bonds-and-ph/03-who-carries-a-charge.md
source_hash: dfdede72
translator: agent:vi-2026-12
reviewed_by: ""
---

Người đầu bếp đặt một lát chanh bên đĩa cá. Một phân tử nhỏ, trimethylamine, $\ce{(CH3)3N}$, góp phần lớn vào mùi cá [@wikipediatrimethylamine2026]. Vắt nước chanh lên cá, và mùi nhẹ đi ngay. Acid không phá huỷ phân tử ấy. Nó trao cho phân tử một proton:

$$ \ce{(CH3)3N + H+ <=> (CH3)3NH+} $$

Dạng bên phải có điện tích. Nước giữ lấy nó, nên nó không bay vào không khí được, mà cái gì không đến mũi thì không có mùi. Một proton quyết định phân tử này ở lại trong nước hay ra đi.

Trong tế bào, chuyện này xảy ra khắp nơi. Một nhóm thêm hay bớt một proton thì có điện tích khác, nên nó giữ những bạn khác và trốn vào những chỗ khác. Muốn biết một phân tử lớn làm gì, bạn phải biết những nhóm nào của nó mang điện tích *ở pH nơi nó sống*. Có cách nào nhìn ra nhanh không?

## Một công thức cho mọi nhóm {#sec:wat-one-formula}

Hãy lấy một acid bất kì $\ce{HA}$. @eq:pro-ka nói rằng

$$ K_\mathrm{a} = \frac{[\ce{H+}]\,[\ce{A-}]}{[\ce{HA}]}, \qquad \text{nên} \qquad \frac{[\ce{A-}]}{[\ce{HA}]} = \frac{K_\mathrm{a}}{[\ce{H+}]} = 10^{\mathrm{pH} - \mathrm{p}K_\mathrm{a}}. $$

Tỉ số của hai dạng chỉ tuỳ thuộc vào *hiệu* giữa pH và $\mathrm{p}K_\mathrm{a}$. Dung dịch đặc hay loãng không quan trọng. Bây giờ ta muốn biết phần đã cho proton đi chiếm bao nhiêu trong tất cả. Nếu cứ một $\ce{HA}$ có $q$ $\ce{A-}$ thì phần ấy là $q/(1+q)$. Chia cả trên và dưới cho $q$:

$$ \text{phần không còn } \ce{H+} = \frac{1}{1 + 10^{\,\mathrm{p}K_\mathrm{a} - \mathrm{pH}}} $$ {#eq:wat-share}

Hãy thử ba giá trị. Ở $\mathrm{pH} = \mathrm{p}K_\mathrm{a}$, luỹ thừa bằng 1, và phần ấy là một nửa. Trên đó một đơn vị pH, nó là $1/1{,}1 = 0{,}91$. Dưới đó một đơn vị, nó là $1/11 = 0{,}09$. Ra ngoài hai mốc này thì coi như nhóm đã quyết định xong.

::: figure fig:wat-share {fig=b1-02-share-curve interactive=slide-the-pka width=0.95}
Phần đã cho proton đi của một nhóm, theo pH, với ba giá trị của $\mathrm{p}K_\mathrm{a}$. Ba đường cong có cùng một hình và đứng ở ba chỗ khác nhau. Tính từ @eq:wat-share. Trên màn hình, bạn có thể đẩy $\mathrm{p}K_\mathrm{a}$ từng bước và xem phần ấy ở pH 7,4 dời đi thế nào.
:::

@fig:wat-share còn cho biết một điều thứ hai. Đường cong lúc nào cũng là một. Acid mạnh hơn và acid yếu hơn chỉ khác nhau ở chỗ đứng của đường cong. Học một lần, và bạn biết nó cho mọi nhóm của mọi protein.

::: figure fig:wat-three-rules {fig=b1-02-three-rules-of-one width=1}
Ba quy tắc nên nhớ trong đầu. Ở đúng $\mathrm{p}K_\mathrm{a}$, một nửa số nhóm đã cho proton đi. Trên đó một đơn vị, cứ mười nhóm không còn proton thì một nhóm còn, và dưới đó một đơn vị thì ngược lại. Mỗi khung có 22 nhóm.
:::

## Có hay không có proton: dạng nào mang điện? {#sec:wat-which-one}

Đây là chỗ nhiều người vấp. @eq:wat-share đếm dạng *không còn* proton. Nó không nói rằng dạng ấy mang điện tích. Có hai họ:

- Một acid như acetic acid, $\ce{CH3COOH}$, thì trung hoà khi *còn* proton và có điện tích âm khi không còn. Ở trên $\mathrm{p}K_\mathrm{a}$ của mình, nó mang điện.
- Một base như ammonia, $\ce{NH3}$, thì có điện tích dương khi *có* proton, dưới dạng $\ce{NH4+}$, và trung hoà khi không có. Ở *dưới* $\mathrm{p}K_\mathrm{a}$, nó mang điện.

Vì vậy hãy luôn làm hai bước. Trước hết so pH với $\mathrm{p}K_\mathrm{a}$: proton còn ở đó hay đã đi? Rồi viết dạng ấy ra và nhìn vào điện tích của nó. Đừng bao giờ đoán điện tích từ chữ acid.

Bảng dưới đây có những nhóm mà bạn sẽ còn gặp lại nhiều lần. Chúng ở trong một chuỗi amino acid, và các giá trị được đo trong những chuỗi ngắn năm mảnh.

| Nhóm | Khi còn proton | Khi không còn | $\mathrm{p}K_\mathrm{a}$ | Ở pH 7,4, phần lớn |
| --- | --- | --- | --- | --- |
| đầu acid của chuỗi | $\ce{COOH}$ | $\ce{COO-}$ | 3,7 | âm |
| aspartic acid | $\ce{COOH}$ | $\ce{COO-}$ | 3,7 | âm |
| glutamic acid | $\ce{COOH}$ | $\ce{COO-}$ | 4,3 | âm |
| histidine | vòng có $\ce{NH+}$ | vòng có $\ce{N}$ | 6,5 | trung hoà |
| đầu amino của chuỗi | $\ce{NH3+}$ | $\ce{NH2}$ | 8,0 | dương |
| cysteine | $\ce{SH}$ | $\ce{S-}$ | 8,6 | trung hoà |
| tyrosine | $\ce{OH}$ | $\ce{O-}$ | 9,8 | trung hoà |
| lysine | $\ce{NH3+}$ | $\ce{NH2}$ | 10,4 | dương |

Table: Các nhóm trong một chuỗi ở 25 °C, trong nước có 0,1 mol/L potassium chloride [@thurlkill2006]. Chương 3 giải thích các tên gọi. Ở đây bạn chỉ cần các con số.

Hầu hết các con số này ở xa 7. Ở pH của tế bào, các acid đã trơ trụi và các amine còn đầy đủ, và khi pH xê dịch một chút thì chúng vẫn thế. Có một dòng trong bảng không giống vậy, và @sec:a-cell-holds-its-ph sẽ trở lại với dòng ấy.

::: example ex:wat-phosphate (Phosphate trong máu)
Phosphate có $\mathrm{p}K_\mathrm{a}$ bằng 7,2 cho bước từ $\ce{H2PO4-}$ sang $\ce{HPO4^2-}$. Ở pH 7,4, bao nhiêu phần là $\ce{HPO4^2-}$? Điện tích trung bình của phosphate là bao nhiêu?

*Lời giải.* Phần không còn proton là $1/(1 + 10^{7{,}2 - 7{,}4}) = 1/(1 + 0{,}631) = 0{,}61$. Vậy 61 phần trăm mang hai điện tích âm và 39 phần trăm mang một. Điện tích trung bình là $-(0{,}61 \times 2 + 0{,}39 \times 1) = -1{,}61$.

*Kiểm tra.* pH nằm trên $\mathrm{p}K_\mathrm{a}$, nên hơn một nửa phải đã mất proton. Nó chỉ ở trên có 0,2, nên phải kém xa mức mười trên một. Cả hai đều đúng. Trong ví dụ này, cả hai dạng đều mang điện, và chữ "mang điện" không phân biệt nổi chúng.
:::

::: example ex:wat-vinegar (Giấm trong một tế bào)
Acetic acid có $\mathrm{p}K_\mathrm{a}$ bằng 4,76. Bao nhiêu phần còn giữ proton ở pH 4,76, ở pH 3, và trong một tế bào ở pH 7,2?

*Lời giải.* Ở pH 4,76 là một nửa. Ở pH 3, phần *không còn* proton là $1/(1 + 10^{1{,}76}) = 0{,}017$, nên 98 phần trăm còn giữ proton. Ở pH 7,2, tỉ số giữa $\ce{A-}$ và $\ce{HA}$ là $10^{2{,}44} = 275$, nên cứ 276 phân tử thì một phân tử còn giữ, tức 0,4 phần trăm.

*Kiểm tra.* Từ pH 3 đến 7,2, tỉ số phải tăng $10^{4{,}2} = 15\,800$ lần. Ở pH 3 nó là $10^{-1{,}76} = 0{,}0174$, và $0{,}0174 \times 15\,800 = 275$.
:::

Ví dụ cuối này giải thích một công dụng lâu đời của giấm. Dạng còn proton không có điện tích, nên nó qua được lớp vỏ như dầu của tế bào. Dạng không còn proton thì bị nước giữ lại. Trong một thứ chua, phần lớn acid ở dạng trung hoà và lọt vào trong. Vào đến nơi, ở pH 7,2, nó mất proton ngay và bị mắc lại ở đó cùng điện tích của mình. Thế là tế bào phải đẩy đi ngày càng nhiều proton. Món ngâm giấm để được lâu là vì lí do này và vì chính pH thấp. Phép tính không cho biết món nào giữ được an toàn, và giữ được bao lâu. Với việc đó, người ta theo những công thức đã được kiểm nghiệm.

## Một con số biết dời chỗ {#sec:wat-moving-pka}

Có một điều phải dè chừng với bảng trên. $\mathrm{p}K_\mathrm{a}$ thuộc về một nhóm *trong môi trường của nó*. Trong nước, một điện tích mặc lớp áo của mình và ở đó dễ chịu. Ở sâu trong một chỗ như dầu thì không có lớp áo nào. Ở đó dạng trung hoà được ưu tiên, và $\mathrm{p}K_\mathrm{a}$ dời chỗ: lên với một acid, xuống với một base.

Nó dời được bao xa? Người ta đã đặt một glutamic acid vào cái lõi như dầu của một protein nhỏ, nơi vốn không phải chỗ của nó. $\mathrm{p}K_\mathrm{a}$ của nó lên 4,3 đơn vị [@dwyer2000]. Theo bậc mười lần, đó là $4{,}3 \times 5{,}7 = 25$ kJ/mol, cái giá cho một điện tích ở chỗ không tốt. Với $\mathrm{p}K_\mathrm{a}$ gần 8,6, một nhóm như thế trung hoà ở pH 7,4, dù bảng ghi "âm". Một láng giềng mang điện cũng có tác dụng tương tự. Có một điện tích dương ở gần thì một acid dễ thành âm hơn.

Vậy bảng này là lời đoán đầu tiên tốt cho một nhóm ở mặt ngoài protein. Với một nhóm ở trong thì nó đoán kém. Thiên nhiên tận dụng chỗ khác nhau ấy: ở Chương 7 bạn sẽ thấy những nhóm làm được việc chính *vì* $\mathrm{p}K_\mathrm{a}$ của chúng lệch khỏi bảng.

::: check chk:who-carries-a-charge
1. @fig:wat-form cho thấy ba nhóm. Hãy vẽ lại từng nhóm như nó có ở pH 7,4, kèm điện tích.
2. Một nhóm có $\mathrm{p}K_\mathrm{a} = 9{,}4$. Ở pH 7,4, bao nhiêu phần đã cho proton đi?
3. Trimethylamine có $\mathrm{p}K_\mathrm{a} = 9{,}8$ cho dạng còn proton. Ở pH 7, phần lớn có mang điện không? Vì sao cá vẫn có mùi?
4. Một lysine nằm sâu trong cái lõi như dầu của một protein. $\mathrm{p}K_\mathrm{a}$ của nó đi lên hay đi xuống?
:::

::: figure fig:wat-form {fig=b1-02-check-form-at-ph width=0.9}
Ba nhóm cùng $\mathrm{p}K_\mathrm{a}$ của chúng. Cả ba được vẽ lúc còn proton.
:::
