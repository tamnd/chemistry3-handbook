---
title: Phản ứng chậm
source: content/Q2-computational-chemistry/08-water-around-it/05-the-slow-reaction.md
source_hash: "2b272249"
translator: agent:vi-2026-12
reviewed_by: ""
---

Trở lại trang đầu: một phản ứng, nhanh trong pha khí và chậm trong nước. Trong mục này, bạn so hai đường cong, và tìm ra phần lớn chỗ khác nhau bằng hai quả cầu và một cây bút chì. Sau đó bạn thấy một phân tử có một hình dạng trong pha khí và một hình dạng khác trong nước.

## Hai đường cong của một phản ứng {#sec:sur-two-curves}

Trước hết chúng ta cần một chỗ đứng chung. Với pha khí, trang đầu cho một năng lượng, còn với nước là một năng lượng Gibbs. Giữa chúng có hai thứ. Một ion và một phân tử đến với nhau thì mất tự do, và điều này tốn năng lượng Gibbs trong bất cứ môi trường nào. Và điểm xuất phát có 1 mol/L mỗi thứ. Cả hai điều đều thuộc về các chất phản ứng, và hầu như không thuộc về chất lỏng. Vậy hãy so năng lượng với năng lượng, và chỉ hỏi chất lỏng thêm vào điều gì.

Chương trình làm như thế này. Nó lấy vài chỗ trên đường đi, từ hai chất phản ứng tự do đến ngọn đèo. Nửa đường còn lại là ảnh trong gương. Ở mỗi chỗ, nó giữ nguyên hình dạng và chỉ thay những gì bao quanh. Như vậy, hiệu giữa hai đường cong là chất lỏng chứ không là gì khác. Lần chạy của chúng tôi cho bảy chỗ chưa kết thúc (@rem:sur-to-come), nhưng bạn đã nói được nó phải cho thấy điều gì.

Hãy nhìn vào điểm xuất phát chứ đừng nhìn vào ngọn đèo. Nói "nước nâng ngọn đèo lên" thì dễ. Nhưng chẳng phân tử nước nào đẩy cái gì lên cả. Khi chất lỏng đến, đường cong nào cũng đi xuống. Ion tự do ở điểm xuất phát đi xuống nhiều nhất, còn ngọn đèo đi xuống ít hơn. Ngọn đồi cao thêm vì *thung lũng* trước mặt nó chìm xuống.

## Hai quả cầu nửa điện tích {#sec:sur-half-balls}

Vì sao ngọn đèo được lợi ít hơn? Bạn tìm ra được bằng quả cầu Born. Ở điểm xuất phát, cả điện tích nằm trên một nguyên tử chlorine. Trên ngọn đèo, nó được chia cho hai nguyên tử, đứng ở hai bên nguyên tử carbon.

::: example ex:sur-half-balls (Một trăm kilôjun bằng một cây bút chì)
*Hãy coi ngọn đèo là hai quả cầu 181 pm, mỗi quả mang nửa điện tích. Trên ngọn đèo, mỗi nguyên tử chlorine cách nguyên tử carbon 231,5 pm [@tiradorives2019]. Cặp này được lợi bao nhiêu trong nước, và nó khác một quả cầu mang cả điện tích bao nhiêu?*

*Một quả cầu với nửa điện tích.* Phần lợi đi theo *bình phương* của điện tích, nên nửa điện tích có một phần tư phần lợi: $378{,}9/4 = \qty{94.7}{kJ/mol}$. Hai quả có 189,5.

*Hai quả đẩy nhau.* Chúng cách nhau 463 pm. Trong khoảng không, hai nửa điện tích đẩy nhau với $1389{,}4 \times 0{,}25 \times 100/463 = \qty{75.0}{kJ/mol}$. Trong nước, 98,7 phần trăm của số này biến mất, tức là 74,1.

*Gộp lại.* $189{,}5 + 74{,}1 = \qty{263.6}{kJ/mol}$.

*Chỗ khác nhau.* Điểm xuất phát được lợi 378,9 và ngọn đèo 263,6. Vậy nước làm ngọn đồi cao thêm 115 kJ/mol.
:::

Ngọn đồi đo được trong nước cao 111 kJ/mol, còn bạn vừa tìm ra một bước 115 từ kích thước của một nguyên tử chlorine và độ dài của một liên kết bị kéo giãn. Lần này cũng may mắn khá nhiều, vì chúng ta lấy một quả cầu thô, và một con số là năng lượng còn con số kia là năng lượng Gibbs. Nhưng *độ lớn* của hiệu ứng thì không phải may mắn. Nửa điện tích ở hai chỗ được lợi ít hơn cả điện tích ở một chỗ, vì phần lợi đi theo bình phương.

Đây là @law:ipr-charge-types từ O3, giờ có kilôjun trong đó. Điện tích trải ra trên đường lên thì làm phản ứng chậm đi trong nước. Điện tích hiện ra trên đường lên thì làm nó nhanh hơn.

Còn một chất lỏng nằm giữa pha khí và nước thì sao? Theo @law:sur-half, phần lớn thay đổi phải có mặt từ sớm.

::: figure fig:sur-solvents-in-a-row {fig=q2-08-solvents-in-a-row width=1}
Trong một chất lỏng trơn, ngọn đèo cao hơn trong pha khí bao nhiêu? Đường này thuộc về hai quả cầu nửa điện tích của @ex:sur-half-balls, và các điểm là bốn hằng số điện môi.
:::

@fig:sur-solvents-in-a-row nói là đúng. Với $\varepsilon_\mathrm{r} = 2$, ngọn đèo đã cao hơn trong pha khí 58 kJ/mol, một nửa việc nước làm. Với 20 là 111, và cả quãng dài từ 20 đến 78 chỉ thêm 4 nữa. Vậy theo quả cầu, bước từ pha khí vào một dung môi kém cũng lớn bằng bước từ đó vào nước. Một alcohol thật còn cho ion những liên kết hydrogen, và quả cầu không biết gì về chúng.

## Xuống đến tốc độ {#sec:sur-rate}

::: example ex:sur-slow (Bốn mươi ngày)
*Trong nước, năng lượng Gibbs hoạt hoá đo được là 26,6 kcal/mol [@tiradorives2019]. Phản ứng nhanh bao nhiêu ở 25 °C với chloride 1 mol/L?*

*Theo đơn vị của chúng ta.* $26{,}6 \times 4{,}184 = \qty{111.3}{kJ/mol}$.

*Công thức Eyring* (@law:pas-eyring): $k_\mathrm{B}T/h = \qty{6.21e12}{s^{-1}}$, và
$$ k = \qty{6.21e12}{} \times \mathrm{e}^{-\qty{111.3}{}/\qty{2.479}{}} = \qty{2.0e-7}{}\ \text{L/(mol s)}. $$

*Chu kì bán huỷ.* Khi có nhiều chloride, các phân tử biến mất theo $k \times \qty{1}{mol/L}$, nên
$$ t_{1/2} = \frac{\qty{0.693}{}}{\qty{2.0e-7}{s^{-1}}} = \qty{3.5e6}{s}, $$
tức là 40 ngày. Và cuối cùng bạn thấy đúng thứ bạn có lúc đầu. Chỉ một nguyên tử được đánh dấu mới cho thấy điều đó.
:::

Một sai số 5,7 kJ/mol ở ngọn đồi biến con số này thành 4 ngày hoặc 400 ngày. Ngọn đồi của một phép tính tốt đến đâu? @sec:sur-trust có một câu trả lời đã làm chính các tác giả ngạc nhiên.

## Mỗi nơi một hình dạng {#sec:sur-alanine}

Cho đến giờ, hình dạng trong pha khí và trong nước là một. Với các phân tử nhỏ và cứng, đó không phải là ý tồi. Bây giờ hãy lấy alanine, amino acid có một nhóm methyl. Ở B1, bạn đã đọc rằng trong nước nó là một cặp điện tích: proton của nhóm $\ce{COOH}$ nằm trên nguyên tử nitrogen (@def:ami-zwitterion).

Cái gì giữ hai điện tích ấy? Trong khoảng không, chỉ có chúng giữ nhau. Proton chỉ cách nhóm $\ce{COO-}$ một bước ngắn, và khi nó trở về thì cả hai điện tích không còn nữa. Trong nước, mỗi điện tích có phần đáp lại riêng của chất lỏng. Với glycine, amino acid nhỏ nhất, dạng có hai điện tích nằm *thấp hơn* dạng kia 30,4 kJ/mol trong nước [@zwitterion2005]. Với alanine, lần chạy của chúng tôi sẽ cho các con số, ở cả hai môi trường (@rem:sur-to-come).

Bây giờ hãy nghĩ đến việc tìm hình dạng tốt nhất. Một chương trình đi theo độ dốc trong khoảng không chỉ cảm thấy lực hút giữa hai điện tích. Nó có thể đưa proton trở về, và khi đó nó báo một phân tử không có điện tích, dù bạn đã bắt đầu với dạng kia. Trong kết quả in ra không có gì sai. Cái sai là câu hỏi.

::: law law:sur-shape-too (Hình dạng trong nước thì tìm trong nước) {lean="none: một quy tắc cẩn thận, kèm ví dụ"}
Nếu một phân tử có thể uốn cong, hoặc nếu một proton có thể đổi chỗ, hãy tìm hình dạng ngay trong môi trường mà bạn hỏi đến. Một hình dạng từ pha khí có thể là hình dạng kém trong nước, hoặc không tồn tại ở đó. Chiều ngược lại cũng đúng.
:::

Ngày nay việc này tốn ít. Một chương trình có thể đi theo độ dốc của năng lượng khi có môi trường bao quanh phân tử, và khi đó cả Chương 4 dùng được như trước. Cái thật sự tốn là một cuộc tìm kiếm thứ hai trên mọi hình dạng (Chương 7), vì thứ tự của các thung lũng cũng có thể thay đổi.

## Tin được đến đâu {#sec:sur-trust}

Hãy tổng kết những gì chương này tìm ra, mỗi loại câu trả lời kèm một thanh sai số.

::: figure fig:sur-how-far {fig=q2-08-how-far-to-trust width=1}
Thanh sai số của một môi trường trơn cho bốn loại câu hỏi, tính bằng kJ/mol. Phía dưới, cùng thang ấy: một thừa số mười trong hằng số cân bằng đáng giá bao nhiêu.
:::

- **Một phân tử nhỏ trung hoà trong nước:** 2,5 đến 4 kJ/mol theo các tác giả của SMD. Các tham số được khớp với những phân tử như thế. Với một phân tử thuộc loại khác, không ai hứa với bạn điều gì.
- **Một ion đứng riêng:** khoảng 17 kJ/mol. Chính các giá trị đo cũng khác nhau tới 36 kJ/mol giữa hai bộ số liệu.
- **Hiệu giữa hai ion giống nhau, hoặc hai phân tử giống nhau:** tốt hơn nhiều, vì cùng một sai số đứng ở cả hai bên.
- **Một phản ứng trong đó điện tích di chuyển:** hãy hỏi nhiều hơn một phương pháp.

Dòng cuối có một câu chuyện. Phản ứng của chương này đã được tính đi tính lại với một hộp nước, từ năm 1984. Ngọn đồi đo được là 26,6 kcal/mol. Phép tính đầu tiên, với một bộ hàm nhỏ và nước bằng quả cầu và lò xo, cho 26,3 ± 0,5. Năm 2019, cũng nhóm ấy lấy một phương pháp lượng tử tốt hơn, với một tỉ lần tính, và được 38,3 ± 0,4 [@tiradorives2019]. Phương pháp tốt hơn cho câu trả lời tệ hơn, lệch 49 kJ/mol. Vì sao? Nó đặt −0,57 điện tích nguyên tố lên mỗi nguyên tử chlorine trên ngọn đèo, còn một công thức cũ hơn thì đặt −0,75. Ít điện tích ở hai đầu hơn nghĩa là các liên kết hydrogen từ nước yếu hơn, và chỗ khác ấy đáng giá 44 kJ/mol. Các tác giả viết rằng cải thiện một phần của một phương pháp như vậy không bảo đảm kết quả tốt hơn. Và hãy xem thanh sai số ± 0,4 nói gì. Nó nói câu trả lời dịch đi bao nhiêu nếu bạn chạy lại đúng cái hộp ấy. Nó không nói cái hộp cách cái cốc bao xa.

::: figure fig:sur-check-faster-or-slower {fig=q2-08-check-faster-or-slower width=1}
Ba phản ứng, mỗi phản ứng có điểm xuất phát và ngọn đèo của nó. Các đám mây cho thấy điện tích nằm ở đâu.
:::

::: check chk:the-slow-reaction
1. Với mỗi phản ứng ở @fig:sur-check-faster-or-slower: nước làm nó nhanh hơn hay chậm hơn trong pha khí, và vì sao?
2. Ở @ex:sur-half-balls, hai nửa điện tích đẩy nhau. Vì sao lực đẩy này *giúp* ngọn đèo trong nước?
3. Một lần chạy trong nước dùng hình dạng từ pha khí và thấy alanine có hai điện tích nằm cao hơn dạng không có điện tích. Bạn hỏi điều gì trước tiên?
4. Hai chương trình cho 105 ± 1 và 125 ± 1 kJ/mol cho cùng một ngọn đồi. Cả hai thanh sai số có thể đều trung thực không?
:::
