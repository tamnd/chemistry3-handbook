---
title: Một dòng cho mọi hỗn hợp
source: content/A1-quantitative-analysis/04-speciation/04-one-line-for-every-mixture.md
source_hash: 25fdf49f
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhiều sách giáo khoa có một trang đầy công thức tính pH: một cho acid yếu, một cho muối của nó, một cho dung dịch đệm, một cho dạng ở giữa, một cho hai acid cùng nhau. Mỗi công thức có điều kiện riêng, in bằng chữ nhỏ. Người ta học chúng cho một kì thi và quên sau một tuần.

Bạn cần một dòng. Đó là cân bằng điện tích, trong đó mọi thứ được viết theo pH.

## Cái dòng ấy {#sec:spc-line}

Hãy ghép các kết quả của mục trước lại. Điện tích âm của một acid là $\bar{z}\,c_\mathrm{T}$, và $\ce{OH-}$ là $K_\mathrm{w}/h$. Với citric acid và có sodium trong nước,
$$ [\ce{Na+}] + h = \bar{z}(h)\,c_\mathrm{T} + \frac{K_\mathrm{w}}{h} . $$ {#eq:spc-line}

Thêm acid nữa? Mỗi acid mang $\bar{z}\,c_\mathrm{T}$ của mình vào bên phải. Chloride? Nó cũng đứng bên phải, với nồng độ của chính nó. Một acid mà dạng đủ proton đã mang điện, như $\ce{NH4+}$? Khi đó phần điện tích của nó là $(1 - \bar{z})\,c_\mathrm{T}$, ở bên trái. Bạn viết ra những gì có trong cốc, mỗi thứ kèm điện tích của nó, và còn lại một ẩn: $h$. Tập F1 đã làm như thế với nước cốt chanh (@der:num-charge-balance). Ở đây nó trở thành một dụng cụ cho mọi hỗn hợp acid, base và muối.

::: check chk:spc-write-lines
Hãy viết dòng ấy cho mỗi dung dịch sau. Đừng giải nó.

1. Acetic acid 0,10 mol/L.
2. Sodium acetate 0,10 mol/L.
3. Ammonium chloride 0,10 mol/L.
4. Acetic acid và citric acid, với 0,10 và 0,010 mol/L.
:::

## Đúng một đáp số {#sec:spc-one-answer}

Dòng của nước chanh, khi nhân ra, là một phương trình bậc năm theo $h$. Nó có thể có năm nghiệm. Làm sao bạn biết cái cốc chỉ có một?

Hãy đưa mọi thứ về một bên và gọi nó là *phần dư*, điện tích dương trừ điện tích âm:
$$ S(h) = [\ce{Na+}] + h - \bar{z}(h)\,c_\mathrm{T} - \frac{K_\mathrm{w}}{h} . $$ {#eq:spc-surplus}
Bây giờ hãy đi từ pH 0 đến pH 14 và xem từng phần. Sodium đứng yên. Oxonium $h$ giảm. Hydroxide tăng. Còn điện tích trung bình? Trên cái thang của @fig:spc-ladder, mỗi bậc là $K/h$. Khi $h$ giảm thì bậc nào cũng lớn lên, nên ở bậc nào đám đông cũng dời sang dạng đã mất thêm một proton. Không phân tử nào có lí do để quay lại. Vậy $\bar{z}$ tăng (@der:spc-one-ph).

Mọi thay đổi đều đẩy phần dư về cùng một phía: xuống. Một đường chỉ đi xuống thì cắt mức không một lần là nhiều nhất. Và nó có cắt. Ở pH 0 phần dư lớn và dương. Ở pH 14 nó âm, trừ khi có rất nhiều sodium, và khi đó nó cắt muộn hơn một chút (@fig:spc-one-crossing).

::: figure fig:spc-one-crossing {fig=a1-04-only-one-crossing width=1}
Phần dư điện tích dương trong 0,050 mol/L citric acid, khi không có sodium, khi có 0,020 và khi có 0,100 mol/L. Mỗi đường cong đi xuống suốt và cắt mức không một lần. Chỗ cắt là pH.
:::

::: derivation der:spc-one-ph (Phần dư chỉ giảm)
*Điện tích trung bình.* Cho $h$ giảm xuống $h/r$, với $r > 1$. Dạng đã mất $i$ proton có $h^i$ ở mẫu số trong @eq:spc-terms, nên số hạng $t_i$ của nó được nhân với $r^i$.

Trước khi thay đổi, trung bình là $\bar{z}$. Các khoảng cách tính từ một trung bình, mỗi cái nhân với số hạng của nó, cộng lại bằng không:
$$ \sum_i (i - \bar{z})\,t_i = 0 . $$
Sau khi thay đổi, các số hạng là $r^i t_i$. Hãy chia tất cả cho $r^{\bar{z}}$. Việc này không đổi tỉ phần nào, và bây giờ mỗi số hạng có hệ số $r^{\,i - \bar{z}}$. Với một dạng nằm trên trung bình cũ, hệ số ấy lớn hơn 1, và với một dạng nằm dưới thì nó nhỏ hơn 1. Vậy các khoảng cách dương được tính nặng hơn trước và các khoảng cách âm nhẹ hơn. Tổng của chúng bây giờ lớn hơn không, và điều đó có nghĩa là trung bình mới nằm trên $\bar{z}$.

*Phần dư.* Khi $h$ giảm thì $-\bar{z}\,c_\mathrm{T}$ giảm, và $-K_\mathrm{w}/h$ cũng vậy. Sodium đứng yên. Vậy $S$ giảm ở mỗi bước, và nó bằng không nhiều nhất ở một pH. Khi $h$ lớn, phần dư dương. Khi $h$ nhỏ, số hạng $-K_\mathrm{w}/h$ làm nó âm. Ở giữa, $S$ không nhảy bậc, nên có đúng một pH như thế.
:::

::: lean der:spc-one-ph
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra điều này cho bao nhiêu acid trong một cốc cũng được, mỗi acid có số proton bất kì, và cho mọi lượng sodium hay chloride. Với mỗi hỗn hợp như thế, có đúng một $h$ dương làm cho sổ điện tích khớp. Các hằng số được đưa vào nguyên như thế, là những số dương. Trong cốc nước chanh của bạn chúng lớn bao nhiêu thì chỉ phép đo mới nói được.
:::

Đây không chỉ là lời an ủi cho người thích chứng minh. Nó cho bạn biết cách tìm. Nếu phần dư ở số bạn đoán là dương thì pH cao hơn. Nếu nó âm thì pH thấp hơn. Bạn không bao giờ phải hỏi nên đi về phía nào, và bạn không thể lạc.

## Mười lần chia đôi {#sec:spc-halving}

Bạn đã biết cách tìm này từ @sec:num-halving. Lấy một khoảng chắc chắn chứa đáp số, thử điểm giữa của nó, và bỏ đi nửa không chứa đáp số.

::: example ex:spc-lemonade (pH của một thứ nước chanh)
Một thứ nước chanh có 0,050 mol/L citric acid và không có soda. Dòng của nó là $h = 0{,}050\,\bar{z} + K_\mathrm{w}/h$. Hãy bắt đầu với khoảng từ 0 đến 14.

| Lần thử | pH | dương | âm | pH thật thì |
| --: | --: | --: | --: | --- |
| 1 | 7,000 | 0,0000001 | 0,1399 | thấp hơn |
| 2 | 3,500 | 0,000316 | 0,0375 | thấp hơn |
| 3 | 1,750 | 0,01778 | 0,00201 | cao hơn |
| 4 | 2,625 | 0,00237 | 0,01210 | thấp hơn |
| 5 | 2,188 | 0,00649 | 0,00517 | cao hơn |
| 6 | 2,406 | 0,00392 | 0,00804 | thấp hơn |
| 7 | 2,297 | 0,00505 | 0,00647 | thấp hơn |
| 8 | 2,242 | 0,00573 | 0,00579 | thấp hơn |
| 9 | 2,215 | 0,00610 | 0,00547 | cao hơn |
| 10 | 2,229 | 0,00591 | 0,00563 | cao hơn |

Sau mười lần thử, đáp số nằm giữa 2,229 và 2,242. Điểm giữa là 2,235, và nó sai nhiều nhất 0,007. pH là 2,24, và muốn thêm một chữ số thì cần ba hay bốn lần thử nữa.

*Có hợp lí không?* Ở pH này, $\bar{z} = 0{,}115$: cứ chừng chín phân tử thì một phân tử đã cho đi một proton. Vậy $0{,}115 \times 0{,}050 = 0{,}0058$, và $-\log_{10} 0{,}0058 = 2{,}24$. Khớp.
:::

Mỗi lần thử tốn một lần tính điện tích trung bình, tức là một hàng của cái bảng. Mỗi lần thử làm nỗi ngờ còn một nửa, nên mười lần thử làm nó nhỏ đi $2^{10} = 1024$ lần: 14 đơn vị thành 0,014 (@fig:spc-halving). Một khoảng ban đầu tốt hơn thì đỡ được vài lần thử. Bạn biết nước chanh thì chua, nên từ 2 đến 4 là đủ, và bớt được ba lần thử.

::: figure fig:spc-halving {fig=a1-04-halving width=1}
Cuộc tìm pH của nước chanh. Mỗi thanh là khoảng còn có thể, và vạch dấu là lần thử kế tiếp.
:::

Bây giờ đến sodium. Hãy cộng nó vào bên trái, tìm lại, và ghi kết quả:

| $[\ce{Na+}]$, mol/L | 0 | 0,010 | 0,020 | 0,050 | 0,100 | 0,150 |
| --- | --: | --: | --: | --: | --: | --: |
| pH | 2,24 | 2,63 | 2,97 | 3,95 | 5,58 | 9,55 |

Dòng ấy vẫn như cũ, và chỉ một con số trong đó thay đổi. Nhưng trang công thức kia sẽ gọi sáu cái cốc này là một acid yếu, hai dung dịch đệm, hai dạng ở giữa và một muối. Nếu bạn vẽ các cặp số này với nhiều điểm hơn hẳn ở giữa chúng, bạn có một đường cong chuẩn độ, và Chương 5 bắt đầu như thế.

## Khi công thức gần đúng thất bại {#sec:spc-short-fails}

Tập P2 có một công thức gần đúng cho acid yếu có một proton, $\mathrm{pH} \approx \tfrac{1}{2}(\mathrm{p}K_\mathrm{a} - \log_{10} c)$, và nói rằng công thức ấy nói dối khi acid loãng (@sec:pro-short). Bây giờ bạn có một trọng tài.

::: example ex:spc-short-formula (Acetic acid, loãng dần)
Acetic acid có $\mathrm{p}K_\mathrm{a} = 4{,}757$ [@harveyacpka2026]. Hãy giải dòng $h = \bar{z}\,c_\mathrm{T} + K_\mathrm{w}/h$ bằng cách chia đôi, rồi so sánh.

| $c_\mathrm{T}$, mol/L | công thức gần đúng | dòng đầy đủ | phần đã phân li |
| --- | --: | --: | --: |
| 0,1 | 2,88 | 2,88 | 1,3 % |
| $10^{-3}$ | 3,88 | 3,91 | 12 % |
| $10^{-5}$ | 4,88 | 5,15 | 71 % |
| $10^{-7}$ | 5,88 | 6,79 | 99 % |

Công thức gần đúng coi như gần hết các phân tử còn nguyên. Ở 0,1 mol/L thì điều đó đúng. Ở $10^{-5}$ thì phần lớn đã phân li, và công thức hứa hẹn nhiều ion oxonium hơn cả số phân tử (@fig:spc-short-fails).
:::

::: figure fig:spc-short-fails {fig=a1-04-short-formula-fails width=1}
pH của acetic acid khi nó loãng dần, về phía phải. Đường đứt nét là công thức gần đúng. Nó đi vượt qua 7 và sẽ biến một acid loãng thành một base.
:::

Hãy nhìn đầu mút của đường đứt nét trong @fig:spc-short-fails. Ở $10^{-10}$ mol/L, công thức gần đúng cho pH 7,4. Một acid không làm được việc đó. Dù loãng đến đâu, nó cũng thêm vài proton cho nước và không lấy đi proton nào. Đường cong thật tiến lại gần 7 và không bao giờ vượt qua.

::: misconception mis:spc-acid-above-seven (Một acid loãng có thể có pH 8)
"Hydrochloric acid $10^{-8}$ mol/L có pH 8." Trừ logarit của $10^{-8}$ là 8, và không bước nào của phép tính bị sai. Nhưng phép tính chỉ đếm các proton của acid, mà nước tinh khiết đã có nhiều gấp mười. Dòng của @sec:spc-line đếm cả hai: $h = 10^{-8} + K_\mathrm{w}/h$, và pH là 6,98. Chúng tôi không tìm thấy nghiên cứu nào nói câu trả lời này phổ biến đến đâu, và chúng tôi không khẳng định rằng nó phổ biến. @fig:spc-thinner cho thấy việc pha loãng từng bước một.
:::

::: figure fig:spc-thinner {fig=a1-04-thinner-and-thinner interactive=thinner-and-thinner width=1}
Một acid mạnh và một acid yếu, pha loãng hết lần này đến lần khác. Trên giấy bạn thấy bốn bước. Trong bản web bạn kéo nồng độ và chọn acid yếu. Cả hai kết thúc ở 7, từ phía chua.
:::

Có hai cách thất bại, và @fig:spc-error-map đặt cả hai trên một tờ giấy. Nếu acid loãng hoặc hằng số của nó lớn thì có quá nhiều phân tử đã phân li, và pH thật cao hơn pH của công thức gần đúng. Nếu acid loãng và hằng số của nó rất nhỏ thì nước cho nhiều proton hơn acid, và pH thật thấp hơn.

::: figure fig:spc-error-map {fig=a1-04-error-map width=1}
Ở đâu bạn tin được công thức gần đúng cho một acid có một proton? Trong vùng xanh lục, pH của nó lệch khỏi dòng đầy đủ không quá 0,05. Các chấm là bốn hàng của ví dụ.
:::

Hai bờ của vùng xanh lục dễ nhớ. Công thức gần đúng đúng đến 0,05 nếu

- acid nhiều hơn hằng số của nó ít nhất 20 lần, $c_\mathrm{T} > 20\,K_\mathrm{a}$, và
- acid làm được nhiều hơn nước, $K_\mathrm{a}\,c_\mathrm{T} > 4\,K_\mathrm{w}$.

Với phần lớn chai lọ trong bếp hay trong trường học, cả hai điều đều đúng. Khi ấy hãy dùng công thức gần đúng, nó là một người bạn tốt. Khi một điều không đúng, hoặc khi có một acid thứ hai, một muối, hay một proton thứ hai rời đi, hãy lấy dòng đầy đủ. Nó tốn mười hàng của một cái bảng, và nó không có chữ nhỏ nào, chỉ trừ một dòng mà Chương 6 sẽ thêm vào.

::: check chk:spc-which-formula
@fig:spc-check-formula có bốn dung dịch là bốn điểm trên bản đồ.

1. Với những dung dịch nào bạn được dùng công thức gần đúng?
2. Với những dung dịch còn lại, pH thật cao hơn hay thấp hơn pH của công thức gần đúng?
3. Điểm B được thêm nước cho loãng đi mười lần. Trên bản đồ nó đi đến đâu?
:::

::: figure fig:spc-check-formula {fig=a1-04-check-which-formula width=1}
Cho phần tự kiểm tra. Bốn dung dịch trên bản đồ của hằng số và nồng độ.
:::

Dòng ấy cho một con số, và đó là một con số tốt. Nhưng nó không cho một cảm nhận. Ở pH này số hạng nào đáng kể, và số hạng nào đang ngủ? Để biết điều đó có một cách cũ hơn, với một cây bút chì và một dải giấy, và nó cho thấy trong một cái nhìn điều mà mười hàng kia che khuất.
