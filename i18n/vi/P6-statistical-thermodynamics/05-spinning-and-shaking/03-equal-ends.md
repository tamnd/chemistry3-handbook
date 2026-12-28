---
title: Hai đầu giống nhau
source: content/P6-statistical-thermodynamics/05-spinning-and-shaking/03-equal-ends.md
source_hash: 87e597d2
translator: agent:vi-2026-12
reviewed_by: ""
---

Nitơ và carbon monoxide có $\theta_\mathrm{r}$ gần như bằng nhau. Vậy công thức ngắn cho chúng số trạng thái gần như bằng nhau, 104 và 108. Nhưng các bảng số nói rằng nitơ chỉ có một nửa. Nửa kia đi đâu mất?

## Nửa vòng {#sec:stp-half-turn}

Hãy cho mỗi phân tử quay nửa vòng, đầu này sang chỗ đầu kia (@fig:stp-half-turn). Carbon monoxide bây giờ trông khác: oxygen đứng ở chỗ của carbon lúc trước. Đây là một vị trí khác của phân tử. Nitơ thì trông như cũ. Và không phải chỉ *trông* như cũ. Hai nguyên tử của nitơ cùng một loại, mà tráo hai nguyên tử như thế thì chẳng có gì mới (@sec:mon-no-names). *Phân tử ở đúng vị trí lúc đầu.*

::: figure fig:stp-half-turn {fig=p6-05-equal-ends-half-turn width=1}
Nửa vòng. Hàng trên: CO dừng lại ở một vị trí mới. Hàng dưới: phân tử nitơ dừng lại ở đúng vị trí nó đã có. Cái vòng nhỏ đánh dấu một đầu để bạn theo dõi. Các nguyên tử không có dấu nào như thế.
:::

Vậy khi cho nitơ quay qua mọi hướng, ta đã đếm mỗi vị trí hai lần. Ta phải chia cho hai. Đó cũng là sự cẩn thận mà ta đã dành cho các hạt cườm ở chương trước. Ở đó, tên của các *nguyên tử trong chất khí* là thừa. Ở đây, tên của hai *đầu* là thừa.

## Một nửa số mức {#sec:stp-even-odd}

Nhưng phân tử có các mức chứ không có vị trí. Vậy mức nào mất đi? Q1 đã gợi ý. Tráo hai hạt nhân giống nhau thì không được sinh ra trạng thái mới, và điều này loại đi vài cách ghép giữa chuyển động quay và spin của các hạt nhân. Trong trường hợp đơn giản nhất, *cứ hai mức thì nó loại đi một mức*. Hoặc chỉ còn các $J$ chẵn, hoặc chỉ còn các $J$ lẻ. Còn lại loại nào thì tuỳ hạt nhân.

Các mức chẵn giữ bao nhiêu trong cả cái tổng?

::: example ex:stp-half-the-states (Chẵn và lẻ)
Lấy $T = 100\,\theta_\mathrm{r}$, rồi cộng riêng các số hạng có $J$ chẵn và riêng các số hạng có $J$ lẻ. Một chương trình tìm được 50,167 cho phần chẵn và 50,167 cho phần lẻ. Ở các nhiệt độ thấp hơn, hai tổng ấy là:

| $T/\theta_\mathrm{r}$ | $J$ chẵn | $J$ lẻ | tất cả |
| ----: | ------: | ------: | -------: |
| 1 | 1,0124 | 0,4060 | 1,4184 |
| 3 | 1,6881 | 1,6690 | 3,3571 |
| 10 | 5,1701 | 5,1701 | 10,3401 |
| 100 | 50,167 | 50,167 | 100,334 |

Table: Cái tổng theo các mức quay, chia làm hai phần.

*Nhìn lại.* Từ $T = 3\,\theta_\mathrm{r}$ trở lên, hai nửa bằng nhau đến một phần trăm. Vậy với một chất khí ấm, bạn không cần biết nửa nào còn lại. Đằng nào cũng là một nửa.
:::

::: figure fig:stp-even-or-odd {fig=p6-05-even-or-odd width=1}
Các số hạng của cái tổng ở $T = 30\,\theta_\mathrm{r}$. Các mức chẵn có cột tô đầy, các mức lẻ có cột gạch chéo. Hai loại cùng tăng cùng giảm, nên cả hai có diện tích bằng nhau.
:::

Hạt nhân có spin thì đem thêm trạng thái của riêng mình. Một số trạng thái ấy đi với $J$ chẵn, số khác đi với $J$ lẻ. Các bảng entropy bỏ trạng thái của hạt nhân ra ngoài, và ta cũng làm thế. Trong phản ứng hoá học, các hạt nhân vẫn y nguyên, và trong chất khí ấm, các trạng thái của chúng triệt tiêu. Với chuyển động quay, còn lại thừa số một phần hai. Trong hydrogen lạnh, cách tính đơn giản này thất bại, và Chương 6 sẽ mở lại vụ ấy.

## Số đối xứng {#sec:stp-symmetry}

Điều đúng với nửa vòng của nitơ cũng đúng với các phân tử khác. Hãy cho phân tử ammonia (amoniac) quay một phần ba vòng quanh trục của nó. Mỗi hydrogen đến đúng chỗ một hydrogen khác vừa đứng, và vị trí vẫn là vị trí cũ. Vậy ta đếm các phép quay không làm thay đổi gì.

::: definition def:stp-symmetry-number (Đếm các phép quay) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Số đối xứng** $s$ của một phân tử là số phép quay đưa phân tử trùng với chính nó, nguyên tử loại nào về chỗ nguyên tử loại ấy. Phép quay "không quay gì cả" cũng tính là một.
:::

::: law law:stp-symmetry (Chia cho số đối xứng) {lean="none: mỗi vị trí đã bị đếm s lần; bài thử điều này cho phân tử thẳng, với các mức chẵn và lẻ"}
Trong một chất khí ấm, cái tổng theo các trạng thái quay được chia cho $s$. Với phân tử thẳng,
$$ q_\mathrm{rot} = \frac{T}{s\,\theta_\mathrm{r}}. $$ {#eq:stp-rot-s}
:::

Chỉ phép quay mới được tính, vì phân tử quay được chứ không lật thành ảnh trong gương được. Để đếm cho khỏi sai, hãy chọn một nguyên tử rồi hỏi hai câu. Phép quay đưa được nó đến bao nhiêu chỗ? Và bao nhiêu phép quay để nó ở nguyên chỗ? Tích của hai số là $s$.

::: figure fig:stp-counting-turns {fig=p6-05-counting-turns width=1 interactive=counting-turns}
Nước, ammonia và methane, mỗi phân tử với một phép quay đưa nó trùng với chính nó. Đường gạch là trục. Trong hình động, bạn tự làm các phép quay, và một bộ đếm đi cùng bạn.
:::

::: example ex:stp-methane (Mười hai phép quay của methane)
Methane (metan) có một carbon ở giữa và bốn hydrogen ở bốn đỉnh của một hình tứ diện. Hãy chọn một hydrogen. Phép quay đưa được nó đến bốn chỗ. Khi nó ở nguyên chỗ, phân tử vẫn quay được quanh liên kết của hydrogen ấy. Có ba phép quay đưa ba hydrogen kia về chỗ của nhau: không quay gì cả, một phần ba vòng và hai phần ba vòng. Vậy $s = 4\times3 = 12$.

Hãy đếm theo cách khác. Có phép quay "không quay gì cả". Có bốn liên kết làm trục, mỗi trục hai phép quay, thành 8. Rồi có ba trục đi qua giữa các liên kết, mỗi trục một phép quay nửa vòng. Tất cả là $1 + 8 + 3 = 12$.

*Nhìn lại.* Methane ấm chỉ có một phần mười hai số trạng thái quay mà nó sẽ có nếu bốn đỉnh khác nhau.
:::

::: figure fig:stp-symmetry-table {fig=p6-05-symmetry-table width=1}
Số đối xứng của mười phân tử, và phần entropy mà nó lấy đi: $R\ln s$.
:::

## Cặp sinh đôi {#sec:stp-twins}

Bây giờ đến câu hỏi ở trang đầu. Carbon monoxide có $s = 1$, còn nitơ có $s = 2$. Vậy carbon monoxide có số trạng thái quay gấp đôi, và entropy của nó lớn hơn $R\ln2 = 5{,}76$ J/(K mol). Một phần nhỏ còn lại đến từ $\theta_\mathrm{r}$, hơi nhỏ hơn ở CO. @exr:stp-six-apart cộng tất cả lại. Các bảng số ghi 197,65 và 191,61, tức là chênh nhau 6,04.

Nhiệt dung không hề biết chuyện này. Số $s$ là một thừa số cố định trong $q$, và độ dốc của logarit không nhìn thấy nó. Hai khí có cùng một bậc cầu thang thứ hai. *Có những điều hiện ra trong nhiệt dung, và có những điều chỉ hiện ra trong entropy.*

::: check chk:stp-symmetry
$s$ của ethene, của benzene và của chloromethane là bao nhiêu? @fig:stp-check-symmetry vẽ cả ba.
:::

::: figure fig:stp-check-symmetry {fig=p6-05-check-symmetry width=1}
Ba phân tử. Ethene (etilen) và benzene (benzen) thì phẳng. Chloromethane (metyl clorua) có một chlorine và ba hydrogen.
:::
