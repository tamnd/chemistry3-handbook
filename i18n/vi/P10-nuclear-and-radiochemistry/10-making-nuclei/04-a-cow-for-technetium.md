---
title: Một con bò cho technetium
source: content/P10-nuclear-and-radiochemistry/10-making-nuclei/04-a-cow-for-technetium.md
source_hash: 4ca19350
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong bệnh viện, người ta nói rằng họ vắt sữa chiếc hộp, và họ gọi nó là con bò. Cái tên ấy hay hơn người ta tưởng. Con bò không phải là kho chứa sữa. Nó *làm ra* sữa, và đến chiều lại có sữa mới.

## Một ở lại, một ra đi {#sec:mkn-one-stays}

Trong chiếc hộp xám có một cột nhồi các hạt nhỏ bằng alumina, một oxide của nhôm. Trên các hạt có molybdenum-99. Nó có chu kì bán rã 65,9 giờ, và nó tự biến thành technetium [@iaealivechart2026]:
$$ {}^{99}_{42}\mathrm{Mo} \to {}^{99\mathrm{m}}_{43}\mathrm{Tc} + \mathrm{e^-} + \bar\nu . $$ {#eq:mkn-molybdenum}
Số khối giữ nguyên, và có thêm một proton. Trong 100 phân rã, khoảng 88 phân rã dẫn đến trạng thái này của technetium, trạng thái mà chữ m nhỏ đánh dấu [@lnhb]. Số còn lại đi vòng qua nó.

Bây giờ hãy nghĩ như một nhà hoá học. Ở đó, molybdenum không phải là kim loại. Nó là ion molybdate, $\mathrm{MoO_4^{2-}}$: một kim loại, bốn oxygen (oxi), hai điện tích. 76 electron của ion được 74 proton giữ lại. Rồi một neutron trong hạt nhân thành proton, và hạt beta bay đi, rời xa hẳn ion. Bốn oxygen vẫn ở đó, 76 electron cũng vẫn ở đó. Nhưng bây giờ có 75 proton. Ion mang điện tích $1-$:
$$ \mathrm{MoO_4^{2-}} \to \mathrm{TcO_4^{-}} + \mathrm{e^-} + \bar\nu . $$ {#eq:mkn-pertechnetate}
Nó tên là pertechnetate, và nó là họ hàng của permanganate màu tím.

Bề mặt các hạt có những chỗ mang điện dương. Những chỗ ấy giữ một ion hai điện tích chặt hơn nhiều so với một ion một điện tích. Vậy mẹ ở lại, còn con thì không bám chắc vào alumina [@eanm2019]. Chất lỏng chảy qua mang con đi theo (@fig:mkn-charge). Một phân rã trong hạt nhân đã đổi một điện tích, và một điện tích quyết định ai ra đi.

::: figure fig:mkn-charge {fig=p10-10-charge-holds-and-lets-go width=1 interactive=charge-holds-and-lets-go}
Hai ion trên một bề mặt. Ion có hai điện tích bị giữ lại. Sau khi phân rã, nó chỉ còn một điện tích, và nó đi theo dòng chảy. Trên trang web, bạn có thể xem từng bước một. Hình sơ lược.
:::

::: definition def:mkn-generator (Máy phát nuclit phóng xạ) {lean="none: một định nghĩa"}
Một **máy phát nuclit phóng xạ** chứa một nuclit mẹ có chu kì bán rã dài. Con của nó có chu kì ngắn, và hoá học lấy được con ra hết lần này đến lần khác.
:::

Muốn vậy, cần có hai điều. Con phải là *một nguyên tố khác*, nếu không thì chẳng hoá học nào tách được hai bên. Và mẹ phải sống lâu hơn con, để có thời gian cho quãng đường đến bệnh viện. @fig:mkn-generator cho thấy ý tưởng trong một hình, còn @fig:mkn-three-views cho thấy cùng một điều ba lần: cái mà bạn nhìn thấy, việc mà các ion làm, và điều mà các con số làm.

::: figure fig:mkn-generator {fig=p10-10-generator-cut-open width=1}
Nguyên lí của một máy phát. Mẹ bị giữ trên cột, chất lỏng mang con ra ngoài. Chì dày bao quanh, vì cả hai đều phát ra tia gamma. Hình phác một ý tưởng, không theo tỉ lệ. Những người được đào tạo dùng chiếc hộp như thế trong bệnh viện.
:::

::: figure fig:mkn-three-views {fig=p10-10-three-views-a-generator width=1}
Một chiếc hộp, ba cách nhìn. Bên trái là cột. Ở giữa là hai ion trên bề mặt của một hạt. Bên phải là độ phóng xạ của mẹ và con sau một lần rửa.
:::

::: remark rem:mkn-found (Một chiếc hộp mà bạn không đi tìm)
Đôi khi một nguồn phóng xạ bị thất lạc và nằm giữa đống sắt vụn. Ai thấy một gói hàng hay một chiếc hộp kim loại có dấu hiệu phóng xạ thì không chạm vào, đi ra xa và gọi cảnh sát hoặc cơ quan có thẩm quyền. Đó là lời khuyên của Cơ quan Năng lượng Nguyên tử Quốc tế [@iaeasealedsources2013].
:::

## Trong hộp có bao nhiêu? {#sec:mkn-in-the-box}

Lúc tám giờ, một lần rửa lấy ra toàn bộ technetium. Sau đó $t$ giờ thì trong hộp có gì?

Chương 3 đã làm xong việc này (@der:clk-daughter). Một nuclit con bắt đầu từ không thì đi theo @eq:clk-daughter. Chúng ta chỉ thêm rằng có một phần $f$ của các phân rã dẫn đến nó:
$$ \mathcal{A}_2(t) = f\,\mathcal{A}_1(0)\,\frac{\lambda_2}{\lambda_2 - \lambda_1}\left(\mathrm{e}^{-\lambda_1 t} - \mathrm{e}^{-\lambda_2 t}\right) . $$ {#eq:mkn-daughter}
Ở đây 1 là molybdenum và 2 là technetium-99m. Với các chu kì bán rã 65,924 h và 6,0072 h, ta có $\lambda_1$ = 0,010514 và $\lambda_2$ = 0,115386 mỗi giờ, và $f$ = 0,876.

Hàm mũ thứ nhất là người mẹ đang yếu dần. Hàm thứ hai là lúc khởi đầu, chẳng bao lâu sau đã bị quên. Con số đứng trước là $0{,}876 \times 1{,}1003 = 0{,}9638$. Vậy một hai ngày sau một lần rửa, con có 96 phần trăm độ phóng xạ của mẹ, và nó giảm theo chu kì bán rã 66 giờ của *mẹ* chứ không theo chu kì sáu giờ của chính nó.

Khi nào có nhiều nhất? Khi đến bao nhiêu thì đi bấy nhiêu.

::: derivation der:mkn-top (Giờ có nhiều nhất) {lean="none: cực đại của hai hàm mũ, đã tìm trong Tập F1"}
**Ta muốn gì.** Thời điểm mà $\mathcal{A}_2$ lớn nhất.

**Bước 1. Độ dốc bằng không.** Theo @eq:mkn-daughter, độ dốc bằng không khi
$$ \lambda_2\,\mathrm{e}^{-\lambda_2 t} = \lambda_1\,\mathrm{e}^{-\lambda_1 t} . $$

**Bước 2. Đưa các hàm mũ về một bên.** Chia cho $\lambda_1$ và cho $\mathrm{e}^{-\lambda_2 t}$:
$$ \frac{\lambda_2}{\lambda_1} = \mathrm{e}^{(\lambda_2 - \lambda_1)t} . $$

**Bước 3. Lấy lôgarit.**
$$ t_\mathrm{max} = \frac{\ln(\lambda_2/\lambda_1)}{\lambda_2 - \lambda_1} . $$ {#eq:mkn-top}

**Ta đã coi điều gì là đương nhiên.** Lần rửa không để sót lại chút technetium nào.

**Kiểm tra.** Phần $f$ và lượng molybdenum đã triệt tiêu. Vậy giờ ấy như nhau cho một chiếc hộp đầy và một chiếc hộp cũ.
:::

::: example ex:mkn-twenty-three-hours (Đỉnh đến vừa kịp bữa sáng)
*Câu hỏi.* Khi nào đến đỉnh, và sau 6, 12, 24 và 48 giờ thì có bao nhiêu?

*Hãy đoán trước.* Bạn đã viết một lời đoán ở đầu chương. Hãy lấy nó ra.

*Cách làm.* Tỉ số của hai hằng số là $0{,}115386/0{,}010514$ = 10,974, lôgarit của nó là 2,3956. Hiệu là 0,104872 mỗi giờ. Vậy
$$ t_\mathrm{max} = \frac{\qty{2.3956}{}}{\qty{0.104872}{}\ \mathrm{h^{-1}}} = \qty{22.8}{}\ \mathrm{h} . $$
Với @eq:mkn-daughter, độ phóng xạ, tính theo phần của độ phóng xạ của molybdenum lúc tám giờ, là

| Số giờ sau lần rửa | 3 | 6 | 12 | 22,8 | 24 | 48 | 72 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Molybdenum-99 | 0,97 | 0,94 | 0,88 | 0,79 | 0,78 | 0,60 | 0,47 |
| Technetium-99m | 0,25 | 0,42 | 0,61 | 0,69 | 0,69 | 0,58 | 0,45 |

*Nhìn lại.* Đỉnh rất bằng. Từ giờ thứ 20 đến giờ thứ 26 hầu như không gì thay đổi, và một ngày có 24 giờ. Không ai sắp đặt điều này. Đó là món quà của hai chu kì bán rã.
:::

::: figure fig:mkn-top {fig=p10-10-top-after-a-day width=1}
Mẹ và con sau một lần rửa. Đỉnh ở 22,8 h, và ở đó con có 87,6 phần trăm độ phóng xạ mà mẹ có vào cùng lúc. Một mô hình với @eq:mkn-daughter.
:::

Một bản hướng dẫn đã công bố cho nhân viên bệnh viện cũng nói thế: con cao nhất ở 23 giờ sau một lần rửa, và mỗi ngày rửa một lần vào một giờ cố định thì hợp với chiếc hộp nhất [@eanm2019]. Nhãn của một máy phát ghi 95 phần trăm của mức cực đại sau 23 giờ. Tập F1 đã xem vì sao con số này khác mô hình một chút (@rem:req-label).

## Vì sao thứ ba không rỗng {#sec:mkn-why-tuesday}

Bây giờ trả lời được câu hỏi mở đầu. Thứ hai, lần rửa đã lấy technetium. Nó không lấy molybdenum. Trong 24 giờ tiếp theo, 22 phần trăm molybdenum phân rã, và phần lớn các hạt nhân ấy thành technetium-99m. Nhiều hạt trong số đó cũng đã phân rã. Cái còn lại vào thứ ba là 0,69 của mức mà molybdenum có lúc tám giờ thứ hai.

Ngày nào cũng như ngày trước, chỉ khác một điều. Mẹ chỉ còn 77,7 phần trăm của những gì mình đã có. Vậy mỗi buổi sáng cho 77,7 phần trăm của buổi sáng hôm trước (@fig:mkn-cow).

::: figure fig:mkn-cow {fig=p10-10-cow-of-each-morning width=1 interactive=cow-of-each-morning}
Một tuần, mỗi sáng rửa một lần lúc tám giờ, từ thứ hai đến thứ bảy. Con rơi về không ở mỗi lần rửa rồi leo trở lại. Các đỉnh của nó đi xuống theo mẹ. Trên trang web, bạn có thể thay đổi thời gian giữa hai lần rửa. Một mô hình.
:::

::: example ex:mkn-friday (Một tuần đáng giá bao nhiêu?)
*Câu hỏi.* Molybdenum có độ phóng xạ 1 vào thứ hai lúc tám giờ. Lần rửa của thứ ba và của thứ sáu cho bao nhiêu, và sau một tuần mẹ còn lại bao nhiêu?

*Hãy đoán trước.* Đến thứ sáu thì hộp đã chết chưa?

*Cách làm.* Thứ ba cho 0,688. Thứ sáu đến sau đó ba ngày, và mỗi ngày đem lại hệ số 0,777:
$$ \qty{0.688}{} \times \qty{0.777}{}^3 = \qty{0.323}{} . $$
Sau 168 giờ, mẹ còn $\mathrm{e}^{-0{,}010514 \times 168}$ = 0,171, tức 17 phần trăm.

*Nhìn lại.* Đến thứ sáu, hộp vẫn cho gần một nửa lượng của thứ ba. Sau một tuần, nó yếu chứ không rỗng. Nó sẽ không bao giờ rỗng vào một ngày nhất định nào. Nó chỉ trở nên quá yếu cho công việc của mình.
:::

Thế còn cuối tuần? Nếu từ thứ sáu đến thứ hai không ai rửa, technetium không chất đống lên. Thứ hai có 0,165. Nếu thứ bảy và chủ nhật đều rửa thì sẽ là 0,151. Ba ngày chờ hầu như không đem lại nhiều hơn một ngày.

::: misconception mis:mkn-a-store (Máy phát là một kho technetium)
*Vì sao người ta nghĩ vậy.* Nó là một chiếc hộp, nó được giao đến, và người ta lấy thứ gì đó ra khỏi nó. Một cái chai cũng hoạt động như thế.

*Sai ở đâu* (@sec:mkn-why-tuesday). Một cái kho mất đi những gì bạn lấy, và giữ những gì bạn để lại. Máy phát không làm cả hai điều ấy. Cái bạn lấy thì trong vòng một ngày đã trở lại. Cái bạn để lại thì phân rã (@fig:mkn-error-store).

*Một phép thử.* Hãy hỏi điều gì xảy ra nếu không ai đến. Một cái kho sau một tuần vẫn đầy. Máy phát thì còn 17 phần trăm lượng mẹ, dù có rửa hay không.
:::

::: figure fig:mkn-error-store {fig=p10-10-error-box-as-a-store width=1}
Hình sai bị gạch bỏ: một đống vơi đi sau mỗi lần rửa. Hình đúng là một mạch nước tự yếu dần.
:::

::: check chk:mkn-when-to-milk
Một bệnh viện có việc buổi sáng và có việc buổi tối. @fig:mkn-check-milk cho thấy hai kế hoạch cho một ngày: rửa một lần sau 24 giờ, hoặc rửa một lần sau 12 giờ và một lần nữa sau 24 giờ.

1. Kế hoạch nào đem lại tổng cộng nhiều technetium-99m hơn?
2. Kế hoạch nào có nhiều hơn vào lúc tám giờ sáng?
3. Kế hoạch thứ hai có làm molybdenum hao nhanh hơn không?
:::

::: figure fig:mkn-check-milk {fig=p10-10-check-when-to-milk width=1}
Dùng cho @chk:mkn-when-to-milk. Các chấm đặc đánh dấu những lần rửa. Một mô hình với @eq:mkn-daughter.
:::

## Kích thích suốt sáu giờ {#sec:mkn-excited}

Chữ m nhỏ nghĩa là gì? Hãy nhìn @fig:mkn-excited. Khi molybdenum-99 phân rã, hạt nhân mới chưa yên nghỉ. Giống như lớp electron, hạt nhân có các bậc năng lượng, và nó đi xuống bằng cách phát ra tia gamma. Phần lớn hạt nhân làm việc đó trong khoảng một phần tỉ của một miligiây [@wikipedianuclearisomer2026]. Technetium-99 có một bậc, cao hơn trạng thái cơ bản 143 keV, và nó đứng lại ở đó hàng giờ.

::: definition def:mkn-isomer (Đồng phân hạt nhân) {lean="none: một định nghĩa"}
Một **đồng phân hạt nhân** là một hạt nhân ở lại trong trạng thái kích thích một khoảng thời gian đo được. Nó có cùng số proton và cùng số neutron như trạng thái cơ bản, và có nhiều năng lượng hơn. Chữ m đứng sau số khối đánh dấu nó.
:::

::: figure fig:mkn-excited {fig=p10-10-excited-for-six-hours width=1}
Từ molybdenum-99 đến ruthenium-99. Các phân rã beta phần lớn dẫn đến bậc 142,7 keV. Bậc này sống sáu giờ. Rồi đến một bậc tí hon 2,2 keV và một bậc 140,5 keV, chính là tia gamma mà bác sĩ dùng. Chu kì bán rã của trạng thái cơ bản là 211 000 năm. Các giá trị lấy từ [@iaealivechart2026].
:::

Vì sao nó đợi? Một hạt nhân có spin. Ở bậc cao spin là 1/2, ở bậc nhỏ bên dưới là 7/2, và ở trạng thái cơ bản là 9/2. Tia gamma phải mang phần chênh lệch đi, và chênh lệch lớn thì khó mang. Bước năng lượng tí hon lại càng làm khó thêm. Vậy lối xuống gần như bị đóng, và "gần như" ở đây nghĩa là sáu giờ. Nhà hoá học biết một chuyện như thế từ ánh sáng. Một phân tử phải lật một spin trên đường đi xuống thì phát sáng hàng giây, còn một phân tử không phải lật thì sau một phần tỉ giây đã tối.

*Chữ "đồng phân" được mượn từ hoá học.* Hai đồng phân hoá học có cùng các nguyên tử, xếp theo thứ tự khác. Hai đồng phân hạt nhân có cùng các hạt, ở trạng thái khác. Đừng đẩy sự giống nhau đi quá xa. Hai dạng của technetium-99 có *cùng một* hoá học, vì lớp electron không để ý hạt nhân làm gì bên trong.

Điều này có một hệ quả. Một cái cột không tách được technetium-99m khỏi technetium-99. Trong số các nguyên tử technetium sinh ra từ lần rửa trước, sau 24 giờ còn 28 phần trăm ở trạng thái kích thích, và sau 72 giờ còn 8 phần trăm. Phần còn lại là technetium-99. Nó đi ra cùng chất lỏng, và trong mỗi phản ứng nó chiếm cũng những chỗ ấy. Với một lần chụp, việc nó phát mạnh đến đâu chẳng quan trọng mấy, vì nó hầu như không phát. Quan trọng là nó chiếm bao nhiêu chỗ.
