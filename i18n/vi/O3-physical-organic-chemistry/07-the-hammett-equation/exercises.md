---
title: Bài tập
source: content/O3-physical-organic-chemistry/07-the-hammett-equation/exercises.md
source_hash: 430f87d7
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao có một gợi ý trong phần lời giải. Mọi bài đều làm bằng giấy và bút chì. Hãy lấy σ từ bảng ở Mục 7.1 và σ⁺ từ bảng ở Mục 7.3. Khi không nói gì khác, độ dốc của các ester là 2,48 và đường thẳng cắt $\sigma = 0$ ở độ cao 0,07.

## Những bước đầu tiên

::: exercise exr:ham-sigma-from-an-acid {level=1 kind=computation}
Một danh sách hiện đại có các giá trị p$K_\mathrm{a}$ sau đây trong nước ở 25 °C [@iupac2026]: benzoic acid 4,204; 3-bromobenzoic acid 3,813; 4-bromobenzoic acid 3,963; 3-fluorobenzoic acid 3,862; 4-fluorobenzoic acid 4,153.

- *(a)* Hãy viết σ theo các giá trị p$K_\mathrm{a}$ thay cho các hằng số.
- *(b)* Hãy tính $\sigma_m$ và $\sigma_p$ của bromine và của fluorine.
- *(c)* Hãy so với bảng. Trong bốn con số, bạn nghĩ con số nào sẽ kém chắc chắn nhất nếu tính theo phần trăm, và vì sao?
:::

::: exercise exr:ham-rate-from-the-line {level=1 kind=computation}
Trong bộ chín ester có hai ester chưa được đo: ester có $\ce{CF3}$ ở *meta*, và ester có $\ce{OCH3}$ ở *meta*.

- *(a)* Hãy dự đoán $10^5 k$ của cả hai, trong ethanol 85% ở 30 °C. Ester thường có 81,7.
- *(b)* Độ lệch thường gặp là 0,12 trong logarit. Hãy cho một khoảng với mỗi dự đoán.
- *(c)* Vì sao bạn không được làm như thế với $\ce{CF3}$ ở *ortho*?
:::

::: exercise exr:ham-sign-before-the-data {level=1 kind=context}
**Trước khi nhìn.** @fig:ham-problem-sign có bốn phản ứng. Vòng mang một vị khách G ở *meta* hoặc *para*. Với mỗi phản ứng, hãy viết ra dấu của ρ mà bạn dự đoán và một dòng nêu lí do. Hãy viết cả điều bạn sẽ nghĩ nếu ra dấu ngược lại. Rồi hãy lật sang lời giải. Ở đó có các độ dốc đo được.
:::

::: figure fig:ham-problem-sign {fig=o3-07-problem-sign-before-data width=1}
Bốn phản ứng cho @exr:ham-sign-before-the-data. Chỗ thay đổi được tô màu.
:::

::: exercise exr:ham-two-places {level=1 kind=context}
Có người nói: "Chlorine là nhóm kéo electron, nên 4-chlorobenzoic acid phải mạnh hơn 3-chlorobenzoic acid. Ở đó nó ngồi cuối vòng và có con đường thông thoáng đến nhóm acid."

- *(a)* Nửa đầu của câu có đúng không? Hãy nhìn bảng mười acid.
- *(b)* Kết luận có đúng không?
- *(c)* Hãy giải thích thứ tự của ba acid, không có chlorine, có chlorine ở *meta* và có chlorine ở *para*, bằng hai con đường của @fig:ham-meta-para.
:::

## Hai ý cùng lúc

::: exercise exr:ham-ortho-leaves {level=2 kind=data views=true}
Vẫn nguồn ấy có bốn ester *ortho*, trong ethanol 85% ở 30 °C [@roberts1977]. $10^5 k$ là 15,8 với $\ce{CH3}$; 462 với $\ce{F}$; 267 với $\ce{Cl}$ và 912 với $\ce{NO2}$. Một sinh viên gán cho mỗi ester giá trị $\sigma_p$ của vị khách, rồi đặt chúng vào đồ thị (@fig:ham-problem-ortho).

- *(a)* Mỗi ester chậm hơn hay nhanh gấp mấy lần so với điều đường thẳng nói? Hãy lấy $\sigma_p$ = −0,17; 0,06; 0,22 và 0,77.
- *(b)* Ba ester quá chậm và một ester quá nhanh. Ba ester kia có gì chung, và fluorine khác ở chỗ nào?
- *(c)* Hãy vẽ ba thứ cho ester nitro ở *ortho*: ta thấy gì trong bình, các hạt làm gì khi hydroxide đến, và điểm trên đồ thị.
- *(d)* Một cái thước mới, "σ cho *ortho*", có giúp được không? Bạn phải chứng tỏ điều gì trước đã?
:::

::: figure fig:ham-problem-ortho {fig=o3-07-problem-ortho-leaves width=1}
Bốn ester *ortho* đặt trên cái thước $\sigma_p$, cùng đường thẳng của chín ester kia, cho @exr:ham-ortho-leaves.
:::

::: exercise exr:ham-two-media {level=2 kind=data views=true}
Các ethyl benzoate với hydroxide ở 25 °C trong hai hỗn hợp [@nbs1951]. Bảng cho $\lg(k/k_0)$, còn $k_0$ là 5,85 × 10⁻⁴ L/(mol s) trong ethanol có nước và 2,87 × 10⁻³ L/(mol s) trong acetone có nước.

| Khách | σ | Ethanol có nước | Acetone có nước |
| ------ | ------ | ------ | ------ |
| *p*-$\ce{OCH3}$ | −0,27 | −0,71 | không đo |
| *p*-$\ce{CH3}$ | −0,17 | −0,37 | −0,39 |
| *m*-$\ce{CH3}$ | −0,07 | −0,13 | −0,22 |
| không có | 0 | 0 | 0 |
| *p*-$\ce{Br}$ | 0,23 | 0,69 | không đo |
| *m*-$\ce{Cl}$ | 0,37 | 0,91 | không đo |
| *p*-$\ce{NO2}$ | 0,78 | không đo | 1,93 |

- *(a)* Hãy khớp cả hai đường thẳng, mỗi đường kèm sai số của nó (@fig:ham-problem-media).
- *(b)* Trong hỗn hợp nào ester thường nhanh hơn, và nhanh gấp mấy lần?
- *(c)* Một người bạn nói: "Acetone làm mọi thứ nhanh hơn, nên ở đó độ dốc phải lớn hơn." Hai con số của bạn nói gì?
- *(d)* Độ dốc thứ hai dựa vào đâu? Bạn sẽ đo vị khách nào tiếp theo trong acetone?
:::

::: figure fig:ham-problem-media {fig=o3-07-problem-two-media width=1}
Hai bộ số của @exr:ham-two-media. Trục đứng của mỗi bộ là chính $\lg k$, không phải một tỉ số.
:::

::: exercise exr:ham-acid-and-base {level=2 kind=context}
**Nó không cho biết điều gì?** Các ethyl benzoate có $\rho = 2{,}5$ với hydroxide và $\rho = 0{,}0$ với một acid mạnh. Một bản báo cáo rút ra bốn kết luận. Với mỗi kết luận, hãy cho biết các độ dốc *cho phép* nó, *loại bỏ* nó, hay *không cho biết gì* về nó.

- *(a)* "Với acid, vòng không cảm thấy thay đổi nào, vậy không có điện tích xuất hiện ở bất cứ đâu trong phân tử."
- *(b)* "Hai phản ứng không có cùng một ngọn đèo."
- *(c)* "Với hydroxide, tấn công là giai đoạn chậm, còn việc mất ethoxide thì nhanh."
- *(d)* "Với acid, phản ứng chậm hơn."
:::

::: exercise exr:ham-eight-points {level=2 kind=data}
**Tám điểm và ba câu chuyện.** Các con số là của một mô hình. Một phản ứng của tám chloride cho các logarit sau (@fig:ham-problem-curved):

| Khách | $\lg(k/k_0)$ | Khách | $\lg(k/k_0)$ |
| ------ | ------ | ------ | ------ |
| *m*-$\ce{CH3}$ | 0,25 | *p*-$\ce{OCH3}$ | 2,38 |
| *m*-$\ce{OCH3}$ | −0,20 | *p*-$\ce{CH3}$ | 0,90 |
| *m*-$\ce{Cl}$ | −1,17 | *p*-$\ce{Cl}$ | −0,37 |
| *m*-$\ce{NO2}$ | −2,03 | *p*-$\ce{CF3}$ | −1,78 |

Người ta kể ba câu chuyện. *Thứ nhất*: ở đầu bên trái, một cơ chế mới bắt đầu, nên đồ thị cong lên. *Thứ hai*: giai đoạn chậm thay đổi. *Thứ ba*: cái thước sai.

- *(a)* Chỉ từ hình dạng, không cần phép thử nào khác, đã loại bỏ được một trong ba câu chuyện. Đó là câu chuyện nào?
- *(b)* Hãy vẽ riêng các khách ở *meta*. Bạn thấy gì? Điều đó ủng hộ câu chuyện nào?
- *(c)* Bây giờ hãy thử với σ⁺. Với các khách ở *meta*, bài tổng quan có −0,07; 0,05; 0,40 và 0,67, còn với $\ce{CF3}$ ở *para* là 0,61 [@fernandes2021]. Hãy cho độ dốc, sai số của nó và $R^2$ với cả hai cái thước.
- *(d)* Phản ứng làm gì ở gần vòng?
:::

::: figure fig:ham-problem-curved {fig=o3-07-problem-curved-plot width=1}
Một mô hình cho @exr:ham-eight-points. Điểm đặc là khách ở *meta*, điểm rỗng là khách ở *para*.
:::

::: exercise exr:ham-weight-of-a-point {level=2 kind=computation}
Không phải điểm nào cũng có tiếng nói như nhau trong một độ dốc. Nếu một điểm dời lên $d$, độ dốc dời đi $d(\sigma - \bar\sigma)/S$. Với chín ester, trung bình là $\bar\sigma = 0{,}18$, và $S = \sum(\sigma - \bar\sigma)^2 = 1{,}10$.

- *(a)* Mỗi hằng số trong chín hằng số tốc độ đều có thể lớn quá 20%. Khi ấy độ dốc sẽ dời bao nhiêu nếu đó là nitro ở *para*, chloro ở *para*, methoxy ở *para*?
- *(b)* Vị khách nào có thể sai mà không làm độ dốc thay đổi? Đó có phải là một vị khách vô dụng không?
- *(c)* Bạn có tiền để đo thêm một ester, và bạn muốn sai số của độ dốc nhỏ nhất có thể. Bạn sẽ tìm ở chỗ nào trên cái thước? Đi kèm với nó là mối nguy gì?
:::

::: exercise exr:ham-next-experiment {level=2 kind=context}
**Thí nghiệm tiếp theo.** Đồ thị ở @fig:ham-problem-next là một mô hình. Nó cong xuống. Còn lại hai câu chuyện: *một giai đoạn chậm mới*, hoặc *cái thước sai cho các khách kéo*. Bạn được chọn một thí nghiệm.

- *(a)* thêm bốn vị khách ở *para* có σ trên 0,5
- *(b)* hai vị khách ở *meta*, một có σ gần 0,4 và một có σ gần 0,7
- *(c)* vẫn bảy vị khách ấy, ở nhiệt độ cao hơn 10 °C

Với thí nghiệm bạn chọn, hãy nói mỗi câu chuyện dự đoán điều gì. Rồi nói vì sao hai thí nghiệm kia kém giá trị hơn.
:::

::: figure fig:ham-problem-next {fig=o3-07-problem-next-experiment width=1}
Một mô hình cho @exr:ham-next-experiment: bảy điểm, và mọi vị khách ở phía bên phải đều ở *para*.
:::

## Cho một buổi tối dài

::: exercise exr:ham-derive-line {level=3 kind=derivation}
Giả sử một vị khách làm dời năng lượng Gibbs của điểm đầu và của ngọn đèo. Giả sử mỗi độ dời là tổng của hai phần: một phần tỉ lệ với điện tích $q$ trên nguyên tử cạnh vòng, $\delta G = -c\,\sigma q$ với một hằng số $c > 0$, trong đó $q$ âm nếu là dấu trừ, và một phần như nhau ở điểm đầu và ở ngọn đèo.

- *(a)* Hãy kiểm tra dấu: trong công thức này, một vị khách kéo có hạ năng lượng của một dấu trừ không? Nếu không, hãy sửa công thức.
- *(b)* Hãy tìm $\lg(k/k_0)$, và chứng tỏ rằng đó là một đường thẳng qua gốc toạ độ.
- *(c)* Trong mô hình này, ρ là gì? Với những phản ứng nào nó bằng 0?
- *(d)* Hãy nêu hai điều mà một ρ thật có và mô hình này không có.
:::

::: exercise exr:ham-derive-u {level=3 kind=derivation}
Một mô hình có hai con đường song song cho
$$\frac{k}{k_0} = \tfrac12\left(10^{-2\sigma} + 10^{\sigma}\right).$$

- *(a)* Hãy chứng tỏ rằng nó bằng 1 ở $\sigma = 0$. Độ dốc ở xa về bên trái và ở xa về bên phải là bao nhiêu?
- *(b)* Hãy tìm σ của vị khách chậm nhất và $k/k_0$ của nó.
- *(c)* Bây giờ hãy đặt hai thứ nối tiếp nhau, $k_0/k = \tfrac12\left(10^{2\sigma} + 10^{-\sigma}\right)$. Không cần tính lại, hãy chứng tỏ rằng đồ thị này chính là đồ thị thứ nhất, lật từ trái sang phải rồi lộn ngược từ trên xuống dưới.
- *(d)* Với hydroxide, số nhỏ nhất của các benzyl chloride là 0,54, ở $\sigma = 0{,}39$. Mô hình ở câu (a) có xuống thấp được như thế không? Điều đó cho bạn biết gì?
:::

::: exercise exr:ham-two-ch2-away {level=3 kind=estimation}
Các phenylacetic acid có $\rho = 0{,}49$, còn các benzoic acid có 1,00. Trong *3-phenylpropanoic acid*, có thêm một nhóm $\ce{CH2}$ thứ hai đứng ở giữa.

- *(a)* Hãy đoán ρ của nó. Nói rõ bạn giả thiết điều gì.
- *(b)* Trong ba họ ấy, acid có vị khách $\sigma = 0{,}78$ mạnh gấp mấy lần acid thường?
- *(c)* Một p$K_\mathrm{a}$ được đo với sai số 0,02. Ở họ thứ ba, bạn có thấy được tác dụng của vị khách này không? Có thể có bao nhiêu nhóm $\ce{CH2}$ đứng ở giữa trước khi bạn không còn thấy nó nữa?
- *(d)* Một phần tin tức đi qua khoảng không chứ không dọc theo các liên kết. Nếu tính cả điều này, con số bạn đoán lớn lên hay nhỏ đi?
:::

::: exercise exr:ham-second-parameter {level=3 kind=data}
**Có đáng không?** Hãy lấy ester thường và năm ester *para*. $\sigma_m$ là phần của sức kéo và $\sigma_p - \sigma_m$ là phần của sự lan ra, cả hai lấy từ các acid.

| Khách | $\sigma_m$ | $\sigma_p - \sigma_m$ | $\lg(k/k_0)$ |
| ------ | ------ | ------ | ------ |
| không có | 0 | 0 | 0 |
| $\ce{CH3}$ | −0,07 | −0,10 | −0,33 |
| $\ce{OCH3}$ | 0,11 | −0,38 | −0,67 |
| $\ce{F}$ | 0,34 | −0,28 | 0,49 |
| $\ce{Cl}$ | 0,37 | −0,15 | 0,64 |
| $\ce{NO2}$ | 0,71 | 0,06 | 2,02 |

Với một độ dốc, máy tính tìm được $\rho = 2{,}54$, $R^2 = 0{,}984$, và tổng bình phương còn lại là 0,074. Với hai độ dốc (@eq:ham-two-slopes), nó tìm được 2,66 cho sức kéo và 2,25 cho sự lan ra, $R^2 = 0{,}986$, và còn lại 0,061. Máy tính lấy các số chưa làm tròn, nên khi dùng bảng, bạn được các chữ số hơi khác.

- *(a)* Hãy tính con số mà độ dốc thứ hai phải vượt qua: trung bình một danh sách vô dụng sẽ mang lại bao nhiêu?
- *(b)* Hãy tính phần còn lại chia cho số điểm tự do, với cả hai phép khớp. Theo cách đo này, phép khớp nào tốt hơn?
- *(c)* Hãy viết một câu về hai độ dốc ấy cho một bài báo.
- *(d)* Bạn sẽ thêm loại khách nào để biết nhiều hơn về sự khác nhau giữa 2,66 và 2,25?
:::

::: exercise exr:ham-sentence-in-a-paper {level=3 kind=context}
**Một câu trong một bài báo.** Bài báo và các con số của nó là bịa ra. "Các hằng số tốc độ của *p*-$\ce{CH3}$, H và *p*-$\ce{Br}$ cho $\rho = -0{,}94$ với $R^2 = 0{,}98$. Điều này chứng minh rằng một cation tự do hình thành trong giai đoạn chậm." Ba logarit là 0,21; 0 và −0,17.

- *(a)* Hãy khớp lại đường thẳng và cho sai số chuẩn.
- *(b)* Có ba điểm thì một điểm là tự do. Khi ấy khoảng 95% là độ dốc ± 12,7 lần sai số chuẩn. Hãy cho khoảng ấy. Từ đó suy ra điều gì về dấu?
- *(c)* Hãy tìm ba lỗi trong câu thứ hai.
- *(d)* Hãy viết lại hai câu ấy sao cho chúng đúng.
- *(e)* Hãy nêu ba vị khách mà bạn sẽ đo tiếp theo, kèm lí do cho từng vị.
:::
