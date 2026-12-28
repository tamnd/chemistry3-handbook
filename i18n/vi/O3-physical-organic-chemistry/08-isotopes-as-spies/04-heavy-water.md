---
title: Nước nặng
source: content/O3-physical-organic-chemistry/08-isotopes-as-spies/04-heavy-water.md
source_hash: 0354663d
translator: agent:vi-2026-12
reviewed_by: ""
---

Có một cách rẻ để đưa deuterium vào một phản ứng: cho nó chạy trong nước nặng. Bạn không phải điều chế phân tử đánh dấu nào, bạn chỉ đổi cái chai. Vì thế phép thử này có mặt trong nhiều bài báo. Nó cũng là phép thử hay bị đọc sai nhất, vì nó làm thay đổi nhiều hơn một thứ.

::: definition def:kie-solvent (Hiệu ứng đồng vị của dung môi) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hiệu ứng đồng vị của dung môi (solvent isotope effect)** là hằng số tốc độ trong nước thường chia cho hằng số tốc độ trong nước nặng, $k_{\ce{H2O}}/k_{\ce{D2O}}$.
:::

## Cái gì đổi chỗ {#sec:kie-exchange}

Nước nặng, $\ce{D2O}$, là nước có hai nguyên tử deuterium. Nó không có tính phóng xạ, và nó gây hại cho động vật và thực vật khi thay chỗ một phần lớn lượng nước của chúng [@wikipediaheavywater2026]. Đặt lên cân, nó nặng hơn nước 11 phần trăm (@sec:hyd-heavy-water).

Hãy cho một chất đường hoặc một amine vào đó. Chỉ trong chốc lát, mọi nguyên tử hydrogen trên oxygen và nitrogen đã đổi chỗ với deuterium, vì những proton như thế lúc nào cũng qua lại giữa các phân tử (@sec:exh-swap). Các nguyên tử hydrogen trên carbon thì ở lại (@fig:kie-exchange). Vậy cái chai đã đánh dấu cùng một lúc ba loại chỗ: chính nước, mọi liên kết O−H và N−H trong phân tử của bạn, và acid hoặc base mà bạn đã cho vào.

::: figure fig:kie-exchange {fig=o3-08-heavy-water-exchanges width=1}
Glucose trong nước nặng. Năm nguyên tử hydrogen trên oxygen đã thành deuterium. Bảy nguyên tử trên carbon vẫn như trước.
:::

Một con số từ nước nặng trả lời câu hỏi "trong tất cả những thứ ấy, có thứ nào có tác dụng không?" Nó không nói đó là thứ nào.

## Lại là glucose {#sec:kie-glucose-water}

Các vòng của glucose mở ra và đóng lại trong nước mà không cần giúp, và nhanh hơn khi có acid hoặc base. Năm 1967, hai nhà hoá học đã tập hợp những gì mà các số đo cũ cho biết ở 20 °C [@isbell1967].

| Ai mở vòng | $k_{\ce{H2O}}/k_{\ce{D2O}}$ |
| ------------------------ | ------ |
| riêng nước | 3,87 |
| acid, $\ce{H3O+}$ hoặc $\ce{D3O+}$ | 1,39 |
| base, $\ce{HO-}$ hoặc $\ce{DO-}$ | 1,83 |

Với hàng đầu, một nhóm sau này tìm được 2,97 ± 0,09, ở 25 °C và khi trong nước có một phần mười là một alcohol [@lewis2006]. Bạn thấy một điều kiện có thể làm được nhiều đến đâu. Nhưng cả hai con số nói cùng một điều: có một proton chuyển động trên đèo. Một proton O−H phải rời khỏi nguyên tử oxygen thứ nhất, và một proton khác phải đến nguyên tử oxygen nằm trong vòng. Nước làm được cả hai việc.

Số 3 là hiệu ứng của một proton có tác dụng vừa phải, hay của nhiều proton có tác dụng nhỏ?

## Nhiều proton, một con số {#sec:kie-many}

Nếu có nhiều proton chuyển động trên một ngọn đèo, mỗi proton mang theo thừa số của mình, và các thừa số nhân với nhau. Vậy 2,97 có thể là một proton với 2,97. Nó có thể là hai proton, mỗi proton 1,72, vì $1{,}72^2 = 2{,}97$. Nó có thể là ba proton, mỗi proton 1,44 (@fig:kie-many).

::: figure fig:kie-many {fig=o3-08-many-protons-one-number width=0.9}
Ba con đường đến cùng một con số. Độ cao của mỗi bậc là một thừa số. Con số ở cuối không cho bạn biết đã có bao nhiêu bậc.
:::

Có một mẹo đôi khi giúp được. Đừng lấy nước nặng nguyên chất. Hãy trộn nước thường và nước nặng theo nhiều tỉ lệ, rồi đo tốc độ trong mỗi hỗn hợp. Giả sử một nửa số hydrogen là deuterium. Nếu chỉ có *một* proton có tác dụng, một nửa số phân tử qua đèo với H ở đó và một nửa với D. Tốc độ nằm đúng chính giữa hai đầu, và đồ thị của tốc độ theo phần nước nặng là một đường thẳng. Nếu có *hai* proton có tác dụng, chỉ một phần tư số phân tử có H ở cả hai chỗ. Tốc độ thấp hơn điểm chính giữa, và đường ấy võng xuống (@fig:kie-parts).

::: figure fig:kie-parts {fig=o3-08-add-heavy-water-by-parts width=0.9}
Một mô hình. Tốc độ theo phần nước nặng khi một, hai hoặc ba proton như nhau cùng chia một hiệu ứng 2,97. Khác biệt lớn nhất ở gần chính giữa.
:::

Với phần deuterium $n$ và với những proton mà mỗi proton có hiệu ứng $K_1$, mô hình nói rằng
$$\frac{k_n}{k_0} = \left(1 - n + \frac{n}{K_1}\right)^{m},$$ {#eq:kie-parts}
trong đó $m$ là số proton và $K_1^m$ là toàn bộ hiệu ứng.

Hãy nhìn hình ấy bằng con mắt của người phải đo nó. Ở chính giữa, ba đường nằm ở 0,67; 0,62 và 0,61. Muốn phân biệt một proton với hai, bạn cần đo tốc độ sai không quá khoảng 3 phần trăm. Muốn phân biệt hai với ba, bạn sẽ cần sai không quá một phần trăm. Vậy một đường thẳng là bằng chứng tốt cho một proton, còn một đường võng nói "nhiều hơn một". Hiếm khi nó nói được là bao nhiêu. Nhóm sau này đã làm việc ấy với glucose. Đường của họ võng, và họ nói "ít nhất là hai" [@lewis2006].

## Khi nước nặng lại nhanh hơn {#sec:kie-faster}

Nhiều phản ứng có acid chạy *nhanh hơn* gấp hai hoặc ba lần trong nước nặng [@wikipediaisotopeeffect2026]. Ở đó không có liên kết nào với deuterium đứt dễ hơn. Nguyên nhân nằm sớm hơn một giai đoạn. Trước tiên, một proton nhảy lên phân tử, rất nhanh, tới rồi lui, và sau đó phân tử có thêm proton ấy mới phản ứng chậm. Deuterium chuộng liên kết cứng hơn trong hai liên kết, vì ở đó hai tầng nằm xa nhau hơn. Các liên kết trong $\ce{D3O+}$ là những liên kết mềm. Vậy trong nước nặng, vào mỗi lúc, có *nhiều* phân tử mang thêm hạt ấy hơn. Giai đoạn chậm có nhiều nguyên liệu hơn để làm việc.

Vậy một hiệu ứng nghịch trong nước nặng là dấu hiệu của một cân bằng nhanh đứng trước giai đoạn chậm. Bạn đã thấy cách suy luận này ở Chương 7, khi một độ dốc bằng 0 hình thành từ hai nửa.

Vậy sau một thí nghiệm trong nước nặng, bạn có thể viết gì? Câu này thì chắc chắn: "Có một thứ gì đó trao đổi được có tác dụng trên đường lên đến đèo." Muốn nói nhiều hơn, bạn cần một thí nghiệm thứ hai.

::: check chk:kie-solvent
1. @fig:kie-check-solvent có ba đồ thị của tốc độ theo phần nước nặng. Mỗi đồ thị nói gì về số proton?
2. Một phản ứng có $k_{\ce{H2O}}/k_{\ce{D2O}} = 1{,}0$. Có phải không proton nào chuyển động không?
3. Hai proton có hiệu ứng 2,0 và 1,5 thì toàn bộ hiệu ứng lớn bao nhiêu?
4. Những nguyên tử hydrogen nào của ethanol, $\ce{CH3CH2OH}$, đổi chỗ trong nước nặng?
:::

::: figure fig:kie-check-solvent {fig=o3-08-check-solvent-effect width=1}
Ba đồ thị mô hình cho @chk:kie-solvent. Các điểm có sai số 2 phần trăm.
:::
