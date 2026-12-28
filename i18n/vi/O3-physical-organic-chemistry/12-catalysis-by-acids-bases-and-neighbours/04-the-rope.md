---
title: Sợi dây
source: content/O3-physical-organic-chemistry/12-catalysis-by-acids-bases-and-neighbours/04-the-rope.md
source_hash: c5dec8e8
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy trở lại ngôi nhà tối. Hai người có một sợi dây dài một mét nối giữa thì gặp nhau hoài. Ta đã muốn biết phải có bao nhiêu người không có dây đứng trong nhà thì mới bù được. Bây giờ bạn có thể biến câu hỏi ấy thành một con số đo được.

## Một câu hỏi, hai đơn vị {#sec:nbr-effective}

Hãy lấy một phản ứng giữa hai nhóm. Có lúc chúng nằm trong hai phân tử, và hằng số tốc độ là $k_\mathrm{two}$, tính bằng L/(mol s). Có lúc chúng nằm trong một phân tử, và nó là $k_\mathrm{one}$, tính bằng 1/s. Cái nào nhanh hơn? Bạn không nói được. Hỏi như thế chẳng khác nào hỏi một đoàn tàu có nhanh hơn chiều dài của một con đường không. Các đơn vị không khớp nhau.

Nhưng bạn có thể hỏi: ở nồng độ nào của chất tham gia tự do thì cả hai nhanh *bằng nhau*? Ở nồng độ $c$, cặp tự do phản ứng với $k_\mathrm{two}\,c$ trên giây. Hãy cho nó bằng $k_\mathrm{one}$.

::: definition def:nbr-effective-molarity (Nồng độ mol hiệu dụng) {lean="none: một định nghĩa, tỉ số của hai hằng số đo được"}
**Nồng độ mol hiệu dụng** của một nhóm trong một phân tử là tỉ số
$$ \mathrm{EM} = \frac{k_\mathrm{one}}{k_\mathrm{two}} $$ {#eq:nbr-em}
giữa hằng số tốc độ trong một phân tử và hằng số tốc độ của chính phản ứng ấy giữa hai phân tử. Đơn vị của nó là mol/L.
:::

::: figure fig:nbr-em-hand {fig=o3-12-effective-molarity-by-hand width=1}
Hai hằng số, đơn vị của chúng và tỉ số của chúng. Hàng thứ nhất: một mô hình. Các hàng khác: một liên kết giữa hai mảnh, một lần tự do trong nước và hai lần được giữ cạnh nhau trong một sợi kép DNA, ở 37 °C. Dữ liệu: [@catalano2016].
:::

::: example ex:nbr-rope (Buộc vào nhau và tự do)
Một phản ứng mô hình có $k_\mathrm{one} = 0{,}020$ trên giây khi có sợi dây và $k_\mathrm{two} = 1{,}0 \times 10^{-4}$ L/(mol s) khi không có.
$$ \mathrm{EM} = \frac{\qty{0.020}{}\ \mathrm{s}^{-1}}{\qty{1.0}{} \times 10^{-4}\ \mathrm{L\,mol^{-1}\,s^{-1}}} = 200\ \mathrm{mol/L}. $$

*Bạn có thể pha một cái bình như thế không?* Nước tinh khiết có 55 mol phân tử trong một lít, mà phân tử nước thì nhỏ. Với 200 mol/L, mỗi chất tham gia có một khoảng không gian là $1/(200 \times 6{,}022 \times 10^{23})$ L, tức là 8,3 ångström khối. Đó là một khối lập phương có cạnh 2,0 Å. Ngay cả một phân tử nước cũng không lọt vào được. Vậy không dung dịch nào làm được điều mà sợi dây làm.
:::

Hai giá trị đo được trong @fig:nbr-em-hand là 11 và 25 mol/L. Chúng không lớn, vì sợi kép không được tạo ra cho phản ứng này. Nhưng chúng có thật, và chúng đến từ một công trình duy nhất với một chiếc đồng hồ.

::: figure fig:nbr-crowd {fig=o3-12-crowd-that-does-not-fit width=1}
Những cái hộp có cạnh 10 Å, mỗi hộp có số chất tham gia ứng với nồng độ của nó. Bên trái là 1 mol/L: trung bình 0,6 phân tử, nên nhiều hộp trống. Ở giữa là 55 mol/L, 33 phân tử của nước. Bên phải là 200 mol/L: 120 phân tử trong một cái hộp như thế. Các vòng tròn có kích thước thật của nước, và chúng không lọt vào hết.
:::

Người ta hay coi nồng độ mol hiệu dụng như một nồng độ thật, như thể ở đâu đó có 200 mol của một thứ gì. Không có đâu. Trong phân tử có đúng *một* nhóm để phản ứng. Con số nói nhóm ấy đứng đúng chỗ đến đâu.

## Sợi dây nên dài bao nhiêu? {#sec:nbr-length}

::: figure fig:nbr-rope-lengths {fig=o3-12-rope-of-different-length width=1}
Hai nhóm trên một phân tử với một đoạn mạch ở giữa: quá ngắn, vừa phải và quá dài. Với đoạn ngắn, chúng không chạm được nhau, hoặc chỉ chạm được khi các góc bị bẻ cong. Đoạn dài thì có một khoảng rộng để lạc mất nhau.
:::

Nếu đoạn mạch quá ngắn, hai nhóm hoàn toàn không gặp được nhau, hoặc chỉ gặp khi các liên kết bị uốn cong, và việc đó tốn năng lượng (@fig:nbr-rope-lengths). Nếu nó quá dài, chúng bơi lung tung xa nhau. Ở giữa có một độ dài tốt nhất, và độ dài ấy ngắn. Kẻ thắng thường là một vòng có năm hoặc sáu nguyên tử ở ngọn đèo. Bạn đã biết những vòng như thế từ chương về sức căng của tập này.

Sự giúp sức phai đi nhanh thế nào theo độ dài? Với một mạch *dài và mềm* thì có một câu trả lời gọn gàng.

::: figure fig:nbr-chain-length {fig=o3-12-chain-length-and-rate width=1}
Nồng độ hiệu dụng ở hai đầu của một mạch protein mềm, theo số mắt xích của nó, tính bằng phần của giá trị ở 20 mắt xích. Đường cong có số mũ đo được, −1,46, cho các mạch không mang điện có từ 20 đến 120 mắt xích [@sorensen2019].
:::

Charlotte Sørensen và Magnus Kjaergaard dựng những mạch protein có từ 20 đến 120 mắt xích và gắn hai chất tham gia vào hai đầu. Độ dài gấp đôi còn lại $2^{-1{,}46}$, tức là 36 phần trăm. Vì sao khoảng −1,5? Một mạch đi lang thang không theo kế hoạch trải đầu của nó ra trong một quả cầu có bán kính tỉ lệ với căn bậc hai của độ dài. Thể tích tỉ lệ với luỹ thừa ba của bán kính, tức là với độ dài luỹ thừa 1,5. Thể tích càng lớn thì chất tham gia càng loãng. Sợi dây tạo ra một nồng độ, và bạn có thể tính nó từ một thể tích. Với ngôi nhà, bạn đã làm đúng như thế trong hai chiều.

## Một nhóm lân cận trong phân tử {#sec:nbr-neighbour}

::: definition def:nbr-neighbouring-group (Nhóm lân cận) {lean="none: một cái tên cho một vai trò trong một cơ chế"}
**Sự tham gia của nhóm lân cận** là trường hợp một nhóm trong chính phân tử ấy tham gia vào giai đoạn chậm, mà nó không phải là nhóm rời đi, cũng không phải là nhóm cuối cùng bị biến đổi.
:::

Bạn đã gặp một nhóm như thế trong sinh học. Trong RNA, nhóm OH bên cạnh mỗi mối nối có thể tấn công mối nối ấy, còn DNA không có nhóm này (@sec:dna-rna-breaks). Bây giờ hãy nhìn một viên thuốc.

Aspirin là một ester có một nhóm acid làm láng giềng trên vòng. Nó gây hại khi nuốt phải với lượng lớn hơn [@pubchem2026]. Câu hỏi về một loại thuốc là dành cho bác sĩ hoặc dược sĩ. Ở đây ta chỉ hỏi chuyện gì xảy ra với nó trong nước. Nước tách ester này ra, như với mọi ester. H⁺ giúp sức khi pH thấp hơn khoảng 2,4, còn OH⁻ khi pH cao hơn khoảng 8,5 [@delattre2025]. Giữa hai chỗ ấy là một quãng dài mà cả hai đều không đáng kể. Trước hết đường cong đi lên, trong khi nhóm acid mất proton. Khi pH cao hơn khoảng 4,5, gần như mọi phân tử đã mất nó, và đường cong nằm ngang. Đây là hình dạng thứ tư của @fig:nbr-shapes.

Trên phần nằm ngang, aspirin đáng lẽ phải kiên nhẫn như người anh em họ không có nhóm acid của nó, phenyl ethanoate (phenyl acetate). Nhưng không phải vậy. Ở 25 °C và pH gần 7, các hằng số của aspirin là từ $5 \times 10^{-6}$ đến $7 \times 10^{-6}$ trên giây [@delattre2025]. Với người anh em họ, 38 ngày của Tập O2 cho $2 \times 10^{-7}$ (@sec:acy-three-constants). Hai chất được đo trong hai loại nước khác nhau, nên hãy nói "khoảng ba mươi lần". Nhóm lân cận có làm gì đó.

::: figure fig:nbr-aspirin {fig=o3-12-aspirin-helps-itself width=1}
Hai đề xuất về việc nhóm lân cận làm trong aspirin. Ở trên, nó tự mình tấn công ester. Ở dưới, nó lấy một proton của một phân tử nước trong khi phân tử nước này tấn công. Cả hai có cùng một phương trình tốc độ.
:::

Cả hai đề xuất của @fig:nbr-aspirin đều là hoá học bạn đã biết, và tốc độ không thể chọn giữa chúng. Trên hai ngọn đèo có những nguyên tử như nhau, chỉ khác một phân tử nước, mà không ai đếm được nước trong nước. Vậy cái gì sẽ chứng tỏ một trong hai là sai?

Hãy nhìn xem nguyên tử oxygen của nước cuối cùng nằm ở đâu. Theo đề xuất ở dưới, nước tấn công ester, nên nguyên tử oxygen của nó đi vào mảnh nhỏ, ethanoic acid. Theo đề xuất ở trên, trước hết một mối nối mới hình thành giữa hai nhóm acid. Khi nước mở mối nối ấy, nó có thể đến từ phía này hoặc phía kia. Khi đó một phần oxygen mới phải xuất hiện trong mảnh *lớn* có vòng. Hãy cho phản ứng chạy trong nước có oxygen nặng, rồi cân mảnh lớn. Câu trả lời của A. R. Fersht và A. J. Kirby nằm ngay trong nhan đề bài báo năm 1967 của họ, "Intramolecular general base catalysis", nghĩa là xúc tác base tổng quát trong nội bộ phân tử: đề xuất ở dưới [@fersht1967]. Nhóm lân cận không chạm vào ester. Nó giữ cửa cho nước.

## Hai lần lộn thành không lần nào {#sec:nbr-two-turns}

Loại láng giềng kia thì có chạm vào. Hãy nhớ chuyện gì xảy ra khi một chất tham gia tấn công từ phía sau và một nhóm rời đi ở phía trước: nguyên tử carbon lộn từ trong ra ngoài, như chiếc ô trong gió (@def:sub-walden-inversion).

::: figure fig:nbr-holds-place {fig=o3-12-neighbour-holds-the-place width=1}
Một vòng sáu có một nguyên tử bromine và một nhóm ethanoate cạnh nhau, một ở trên và một ở dưới. Nhóm lân cận đẩy bromide ra từ phía sau và ngồi trên cả hai nguyên tử carbon một lúc. Rồi một chất tham gia từ bên ngoài, ở đây là một ion ethanoate thứ hai, mở một trong hai liên kết, lại từ phía sau. Trong sản phẩm, hai nhóm đứng như lúc đầu, một ở trên và một ở dưới.
:::

Trong @fig:nbr-holds-place, nguyên tử carbon lộn *hai lần*. Sau hai lần lộn, nó trông như lúc đầu, chỉ có vị khách là khác. Nếu không biết về nhóm lân cận, bạn sẽ bối rối: một cuộc tấn công từ phía sau phải làm nó lộn một lần. Vậy một sản phẩm giữ *nguyên* phía cũ, ở chỗ bạn nghĩ sẽ là phía kia, là dấu vết của một nhóm lân cận.

Có một điều kiện. Chất giúp sức phải với tới được phía sau của nguyên tử carbon. Trên một vòng, nó chỉ làm được thế khi nó đứng ở phía bên kia của vòng so với nhóm rời đi.

::: figure fig:nbr-turn {fig=o3-12-neighbour-turn width=1 interactive=neighbour-turn}
Hai chất anh em của vòng trong không gian. Một chương trình tính chúng với nguyên tử oxygen tự do của chất giúp sức cách nguyên tử carbon mang bromine 2,4 Å (nét đứt). Bên trái, hai nhóm ở hai phía ngược nhau của vòng, và nguyên tử oxygen đến từ phía sau. Bên phải, cả hai ở cùng một phía, và nó đến từ bên cạnh. Trên màn hình, bạn quay được cả hai phân tử.
:::

Một cú đẩy từ phía sau có nghĩa là nguyên tử oxygen, nguyên tử carbon và nguyên tử bromine đứng trên một đường thẳng, với góc 180° ở nguyên tử carbon. Phân tử bên trái của @fig:nbr-turn đến gần góc ấy, với 152°. Phân tử bên phải có 96°. Chương trình đã thử sáu mươi hình dạng của nó ở khoảng cách này, và không hình dạng nào có hơn 101°. Vậy hai chất chỉ khác nhau ở *chỗ đứng* của các nguyên tử, và một chất có kẻ giúp sức còn chất kia thì không. Một cặp như thế là món quà cho một thí nghiệm: hãy so sánh tốc độ của chúng, và bạn thấy nhóm lân cận đáng giá bao nhiêu.

## Làm sao bắt được một nhóm lân cận {#sec:nbr-catch}

Bây giờ bạn có bốn dấu vết. Không dấu vết nào đủ nếu đứng riêng.

- Phản ứng *nhanh hơn* phản ứng của một chất sinh đôi không có nhóm lân cận, và nhanh hơn mức mà hiệu ứng của khách ở Chương 7 giải thích được.
- *Hình dạng* của đường cong theo pH bị bẻ cong ở chỗ nhóm lân cận nhường proton.
- *Kiểu bàn tay* giữ nguyên, ở chỗ người ta nghĩ sẽ có một lần lộn.
- Một *dấu* xuất hiện ở một chỗ mà chỉ một đường vòng mới giải thích được.

## Trước khi bạn đi tiếp {#sec:nbr-check-four}

::: figure fig:nbr-check-neighbour {fig=o3-12-check-neighbour-or-not width=1}
Năm ester. Ở cả năm chất, nước đều có thể tách ester ra.
:::

::: check chk:nbr-neighbour
1. Trong những phân tử nào của @fig:nbr-check-neighbour, nhóm acid với tới được ester? Trong những phân tử nào thì không?
2. Phân tử nào là chất sinh đôi tốt nhất không có nhóm lân cận cho số 1, và vì sao số 2 là một chất sinh đôi tốt hơn bạn tưởng?
3. Một liên kết trong nội bộ một phân tử hình thành với 0,5 trên giây. Giữa hai phân tử, chính liên kết ấy có 0,01 L/(mol s). Nồng độ mol hiệu dụng lớn bao nhiêu? Một cái bình có thể có nồng độ ấy không?
4. Có người viết: "EM = 3 × 10⁴, vậy phản ứng nhanh gấp 3 × 10⁴ lần." Còn thiếu điều gì?
:::
