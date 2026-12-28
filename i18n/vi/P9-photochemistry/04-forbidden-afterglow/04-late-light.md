---
title: Ánh sáng muộn
source: content/P9-photochemistry/04-forbidden-afterglow/04-late-light.md
source_hash: ffd6705e
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ bạn có một phân tử ở T₁. Nó giữ năng lượng của một photon, mọi cánh cửa của nó gần như đóng, và nó chờ. Cuối cùng một trong hai điều xảy ra. Hoặc năng lượng ra đi thành nhiệt, hoặc nó ra đi thành ánh sáng, muộn.

::: definition def:aft-phosphorescence (Sự lân quang) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự lân quang** là ánh sáng mà một phân tử cho ra khi nó đi từ một trạng thái electron xuống một trạng thái thấp hơn có spin toàn phần khác, trong phần lớn trường hợp là từ T₁ về S₀.
:::

Hãy đọc lại định nghĩa và tìm từ "lâu". Nó không có ở đó. Phức chất ruthenium cho sự lân quang, và chỉ sau một micrô giây là hết. Chúng tôi hay nói *ánh lưu quang* cho loại mà ta nhìn thấy được. Nhưng điều làm ánh sáng này khác đi là *spin* chứ không phải thời gian.

## Hai dải và hai chiếc đồng hồ {#sec:aft-two-clocks}

::: figure fig:aft-two-bands {fig=p9-04-glow-and-afterglow width=1}
Sự phát sáng và ánh lưu quang của một phân tử. Bên trái: sự phát sáng nằm gần đầu tím, ánh lưu quang nằm về phía đỏ của nó. Bên phải: cả hai tàn đi thế nào sau một ánh chớp, trên một thang luỹ thừa của mười cho thời gian. Hình vẽ phác, không phải đo được. Độ lớn của các thời gian sống là như trong bài.
:::

Hai dấu hiệu phân biệt hai thứ ánh sáng của một phân tử. Ánh lưu quang *đỏ hơn*, vì T₁ nằm thấp hơn (@ex:aft-gap-in-colours). Và nó *muộn hơn*. Dấu hiệu thứ hai cho các nhà hoá học một mẹo có ích. Họ cho đèn chớp, giữ máy ảnh đóng trong một phần nghìn giây, rồi mới mở. Lúc này một triệu thời gian sống của sự phát sáng đã trôi qua, và không còn lấy một photon nào của nó. Mọi thứ đi vào đều thuộc về một triplet. Bằng cách này người ta tìm ra một ánh lưu quang cả khi nó yếu hơn sự phát sáng rất nhiều [@reineke2013].

::: misconception mis:aft-slow-fluorescence (Lân quang là huỳnh quang chậm)
*Vì sao người ta nghĩ vậy.* Ta thấy một ánh sáng còn tiếp tục sau khi đèn tắt. Khác biệt duy nhất mà mắt tìm được là thời gian.

*Sai ở đâu* (@sec:aft-two-clocks). Hai thứ ánh sáng bắt đầu từ hai trạng thái khác nhau. Thứ đến từ T₁ có một màu khác, và phải có một spin lật. Thời gian chỉ là hệ quả của điều ấy.

*Một phép thử.* Có một sự huỳnh quang chậm thật. Nếu một phân tử ở T₁ trở lên được S₁ và phát sáng từ đó, thì ánh sáng đến muộn, và nó có màu của *sự phát sáng*. Vậy hãy đo quang phổ của ánh sáng muộn. Một dải mới ở phía đỏ nói rằng đó là sự lân quang. Dải cũ, đến muộn, nói rằng đã có thứ gì leo lên.
:::

::: figure fig:aft-slow-error {fig=p9-04-error-slow-fluorescence width=1}
Ba thứ ánh sáng của một phân tử. A: sự phát sáng, từ S₁, nhanh. B: ánh lưu quang, từ T₁, muộn và đỏ hơn. C: sự phát sáng muộn. Phân tử đã ở T₁ và đã trở lại S₁, nên ánh sáng đến muộn và có màu của A.
:::

## Hai phần nối tiếp nhau {#sec:aft-two-shares}

Trong một trăm photon, có bao nhiêu trở lại thành ánh sáng muộn? Phân tử phải thắng hai cuộc đua, cuộc này sau cuộc kia. Trước hết nó phải đi từ S₁ sang T₁. Rồi nó phải rời T₁ kèm ánh sáng. Phần của một phần là một tích:

$$ \Phi_\mathrm{ph} = \Phi_\mathrm{isc} \times \frac{k_\mathrm{ph}}{k_\mathrm{ph} + k_\mathrm{nr}}, \qquad \tau_\mathrm{T} = \frac{1}{k_\mathrm{ph} + k_\mathrm{nr}} . $$ {#eq:aft-late-yield}

Ở đây $\Phi_\mathrm{isc}$ là phần đến được T₁. $k_\mathrm{ph}$ là hằng số tốc độ của ánh sáng từ T₁, và $k_\mathrm{nr}$ là hằng số tốc độ của mọi lối ra khỏi T₁ không có ánh sáng. Công thức đúng khi không có gì trở lại từ T₁ lên S₁ và mọi sự mất đều là bậc nhất.

::: example ex:aft-warm-and-cold (Cùng một phân tử, ấm và đông cứng)
*Câu hỏi.* Trong một phân tử mà chúng tôi tự nghĩ ra, 0,80 số phân tử kích thích thành triplet. Ánh sáng từ T₁ có $k_\mathrm{ph} = 0{,}50\ \mathrm{s^{-1}}$. Trong một chất lỏng ấm, các lối không có ánh sáng có $k_\mathrm{nr} = 1{,}0 \times 10^{4}\ \mathrm{s^{-1}}$, trong một khối thuỷ tinh đông cứng là 0,30 s⁻¹. Ở mỗi nơi có bao nhiêu ánh sáng muộn, và nó kéo dài bao lâu?

*Đoán trước đã.* Trong chất lỏng, sự mất nhanh hơn ánh sáng 20 000 lần. Sẽ hầu như không còn gì.

*Tính.* Ấm:
$$ \Phi_\mathrm{ph} = \qty{0.80}{} \times \frac{\qty{0.50}{}}{\qty{1.0}{} \times 10^{4}} = \qty{4.0}{} \times 10^{-5}, \qquad \tau_\mathrm{T} = \qty{1.0}{} \times 10^{-4}\ \mathrm{s} . $$
Đông cứng:
$$ \Phi_\mathrm{ph} = \qty{0.80}{} \times \frac{\qty{0.50}{}}{\qty{0.80}{}} = \qty{0.50}{}, \qquad \tau_\mathrm{T} = \frac{1}{\qty{0.80}{}\ \mathrm{s^{-1}}} = \qty{1.25}{}\ \mathrm{s} . $$

*Nhìn lại.* Với bản thân ánh sáng thì không có gì thay đổi. Hằng số tốc độ của nó ở hai nơi như nhau. Cái lạnh chỉ gạt đối thủ đi. Trong chất lỏng, cứ 25 000 photon thì một photon trở lại muộn, trong vòng một phần mười mili giây, và không con mắt nào thấy nó.
:::

## Vì sao phải lạnh, cứng và không có không khí? {#sec:aft-why-frozen}

Các con số của ví dụ là tự nghĩ ra, nhưng không phải từ hư không. Với các phân tử hữu cơ ở nhiệt độ phòng, các sự mất từ T₁ có hằng số tốc độ từ $10^{2}$ đến $10^{6}\ \mathrm{s^{-1}}$, còn ánh sáng nhiều nhất là $10^{2}$ [@reineke2013]. Ánh sáng thua. Vậy ai muốn thấy nó thì phải làm các đối thủ chậm lại. Họ là ai?

*Chính phân tử.* Nó uốn, xoắn và rung, và ở vài khoảnh khắc như thế, năng lượng của đám mây trượt vào các nguyên tử. Khi lạnh, nó động đậy ít hơn, và một phân tử cứng, phẳng, có nhiều vòng thì động đậy ít hơn một phân tử lỏng lẻo.

*Các hàng xóm.* Trong một chất lỏng, lúc nào cũng có thứ gì va vào phân tử. Trong đời sống dài của một triplet có nhiều cú va hơn mức ai hình dung được: một tỉ cú trong một mili giây. Chỉ cần một cú va trong một triệu lấy năng lượng đi là triplet mất. Trong một khối thuỷ tinh đông cứng, các hàng xóm đứng yên.

*Không khí.* Có một loại hàng xóm tệ hơn mọi loại khác, và nó tan trong gần như mọi chất lỏng. Nó có riêng mục tiếp theo cho mình.

::: figure fig:aft-why-frozen {fig=p9-04-why-frozen width=1}
Cùng một phân tử kích thích trong một chất lỏng và trong một khối thuỷ tinh đông cứng. Trong chất lỏng, các hàng xóm đến rồi đi, và một trong số đó sẽ lấy năng lượng. Trong thuỷ tinh, mỗi hàng xóm có chỗ của mình. Hình vẽ minh hoạ, không theo tỉ lệ.
:::

Vậy công thức trong nhiều cuốn sách, "sự lân quang cần nhiệt độ thấp", chỉ đúng một nửa. Nó cần *sự yên tĩnh*. NPB của mục trước đã sáng 400 ms ở nhiệt độ phòng, vì nó ngồi trong một loại nhựa cứng. Có những phân tử phẳng khác sáng nhiều giây trong một chất rắn ấm [@bhattacharjee2021]. Lạnh là một con đường đến sự yên tĩnh, và cứng là một con đường khác.

::: figure fig:aft-air {fig=p9-04-air-comes-in width=1}
Điều mà oxygen làm với ánh sáng muộn của một triplet sống 1 ms khi không có oxygen, tính cho một dung dịch trong nước. Đường nét đứt đánh dấu nước đã để ngoài không khí. Một mô hình, trong đó cứ chín lần gặp thì một lần lấy năng lượng, như trong @exr:aft-glass-of-water.
:::

## Tự kiểm tra

::: check chk:aft-late-yield
@fig:aft-check-yield cho thấy hai cuộc đua dưới dạng những dòng chảy. Trong 100 phân tử ở S₁, 60 phân tử sang T₁. Trong số ở T₁, cứ bốn thì một cho ánh sáng.

1. Hiệu suất của ánh sáng muộn là bao nhiêu?
2. Một nhà hoá học muốn có nhiều ánh sáng muộn hơn. Ông được phép nhân đôi phần ở ngã rẽ thứ nhất, hoặc nhân đôi phần ở ngã rẽ thứ hai. Cách nào làm được, và cách nào cho nhiều hơn?
3. Không khí lọt vào, và cứ bốn triplet lẽ ra cho ánh sáng thì ba triplet nay mất năng lượng cho không khí. Bây giờ hiệu suất là bao nhiêu? Sự phát sáng từ S₁ có thay đổi nhiều không?
:::

::: figure fig:aft-check-yield {fig=p9-04-check-yield-of-late-light width=1}
Cho @chk:aft-late-yield. Bề rộng của các dòng chảy được vẽ theo tỉ lệ.
:::
