---
title: HD bằng bút chì
source: content/P6-statistical-thermodynamics/07-equilibrium-from-spectra/03-hd-with-a-pencil.md
source_hash: ef5eee70
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ đến cột mốc của chương. Bạn tính $K$ của $\ce{H2 + D2 <=> 2 HD}$ ở 298,15 K, từ ba khối lượng và ba phổ. Con số ấy có bốn phần, và mỗi phần là một chuyển động hoặc một bậc. Hãy lấy từng phần một.

## Bay: chỉ có các khối lượng {#sec:keq-flying}

Hai phân tử bên trái, hai phân tử bên phải: chỗ rộng cho mỗi phân tử triệt tiêu. Trong $\Lambda$, mọi thứ đều như nhau với ba chất khí, chỉ trừ khối lượng, và $1/\Lambda^3$ tăng theo $m^{3/2}$ (@def:mon-wavelength).

::: law law:keq-mass-factor (Phần của các khối lượng) {lean="none: tỉ số của ba bước sóng nhiệt, trong đó mọi thứ trừ khối lượng đều triệt tiêu"}
Khi số phân tử không thay đổi, chuyển động bay cho thừa số $\prod_i m_i^{3\nu_i/2}$. Với $\ce{H2 + D2 <=> 2 HD}$, đó là
$$ \left(\frac{m_\mathrm{HD}^2}{m_\mathrm{H_2}\,m_\mathrm{D_2}}\right)^{3/2} = \left(\frac{\qty{3.0219}{}^2}{\qty{2.0157}{}\times\qty{4.0282}{}}\right)^{3/2} = \qty{1.193}{}. $$ {#eq:keq-mass-factor}
:::

Điều này giúp $\ce{HD}$ một chút. Lấy khối lượng bằng số nguyên thì bạn thấy vì sao: $3\times3$ lớn hơn $2\times4$. Hai khối lượng bằng nhau có tích lớn hơn hai khối lượng khác nhau có cùng tổng.

## Các sàn: liên kết không bao giờ đứng yên {#sec:keq-floors}

Ba phân tử có cùng số electron và cùng hai điện tích. Vậy chúng có cùng một cái giếng (@fig:keq-zero-points). Nhưng cặp nhẹ dao động nhanh hơn cặp nặng, và nằm cao hơn so với đáy.

::: figure fig:keq-zero-points {fig=p6-07-zero-points-of-three width=1}
Một cái giếng cho ba phân tử. Mức thấp nhất của mỗi phân tử nằm cao hơn đáy giếng: 2170 cm⁻¹ với $\ce{H2}$, 1884 với $\ce{HD}$ và 1542 với $\ce{D2}$. Tính từ các hằng số của phổ [@huberherzberg2026].
:::

$\ce{HD}$ nằm giữa hai phân tử kia. Nếu nó nằm đúng chính giữa thì các sàn sẽ triệt tiêu nhau. Nó nằm cao hơn chính giữa một chút:
$$ 2\times\qty{1883.66}{} - \qty{2170.27}{} - \qty{1542.30}{} = \qty{54.75}{cm^{-1}}, $$
và đó là $\Delta E_0 = \qty{655}{J/mol}$ (@fig:keq-floor-of-hd). Ở 298,15 K, cái giá ấy là thừa số
$$ \mathrm{e}^{-655/(\qty{8.3145}{}\times\qty{298.15}{})} = \qty{0.768}{}. $$ {#eq:keq-floor-hd}

::: figure fig:keq-floor-of-hd {fig=p6-07-floor-of-hd width=1}
Bước từ sàn này lên sàn kia, vẽ phóng to. Hai phân tử $\ce{HD}$ nằm cao hơn một $\ce{H2}$ và một $\ce{D2}$ là 54,8 cm⁻¹.
:::

655 J/mol không nhiều. Đó là một phần sáu trăm của năng lượng làm đứt liên kết. Thế mà nó lấy đi gần một phần tư của $K$. Tất cả chỉ vì không liên kết nào đứng yên được. Nếu không có năng lượng điểm không thì $K$ ở nhiệt độ phòng sẽ là 4,25, hơn số 4 của các tấm thẻ một chút.

## Quay: ba cái tổng {#sec:keq-turning}

Với chuyển động quay, bạn cần ba cái tổng, cộng từng số hạng (@fig:keq-terms). $\ce{HD}$ có hai đầu khác nhau, và mọi cách quay đều được phép. $\ce{H2}$ có các trọng số 1/4 và 3/4 cho $J$ chẵn và $J$ lẻ, còn $\ce{D2}$ có 6/9 và 3/9 (@law:oph-weights). Các trọng số đã được chia cho số tất cả các trạng thái spin, để chúng thuộc về một phân tử không kể đến spin.

::: figure fig:keq-terms {fig=p6-07-hd-term-by-term width=1}
Các số hạng của ba cái tổng cho chuyển động quay ở 298,15 K. Độ lớn của mỗi cột là số hạng của nó. Công thức ngắn của Chương 5 sẽ cho 4,640; 1,747 và 3,465.
:::

Các tổng là 4,988; 1,922 và 3,636. Vậy chuyển động quay cho
$$ \frac{\qty{4.988}{}^2}{\qty{1.922}{}\times\qty{3.636}{}} = \qty{3.560}{}. $$ {#eq:keq-turning}
Bạn có thể hỏi số 4 của các tấm thẻ đâu rồi. Nó ở đây: mỗi phân tử có hai đầu giống nhau chỉ có một nửa số cách quay, và có hai phân tử như thế. Với các công thức ngắn, tỉ số sẽ là $4\times0{,}889$, và số 0,889 là do khối lượng ở hai đầu.

::: example ex:keq-hd-parts (Bốn phần ở 298,15 K)
Dao động trước, vì nó ngắn. Bậc đầu tiên của $\ce{D2}$ là thấp nhất trong ba, 4305 K. Cái tổng là $1 + \mathrm{e}^{-4305/298{,}15}$, và đó là 1 đến sáu chữ số. Với hai phân tử kia cũng thế, mà còn nhiều số không hơn. Vậy dao động cho 1,000. Bây giờ nhân lại:
$$ K = \qty{1.193}{}\times\qty{3.560}{}\times\qty{1.000}{}\times\qty{0.768}{} = \qty{3.26}{}. $$
Còn thí nghiệm? Gần nhiệt độ này, ở 296,8 K, người ta đo được 3,28 (@fig:keq-old-points).

*Nhìn lại.* Không có gì trong số 3,26 được chỉnh cho khớp. Ba khối lượng đến từ một máy đo phổ khối lượng, còn các hằng số của dao động và chuyển động quay đến từ ánh sáng. Số 3,28 đến từ một hỗn hợp khí. Lần này đó là một phép thử: hai con đường không có con số nào chung.
:::

::: figure fig:keq-four-parts {fig=p6-07-four-parts-of-hd width=1}
Bốn phần, vẽ thành các bước trên một trục mà ở đó hai bước dài bằng nhau là hai thừa số bằng nhau. Khối lượng và chuyển động quay đi lên đến 4,25, rồi sàn đưa hằng số xuống 3,26.
:::

## Lạnh và nóng {#sec:keq-cold-and-hot}

Một chương trình làm được như thế ở mọi nhiệt độ. @fig:keq-curve có đường cong và các điểm.

::: figure fig:keq-curve {fig=p6-07-hd-climbs-to-four width=1}
Hằng số của $\ce{H2 + D2 <=> 2 HD}$ từ 50 đến 2000 K. Đường: các tổng của chúng tôi, từ khối lượng và phổ. Chấm: số đo, đọc từ Hình 5 của [@woolley1948].
:::

| $T$ (K) | 50 | 83 | 100 | 195 | 298,15 | 383 | 1000 | 2000 |
| --------------- | -----: | -----: | -----: | -----: | -----: | -----: | -----: | -----: |
| khối lượng × quay | 6,458 | 5,344 | 4,965 | 4,305 | 4,247 | 4,244 | 4,243 | 4,243 |
| dao động | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 | 0,995 | 0,978 |
| sàn | 0,207 | 0,387 | 0,455 | 0,668 | 0,768 | 0,814 | 0,924 | 0,961 |
| $K$ | 1,34 | 2,07 | 2,26 | 2,87 | 3,26 | 3,45 | 3,90 | 3,99 |

Table: Các phần của $K$. Bảng này và @fig:keq-which-part cho thấy phần nào làm việc ở đâu.

::: figure fig:keq-which-part {fig=p6-07-which-part-is-cold width=1}
Logarit của $K$ và của các phần của nó theo $1/T$. Đầu nóng ở bên trái. Sàn là một đường thẳng đi xuống. Khối lượng và chuyển động quay đi lên khi lạnh, và làm cong cái tổng.
:::

Khi lạnh, hai thứ kéo ngược nhau. Sàn lấy đi mỗi lúc một nhiều. Chuyển động quay trả lại một chút: khi các bậc của $\ce{H2}$ trở nên quá cao so với $kT$, cái tổng của nó giảm nhanh hơn của $\ce{HD}$. Nhưng sàn thắng, và ở 0 K sẽ chẳng còn chút $\ce{HD}$ nào.

Bây giờ bạn kiểm tra được dự đoán ở trang đầu. Gọi phần của $\ce{HD}$ là $x$, và chia đều phần còn lại. Khi đó $K = x^2/(\tfrac{1-x}{2})^2$, và
$$ x = \frac{\sqrt K}{2 + \sqrt K}. $$ {#eq:keq-share-hd}
Ở 83 K, $K = 2{,}07$ cho $x = 0{,}418$. Các tấm thẻ cho 0,500. Vậy trong 200 phân tử có 84 phân tử $\ce{HD}$, chứ không phải 100. Ở 2000 K là 0,4995, và không nhà hoá học nào phân biệt nổi chất khí với các tấm thẻ.

::: figure fig:keq-scatter {fig=p6-07-points-and-their-scatter width=1}
Mỗi điểm đo so với đường cong, tính bằng phần trăm. Khoảng cách trung bình là 4 %. Hai điểm ở 670 K lệch 11 %, mỗi điểm về một phía.
:::

Khớp như thế có tốt không? @fig:keq-scatter nhìn gần hơn. Trong 17 điểm, 9 điểm nằm cách đường cong không quá 3 %. Những chỗ lệch nhiều nhất ở hai đầu, khi lạnh và ở 670 K, nơi chính các điểm cũng không khớp với nhau. Đường cong không cần chúng giúp gì. Các tác giả của bài tổng quan cũng nghĩ gần như thế: họ tin đường cong tính từ phổ hơn các điểm đo [@woolley1948].

## Rốt cuộc, vì sao lại là bốn {#sec:keq-hot}

::: law law:keq-hot-limit (Giới hạn nóng của một phản ứng trao đổi) {lean="none: các khối lượng và các hằng số của lò xo triệt tiêu; phần đại số nằm trong bài tập"}
Hai cặp nguyên tử đổi bạn cho nhau, còn các liên kết giữ nguyên. Khi $kT$ lớn so với mọi bậc, chỉ còn lại các số đối xứng $s_i$:
$$ K = \prod_i s_i^{-\nu_i}. $$ {#eq:keq-hot-limit}
Với $\ce{H2 + D2 <=> 2 HD}$, đó là $2\times2/(1\times1) = 4$.
:::

Khi nóng, một phân tử là hai quả cầu nối bằng lò xo, và các định luật Newton là đủ tốt. Khi ấy khối lượng của một nguyên tử nói nó chuyển động thế nào, nhưng không nói tìm thấy nó *ở đâu*. Vậy các khối lượng biến khỏi phép đếm, và cái còn lại là việc đếm các chữ cái. Đó là lí do các tấm thẻ nói đúng về khí nóng. @exr:keq-four làm phần đại số.

::: example ex:keq-hd-hot (Ở 1000 và 2000 K)
Ở 2000 K, khối lượng và chuyển động quay cho 4,243, sàn cho 0,961, còn dao động cho 0,978, vì bây giờ có vài phân tử dao động, và $\ce{D2}$ nhiều hơn $\ce{HD}$. Tích là 3,99. Ở 1000 K là $4{,}243\times0{,}995\times0{,}924 = 3{,}90$. Trong một liên kết thật, các bậc còn co lại dần khi nó dao động. Kể cả điều này, chương trình tìm ra 3,985 ở 2000 K.

*Nhìn lại.* Lấy riêng từng phần thì phần nào cũng sai. Khối lượng và chuyển động quay ở trên 4, còn hai phần kia ở dưới 1. Số 4 đến từ tất cả cùng nhau.
:::

::: example ex:keq-short-formula-too-far (Dùng công thức ngắn quá xa)
Có người muốn đỡ việc. "Khi nóng thì sàn chẳng tốn gì, còn với chuyển động quay tôi lấy $T/\theta_\mathrm{r}$." Với $\theta_\mathrm{r}$ ở @sec:stp-theta, người ấy tìm được
$$ \qty{1.193}{}\times4\times\frac{\qty{85.35}{}\times\qty{43.03}{}}{\qty{64.26}{}^2} = \qty{4.24}{}, $$
ở mọi nhiệt độ, và tự hỏi vì sao không phải là 4. Người ấy đã quên dao động. "Nóng" nghĩa là $kT$ cao hơn *mọi* bậc, kể cả những bậc 5000 K. Khi đó mỗi cái tổng của dao động là $T/\theta_\mathrm{v}$, và cả ba cùng cho thừa số còn thiếu, 0,943. Chừng nào các liên kết còn ngủ thì còn cái sàn. Khi chúng thức dậy, các tổng của chúng thế chỗ cho nó.
:::

::: check chk:keq-other-isotopes
@fig:keq-others có ba phản ứng trao đổi: $\ce{H2 + D2}$, rồi $\ce{^14N2 + ^15N2}$, rồi $\ce{^35Cl2 + ^37Cl2}$. Cả ba đều tạo ra phân tử có hai đầu khác nhau. Vào một ngày ấm, $K$ nào gần 4 nhất, và $K$ nào xa 4 nhất?
:::

::: figure fig:keq-others {fig=p6-07-check-other-isotopes width=1}
Ba cặp hạt nhân đổi bạn cho nhau. Kích thước của các quả cầu vẽ theo khối lượng.
:::
