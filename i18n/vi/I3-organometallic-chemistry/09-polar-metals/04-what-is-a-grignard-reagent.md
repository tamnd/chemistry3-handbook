---
title: Tác nhân Grignard là gì?
source: content/I3-organometallic-chemistry/09-polar-metals/04-what-is-a-grignard-reagent.md
source_hash: 30c155e2
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy tờ giấy ghi các dự đoán của bạn ra. Bây giờ chúng ta mở cái chai thứ ba, cái chai đã làm việc cho O2 qua biết bao nhiêu chương. Trong đó có gì?

## Tinh thể {#sec:slk-crystal}

Ý đầu tiên là để cho một thứ gì đó kết tinh rồi chiếu tia X qua nó. Người ta đã làm thế. Trong các tinh thể đi ra từ ether, phenylmagnesium bromide đúng như nhãn ghi, cộng thêm hai vị khách: một nhóm phenyl, một nguyên tử bromine và các nguyên tử oxygen của hai phân tử ether nằm quanh magnesium, ở các góc của một hình tứ diện [@winokur1969].

::: figure fig:slk-crystal {fig=i3-09-magnesium-in-a-crystal width=1}
Magnesium với một nhóm carbon, một nguyên tử bromine và hai phân tử ether, trong đó chỉ vẽ các nguyên tử oxygen. Hình tứ diện lí tưởng, không phải các vị trí đo được. Bên phải là hai đơn vị với hai nguyên tử bromine làm cầu.
:::

Bạn biết hình dạng này từ mục trước. Magnesium mang đến hai electron, và hai cặp nằm trong các liên kết của nó. Hai vị trí còn trống, và hai nguyên tử oxygen lấp vào. Các tinh thể khác từ cùng một loại dung dịch chứa hai nguyên tử magnesium với hai nguyên tử bromine ở giữa [@cascella2025]. Nguyên tử bromine có dư cặp electron, và một trong các cặp ấy có thể lấp vị trí trống của láng giềng.

Vậy cái nhãn đúng? Với tinh thể này thì đúng. Nhưng một tinh thể cho thấy cái gì đi ra khỏi dung dịch trước tiên, và đó là hạt xếp chặt tốt nhất. Dietmar Seyferth, người đã viết về lịch sử của các tác nhân này, cảnh báo rằng tinh thể không nhất thiết cho biết "những hạt nào đang bơi trong dung dịch". Bài tổng quan mà chúng tôi đọc có trích lời ông [@cascella2025]. Nếu bạn muốn biết ai sống trong một cái hồ, đừng chỉ nhìn con cá đã nhảy vào thuyền.

## Dung dịch {#sec:slk-solution}

::: figure fig:slk-solution {fig=i3-09-label-against-solution width=1}
Bên trái là điều cái nhãn có vẻ muốn nói. Bên phải là hình vẽ một dung dịch với mười hai nguyên tử magnesium: các $\ce{RMgX}$ đơn lẻ, vài $\ce{R2Mg}$, vài $\ce{MgX2}$, và những đôi được halogen giữ lại với nhau. Dung môi không được vẽ. Các con số trong hình được chọn cho hình vẽ.
:::

Năm 1929 Wilhelm Schlenk và con trai ông, người mang cùng một tên, viết ra điều xảy ra giữa các hạt [@wikipediaschlenkequilibrium2026]. Hai $\ce{RMgX}$ gặp nhau, và hạt này đưa nhóm carbon của mình để đổi lấy halogen của hạt kia.

::: definition def:slk-schlenk-equilibrium (Cân bằng Schlenk) {lean="none: một định nghĩa, không có gì để chứng minh"}
Trong dung dịch của một tác nhân Grignard, các nhóm carbon và các halogen đổi chỗ cho nhau giữa các nguyên tử magnesium, theo cả hai chiều, cho đến khi hỗn hợp đạt cân bằng. Đó là **cân bằng Schlenk**:
$$\ce{2RMgX <=> R2Mg + MgX2}.$$
Hằng số của nó là $K = \dfrac{[\ce{R2Mg}][\ce{MgX2}]}{[\ce{RMgX}]^2}$.
:::

::: figure fig:slk-two-equilibria {fig=i3-09-two-equilibria width=1}
Hai việc diễn ra cùng một lúc. Phía trên, các nhóm đổi chỗ, và số hạt giữ nguyên. Phía dưới, hai hạt nối với nhau qua các cầu halogen, và hai thành một.
:::

Một lời cảnh báo trước khi bạn dùng một con số trong một bài báo. Một số tác giả viết phản ứng từ phải sang trái. Khi ấy hằng số của họ là 1 chia cho hằng số của chúng ta. Bài tổng quan cho chúng ta các con số cũng làm như thế [@cascella2025]. Hằng số lớn ở đó là hằng số nhỏ ở đây. Lúc nào cũng hãy nhìn phương trình trước, rồi mới nhìn con số đi sau nó.

## Từ hằng số đến phần {#sec:slk-share}

Bao nhiêu phần của magnesium nằm trong $\ce{RMgX}$? Gọi phần ấy là $s$. Chúng ta có số nhóm carbon bằng số halogen. Vì vậy $\ce{R2Mg}$ và $\ce{MgX2}$ phải có lượng bằng nhau, và mỗi chất có phần $(1-s)/2$. Đặt vào $K$:
$$K = \frac{\left(\frac{1-s}{2}\right)^2}{s^2}, \qquad \sqrt{K} = \frac{1-s}{2s}.$$
Giải ra $s$:
$$s = \frac{1}{1 + 2\sqrt{K}}.$$ {#eq:slk-share}

Trong đó không có nồng độ nào. Mỗi bên có hai hạt, nên thể tích triệt tiêu. Nếu bạn pha loãng dung dịch, phần của $\ce{RMgX}$ trong số các hạt đơn lẻ vẫn như cũ.

::: example ex:slk-from-constant-to-share (Ba hằng số)
*Câu hỏi.* Phần nào của magnesium là $\ce{RMgX}$ khi $K$ bằng 0,01; 0,0025 và 4?

*Các căn bậc hai* là 0,1; 0,05 và 2.

*Các phần.* $1/1{,}2 = 0{,}833$; $1/1{,}1 = 0{,}909$; $1/5 = 0{,}20$. Vậy là 83, 91 và 20 phần trăm.

*Nhìn lại.* Hằng số giảm còn một phần tư, từ 0,01 xuống 0,0025, mà phần ấy chỉ đổi 8 điểm phần trăm. Căn bậc hai làm cho phần thay đổi chậm. Và không ai đạt được 100 phần trăm.
:::

::: figure fig:slk-share {fig=i3-09-share-against-constant width=1 interactive=share-of-rmgx}
Phần của $\ce{RMgX}$ theo hằng số, từ @eq:slk-share. Các chấm nằm ở các hằng số của @ex:slk-from-constant-to-share và ở một phần tư. Trong hình động, bạn kéo hằng số.
:::

Bạn dự đoán điều gì nếu magnesium chẳng quan tâm chút nào đến việc ai gắn vào mình?

::: example ex:slk-random-mixture (Chia bài ngẫu nhiên)
*Câu hỏi.* Một nửa số nhóm là R và một nửa là X. Mỗi magnesium nhắm mắt lấy hai nhóm. $K$ bằng bao nhiêu?

*Nhóm thứ nhất* là R trong một nửa số trường hợp, và nhóm thứ hai cũng thế. Cả hai là R trong một trên bốn trường hợp, cả hai là X trong một trên bốn. Còn lại hai trên bốn trường hợp có mỗi thứ một: R trước hoặc X trước.

*Hằng số.* $K = 0{,}25 \times 0{,}25 / 0{,}5^2 = 0{,}25$, và một nửa magnesium là $\ce{RMgX}$.

*Nhìn lại.* Vậy $\ce{RMgX}$ có một lợi thế xuất phát chẳng liên quan gì đến liên kết. Có hai cách chia ra nó, và mỗi chất kia chỉ có một cách. Bài thực hành trên giấy của chương này làm điều đó bằng các tấm thẻ.
:::

::: figure fig:slk-chance {fig=i3-09-chance-gives-one-quarter width=1}
Bốn mươi nhóm, một nửa là R, được máy tính chia cho hai mươi nguyên tử magnesium. Đây là hình mô phỏng với một điểm bắt đầu cố định. Phía dưới là trung bình của nhiều lần chia.
:::

Bây giờ hãy so sánh với những gì người ta đo được, đã đổi sang chiều của chúng ta [@cascella2025].

| Tác nhân | Dung môi | $K$ | Phần của $\ce{RMgX}$ |
| --- | --- | ---: | ---: |
| $\ce{CH3MgBr}$ | diethyl ether | 0,0022 đến 0,0031 | 90 đến 91 % |
| $\ce{C2H5MgBr}$ | diethyl ether | 0,0021 | 92 % |
| $\ce{C6H5MgBr}$ | diethyl ether | 0,017 | 79 % |
| $\ce{CH3MgBr}$ | THF | 0,25 đến 0,29 | 48 đến 50 % |
| $\ce{C2H5MgBr}$ | THF | 0,20 đến 0,60 | 39 đến 53 % |
| $\ce{C6H5MgBr}$ | THF | 0,13 đến 0,27 | 49 đến 58 % |

Table: Hằng số của cân bằng Schlenk với các bromide. Chỗ có hai giá trị là do các phương pháp khác nhau hoặc các nhóm người khác nhau cho ra. Chúng tôi tính các phần bằng @eq:slk-share.

Trong ether, chín trên mười theo đúng nhãn. Trong THF thì khoảng một nửa, và đó là điều ngẫu nhiên sẽ cho. Hãy nhìn cả độ phân tán: với cùng một bromide trong cùng một dung môi, hai phép đo bằng nhiệt khác nhau ba lần. Người ta chỉ biết các hằng số này một cách thô, và một phần viết với ba chữ số sẽ là một lời nói dối.

Vì sao dung môi quan trọng đến thế? THF cho cặp electron tốt hơn, và quanh một nguyên tử magnesium có chỗ cho nhiều phân tử nhỏ của nó hơn. Một nguyên tử magnesium càng có nhiều halogen thì càng nghèo, và càng được lợi từ những vị khách như thế. Vậy THF giúp $\ce{MgX2}$ nhiều nhất, và nó kéo cân bằng sang phải. Đó là lí do người ta thường đưa ra. Nó khớp với bảng, nhưng bảng không chứng minh nó.

## Ai đã đếm các đôi? {#sec:slk-pairs}

Dự đoán thứ hai của bạn nói về hạt trung bình. Làm sao đếm được hạt? Muối trên một con đường đóng băng làm việc ấy cho bạn: với mỗi hạt hoà tan trong đó, dù là hạt gì, một chất lỏng sôi ở nhiệt độ cao hơn và đông đặc ở nhiệt độ thấp hơn (P3, @def:osm-molality). Cân chất, đọc nhiệt kế, và người ta có số hạt. Khối lượng chia cho số hạt là khối lượng trung bình.

::: figure fig:slk-counted {fig=i3-09-particles-counted width=1}
Trung bình có bao nhiêu công thức $\ce{RMgX}$ đứng cùng nhau trong một hạt, theo nồng độ [@winokur1969]. Giá trị 1 nghĩa là tất cả đều đơn lẻ, giá trị 2 nghĩa là tất cả đều thành đôi. Các điểm đến từ các phép đo trong ether, phần lớn ở điểm sôi của nó, và trong THF ở gần 30 °C, được gom lại trong một luận án năm 1969.
:::

@fig:slk-counted có ba thông điệp. Với một *chloride* trong ether, số trung bình gần 2: các đôi, ngay cả trong dung dịch loãng. Với một *bromide* trong ether, nó bắt đầu ở 1 rồi tăng theo nồng độ, vì ở đâu có nhiều hạt thì hai hạt gặp nhau thường xuyên hơn. Đó là dự đoán thứ hai của bạn: pha loãng dung dịch thì các đôi vỡ ra. Còn trong *THF*, nó gần 1. Các nguyên tử oxygen của dung môi nằm đúng chỗ các cây cầu sẽ đi vào.

Các cây cầu làm bằng halogen chứ không phải bằng carbon [@winokur1969]. Một nguyên tử bromine còn dư cặp electron, còn một nhóm carbon đã tiêu hết cặp duy nhất của mình.

Số trung bình *không* cho bạn biết điều gì? Bạn đang có loại nào trong ba loại. $\ce{RMgX}$ tinh khiết có số trung bình 1. Một hỗn hợp $\ce{R2Mg}$ và $\ce{MgX2}$, mỗi thứ một nửa, cũng có số ấy. Nhiệt kế đếm đầu. Nó không hỏi tên.

## Một tín hiệu cho ba chất {#sec:slk-one-signal}

Vậy hãy hỏi tên. Các nguyên tử hydrogen trên carbon cạnh magnesium cho một tín hiệu trong phổ NMR, và trong $\ce{RMgX}$ chúng phải cho một tín hiệu khác so với trong $\ce{R2Mg}$. Hai hạt, hai tín hiệu. Ở nhiệt độ phòng người ta thường chỉ thấy *một*.

::: figure fig:slk-one-signal {fig=i3-09-one-signal-for-three width=1}
Hình phác tín hiệu của R ở hai nhiệt độ. Khi lạnh, các nhóm ở lại đủ lâu trên một nguyên tử magnesium, và mỗi loại hạt có tín hiệu của mình. Khi ấm, chúng đổi chỗ quá nhanh, và máy thấy giá trị trung bình. Các đường cong được tính cho hai loại bằng nhau, không phải đo được.
:::

"Một tín hiệu, vậy là một chất." Từ A2 bạn biết vì sao không suy ra được như thế. Khi hai vị trí đổi cho nhau nhanh hơn mức máy phân biệt được, các tín hiệu của chúng nhập làm một ở vị trí trung bình (@sec:exh-slow-middle-fast). Một tín hiệu nghĩa là *một loại, hoặc vài loại đổi qua lại nhanh*. Một luận án của Caltech cho thấy điều đó với cadmium, họ hàng của kẽm: một hỗn hợp methylcadmium bromide với các bạn của nó có một tín hiệu ở nhiệt độ phòng, và các tín hiệu tách biệt ở −100 °C [@winokur1969].

Có một thời người ta đã sai ở đây theo chiều ngược lại. Năm 1957 một nhóm trộn diethylmagnesium với magnesium bromide có magnesium phóng xạ, rồi tìm dấu ấy ở phía bên kia. Họ không thấy sự trao đổi nào. Một loại magnesium thứ hai, từ một nguồn khác, thì *có* đổi chỗ, và họ đổ cho các tạp chất trong đó [@winokur1969]. Vì vậy họ viết tác nhân này thành một hạt, $\ce{R2Mg.MgX2}$, trong đó hai nguyên tử magnesium không đổi vai cho nhau. Rồi những người khác đếm hạt, và kết quả không khớp. Người đứng đầu nhóm thứ nhất làm lại thí nghiệm của chính mình một lần nữa. Lần này dấu trải đều ra cả hai phía. Chỉ một loại kim loại không tinh khiết vẫn không cho sự trao đổi nào [@winokur1969]. Vậy có vẻ đúng là có một tạp chất, nhưng nó nằm trong loại đã nói không. Phải có một thí nghiệm kiểu khác thì người ta mới tìm nó ở đó. Luận án kể lại chuyện này mà không trách ai một lời, và chúng tôi cũng thế.

## Vì sao O2 có thể bình thản như vậy {#sec:slk-calm}

Nếu có bốn hay năm loại hạt, vì sao một công thức lần nào cũng cho sản phẩm đúng?

::: figure fig:slk-same-product {fig=i3-09-same-product-all-the-same width=1}
Dù hạt nào đưa nhóm carbon của mình, nguyên tử carbon của nhóm carbonyl cũng nhận cùng một thứ: R với cặp electron của nó. Và cái gì đã dùng hết thì được các hạt khác bù lại.
:::

Thứ nhất, mọi hạt có liên kết từ carbon đến magnesium đều đưa ra cùng một thứ: một nguyên tử carbon giàu electron. Ai đưa cũng vậy, sản phẩm có cùng một liên kết mới. Thứ hai, các loại biến đổi qua lại nhanh. Nếu một loại phản ứng và trở nên hiếm, định luật tác dụng khối lượng bù lại nó từ các loại khác (@law:far-mass-action). Cuối cùng mỗi R đều đã được trao đi, dù lúc đầu nó nằm ở đâu.

Một địa chỉ làm đúng như thế. Thư đến được nhà, dù ai ra mở cửa. Đừng vứt công thức $\ce{RMgX}$ đi. Hãy dùng nó cho *phép tính*: bao nhiêu nhóm carbon, bao nhiêu magnesium, sản phẩm nào. Hãy để nó sang một bên khi bạn hỏi *ai* phản ứng, *nhanh đến đâu*, hoặc một phổ cho thấy gì. Các phép tính cho đòn tấn công vào nhóm carbonyl tìm ra vài hạt phản ứng tốt gần ngang nhau, có hạt chứa một nguyên tử magnesium và có hạt chứa hai [@cascella2025]. Vậy câu "đâu là tác nhân thật?" không có một câu trả lời duy nhất.

::: check chk:slk-which-solvent
@fig:slk-check-solvent có ba dung dịch A, B và C.

1. Trong dung dịch nào cái nhãn nói đúng cho phần lớn magnesium?
2. Một trong ba dung dịch gần với ngẫu nhiên. Dung dịch nào?
3. Dung dịch nào có nhiều đôi nhất, và bạn có đọc được điều đó từ hằng số không?
4. Dung dịch B được pha loãng mười lần. Phần của $\ce{RMgX}$ thay đổi thế nào, nếu bạn chỉ đếm các hạt đơn lẻ?
:::

::: figure fig:slk-check-solvent {fig=i3-09-check-which-solvent width=1}
Ba dung dịch dùng cho các câu hỏi tự kiểm tra, mỗi dung dịch có một hằng số và một cỡ trung bình. Các con số được đặt ra cho câu hỏi.
:::
