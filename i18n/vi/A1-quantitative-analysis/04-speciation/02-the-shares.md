---
title: Các tỉ phần
source: content/A1-quantitative-analysis/04-speciation/02-the-shares.md
source_hash: 55e61f41
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn nhúng một dải giấy chỉ thị vào một cốc nước chanh để hở có pha ít baking soda, và thang màu bên cạnh nói pH 5. Từ lúc này cái cốc ấy là một mẫu, không phải thức uống. Trong cốc có bao nhiêu citric acid? Dải giấy không nói cho bạn được. Nhưng hãy hỏi một câu khác, và nó biết gần như mọi thứ. Trong 100 phân tử citric acid ở cốc này, bao nhiêu còn đủ ba proton, bao nhiêu còn hai, bao nhiêu còn một, và bao nhiêu không còn proton nào?

Muốn trả lời, bạn không cần nồng độ. Bạn cần pH, ba hằng số lấy từ một cái bảng, và sự thật rằng 100 là 100.

## Một cái thang có bốn số hạng {#sec:spc-ladder}

Lấy hai dạng đầu tiên. Cân bằng giữa chúng có một hằng số, như trong @def:pro-ka:
$$ K_1 = \frac{h\,[\mathrm{H_2Cit^-}]}{[\mathrm{H_3Cit}]}, \qquad\text{nên}\qquad \frac{[\mathrm{H_2Cit^-}]}{[\mathrm{H_3Cit}]} = \frac{K_1}{h}. $$ {#eq:spc-first-step}
Ở đây $h$ là nồng độ của $\ce{H3O+}$ chia cho 1 mol/L, như trong Tập P2. Hãy đọc to nửa bên phải: số hạt láng giềng đã mất thêm một proton lớn gấp $K_1/h$ lần. Hằng số thứ hai nối dạng thứ hai với dạng thứ ba theo cùng cách ấy, và hằng số thứ ba nối dạng thứ ba với dạng cuối. Vậy bốn dạng đứng trên một cái thang. Bạn leo một bậc khi bạn nhân với $K/h$ (@fig:spc-ladder).

::: figure fig:spc-ladder {fig=a1-04-ladder-of-terms width=1}
Từ một dạng sang dạng kế tiếp, bạn nhân với hằng số nằm giữa chúng chia cho $h$. Các con số là cho pH 5. Hãy bắt đầu với một phân tử của dạng thứ nhất, và cái thang cho ra phần còn lại.
:::

Bạn không biết có bao nhiêu phân tử của dạng thứ nhất, và điều đó không sao cả. Cứ nói là có một, rồi đếm các dạng khác so với nó. Cuối cùng bạn chia cho tổng. Đó là việc mà người nấu ăn làm khi viết "một phần giấm, ba phần dầu".

::: derivation der:spc-shares (Tỉ phần của mỗi dạng)
Đặt dạng thứ nhất bằng 1. Các bậc của cái thang cho bốn số hạng
$$ 1, \qquad \frac{K_1}{h}, \qquad \frac{K_1K_2}{h^2}, \qquad \frac{K_1K_2K_3}{h^3}. $$ {#eq:spc-terms}
Gọi tổng của chúng là $D$. Không phân tử nào của acid ở chỗ khác, nên $D$ đại diện cho tất cả. Tỉ phần của một dạng là số hạng của chính nó chia cho $D$:
$$ \alpha_0 = \frac{1}{D}, \quad \alpha_1 = \frac{K_1/h}{D}, \quad \alpha_2 = \frac{K_1K_2/h^2}{D}, \quad \alpha_3 = \frac{K_1K_2K_3/h^3}{D}. $$ {#eq:spc-shares}
Con số nhỏ ở $\alpha$ đếm số proton đã đi. Một acid có một proton thì có hai số hạng, acid có hai proton thì có ba, và một acid có sáu proton, mà bạn gặp trong Chương 7, thì có bảy.
:::

::: lean der:spc-shares
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra điều này cho một acid có số proton bất kì và ở mọi pH. Các tỉ phần cộng lại bằng 1, và mỗi dạng nhiều gấp $K/h$ lần dạng láng giềng có thêm một proton. Việc không phân tử nào của acid ở chỗ khác được đưa vào nguyên như thế.
:::

::: law law:spc-shares-add-to-one (Các tỉ phần cộng lại bằng một) {evidence=xp:eqp-sealed-vessel lean="none: một quy tắc ghi sổ; nội dung của nó là không phân tử acid nào bị mất"}
Nếu $c_\mathrm{T}$ là toàn bộ acid trong một lít, dù ở dạng nào, thì dạng đã mất $i$ proton có nồng độ $\alpha_i\,c_\mathrm{T}$, và
$$ \alpha_0 + \alpha_1 + \alpha_2 + \dots = 1. $$ {#eq:spc-sum-one}
Các tỉ phần phụ thuộc vào pH và vào các hằng số. Chúng không phụ thuộc vào $c_\mathrm{T}$.
:::

Câu cuối dễ bị đọc lướt qua, mà nó lại là câu có ích nhất. Một giọt nước chanh và một bồn tắm đầy xi-rô có cùng bốn tỉ phần nếu chúng có cùng pH. Ai biết pH thì có các tỉ phần, và ai cần các nồng độ thì nhân với $c_\mathrm{T}$.

::: example ex:spc-shares-at-ph-5 (Bốn tỉ phần ở pH 5)
Các hằng số của citric acid ở 25 °C là $\mathrm{p}K_1 = 3{,}128$, $\mathrm{p}K_2 = 4{,}761$ và $\mathrm{p}K_3 = 6{,}396$ [@harveyacpka2026]. pH là 5, nên $h = 10^{-5}$.

*Các bậc.* $K_1/h = 10^{5 - 3{,}128} = 74{,}5$. Cũng như thế, $K_2/h = 10^{0{,}239} = 1{,}73$ và $K_3/h = 10^{-1{,}396} = 0{,}0402$.

*Các số hạng.* $1$, rồi $74{,}5$, rồi $74{,}5 \times 1{,}73 = 129$, rồi $129 \times 0{,}0402 = 5{,}19$. Tổng là $D = 209{,}8$.

*Các tỉ phần.* $1/209{,}8 = 0{,}005$, $74{,}5/209{,}8 = 0{,}355$, $129{,}1/209{,}8 = 0{,}616$ và $5{,}19/209{,}8 = 0{,}025$.

Trong một trăm phân tử, 62 còn một proton để cho, 35 hay 36 còn hai, hai hay ba không còn proton nào, và bạn cần hai trăm phân tử mới tìm được một phân tử còn nguyên. Bốn tỉ phần cộng lại được 1,001, vì mỗi số đã được làm tròn.
:::

Nếu ở đầu chương bạn chọn dạng còn một proton thì bạn đã đúng. Nếu bạn chọn phân tử còn nguyên thì bạn cũng không lẻ loi: chính cái nhãn ghi "citric acid", mà ở pH 5 cứ 210 phân tử mới có một phân tử còn xứng với công thức trên nhãn.

Hãy nhìn các số mũ thêm một lần nữa. Bạn không hề cần đến $10^{-3{,}128}$. Bậc thang là mười luỹ thừa một hiệu, $\mathrm{pH} - \mathrm{p}K$. Ở pH = p$K$ thì nó bằng 1, và hai láng giềng nhiều bằng nhau. Cao hơn một đơn vị thì nó là 10, thấp hơn một đơn vị thì là 0,1.

## Bốn đường cong với một cây bút chì {#sec:spc-four-curves}

Hãy làm phép tính ấy cho tám giá trị pH, và bạn có một cái bảng để vẽ (@fig:spc-shares-table). Việc ấy mất mười lăm phút. Bạn hãy tự làm hai hàng, chẳng hạn pH 3 và pH 6. Sau đó các đường cong của @fig:spc-citric-shares sẽ dễ hiểu hơn.

::: figure fig:spc-shares-table {fig=a1-04-shares-in-a-table width=1}
Bốn tỉ phần của citric acid tính theo phần trăm, mỗi pH một hàng. Ô càng đậm thì tỉ phần càng lớn. Hàng pH 5 là ví dụ ở trên.
:::

::: figure fig:spc-citric-shares {fig=a1-04-citric-shares width=1}
Tỉ phần của bốn dạng citric acid theo pH. Hai láng giềng cắt nhau ở chỗ pH bằng hằng số nằm giữa chúng, tại 3,13; 4,76 và 6,40. Các chấm là các hàng của @fig:spc-shares-table.
:::

@fig:spc-citric-shares nói gì? Hãy theo từng đường cong một. Phân tử còn nguyên chỉ giảm. Ion cuối cùng chỉ tăng. Hai dạng ở giữa tăng rồi lại giảm, vì chúng được tạo ra từ một phía và bị dùng đi ở phía kia.

Bây giờ hãy nhìn đỉnh của hai quả đồi. Không đỉnh nào tới 100. Dạng $\mathrm{H_2Cit^-}$ nhiều nhất ở gần pH 3,9, đúng giữa hai hằng số ở hai bên nó, và ngay ở đó nó cũng chỉ chiếm 77 phần trăm số acid. Không có pH nào mà cốc chỉ chứa ion này, không có dạng khác. Một nhà hoá học viết "dung dịch dihydrogen citrate" là đang nói về thứ lấy từ chai ra, chứ không nói về đám đông trong cốc.

Trong @fig:spc-slider, đám đông xoay chuyển dưới tay bạn.

::: figure fig:spc-slider {fig=a1-04-ph-slider-crowd interactive=ph-slider-crowd width=1}
Một trăm phân tử citric acid ở pH mà bạn chọn. Trên giấy bạn thấy pH 3, 5 và 7. Trong bản web bạn kéo pH và chọn acid.
:::

::: check chk:spc-rungs
1. Ở pH nào thì $\mathrm{HCit^{2-}}$ và $\mathrm{Cit^{3-}}$ nhiều bằng nhau? Cao hơn pH ấy một đơn vị thì dạng cuối nhiều gấp mấy lần?
2. Hai cốc cùng có pH 4. Một cốc có 0,5 g citric acid trong một lít, cốc kia có 50 g. Ở cốc nào tỉ phần của $\mathrm{H_2Cit^-}$ lớn hơn?
3. Có người tính các tỉ phần của một acid ở pH 6 và được 0,12; 0,55 và 0,43. Không biết đó là acid gì, bạn nói được điều gì?
:::

## Hằng số xa nhau, hằng số gần nhau {#sec:spc-far-near}

Phosphoric acid cũng có ba proton. Nhưng các hằng số của nó là 2,15; 7,20 và 12,35, cái này cách cái kia chừng năm đơn vị [@harveyacpka2026]. Ở citric acid chúng cách nhau 1,6 đơn vị. @fig:spc-far-near vẽ cả hai trên cùng một thang.

::: figure fig:spc-far-near {fig=a1-04-far-and-near-constants width=1}
Ở trên, phosphoric acid: ba bậc với những đồng bằng rộng ở giữa. Ở dưới, citric acid: bậc sau bắt đầu trước khi bậc trước kết thúc. Các dấu ngoặc chỉ chỗ một dạng chiếm hơn 90 phần trăm số acid.
:::

Trên các đồng bằng của phosphoric acid, một dạng gần như có cả cái cốc cho riêng mình. Ở pH 4,7, ion $\ce{H2PO4-}$ chiếm 99,4 phần trăm toàn bộ phosphate. Vì vậy ở đó "dung dịch dihydrogen phosphate" là một cái tên thật thà. Bạn cũng có thể coi một acid như thế là ba acid mỗi acid một proton, và làm từng acid một. Với citric acid thì làm vậy là sai ở gần như mọi pH mà căn bếp biết đến. Tập F1 đã cho thấy điều đó có nghĩa gì với một phép chuẩn độ: ba nhóm acid và một bước nhảy (@sec:num-three-protons).

Vì sao phân tử này giữ các proton của mình ở những mức cách xa nhau như thế, còn phân tử kia thì không? Trong phosphoric acid, mọi nhóm OH acid đều gắn vào một nguyên tử phosphorus. Khi một proton rời đi, điện tích ở lại ngay gần đó, và nó giữ chặt proton kế tiếp. Trong citric acid, ba nhóm gắn vào ba nguyên tử carbon khác nhau, và một điện tích ở nhóm này ít tác động đến các nhóm kia hơn.

::: example ex:spc-cola (Phosphate nào ở trong nước cola?)
Nước cola có vị chua chủ yếu nhờ phosphoric acid. Hãy lấy một thứ cola có pH 2,5. Chỉ hằng số thứ nhất ở gần, nên hai dạng là đủ. Bậc thang là $10^{2{,}5 - 2{,}148} = 2{,}25$. Các tỉ phần là $1/3{,}25 = 31$ phần trăm $\ce{H3PO4}$ và $2{,}25/3{,}25 = 69$ phần trăm $\ce{H2PO4-}$. Bậc kế tiếp là $10^{2{,}5 - 7{,}199} = 0{,}00002$, nên thực tế không có $\ce{HPO4^2-}$.

Danh sách trên chai ghi "phosphoric acid". Cứ ba hạt thì hai hạt là một ion có một điện tích.
:::

## Điện tích trung bình {#sec:spc-mean-charge}

Bốn tỉ phần là bốn con số. Trong mục sau, một con số là đủ, và bạn đã biết nó từ Tập F1.

::: definition def:spc-mean-charge (Điện tích trung bình) {lean="none: một định nghĩa, không có gì phải chứng minh"}
**Điện tích trung bình** $\bar{z}$ của một acid là số proton trung bình mà một phân tử của nó đã cho đi:
$$ \bar{z} = 0\cdot\alpha_0 + 1\cdot\alpha_1 + 2\cdot\alpha_2 + 3\cdot\alpha_3 + \dots $$ {#eq:spc-mean-charge}
Nếu dạng còn đủ proton không mang điện, thì $-\bar{z}$ là điện tích trung bình của một hạt, tính theo đơn vị là điện tích của một proton.
:::

Ở pH 5, bốn tỉ phần cho $\bar{z} = 0{,}355 + 2 \times 0{,}6155 + 3 \times 0{,}0247 = 1{,}66$. Không phân tử nào có 1,66 điện tích. Con số này là một trung bình, giống như 1,7 đứa con trong một gia đình. Nhưng một lít có $c_\mathrm{T} = 0{,}050$ mol citric acid thì mang $1{,}66 \times 0{,}050 = 0{,}083$ mol điện tích âm trên acid, và đó là một lượng điện tích có thật.

Có những acid mang điện ngay từ đầu. Ion ammonium $\ce{NH4+}$ có điện tích +1 khi nó còn đủ proton. Khi đó điện tích trung bình của hạt là $1 - \bar{z}$. Vậy trước hết hãy viết ra điện tích của dạng đủ proton, rồi trừ đi $\bar{z}$. Trên suốt khoảng pH, điện tích trung bình vẽ nên một đường cong mà bạn đọc được như đọc một cầu thang (@fig:spc-stairs).

::: figure fig:spc-stairs {fig=a1-04-mean-charge-stairs width=1}
Điện tích trung bình theo pH. Phosphoric acid leo cầu thang, và bạn đứng được trên từng bậc. Citric acid leo một con dốc. Cả hai kết thúc ở 3.
:::

@fig:spc-stairs cho thấy cùng sự khác nhau như trước, bây giờ chỉ với một đường cho mỗi acid. Một đoạn bằng phẳng có nghĩa là acid giữ các proton của mình trong khi pH thay đổi. Một đoạn dốc có nghĩa là nó cho proton đi ngay khi có ai hỏi đến. Trong Chương 5 bạn sẽ gặp lại các đường cong này, khi chúng nằm nghiêng sang một bên.

::: example ex:spc-blood (Cùng một thìa bột ấy, trong máu)
Máu có pH 7,4. Với citric acid, các bậc thang là $10^{4{,}272} = 18\,700$, $10^{2{,}639} = 436$ và $10^{1{,}004} = 10{,}1$. Hai dạng đầu đã hết, và hai dạng cuối có tỉ lệ 1 trên 10,1. Vậy 9 phần trăm còn một proton, và 91 phần trăm không còn proton nào. Điện tích trung bình là $2 \times 0{,}09 + 3 \times 0{,}91 = 2{,}91$.

Chữ trên nhãn gọi tên một phân tử không mang điện. Trong máu, cứ 90 triệu phân tử mới có một phân tử như thế.
:::

Hãy kiểm tra câu cuối, vì trông nó như một lỗi viết nhầm. Ba bậc thang nhân với nhau được $18\,700 \times 436 \times 10{,}1 = 8{,}2 \times 10^{7}$, nên ứng với mỗi phân tử còn nguyên có 82 triệu hạt của dạng cuối và 8 triệu hạt của dạng ngay trước nó. Câu ấy đúng.

Những con số này có một dòng chữ nhỏ đi kèm. Các hằng số là cho nước gần như không có ion nào khác. Nước cốt chanh, cola và máu thì đầy ion, và một đám đông ion kéo các proton ra sớm hơn một chút. Vì vậy Tập F1 dùng 2,96; 4,38 và 5,68 cho nước có ít muối. Tập này bắt đầu từ các giá trị cho dung dịch loãng, và Chương 6 tính độ chệch. Trong máu thật, dạng cuối còn chiếm nhiều hơn 91 phần trăm.

::: check chk:spc-read-shares
@fig:spc-check-shares là một biểu đồ không ghi tên.

1. Acid này cho được mấy proton? Bạn thấy điều đó ở đâu?
2. Hãy đọc các hằng số của nó.
3. Ở pH nào điện tích trung bình của nó là 1,0, và ở pH nào là 1,5?
4. Đó là acid nào: tartaric acid (3,04 và 4,37), phthalic acid (2,95 và 5,41) hay carbon dioxide trong nước (6,35 và 10,33)?
:::

::: figure fig:spc-check-shares {fig=a1-04-check-read-shares width=1}
Cho phần tự kiểm tra. Tỉ phần các dạng của một acid.
:::

Bây giờ bạn có cả bốn tỉ phần, chỉ cần ai đó nói cho bạn biết pH. Nhưng ai nói cho bạn biết pH? Cho đến lúc này là một dải giấy. Trong mục sau, chính acid sẽ làm việc ấy.
