---
title: Một lỗ hổng trong biển trơn
source: content/Q2-computational-chemistry/08-water-around-it/02-a-hole-in-a-smooth-sea.md
source_hash: "04ec7f18"
translator: agent:vi-2026-12
reviewed_by: ""
---

Ethanol không phải là một quả cầu, và điện tích của nó không nằm ở giữa. Trong mục này, bạn thấy một chương trình làm gì với một phân tử thật trong một chất lỏng trơn. Cuối mục, bạn đọc được hai phần của năng lượng mà nó in ra, và nói được mỗi phần từ đâu đến.

## Phân tử không phải quả cầu {#sec:sur-hole}

Chương trình không thể đặt ethanol vào công thức Born. Cả phân tử ethanol không có điện tích, nên công thức cho số không. Thế mà ethanol đi vào nước với phần lợi 20,9 kJ/mol [@freesolvfile2017]. (Ethanol là một chất lỏng dễ bắt lửa [@cameoethanol2026].) Nó có những chỗ nhiều electron hơn và những chỗ ít electron hơn, và nước đáp lại từng chỗ một.

Vậy chương trình cần một lỗ hổng có hình của phân tử. Cách làm thường dùng rất đơn giản. Đặt một quả cầu quanh mỗi hạt nhân, với bán kính tuỳ theo nguyên tố. Chỗ nào hai quả cầu chồng lên nhau thì bỏ vách ngăn giữa chúng đi. Còn lại là một lỗ hổng duy nhất có những chỗ phồng.

::: figure fig:sur-hole-of-a-molecule {fig=q2-08-hole-of-a-molecule width=1 interactive=hole-of-a-molecule}
Ethanol và lỗ hổng của nó. Chín quả cầu chồng lên nhau, và chất lỏng trơn bắt đầu từ phần thành còn lại. Hãy xoay nó: chỗ phồng của các nguyên tử hydrogen thì nhỏ, còn nguyên tử oxygen nằm sát dưới thành.
:::

Các bán kính này lại là những con số được chọn, như ở @sec:sur-radius. Trong nước, mô hình SMD lấy 120 pm cho hydrogen, 152 pm cho oxygen và 185 pm cho carbon [@marenich2009; @sun2026]. Người ta chỉnh chúng cho đến khi nhiều năng lượng tính ra khớp với năng lượng đo được.

::: example ex:sur-hole (Lỗ hổng của ethanol lớn bao nhiêu?)
*Chín quả cầu với các bán kính này chồng lên nhau. Lỗ hổng chiếm bao nhiêu chỗ, và còn lại bao nhiêu phần thành?*

*Trước hết hãy cộng các quả cầu.* Hai của carbon, một của oxygen, sáu của hydrogen: $2 \times 0{,}0265 + 0{,}0147 + 6 \times 0{,}0072 = \qty{0.111}{nm^3}$.

*Bây giờ mỗi chỗ chỉ đếm một lần.* Đây là việc của máy tính: ném các điểm vào một cái hộp rồi đếm những điểm nằm trong ít nhất một quả cầu. Được 0,057 nm³, một nửa của tổng. Trong diện tích thành của chín quả cầu, còn lại 36 phần trăm.

*So sánh.* Một mol lỗ hổng như thế chiếm 34 cm³. Một mol ethanol lỏng chiếm 58 cm³. Các phân tử trong chất lỏng để hở những khe giữa chúng, nên lỗ hổng phải nhỏ hơn.
:::

::: definition def:sur-continuum (Mô hình dung môi liên tục) {concept=continuum-solvation lean="none: một định nghĩa, không có gì để chứng minh"}
Trong **mô hình dung môi liên tục**, dung môi không có phân tử. Nó là một môi trường trơn có hằng số điện môi tương đối $\varepsilon_\mathrm{r}$, lấp đầy mọi chỗ ở ngoài một lỗ hổng. Phân tử nằm trong lỗ hổng và được tính như trước, còn các điện tích của phân tử và phần đáp lại của môi trường tác dụng lên nhau.
:::

Bạn cũng sẽ gặp các tên *implicit solvent* (dung môi ẩn) và *PCM*, viết tắt của polarizable continuum model. SMD là một thành viên của họ này, và chữ D là density, mật độ: mô hình lấy cả đám mây của phân tử, chứ không lấy mỗi nguyên tử một điện tích [@marenich2009].

## Phần đáp lại nằm trên thành {#sec:sur-wall}

Môi trường trơn lấp đầy mọi chỗ bên ngoài. Làm sao chương trình ghi lại được nó? Không cần ghi. Ở xa thành, mỗi mẩu nhỏ của môi trường có bao nhiêu dương thì có bấy nhiêu âm. Chỉ ở thành mới có một loại nhô ra. Trước nguyên tử oxygen của ethanol, chỗ phân tử âm, thành nhận điện tích dương. Trước nguyên tử hydrogen của nhóm O-H, nó nhận điện tích âm. Vật lí nói rằng những điện tích này trên thành tác dụng lên phân tử giống hệt như cả môi trường.

Vì vậy chương trình phủ thành bằng các điểm rồi cho mỗi điểm một điện tích. PySCF bắt đầu với 302 điểm trên mỗi quả cầu [@sun2026]. Với ethanol, đó là 2718 điểm, và những điểm nằm trong một quả cầu bên cạnh thì bị bỏ đi. Còn lại khoảng một nghìn, mà một nghìn con số thì rẻ.

::: example ex:sur-wall (Cái thành quanh một quả cầu)
*Một ion chloride bán kính 181 pm nằm trong nước trơn. Thành mang điện tích nào, và từ đó bạn được năng lượng bao nhiêu?*

*Điện tích.* Ở rất xa, một điện tích trong nước tác dụng yếu hơn trong khoảng không 78,4 lần. Vậy ion và thành gộp lại phải trông như $-1/78{,}4$. Thành có phần còn lại, $+(1 - 1/78{,}4) = +0{,}987$ điện tích nguyên tố, trải đều.

*Lực hút.* Ion ở giữa và điện tích trên thành cách nhau 181 pm. Như vậy có
$$ \qty{-1389.4}{} \times \qty{0.987}{} \times \frac{100}{181} = \qty{-757.8}{kJ/mol}. $$

*Hoá đơn.* Số này gấp đôi kết quả của @ex:sur-chloride. Thành có điện tích chỉ vì các phân tử nước đã quay, và bắt chúng quay cũng tốn năng lượng. Hoá đơn bằng một nửa lực hút. Còn lại −378,9 kJ/mol, như trước.
:::

Con số một nửa này đúng nói chung. Trong mọi mô hình loại này, phần lợi bằng một nửa lực hút giữa phân tử và thành, vì nửa kia đã tiêu để tạo ra phần đáp lại. Hãy nhớ lại con số một nửa đầu tiên của chương, ở @der:sur-born. Vẫn là một nửa ấy, nhìn từ phía chất lỏng.

## Đám mây đáp lại {#sec:sur-answer}

Ở đây có một cái vòng ẩn. Đám mây của phân tử tạo ra các điện tích trên thành. Các điện tích này hút đám mây, nên đám mây dịch đi. Khi đó thành lại phải đổi theo. Bạn biết một chương trình làm gì với một cái vòng: nó đi vòng cho đến khi không còn gì thay đổi.

::: algorithm alg:sur-circle (Một phân tử trong môi trường trơn)
1. **Khoét lỗ hổng.** Đặt một quả cầu quanh mỗi hạt nhân, lấy phần thành còn lại rồi phủ nó bằng các điểm.
2. **Xuất phát.** Lấy đám mây của phân tử trong pha khí.
3. **Hỏi cái thành.** Từ các hạt nhân và đám mây, tính trường ở mỗi điểm và điện tích mà môi trường đặt ở đó.
4. **Dời đám mây.** Giải lại các orbital, có thêm lực hút của những điện tích trên thành.
5. **So sánh.** Năng lượng có thay đổi nhiều hơn mức bạn cho phép không? Nếu có thì trở lại bước 3 với đám mây mới.
6. **Trả tiền.** Bớt đi một nửa lực hút giữa phân tử và thành. So năng lượng này với năng lượng trong pha khí.
:::

Mỗi vòng của một phép tính bình thường vốn đã có những bước như vậy, và cái thành chỉ là một phần nhỏ của công việc. Vì thế mô hình này trở nên phổ biến. Nó chỉ đắt hơn pha khí một chút.

Đám mây làm gì? Hãy nhìn acetone, với liên kết đôi $\ce{C=O}$ của nó. (Acetone là một chất lỏng dễ bắt lửa [@pubchemacetone2026].)

Trong pha khí, nguyên tử oxygen có dư một chút electron. Cái thành trước mặt nó thành dương, và điều đó kéo thêm electron về nguyên tử oxygen. Vậy phân tử trong nước phân cực hơn trong pha khí. Môi trường bị phân tử phân cực hơn ấy phân cực mạnh hơn, rồi cả hai dừng lại ở một cân bằng mới.

Phân cực hơn bao nhiêu? Câu hỏi này dành cho một lần chạy, và lần chạy của chúng tôi chưa xong.

::: remark rem:sur-to-come (Những con số còn chưa đến)
Các lần chạy của chúng tôi cho chương này chưa kết thúc. Chúng sẽ cho các điện tích trên thành quanh ethanol, thay đổi của đám mây acetone, moment lưỡng cực của sáu phân tử ở cả hai nơi, và hai phần năng lượng của mười phân tử. Với các ion, chúng sẽ cho các cụm của @sec:sur-clusters và cả hai đường cong của @sec:sur-two-curves, còn với alanine là các năng lượng của @sec:sur-alanine. Đến lúc đó, ở những chỗ này bạn không thấy con số nào của chúng tôi. Chúng tôi để trống và không điền gì vào. Mọi con số của người khác trong chương này đều có nguồn ghi bên cạnh.
:::

Vì vậy, bảng điện tích của một phân tử trong pha khí không phải là bảng của chính phân tử ấy trong nước. Chương 9 cần điều này, vì một trường lực chỉ có *một* bộ điện tích cho mọi nơi.

## Những gì cái thành bỏ ra ngoài {#sec:sur-first-layer}

Bây giờ lấy methane. (Đó là một chất khí cháy được [@ukhsamethane2026].) Nó không có moment lưỡng cực, và electron của nó trải gần như đều. Cái thành hầu như không thấy gì để đáp lại, nên phần điện của năng lượng phải gần bằng không. Nhưng giá trị đo được không bằng không. Nó là +8,4 kJ/mol [@freesolvfile2017]. Methane không ưa vào nước, và mô hình điện không biết vì sao.

Còn thiếu ba thứ, và không thứ nào nói về $\varepsilon_\mathrm{r}$.

- **Lỗ hổng tốn tiền.** Các phân tử nước giữ lấy nhau. Muốn có chỗ, bạn phải kéo một số phân tử rời nhau ra hoặc ép chúng vào một trật tự chặt chẽ hơn. Điều này đẩy năng lượng lên.
- **Lực hút của mọi vật chất.** Electron của phân tử và electron của những phân tử nước gần nhất hút nhau, như ở @sec:ipr-more-than-field và ở Chương 3. Điều này kéo năng lượng xuống.
- **Lớp đầu tiên không phải môi trường trơn.** Liên kết hydrogen chỉ về một hướng. Các phân tử của lớp đầu tiên nằm theo một trật tự mà không hằng số điện môi nào mô tả được.

Cả ba đều xảy ra ở thành hoặc sát thành. Vậy nên mô hình cộng chúng theo cách rẻ nhất: mỗi loại nguyên tử một con số, nhân với diện tích mà nguyên tử ấy phơi ra trước chất lỏng. Trong SMD, các con số này được khớp. Không ai tính chúng ra từ các định luật vật lí.

::: law law:sur-two-parts (Hai phần của một tổng) {lean="none: nó nói các mô hình được dựng như thế nào"}
Một năng lượng hydrat hoá tính ra có hai phần. *Phần điện* đến từ các điện tích của phân tử và phần đáp lại của một môi trường trơn. *Phần lớp đầu* thay cho lỗ hổng, lực hút ở khoảng cách ngắn và trật tự của những phân tử gần nhất. Phần thứ nhất được tính từ đám mây, phần thứ hai được khớp với các giá trị đo.
:::

Phần thứ hai có một cái giá mà bạn nên biết. SMD được khớp với 2821 giá trị đo, trong đó 2346 giá trị thuộc về 318 phân tử trung hoà [@marenich2009]. Vậy khi nó cho đúng giá trị đo của một alcohol nhỏ, có thể nó đã gặp alcohol ấy từ trước. Đó là lí do tốt để dùng nó cho một alcohol khác. Đó không phải là một phép thử về vật lí.

## Ba cách đặt một phân tử vào nước {#sec:sur-three-ways}

Môi trường trơn là một trong ba cách. Bạn cũng có thể đặt vài phân tử nước thật quanh ion rồi tính tất cả bằng cùng một phương pháp lượng tử. Hoặc bạn có thể đổ đầy một cái hộp bằng các phân tử nước, để chúng chuyển động, rồi lấy trung bình.

::: figure fig:sur-three-ways {fig=q2-08-three-ways-to-put-water width=1}
Cùng một ion trong ba loại nước. Trái: một môi trường trơn. Giữa: vài phân tử, với môi trường trơn ở bên ngoài. Phải: một cái hộp đầy những phân tử đang chuyển động.
:::

Cách bên trái chỉ hỏi nước một câu: nước đáp lại một trường mạnh đến đâu? Cách ở giữa còn biết về liên kết hydrogen, nhưng chỉ với những phân tử bạn đặt vào, và bạn phải chọn chỗ cho chúng. Cách bên phải biết nhiều nhất và đắt nhất. @sec:sur-hydrogen-bond-lost đi theo cách ở giữa, còn Q5 đi theo cách bên phải.

::: figure fig:sur-check-name-the-part {fig=q2-08-check-name-the-part width=1}
Sáu câu về một phân tử trong nước. Mỗi câu thuộc về phần điện, về phần lớp đầu, hoặc không thuộc phần nào.
:::

::: check chk:a-hole-in-a-smooth-sea
1. Hãy phân loại sáu câu ở @fig:sur-check-name-the-part.
2. Tổng mọi điện tích trên thành quanh ethanol là bao nhiêu? Còn quanh một ion sodium?
3. Một chương trình tìm ra lực hút −64 kJ/mol giữa một phân tử và thành của nó. Phần điện của phần lợi lớn bao nhiêu, nếu đám mây không dịch đi?
4. Với methane và butane, phần điện gần bằng không. Vì sao giá trị đo được của cả hai đều dương?
5. Một người bạn đặt $\varepsilon_\mathrm{r} = 1$ ở phần điện và để nguyên phần lớp đầu. Với loại phân tử nào thì tổng hầu như không đổi?
:::
