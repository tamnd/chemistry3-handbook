---
title: Khi kết quả không phải là số nguyên
source: content/F7-symmetry-and-group-theory-in-chemistry/07-taking-apart/02-when-the-result-is-not-whole.md
source_hash: 9950095f
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn không thể có hai hình mẫu và một phần ba. Vậy mỗi $n_i$ là một số nguyên, bằng 0 hoặc lớn hơn. Nhờ thế, công thức khai triển biểu diễn là một trong số ít dụng cụ của khoa học tự báo cho bạn biết khi bạn dùng sai.

::: proposition prop:apt-whole-numbers (Phân số là dấu hiệu của chỗ nhầm) {lean="none: đếm thì ra số nguyên"}
Nếu công thức khai triển biểu diễn cho một phân số hoặc một số âm, thì có chỗ nhầm trong dãy số, trong bảng hoặc trong phép cộng. Một tổng đúng trên mọi phép lúc nào cũng chia hết cho $h$.
:::

## Ba chỗ nhầm và phân số của chúng {#sec:apt-three-errors}

Có ba chỗ rất dễ nhầm. Hãy lấy lại mười hai mũi tên của ammonia, ở đó dãy đúng là 12; 0; 2 và câu trả lời đúng là 3; 1; 4.

*Một lớp chỉ được đếm một lần.* Bạn đi qua các cột của bảng chứ không đi qua các phép. Khi đó ba phép gương chỉ được tính như một.

::: example ex:apt-forgotten-factor (Số 3 bị quên)
*Các tổng khi không có cỡ của lớp.* $\mathrm{A_1}$: $12 + 0 + 2 = 14$. $\mathrm{A_2}$: $12 + 0 - 2 = 10$. $\mathrm{E}$: $24 + 0 + 0 = 24$.

*Chia cho sáu.* $\tfrac{14}{6} = 2{,}33$; $\tfrac{10}{6} = 1{,}67$ và $\tfrac{24}{6} = 4$. Hai phân số. Kết quả thứ ba là số nguyên và đúng, vì hàng $\mathrm{E}$ có số 0 cho các phép gương nên không để ý đến chúng.

*Chia cho số khác thì có được không?* Chẳng hạn cho ba, vì có ba cột? $\tfrac{14}{3}$ và $\tfrac{10}{3}$ cũng chẳng khá hơn, còn 8 thì sai. Phải đưa cỡ của các lớp vào.
:::

*Quên một nguyên tử.* Khi soi gương, nguyên tử nitơ và một nguyên tử hydrogen ở yên. Ai không để ý đến nguyên tử nitơ thì viết 12; 0; 1. Kết quả là $\tfrac52$, $\tfrac32$ và 4.

*Một con số sai chỗ hoặc sai dấu.* Giả sử bạn viết số 1 cho phép quay thay vì 0. Khi đó bạn được $\tfrac{10}{3}$, $\tfrac43$ và $\tfrac{11}{3}$.

::: figure fig:apt-three-errors {fig=f7-07-three-errors width=1}
Một bài toán, ba chỗ nhầm, và các kết quả. Dòng màu xanh lá là dòng đúng.
:::

::: figure fig:apt-line {fig=f7-07-fraction-tells-the-error width=1}
Vẫn những kết quả ấy, trên một trục số. Kết quả đúng nằm ngay trên vạch của các số nguyên. Hãy nhìn khoảng cách đến vạch gần nhất: một phần hai khi nhầm ở các phép gương, một phần ba khi nhầm ở các phép quay.
:::

## Phân số cho bạn biết điều gì {#sec:apt-which-class}

Phân số không chỉ rung chuông báo động. Giả sử một con số của dãy bị sai đi $\delta$, ở một lớp có $k$ phép. Khi đó mỗi kết quả sai đi
$$ \frac{k\,\delta\,\chi_i}{h} , $$ {#eq:apt-shift}
trong đó $\chi_i$ là đặc biểu của hàng $i$ cho lớp này. Với ammonia, điều ấy cho một bảng ngắn. Bảng này dùng cho $\delta = 1$.

| Nhầm ở con số cho | $\mathrm{A_1}$ lệch đi | $\mathrm{A_2}$ lệch đi | $\mathrm{E}$ lệch đi |
| ------------ | ------------ | ------------ | ------------ |
| $E$ | $\tfrac16$ | $\tfrac16$ | $\tfrac13$ |
| $C_3$ | $\tfrac13$ | $\tfrac13$ | $-\tfrac13$ |
| $\sigma_\mathrm{v}$ | $\tfrac12$ | $-\tfrac12$ | 0 |

Mẫu số 2 ở $\mathrm{A_1}$ và $\mathrm{A_2}$, cùng một số nguyên ở $\mathrm{E}$, cho biết chỗ nhầm nằm ở các phép gương. Mẫu số 3 cho biết chỗ nhầm nằm ở các phép quay. Mẫu số 6 cho biết nó nằm ở con số đầu tiên, và con số này thì bạn đếm lại được ngay: nó là số hướng.

::: figure fig:apt-repair {fig=f7-07-repair-shop width=0.85}
Một dãy số cho ba nguyên tử hydrogen của ammonia, mỗi nguyên tử có ba mũi tên. Công thức cho những phần ba. Một trong ba con số bị sai.
:::

::: example ex:apt-repair-shop (Tìm con số sai)
*Dãy số.* Chín mũi tên trên ba nguyên tử hydrogen, và có người đã viết 9; 1; 1. Công thức cho $\tfrac{14}{6}$, $\tfrac86$ và $\tfrac{16}{6}$, tức là $2\tfrac13$, $1\tfrac13$ và $2\tfrac23$.

*Lớp nào?* Cả ba đều là phần ba. $\mathrm{A_1}$ và $\mathrm{A_2}$ cao hơn một số nguyên một phần ba, còn $\mathrm{E}$ thấp hơn một số nguyên một phần ba. Trong bảng, đó là dòng $C_3$ với $\delta = 1$.

*Sửa lại.* Con số cho các phép quay phải là 0. Đúng thế: phép quay 120° không để nguyên tử hydrogen nào ở yên chỗ. Bây giờ các kết quả là 2; 1 và 3, và $2 + 1 + 2\times3 = 9$.
:::

## Số nguyên mà vẫn sai {#sec:apt-whole-and-wrong}

Giá mà dừng được ở đây thì hay, nhưng ta phải nói phép thử này *không* làm được gì. Một phân số chứng tỏ có chỗ nhầm. Các số nguyên thì không chứng tỏ rằng không có chỗ nhầm nào.

::: pitfall pit:apt-whole-and-wrong (Số nguyên cũng có thể sai)
Khi soi gương, hai nguyên tử ở yên, và mỗi nguyên tử góp $1 + 1 - 1 = 1$. Có người đếm ngược các dấu, $-1 - 1 + 1 = -1$, cho cả hai nguyên tử. Với 12; 0; −2, công thức cho 1; 3 và 4: ba số nguyên, và hai trong số đó sai. Nhầm 2 ở con số cho các phép gương làm kết quả xê dịch đúng một bước nguyên, và phép thử im lặng.

Vì vậy hãy thử riêng dãy số. Con số thứ nhất là số hướng. Với những con số khác, hãy quay lại phân tử: nguyên tử nào ở yên, và các mũi tên của nó ra sao?
:::

Bạn cũng có thể ghép các phần lại, như ở cuối @ex:apt-ammonia-twelve. Đó là một phép thử tốt cho các *phép cộng* của bạn. Nó không thử được dãy số, vì một dãy sai thì trở lại đúng là dãy sai ấy.

::: misconception mis:apt-rounding (Phân số là do làm tròn)
**Ý nghĩ ấy:** "2,33 thì cũng gần 2. Các con số trong phòng thí nghiệm có bao giờ là số nguyên đâu."

**Sự thật:** Ở đây không có gì được đo, nên không có gì để làm tròn. Mọi số hạng của tổng đều là số nguyên, và kết quả là một phép đếm. 2,33 không phải là một số 2 hơi lệch. Nó là dấu hiệu cho thấy một bước đã làm sai, và ở đây kết quả đúng là 3 (@ex:apt-forgotten-factor và @sec:apt-three-errors).

Chúng tôi không biết nghiên cứu nào về lỗi này. Ai từ phòng thí nghiệm đến thì dễ mắc nó, vì ở đó số nguyên là của hiếm.
:::

::: figure fig:apt-error-round {fig=f7-07-error-fraction-is-fine width=1}
Hai cách đi tiếp sau 2,33: làm tròn nó, hoặc đi tìm chỗ nhầm.
:::

::: figure fig:apt-which-error {fig=f7-07-check-which-error width=0.85}
Cho phần tự kiểm tra: kết quả của ba người học đã tách một bộ của ammonia.
:::

::: check chk:apt-errors
1. Trong @fig:apt-which-error, ba người học làm cùng một bộ. Một người có dãy số đúng và các tổng đúng. Người ấy có thể là ai? Mỗi người trong hai người kia sai ở con số nào của dãy?
2. Có người tách một bộ của nước, với bốn phép, và được $1\tfrac14$, $2\tfrac14$, $\tfrac34$ và $1\tfrac34$. Một con số sai có gây ra được điều này không? Nó sai đi bao nhiêu?
3. Vì sao nhầm ở con số cho các phép gương của ammonia thì không bao giờ lộ ra ở $\mathrm{E}$?
4. Hãy cho một dãy số sai cho chín mũi tên ở @ex:apt-repair-shop mà vẫn qua được phép thử số nguyên.
:::
