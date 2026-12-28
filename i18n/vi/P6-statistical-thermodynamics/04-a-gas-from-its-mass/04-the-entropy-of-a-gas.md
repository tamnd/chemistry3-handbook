---
title: Entropy của một chất khí
source: content/P6-statistical-thermodynamics/04-a-gas-from-its-mass/04-the-entropy-of-a-gas.md
source_hash: 744cb3c5
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có $q$, và bạn biết cách làm ra $Q$ từ đó. Phần còn lại là Chương 3 thêm một lần nữa. Ở cuối đường là entropy của lít argon.

## Từ cái tổng đến entropy {#sec:mon-from-q}

::: derivation der:mon-sackur-tetrode (Entropy của một chất khí gồm các nguyên tử riêng lẻ) {lean="none: đại số với logarit, dựa trên phép gần đúng Stirling cho N lớn"}
1. Lấy logarit của @eq:mon-no-names, với $\ln N! = N\ln N - N$:
$$ \ln Q = N\ln q - N\ln N + N = N\left(\ln\frac{q}{N} + 1\right). $$ {#eq:mon-ln-big-q}
2. Năng lượng Helmholtz là $-kT\ln Q$ (@eq:prt-big-helmholtz):
$$ A = -NkT\left(\ln\frac{q}{N} + 1\right). $$ {#eq:mon-helmholtz}
3. Năng lượng là $kT^2$ nhân với độ dốc của $\ln Q$. Trong $\ln Q$ chỉ có $q$ biết đến nhiệt độ. Nó tăng theo $T^{3/2}$, vì $\Lambda$ giảm theo $1/\sqrt T$. Độ dốc của $\tfrac32\ln T$ là $\tfrac32/T$, nên
$$ U = \tfrac32NkT. $$ {#eq:mon-energy}
4. Entropy là $(U - A)/T$:
$$ S = Nk\left(\ln\frac{q}{N} + \frac52\right). $$ {#eq:mon-entropy}
:::

Bước 3 cho một con số mà bạn đã biết từ P3: động năng của một chất khí (@eq:gas-kinetic). Ở đó, nó đến từ những cú va vào vách. Ở đây, nó đến từ các điểm trong một quả cầu. $N!$ không dự phần gì vào đó, vì nó không thay đổi theo nhiệt độ. Không dây đốt nào nói được với bạn rằng nguyên tử có tên hay không. Entropy thì nói được.

Số $\tfrac52$ có hai phần. $\tfrac32$ là năng lượng, $U/T$. Số 1 là phần còn lại của những cái tên đã mất.

::: law law:mon-sackur-tetrode (Công thức Sackur và Tetrode) {lean="none: suy ra ở ngay phía trên"}
Một mol chất khí gồm các nguyên tử riêng lẻ, ở áp suất $p$, có entropy
$$ S_\mathrm{m} = R\left(\ln\frac{kT}{p\,\Lambda^3} + \frac52\right), \qquad \Lambda = \frac{h}{\sqrt{2\pi mkT}}. $$ {#eq:mon-sackur-tetrode}
Công thức đúng khi các nguyên tử ít ảnh hưởng đến nhau, khi $q/N$ lớn, và khi ngoài chuyển động bay, mỗi nguyên tử chỉ có một trạng thái.
:::

::: example ex:mon-argon (Tính argon bằng bút chì)
Một mol argon ở 25 °C và 1 bar. @ex:mon-chairs có $q/N = 1{,}0056\times10^7$. Logarit của số ấy là 16,124. Khi đó
$$ S_\mathrm{m} = \qty{8.3145}{J/(mol.K)}\times(\qty{16.124}{} + \qty{2.5}{}) = \qty{154.85}{J/(mol.K)}. $$
Với lít khí, bạn cần số mol: $1{,}6116/39{,}95 = 0{,}04034$. Vậy entropy của nó là $0{,}04034\times154{,}85 = 6{,}25$ J/K. Nếu ở mỗi bước lấy thêm một chữ số thì được 6,246 J/K.

*Nhìn lại.* Ta đã đưa vào khối lượng, cùng với nhiệt độ, áp suất và ba hằng số của thiên nhiên. Không ai đo nhiệt. Và sai một phần trăm ở khối lượng thì hầu như không sao. Nó làm entropy thay đổi $\tfrac32R\times0{,}01 = 0{,}12$ J/(K mol).
:::

::: figure fig:mon-argon-steps {fig=p6-04-argon-step-by-step width=1}
Entropy của argon trong năm dòng, từ khối lượng của nguyên tử đến một mol.
:::

## Mỗi thừa số làm gì {#sec:mon-factors}

Logarit biến thừa số thành số hạng. Vậy mỗi thay đổi của chất khí cộng thêm một lượng cố định.

| Thay đổi | $q/N$ | Cộng thêm cho một mol, J/(K mol) |
| :-------------------------------- | :-------------: | -----------: |
| khối lượng gấp đôi | × 2,83 | 8,64 |
| chỗ rộng gấp đôi, nhiệt độ như cũ | × 2 | 5,76 |
| nhiệt độ gấp đôi, chỗ rộng như cũ | × 2,83 | 8,64 |
| nhiệt độ gấp đôi, áp suất như cũ | × 5,66 | 14,41 |
| áp suất gấp mười | ÷ 10 | −19,14 |

Table: Mỗi thay đổi tác động thế nào đến entropy của một chất khí gồm các nguyên tử riêng lẻ. Số thứ nhất là $R\ln2^{3/2}$, số thứ hai là $R\ln2$, và cứ thế.

::: figure fig:mon-factors {fig=p6-04-what-each-factor-does width=1}
Phần cộng thêm khi bạn tăng gấp đôi một thứ. Nguyên tử nặng gấp đôi có các mức sát nhau hơn, cái hộp lớn hơn cũng có các mức sát nhau hơn, còn khí nóng hơn thì dùng nhiều hơn những mức cũ.
:::

::: example ex:mon-six-gases (Năm chất khí trên một dòng)
Ở 25 °C và 1 bar, công thức cho:

| Khí | He | Ne | Ar | Kr | Xe |
| ------------------------- | -----: | -----: | -----: | -----: | -----: |
| Khối lượng tính bằng u | 4,003 | 20,18 | 39,95 | 83,80 | 131,29 |
| Entropy tính bằng J/(K mol) | 126,15 | 146,33 | 154,85 | 164,09 | 169,69 |

Bạn có thể kiểm tra số cuối từ số đầu. Khối lượng lớn hơn 32,8 lần, nên entropy lớn hơn $\tfrac32R\ln32{,}8 = 43{,}5$ J/(K mol).

*Nhìn lại.* P3 đã cho bạn xem dòng này mà không nói được nó từ đâu ra (@sec:low-size). Bây giờ bạn đã biết. Nguyên tử nặng có nhiều trạng thái hơn ở dưới cùng một năng lượng.
:::

::: figure fig:mon-against-mass {fig=p6-04-entropy-against-mass width=1}
Entropy của sáu chất khí gồm các nguyên tử riêng lẻ ở 25 °C và 1 bar, theo khối lượng. Thang khối lượng là thang logarit, nên công thức là một đường thẳng. Mọi điểm đều là số tính ra.
:::

::: figure fig:mon-change-the-gas {fig=p6-04-change-the-gas width=1 interactive=change-the-gas}
Entropy theo nhiệt độ của helium, argon và thuỷ ngân ở 1 bar. Trong hình động, bạn chọn khối lượng, nhiệt độ và áp suất.
:::

## Định luật chất khí là một món quà {#sec:mon-gift}

Bạn không hỏi đến định luật chất khí, thế mà nó đã ở đây.

::: derivation der:mon-gas-law (Áp suất của một chất khí) {lean="none: một đạo hàm của logarit"}
1. Áp suất là $kT$ nhân với độ dốc của $\ln Q$ theo thể tích, ở nhiệt độ cố định (@eq:prt-pressure).
2. Trong @eq:mon-ln-big-q chỉ có $q$ biết đến thể tích, và $q = V/\Lambda^3$. Vậy $\ln Q = N\ln V$ và các số hạng không có $V$. Độ dốc là $N/V$.
3. Khi đó
$$ p = \frac{NkT}{V}. $$ {#eq:mon-gas-law}
:::

::: figure fig:mon-gift {fig=p6-04-gas-law-as-a-gift width=1}
Từ số trạng thái đến áp suất. Chỗ rộng gấp đôi thì số trạng thái cho mỗi nguyên tử gấp đôi, và áp suất là độ dốc của logarit.
:::

Hãy nhìn xem còn thiếu gì. Trong định luật chất khí không có khối lượng, và không có $h$. Chúng nằm trong $\Lambda$, và độ dốc theo thể tích không thấy chúng. Đó là lí do mọi chất khí loãng có cùng một định luật. Đó cũng là lí do người ta tìm ra định luật ấy từ lâu, trước khi có ai biết rằng chất khí có các mức.

## 154,85 có phải là một phép thử không? {#sec:mon-is-it-a-test}

Bạn mở một bảng số tốt và tìm argon. Bảng ghi 154,845 J/(K mol), với độ không chắc chắn 0,003 [@janaf1998, p. 175]. Công thức của ta cho 154,85. Vậy công thức đã được chứng minh?

Không. Hãy đọc trang ấy của bảng. Trang ấy nói con số được làm ra thế nào: từ khối lượng của nguyên tử, từ các hằng số của thiên nhiên, và từ các mức của electron, vốn nằm cao đến nỗi ở 25 °C không đáng kể. *Đó cũng chính là phép tính này.* Ngay cả độ không chắc chắn cũng chỉ là của khối lượng và của các hằng số. Bạn đã so sánh công thức với chính nó.

::: figure fig:mon-is-it-a-test {fig=p6-04-is-154-a-test width=1}
Con số trong bảng từ đâu mà có. Hai con đường bắt đầu ở cùng một khối lượng và đi qua cùng một công thức.
:::

Những người làm bảng không lừa ai cả. Họ đi con đường chắc hơn. Phép đo nhiệt có sai số lớn hơn khối lượng của một nguyên tử. Nhưng như thế có nghĩa là một bảng số có thể đúng mà vẫn không phải là nhân chứng. **Đây có phải là một phép thử không?** Hãy hỏi câu ấy mỗi khi một lí thuyết khớp với một bảng số. Bạn sẽ cần một con số làm ra bằng dây đốt, bằng cân hay bằng áp kế, và không dùng đến công thức này. Mục sau có một con số như thế.
