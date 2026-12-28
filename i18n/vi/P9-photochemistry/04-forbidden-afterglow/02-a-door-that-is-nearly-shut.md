---
title: Cánh cửa gần như đóng
source: content/P9-photochemistry/04-forbidden-afterglow/02-a-door-that-is-nearly-shut.md
source_hash: 4dcc4976
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm 1933, Jabłoński nói rằng một phân tử có thể mắc kẹt trên một mức nằm dưới mức mà nó đến. Ông không nói đó là loại mức gì. Câu hỏi bỏ ngỏ trong nhiều năm. Vào thập niên 1940, Gilbert Lewis và nhóm của ông ở Berkeley làm việc với câu hỏi ấy. Đó là người đã từng vẽ ra cặp electron dùng chung. Họ kết luận rằng mức thấp là triplet, và họ đi tìm một bằng chứng. Triplet có hai spin cùng chiều, nên nó phải cảm thấy một nam châm, còn singlet thì không. Lewis đặt một khối thuỷ tinh đang phát sáng vào một từ trường, và nó đáp lại đúng như phải thế [@wikipediaisc2026].

Vậy một phân tử ở T₁ phải lật một spin thì mới về nhà được. Vì sao việc ấy lâu đến thế?

## Một quy tắc bị rò {#sec:aft-leak}

Ánh sáng là một điện trường dao động. Nó kéo điện tích của electron và làm đám mây đi qua đi lại. Nó không làm gì spin. Vì vậy ánh sáng không biến một singlet thành triplet, cũng không biến một triplet thành singlet. Đó là quy tắc chọn lọc cho spin, và lối từ T₁ về S₀ *bị cấm*.

Đến lúc này bạn đã biết từ ấy có nghĩa gì và không có nghĩa gì. Một quy tắc là một số 0 trong một mô hình (@sec:jmp-keep). Mô hình ở đây nói rằng spin không dính dáng gì đến cách electron chuyển động. Điều đó gần đúng. Nhưng một electron chạy quanh một hạt nhân mang điện thì cảm thấy một từ trường, vì nhìn từ chỗ của electron thì hạt nhân chạy quanh *nó*. Spin là một nam châm nhỏ, và nó cảm thấy từ trường này. Đó là sự ghép spin-quỹ đạo của @sec:jmp-inner-magnet.

Sự ghép ấy làm một điều với hai trạng thái. Trạng thái mà chúng ta gọi là T₁ không phải là triplet thuần tuý. Trong nó có một phần nhỏ singlet, và trạng thái mà chúng ta gọi là S₁ có một phần nhỏ triplet. Nhờ phần nhỏ ấy mà phân tử ra được.

::: figure fig:aft-door {fig=p9-04-door-with-a-gap width=1}
Ba cánh cửa. Mở: một bước nhảy giữa hai singlet. Đóng: điều mà quy tắc thuần tuý nói về một sự lật spin. Gần như đóng: thứ mà các phân tử thật có, một khe nhỏ do sự ghép spin-quỹ đạo giữ hé. Các con số dưới các cánh cửa là hằng số tốc độ đối với ánh sáng [@reineke2013].
:::

Khe cửa ấy nhỏ đến đâu? Hãy so hai hằng số tốc độ đối với ánh sáng. Với sự phát sáng từ S₁ về S₀ của các phân tử hữu cơ, đó là $10^{6}$ đến $10^{9}\ \mathrm{s^{-1}}$. Với ánh sáng từ T₁ về S₀, đó là $10^{-1}$ đến $10^{2}\ \mathrm{s^{-1}}$, nếu trong phân tử chỉ có các nguyên tử nhẹ [@reineke2013]. Quy tắc làm ánh sáng chậm đi khoảng mười triệu lần. Nó không làm ánh sáng bằng 0. *Cánh cửa không đóng. Nó gần như đóng, và thứ nằm sau nó là thời gian.*

::: misconception mis:aft-never (Bị cấm nghĩa là không bao giờ xảy ra)
*Vì sao người ta nghĩ vậy.* Trong đời thường, điều bị cấm là điều không được làm, và từ ấy gợi đến một bức tường.

*Sai ở đâu* (@sec:aft-leak). Trong quang phổ học, từ ấy nói về một mô hình: "moment lưỡng cực chuyển mức bằng 0 nếu spin không dính dáng gì đến quỹ đạo". Trong một phân tử thật, spin có dính dáng một chút.

*Một phép thử.* Nếu bị cấm nghĩa là không bao giờ, thì không triplet nào cho ánh sáng, và cái ống đông cứng trong hình mở đầu sẽ tối. Nó sáng.
:::

## Sang bên, với một spin mới {#sec:aft-sideways}

Bây giờ hãy lùi lại một bước trong câu chuyện. Phân tử đã nhận một photon, và photon không lật spin. Vậy nó ở S₁. Rốt cuộc làm sao nó sang được T₁?

Nó đi qua chính khe cửa ấy, nhưng không có ánh sáng.

::: definition def:aft-intersystem-crossing (Sự chuyển giữa các hệ) {lean="none: một định nghĩa, không có gì để chứng minh"}
Trong **sự chuyển giữa các hệ**, một phân tử đi từ một trạng thái có một spin toàn phần sang một trạng thái có spin toàn phần khác, chẳng hạn từ S₁ sang T₁, và không có ánh sáng nào đi ra. Trong khoảnh khắc của bước ấy, năng lượng của nó giữ nguyên.
:::

Cái tên dài đến từ những quang phổ cũ, nơi các singlet và các triplet của một nguyên tử được thấy như hai *hệ* vạch tách rời nhau. Trong sách này chúng tôi hay nói *sự lật spin*.

::: figure fig:aft-sideways {fig=p9-04-sideways-arrow width=1}
Từ S₁ sang T₁. Mũi tên nét đứt đi sang bên chứ không đi xuống: T₁ có một bậc cao ở đúng độ cao của S₁. Sau nó là các bước nhỏ của sự hồi phục dao động, và khe giữa hai trạng thái kết thúc thành nhiệt ở các hàng xóm.
:::

Hãy nhìn @fig:aft-sideways và so với sự chuyển nội (@def:jab-internal-conversion). Cả hai bước đều không có ánh sáng. Cả hai đều đi sang bên, ở cùng một độ cao, và sau đó các nguyên tử và hàng xóm lấy năng lượng. Khác biệt duy nhất là spin. Trong sự chuyển nội, nó ở lại như cũ, còn ở đây nó lật.

Bước này có chậm không? So với người chị em của nó thì có. So với những thứ khác thì còn tuỳ. Trong một phân tử có vòng mà không có nguyên tử nặng, nó có thể mất nhiều nanô giây. Trong benzophenone, hai vòng gắn trên một carbon còn giữ thêm một oxygen, hằng số tốc độ của nó vào khoảng $10^{11}\ \mathrm{s^{-1}}$, và gần như mọi phân tử đều thành triplet [@reineke2013]. Một cánh cửa "gần như đóng" có thể cho tất cả đi qua trong mười picô giây. Bằng cách nào?

## Chậm, mà vẫn về nhất {#sec:aft-slow-first}

Vì điều đáng kể không phải là chậm hay nhanh. Ở Chương 2 bạn đã thấy một căn phòng có ba cánh cửa, và phần của mỗi cửa là hằng số tốc độ của nó chia cho tổng (@eq:jab-shares). Một cánh cửa hẹp nhận phần lớn số người nếu các cửa khác còn hẹp hơn.

::: example ex:aft-slow-can-win (Một lối bị cấm mà thắng)
*Câu hỏi.* Chất màu của @ex:jab-three-ways có $k_\mathrm{f} = 2 \times 10^{8}$, $k_\mathrm{isc} = 1 \times 10^{7}$ và $k_\mathrm{ic} = 3 \times 10^{8}\ \mathrm{s^{-1}}$, và trong một trăm phân tử có 2 thành triplet. Bây giờ lấy một chất màu mà hai con số cuối đã đổi chỗ: $k_\mathrm{ic} = 1 \times 10^{7}$ và $k_\mathrm{isc} = 3 \times 10^{8}\ \mathrm{s^{-1}}$. Có bao nhiêu phân tử thành triplet?

*Đoán trước đã.* Sự phát sáng có 2 phần, sự lật spin có 3, và lối thứ ba hầu như không đáng kể. Vậy hơn một nửa một chút sẽ kết thúc ở T₁.

*Tính.* Tổng là $(2 + 0{,}1 + 3) \times 10^{8} = 5{,}1 \times 10^{8}\ \mathrm{s^{-1}}$, như trước. Phần của sự lật spin là
$$ \Phi_\mathrm{isc} = \frac{3 \times 10^{8}}{\qty{5.1}{} \times 10^{8}} = \qty{0.59}{} . $$
Sự phát sáng giữ 0,39, và 0,02 mất đi không kèm ánh sáng. S₁ sống $1/(5{,}1 \times 10^{8}\ \mathrm{s^{-1}}) = 1{,}96$ ns, như trước.

*Nhìn lại.* Lối ấy bị cấm, và vẫn có sáu trong mười phân tử đi theo. Trong chất màu này, một sự lật spin mất 3,3 ns nếu không có gì khác xảy ra. Với một phân tử rung khoảng một trăm nghìn lần trong thời gian ấy thì đó là cả một thời đại. Nhưng các đối thủ của nó cần 5 ns và 100 ns.
:::

::: figure fig:aft-slow-but-first {fig=p9-04-slow-but-still-first width=1 interactive=slow-but-still-first}
Bốn phân tử có cùng sự phát sáng và cùng sự mất như trong @ex:aft-slow-can-win. Chỉ sự lật spin là khác: $10^{6}$, $10^{8}$, $3 \times 10^{8}$ và $10^{10}\ \mathrm{s^{-1}}$. Bề rộng của các dòng chảy là các phần. Trên trang web, bạn dời hằng số tốc độ bằng một con trượt. Một mô hình.
:::

Vậy từ *bị cấm* không cho bạn biết gì về kết cục của một cuộc đua. Bạn phải biết những người chạy khác.

## Vì sao nó ở lại đó {#sec:aft-why-wait}

Ở T₁, chính chỗ rò ấy phải làm việc một lần nữa, vì S₀ là singlet. Và bây giờ mọi đối thủ đều chậm.

- *Ánh sáng từ T₁* cần chỗ rò: $10^{-1}$ đến $10^{2}\ \mathrm{s^{-1}}$.
- *Lối không có ánh sáng* cũng cần chỗ rò. Ngoài ra nó phải trả một món năng lượng lớn vào các nguyên tử trong một lần, vì T₁ ở cao phía trên S₀, và bạn đã thấy ở @sec:jab-gap việc ấy chậm đến đâu.
- *Trở lại S₁* cần một cuộc leo qua khe của mục thứ nhất.

Lối ra nào cũng chậm. Vì vậy phân tử chờ nhiều mili giây hay nhiều giây, dù nó đang giữ nhiều năng lượng hơn mức mà một ngọn lửa diêm có thể cho nó. *Nó ở lại không phải vì nó bền. Nó ở lại vì mọi cánh cửa của nó đều gần như đóng.*

## Tự kiểm tra

::: check chk:aft-forbidden
@fig:aft-check-forbidden có một bảng với bảy lối trên tấm bản đồ.

1. Ở những lối nào phải có một spin lật?
2. Trong số đó, những lối nào cũng là lối có ánh sáng?
3. Trong ánh sáng của một chiếc đèn thường, một dung dịch nhận photon để đi từ S₀ lên S₁ và hầu như không nhận photon nào để đi từ S₀ lên T₁. Vì sao?
4. Một người bạn nói: "Sự lật spin trong benzophenone không thể là bị cấm, nó nhanh quá mà." Bạn trả lời thế nào?
:::

::: figure fig:aft-check-forbidden {fig=p9-04-check-forbidden width=1}
Cho @chk:aft-forbidden. Bảy lối giữa các trạng thái của một phân tử.
:::
