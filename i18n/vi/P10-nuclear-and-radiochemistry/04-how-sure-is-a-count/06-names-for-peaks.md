---
title: Tên cho các đỉnh
source: content/P10-nuclear-and-radiochemistry/04-how-sure-is-a-count/06-names-for-peaks.md
source_hash: 010bfefd
translator: agent:vi-2026-12
reviewed_by: ""
---

Một tiếng lách tách không có tên. Với caesium (xesi) hay với kali, nó nghe như nhau. Khi thay cái ống bằng một tinh thể, mỗi tiếng có thêm độ lớn, và cùng với độ lớn thì cái tên đến.

## Phân loại các tia {#sec:sur-sort-rays}

Sau một phân rã, nhiều hạt nhân còn thừa năng lượng, và chúng cho đi phần thừa ấy dưới dạng tia gamma. Các năng lượng là những bậc cố định, như nhau với mọi hạt nhân cùng loại (@fig:sur-lines cho thấy vài bậc). Một tinh thể germanium (gecmani) biến năng lượng của một tia thành một xung điện. Xung lớn nghĩa là nhiều năng lượng. Một máy tính nhỏ xếp các xung vào những ô hẹp, và sau một giờ thì các ô cho thấy một bức hình.

::: definition def:sur-gamma-spectrum (Phổ gamma) {lean="none: một cách xếp các số đếm"}
Một **phổ gamma** cho biết, với từng năng lượng $E$, có bao nhiêu tia gamma đã trao năng lượng ấy cho tinh thể. Năng lượng được cho bằng kilôelectronvôn, keV.
:::

::: figure fig:sur-soil {fig=p10-04-soil-spectrum width=1}
Tia gamma từ đất trong một tinh thể germanium, một mô hình từ chương trình của chính chúng tôi với các vạch lấy từ bảng. Các chữ cái đánh dấu bảy đỉnh cho bài thực hành ở Mục 4.8. Thang của số đếm đi theo luỹ thừa của mười.
:::

Mỗi ô trong @fig:sur-soil là một số đếm, và mỗi số có độ không chắc $\sqrt{n}$ của nó. Vì vậy sườn dốc lởm chởm đến thế ở đầu bên phải, nơi một ô chỉ có vài tiếng. Mọi điều trong các Mục 4.1 đến 4.4 đều đúng cho từng ô.

## Một vạch, ba nét {#sec:sur-three-features}

Caesium-137 phóng ra một tia gamma mạnh, 661,7 keV. (Nói cho đúng thì con của nó, barium-137 (bari), phóng ra tia ấy, trong vòng vài phút.) Bạn sẽ chờ thấy một đỉnh và không gì khác. Tinh thể lại cho thấy nhiều hơn.

::: figure fig:sur-one-line {fig=p10-04-one-line-three-features width=1}
Những gì một tinh thể cho thấy với các tia có cùng một năng lượng, 661,7 keV. Phần sườn được tính cho một lần va vào một electron, không có độ nhiễu của việc đếm.
:::

- *Đỉnh.* Toàn bộ năng lượng ở lại trong tinh thể. Chỉ phần này mang cái tên.
- *Sườn.* Tia đã va vào một electron, trao cho nó một phần năng lượng, rồi bay ra ngoài. Nó trao bao nhiêu là tuỳ vào góc, nên mọi giá trị nhỏ hơn đều có mặt.
- *Mép.* Electron nhận được nhiều nhất khi tia bật thẳng trở lại. Với 661,7 keV, đó là 477,3 keV. Giữa mép và đỉnh thì có rất ít.

Chương 5 kể điều gì xảy ra trong một lần va như thế. Ở đây chỉ một hệ quả là quan trọng: *mỗi vạch mạnh lót một cái sườn bên dưới mọi vạch nằm bên trái nó.* Cái sườn này là một số đếm nền do chính mẫu tạo ra, và không lớp sắt nào ngăn được nó. Một đỉnh yếu ở năng lượng thấp có thể chìm trong đó.

Vậy người ta đo một đỉnh như đo mọi thứ khác trong chương này. Đếm những gì có ở đó, trừ đi những gì sẽ có ở đó khi không có đỉnh, và mang theo cả hai độ không chắc.

::: example ex:sur-peak-area (Diện tích của đỉnh D)
*Câu hỏi.* Đỉnh D trong @fig:sur-soil nằm ở 609 keV. Chín ô từ 605 đến 613 keV chứa 1986 tiếng. Tám ô bên trái và tám ô bên phải chúng chứa tất cả 1678 tiếng. Bao nhiêu tiếng thuộc về đỉnh?

*Phần nền bên dưới.* Mười sáu ô chứa 1678. Chín ô của cùng phần nền ấy chứa $1678 \times 9/16 = 944$.

*Đỉnh.* $1986 - 944 = 1042$ tiếng.

*Độ không chắc.* Hai bên có độ không chắc $\sqrt{1678} = 41$, và với chín ô thì đó là $41 \times 9/16 = 23$. Vậy $u = \sqrt{1986 + 23^2} = 50$. Diện tích là $1042 \pm 50$.

*Nhìn lại.* Căn của 1042 sẽ là 32, và như thế là đẹp quá mức. Gần một nửa số tiếng trong cửa sổ đến từ phần nền, và chúng mang theo độ không chắc của chúng.
:::

## Một cái tên cần hai vạch {#sec:sur-one-name}

Bây giờ hãy lấy một danh sách và so. Trong các bảng có hàng nghìn vạch, mà một tinh thể chỉ tách được hai vạch khi chúng cách nhau hai hay ba keV. Vì vậy một chỗ trên thang thường hợp với vài nuclit. Khi ấy thì sao?

::: figure fig:sur-lines {fig=p10-04-list-of-lines width=1}
Mười hai vạch gamma mà bạn gặp trong đất, kèm số tia cho mỗi trăm phân rã [@iaealivechart2026]. Màu cho biết những vạch nào thuộc cùng một nuclit.
:::

Nhiều nuclit có hơn một vạch mạnh. Nếu có chì-214 ở đó, bạn phải thấy cả 295 *lẫn* 352 keV, và với tỉ số đúng. Một vạch thứ hai ở đúng chỗ của nó là một bằng chứng mà bạn đòi được. Nếu nó vắng mặt, tuy đáng lẽ phải lớn hơn $L_\mathrm{D}$, thì cái tên đã sai.

::: example ex:sur-second-line (Có phải bismuth-214 không?)
*Câu hỏi.* Đỉnh D nằm ở 609 keV. Với chỗ này, danh sách cho bismuth-214 (bitmut). Ta thử được điều gì?

*Vạch thứ hai.* Bismuth-214 còn có một vạch ở 1120,3 keV với 14,9 tia cho mỗi trăm phân rã, so với 45,4 ở 609,3 keV. Nếu tinh thể nhìn cả hai rõ như nhau, diện tích thứ hai sẽ là $1042 \times 14{,}9/45{,}4 = 342$ tiếng. Một tinh thể nhìn các tia năng lượng cao kém hơn, nên ta chờ thấy ít hơn.

*Nhìn thử.* Ở 1120 keV, phổ cho $201 \pm 26$ tiếng. Vạch ấy có ở đó, và nó nhỏ hơn 342 một ít, đúng như ta chờ. Một vạch thứ ba ở 1764,5 keV cho $152 \pm 15$. Cái tên đứng vững.

*Nhìn lại.* Một vạch cho ta một ý, và vạch thứ hai đã có thể giết chết ý ấy. Việc nó không giết đáng giá hơn mười lần nhìn vào vạch thứ nhất.
:::

Hai nuclit của chúng ta không cho bạn bằng chứng ấy. Kali-40 và caesium-137 mỗi thứ chỉ có một vạch mạnh. Tên của chúng dựa vào một điều yếu hơn: không nuclit nào khác có khả năng nằm trong mẫu lại có vạch ở đó. Đó là một lí do tốt, nhưng hãy nói nó ra. *Một cái tên từ một vạch là một cái tên kèm điều kiện.*

::: pitfall pit:sur-daughters (Vạch ấy có thể thuộc về một đứa con)
Sách và báo cáo viết "radium-226 (rađi) trong đất: 609 keV". Nhưng vạch này đến từ bismuth-214, bốn bước xa hơn trong chuỗi. Nó chỉ đại diện cho radium nếu dọc đường không mất gì, mà một trong các bước ấy là radon (rađon), một chất khí. Trước khi dùng vạch này cho radium, phòng thí nghiệm đóng mẫu vào một hộp kín và đợi khoảng một tháng. Đến lúc đó mẹ và các con đi đều bước (Chương 3).
:::

## Mắt phải tinh đến đâu? {#sec:sur-sharp-eye}

Germanium phải được làm lạnh bằng nitơ lỏng, và nó đắt. Một tinh thể sodium iodide làm việc được trong phòng ấm, nhưng kém sắc nét hơn. Đỉnh của nó ở 662 keV rộng khoảng 80 keV, còn với germanium là khoảng 2 keV [@wikipediagammaspectroscopy2026]. Trong một phổ như thế, 583, 609 và 662 keV của mẫu đất của chúng ta nhoè vào nhau thành một ngọn đồi. Bạn thấy là có gì đó, nhưng không thấy đó là ai.

Đây là cùng một câu chuyện như trong @fig:sur-two-hills. Hai ngọn đồi phân biệt được khi khoảng cách của chúng lớn so với bề rộng của chúng. Bạn có thể đợi thêm nhiều tiếng lách tách, hoặc bạn có thể làm cho các ngọn đồi hẹp lại. Với đất và rất nhiều vạch của nó, ngọn đồi hẹp thắng. Với một nguồn đơn lẻ đã biết tên, tinh thể trong phòng ấm làm được việc, và nó bắt được nhiều tia hơn.

::: check chk:sur-names-for-peaks
1. Nếu thay caesium-137 bằng một nguồn có vạch ở 1000 keV, bạn vẫn thấy hai nét nào của @fig:sur-one-line? Chúng có dời chỗ không?
2. Trong một phổ có một đỉnh ở 583 keV. Bạn tìm vạch thứ hai nào, và ở đâu?
3. Cửa sổ của một đỉnh chứa 500 tiếng, và phần nền bên dưới là 460 với độ không chắc 15. Có đỉnh nào không?
4. Vì sao về nguyên tắc, tên của đỉnh ở 1461 keV kém chắc hơn tên của đỉnh ở 609 keV?
:::
