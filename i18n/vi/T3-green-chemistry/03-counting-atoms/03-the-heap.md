---
title: Cái đống
source: content/T3-green-chemistry/03-counting-atoms/03-the-heap.md
source_hash: a54c893a
translator: agent:vi-2026-12
reviewed_by: ""
---

Người lái xe chở thùng rác không có phương trình. Ông có một cái cân. Cuối những năm 1980, một nhà hoá học đứng về phía ông và cân những gì cả nhà máy ném đi.

## Hãy cân phần ra đi {#sec:cta-weigh}

Roger Sheldon làm việc trong công nghiệp, và ông hỏi một câu đơn giản với hết quy trình này đến quy trình khác. Bao nhiêu kilôgam chất thải đi kèm một kilôgam sản phẩm? Ông công bố các câu trả lời năm 1992 [@sheldon2018].

::: definition def:cta-e-factor (Hệ số E) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hệ số E** (tiếng Anh: E factor) của một quy trình là khối lượng của toàn bộ chất thải chia cho khối lượng sản phẩm:
$$ E = \frac{m_\text{thải}}{m_\mathrm{P}}. $$ {#eq:cta-e-factor}
Chất thải là mọi thứ đi vào mà không nằm lại trong sản phẩm. Bên cạnh mỗi E phải ghi đã tính những gì: dung môi nào, nước nào.
:::

E không có đơn vị, vì nó là kilôgam chia cho kilôgam. Một quy trình hoàn hảo có E = 0. Phía trên thì không có điểm cuối. Và hãy để ý chiều của nó: với hiệu suất và mức tiết kiệm nguyên tử, ta muốn một số lớn, còn với E ta muốn một số nhỏ.

Muốn biết nó, bạn không cần nhìn vào thùng rác. Theo cân bằng vật chất (@eq:cta-in-out), chất thải là phần đi vào trừ sản phẩm. Với một bước, không tính dung môi và nước,
$$ E = \frac{m_\text{vào}}{m_\mathrm{P}} - 1 = \frac{1}{\mathrm{RME}} - 1. $$ {#eq:cta-e-and-rme}
Phản ứng ở đầu chương có $E = 1/0{,}38 - 1 = 1{,}63$.

::: example ex:cta-e-from-list (Tính E từ một danh sách)
Một ngày trong một nhà máy tự nghĩ ra. Đi vào: 120 kg chất phản ứng A, 45 kg chất phản ứng B, 6 kg một thứ muối để làm khô, 300 kg dung môi. Cuối ngày thu lại 270 kg dung môi. Đi ra: 90 kg sản phẩm. Hãy tìm E, có tính dung môi bị mất và không tính nước.

*Phép tính.* Dung môi bị mất là $300 - 270 = 30$ kg. Phần đã đi vào mà không trở lại là $120 + 45 + 6 + 30 = 201$ kg. Chất thải là $201 - 90 = 111$ kg, và
$$ E = \frac{111}{90} = \qty{1.2}{}. $$

*Nhìn lại.* Thứ muối làm khô không đứng trong phương trình nào. Nó không hề chạm vào liên kết nào, và mức tiết kiệm nguyên tử không thấy nó. Nhưng người ta phải mua nó, và nó nằm trong thùng rác. E thấy nó, vì E không hỏi lí do.
:::

::: figure fig:cta-heaps {fig=t3-03-heap-for-one-kilogram width=1}
Con số ấy nghĩa là gì. Bên cạnh mỗi ô vuông sản phẩm là đống của nó, tất cả vẽ theo một tỉ lệ. Ở E = 0,1 bạn phải tìm mới thấy cái đống. Ở E = 100 bạn phải tìm mới thấy sản phẩm.
:::

## Cái thang của các ngành {#sec:cta-ladder-of-branches}

Rồi Sheldon xếp thứ tự các nhà máy, không theo thứ chúng làm ra mà theo lượng chúng làm ra. Ông thấy một cái thang.

| Ngành | Sản phẩm mỗi năm, tấn | E |
| --- | ---: | ---: |
| Lọc dầu | 1 đến 100 triệu | dưới 0,1 |
| Hoá chất cơ bản | 10 000 đến 1 triệu | từ dưới 1 đến 5 |
| Hoá chất tinh | 100 đến 10 000 | 5 đến trên 50 |
| Thuốc | 10 đến 1000 | 25 đến trên 100 |

: Hệ số E theo ngành, từ Bảng 1 của [@sheldon2018]. Có tính dung môi bị mất, không tính nước. Chỗ nào không biết lượng dung môi mất đi, Sheldon lấy một phần mười lượng dung môi đã dùng.

::: figure fig:cta-ladder-of-e {fig=t3-03-ladder-of-e width=1}
Cũng bảng ấy trên thang logarit. Mỗi vạch sang phải là chất thải nhiều gấp mười lần. Một ngành càng làm ra ít thì với mỗi kilôgam càng ném đi nhiều.
:::

Hãy cẩn thận với các con số này. Chúng là những khoảng, và chúng đã cũ: phần lớn đến từ một cuộc kiểm kê cuối những năm 1980. Còn một phần mười lượng dung môi thì, theo chính lời Sheldon, có lẽ là quá dễ dãi. Vậy cái thang đúng về độ lớn. Nó không phải một bảng về các hãng ngày nay.

::: example ex:cta-ladder (Đống nào lớn hơn?)
Một nhà máy lọc dầu làm ra 10 triệu tấn nhiên liệu trong một năm với $E = 0{,}1$. Một hãng làm ra 100 tấn một loại thuốc trong một năm với $E = 60$. Ai ném đi nhiều hơn?

Hãy đoán trước. E của thuốc lớn gấp 600 lần. Vậy thì sao?

*Phép tính.* Chất thải của một năm là E nhân với sản phẩm.
$$ 10^7\ \text{t} \times \qty{0.1}{} = \qty{1000000}{}\ \text{t}, \qquad 100\ \text{t} \times 60 = 6000\ \text{t}. $$

*Nhìn lại.* Con số E nhỏ làm ra đống lớn, lớn gấp 170 lần. E là chất thải cho *một kilôgam*. Muốn biết đống của một ngành, bạn phải nhân với số kilôgam. Nếu muốn giúp một con sông, hãy nhìn cái đống. Nếu muốn biết ai làm việc kém, hãy nhìn E.
:::

::: figure fig:cta-small-e {fig=t3-03-small-e-large-heap width=1}
Cái thang với số tấn đứng bên cạnh. Dọc theo một nét đứt, chất thải của một năm như nhau. Chấm tròn là nhà máy lọc dầu của ví dụ, ô vuông là loại thuốc.
:::

## Vì sao thuốc đứng ở trên cùng {#sec:cta-why-medicines}

Nói rằng các nhà hoá học làm thuốc cẩu thả thì dễ. Họ không cẩu thả. Sau con số ấy có bốn lí do, và bạn gặp được cả bốn trong bất cứ phòng thí nghiệm nào.

::: figure fig:cta-why-medicines {fig=t3-03-why-medicines-waste width=1}
Bốn lí do cho một đống cao. Chỉ một lí do dính đến phản ứng.
:::

Thuốc có phân tử lớn, và phải qua nhiều bước mới tới. Mỗi bước có đống riêng, và ta sẽ cộng các đống ấy ở @sec:cta-add-the-steps. Thuốc phải tinh khiết, và mỗi lần làm sạch lại tốn dung môi. Người ta làm nó thành từng mẻ nhỏ trong một cái nồi dùng cho nhiều sản phẩm, và giữa các mẻ phải rửa nồi. Và nó phải sớm đến tay người bệnh. Khi một cơ quan đã cho phép một cách làm, muốn thay đổi thì phải có giấy tờ mới và phép thử mới. Vì thế một cách làm đủ tốt cho gam đầu tiên thường ở lại cho đến tấn đầu tiên [@sheldon2018].

Đây cũng là tin tốt. Một đống cao có bốn lí do thì có bốn chỗ để bắt đầu. Các Chương 4, 5 và 6 nhận phần dung môi, kim loại và năng lượng.

::: figure fig:cta-check-ladder {fig=t3-03-check-read-the-ladder width=1}
Hai nhà máy trên tấm bản đồ của số tấn và E, R là chấm tròn và S là ô vuông.
:::

::: check chk:cta-ladder (Tự kiểm tra)
1. Bạn xếp nhà máy R của @fig:cta-check-ladder vào ngành nào, và nhà máy S vào ngành nào? Hãy dùng cái bảng.
2. Trong một năm, nhà máy nào thải nhiều hơn, và nhiều gấp bao nhiêu lần?
3. E có thể nhỏ hơn 0 không? Với một phản ứng có mức tiết kiệm nguyên tử 90 phần trăm, E có thể bằng 0 không, nếu người ta bán sản phẩm phụ?
:::
