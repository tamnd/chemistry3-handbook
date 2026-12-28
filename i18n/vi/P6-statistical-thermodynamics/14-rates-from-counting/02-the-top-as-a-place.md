---
title: Đỉnh là một nơi
source: content/P6-statistical-thermodynamics/14-rates-from-counting/02-the-top-as-a-place.md
source_hash: 0c7ab98c
translator: agent:vi-2026-12
reviewed_by: ""
---

P4 đã vẽ một tấm bản đồ năng lượng của ba nguyên tử, với một thung lũng, một con đèo và một thung lũng nữa (@sec:a-map-in-place-of-a-hill). Chúng ta kẻ một vạch lên tấm bản đồ ấy, ngang qua con đường, ở đỉnh đèo (@fig:top-map-line). Ai qua vạch thì đã phản ứng. Ai chưa qua thì chưa.

::: figure fig:top-map-line {fig=p6-14-map-with-a-line width=0.97}
Tấm bản đồ của ba nguyên tử hydrogen xếp thành hàng, lấy từ P4. Hai khoảng cách là hai trục, và các đường nối những nơi có cùng năng lượng. Vạch đậm ngang con đèo chia lúc đầu với lúc cuối. Do chúng tôi tính; từ dữ liệu của P4, Chương 8.
:::

## Một vạch không phải là một cái chai {#sec:top-no-bottle}

Ở trên đỉnh có gì? P4 gọi đó là trạng thái chuyển tiếp (@def:pas-pass). Cái tên nghe như một chất, mà không phải là một chất. Đó là một *nơi trên bản đồ*. Các phân tử đi qua nơi ấy, như người ta đi qua một vạch trên mặt đất (@fig:top-no-bottle).

Vào một lúc nào đó, ở đấy có bao nhiêu phân tử? Hãy lấy một chất khí mà trong một giờ một nửa số phân tử phản ứng. Hằng số tốc độ là $\ln2/3600$ s $= 1{,}9\times10^{-4}$ 1/s. Giả sử "ở trên đỉnh" nghĩa là trong một dải rộng 10 pm, và các phân tử đi qua dải ấy với tốc độ 100 m/s. Việc đó mất $10^{-13}$ s. Vậy phần đang ở trên đỉnh là $1{,}9\times10^{-4}\times10^{-13} = 1{,}9\times10^{-17}$. Trong cả một mol, đó là khoảng 12 triệu phân tử. Một phần mười picogiây sau, chúng đã đi mất, và những phân tử khác ở đó.

::: figure fig:top-no-bottle {fig=p6-14-a-line-is-no-bottle width=1}
Ba khoảnh khắc, cách nhau một phần mười picogiây. Gần vạch lúc nào cũng có ai đó, và không bao giờ là cùng một phân tử. Hình vẽ minh hoạ.
:::

Không ai đổ được chúng vào một cái chai. Nhưng ta có thể đếm các *trạng thái mở* của nơi này, rồi so chúng với các trạng thái mở của thung lũng. Chúng ta chỉ cần có thế.

## Đếm cả hai phía {#sec:top-count-both}

Hãy bắt đầu nhỏ thôi, với những con số do chúng tôi đặt ra. Một phân tử ở trong thung lũng, với một cái thang gồm các mức. Cho $q_\mathrm{A} = 20$: hai mươi trạng thái đang mở. Ở trên đỉnh cũng có một cái thang, vì phân tử có thể dao động và quay trong lúc đi qua. Ở đó có $q^\ddagger = 2$ trạng thái mở, đếm từ trạng thái thấp nhất ở đó. Trạng thái thấp nhất này nằm cao hơn trạng thái thấp nhất của thung lũng $10\,kT$ (@fig:top-two-ladders).

Các trạng thái ở trên đỉnh đầy đến đâu? Khi cân bằng, mọi trạng thái thuộc về cùng một đám đông. Trạng thái thấp nhất của thung lũng giữ phần $1/20$ số phân tử. Trạng thái thấp nhất ở trên đỉnh giữ cũng chừng ấy, nhân với $\mathrm{e}^{-10}$. Trên đỉnh có hai trạng thái mở. Vậy

$$ p_0 = \frac{2}{20}\times\mathrm{e}^{-10} = \qty{0.1}{}\times\qty{4.5}{}\times10^{-5} = \qty{4.5}{}\times10^{-6}. $$

Bây giờ hãy để cửa quay làm việc: $k_\mathrm{r} = 6{,}2\times10^{12}\times4{,}5\times10^{-6} = 2{,}8\times10^7$ trong một giây. Đó là một hằng số tốc độ, và chúng ta đã làm ra nó bằng cách đếm.

::: figure fig:top-two-ladders {fig=p6-14-valley-and-top-as-ladders width=1}
Các trạng thái mở trong thung lũng và ở trên đỉnh, cho ví dụ nhỏ này. Cả hai cái thang được tính từ cùng một cái sàn. Trạng thái thấp nhất ở trên đỉnh nằm cao hơn $\Delta E_0^\ddagger$. Các mức do chúng tôi đặt ra.
:::

Có một thứ không được đếm hai lần. Ở trên đỉnh có một chuyển động đặc biệt: chuyển động đi qua vạch. Nó không có lò xo, và không có gì kéo nó lại. Chúng ta đã dùng nó rồi, vì nó *chính là* dòng. Vậy nó không có mặt trong $q^\ddagger$ (@fig:top-missing-motion). Với một phân tử có $N$ nguyên tử, thung lũng có $3N$ chuyển động, còn cái tổng ở trên đỉnh có $3N - 1$.

::: figure fig:top-missing-motion {fig=p6-14-one-motion-is-missing width=1}
Các chuyển động của ba nguyên tử ở trên đỉnh. Bay, quay, uốn và dao động đi vào $q^\ddagger$. Chuyển động đưa nguyên tử giữa qua vạch thì không. Đó là dòng.
:::

## Dòng, tỉ phần, cái giá {#sec:top-three-parts}

::: law law:top-rate (Một tốc độ từ ba phép đếm) {lean="none: dòng của mục trước nhân với phần Boltzmann của các trạng thái ở vạch; các giả thiết nằm trong định luật"}
Hai phân tử A và B trong chất khí phản ứng bằng cách đi qua một đỉnh. Các trạng thái ở trên đỉnh cân bằng với các trạng thái của A và B, và ai đã qua vạch thì ở lại phía bên kia. Khi đó hằng số tốc độ cho một cặp là

$$ k_\mathrm{r} = \frac{kT}{h}\;\frac{q^\ddagger}{q_\mathrm{A}\,q_\mathrm{B}}\;\mathrm{e}^{-\Delta E_0^\ddagger/(RT)}. $$ {#eq:top-rate}

Mỗi $q$ là cái tổng cho một đơn vị thể tích. $q^\ddagger$ không chứa chuyển động qua vạch. $\Delta E_0^\ddagger$ là khoảng cách giữa trạng thái thấp nhất ở trên đỉnh và các trạng thái thấp nhất của A và B, tính cho một mol.
:::

Đây là công thức của Henry Eyring, người mà P4 đã kể cho bạn về bài báo năm 1935 [@eyring1935]. Chúng ta không dẫn lại nó từ tấm bản đồ. Chúng ta hỏi mỗi phần *đếm* cái gì (@fig:top-three-counts).

- **Dòng,** $kT/h$. Đó là cùng một con số cho mọi chất. Nó cho biết trong một giây có bao nhiêu trạng thái đi qua một vạch.
- **Tỉ phần,** $q^\ddagger/(q_\mathrm{A}q_\mathrm{B})$. Nó cho biết đỉnh có bao nhiêu trạng thái ứng với mỗi trạng thái của thung lũng. Mọi thứ thuộc về *hình dạng* đều nằm ở đây: kích thước, khối lượng, sự quay và sự dao động. Với hai phân tử tham gia, nó là một thể tích nhỏ.
- **Cái giá,** $\mathrm{e}^{-\Delta E_0^\ddagger/(RT)}$. Đó là thừa số Boltzmann của ngọn đồi. Trong nó có ngọn đồi, và không có gì khác.

::: figure fig:top-three-counts {fig=p6-14-rate-from-three-counts width=1}
Hằng số tốc độ là tích của ba phép đếm, với các con số của ví dụ nhỏ.
:::

::: example ex:top-recall-h3 (Ba phần của H + H₂)
P4 đã tính hằng số của $\ce{H + H2}$ ở 300 K, từng thừa số một (@ex:pas-hydrogen). Hãy xếp các thừa số ấy vào ba phần của chúng ta.

| Phần | Các thừa số của P4 | Gộp lại |
| --- | --- | ---: |
| dòng | $kT/h$ | $6{,}25\times10^{12}$ 1/s |
| tỉ phần | hai cách, 2; bay $1{,}86\times10^{-24}$ cm³; quay 5,7; dao động 1,03 | $2{,}2\times10^{-23}$ cm³ |
| cái giá | $\mathrm{e}^{-36{,}8/2{,}494}$ | $3{,}9\times10^{-7}$ |

Tích của chúng là $5{,}3\times10^{-17}$ cm³/s, như trong P4.

*Nhìn lại.* Tỉ phần là một thể tích có cạnh 0,28 nm. Nó cỡ bằng chính ba nguyên tử. Đó cũng không phải là ngẫu nhiên, như mục sau cho thấy.
:::

::: figure fig:top-move-the-top {fig=p6-14-move-the-top width=1 interactive=move-the-top}
Một thung lũng và một đỉnh. Trong hình động, bạn thay đổi độ cao của đỉnh và số trạng thái mở ở đó, rồi đọc hằng số tốc độ. Tăng gấp đôi số trạng thái thì có tác dụng như hạ đỉnh xuống $0{,}69\,kT$.
:::

## Đường về dùng cùng một vạch {#sec:top-way-back}

Vạch có hai phía. Những phân tử đến từ bên phải đi qua *cùng những* trạng thái ấy, với cùng $kT/h$. Hãy viết @eq:top-rate cho cả hai chiều rồi chia cho nhau. Dòng mất đi, và $q^\ddagger$ cũng thế. Những gì còn lại chỉ có hai thung lũng ở trong:

$$ \frac{k_\mathrm{r}(\text{đi})}{k_\mathrm{r}(\text{về})} = \frac{q_\mathrm{C}\,q_\mathrm{D}}{q_\mathrm{A}\,q_\mathrm{B}}\;\mathrm{e}^{-\Delta E_0/(RT)}. $$ {#eq:top-both-ways}

Đây là hằng số cân bằng của Chương 7 (@law:keq-ratio), cho phản ứng $\ce{A + B <=> C + D}$. Đỉnh không có mặt trong đó. Vậy một cân bằng không thể cho bạn biết điều gì về đỉnh, và không đỉnh nào chuyển dịch được một cân bằng. Ở @exr:top-forward-and-back, bạn tự viết các dòng ấy.

::: check chk:top-what-changes
Một chất xúc tác cho phản ứng một con đường khác, với một đỉnh khác. Hãy đi qua từng dòng của @fig:top-what-changes. Đại lượng nào thay đổi, đại lượng nào giữ nguyên? Rồi trả lời: một chất xúc tác có thể chỉ làm nhanh riêng chiều đi không?
:::

::: figure fig:top-what-changes {fig=p6-14-check-what-changes width=1}
Dành cho câu hỏi tự kiểm tra. Sáu đại lượng, và bên cạnh mỗi đại lượng là một ô trống.
:::

Công thức có ba phần, và hai phần trong đó bạn tính được mà không cần chút hoá học nào. Với những phân tử thật, tỉ phần là một tích dài. Vậy chúng ta bắt đầu với đỉnh đơn giản nhất có thể có: hai quả cầu chạm nhau.
