---
title: Những con số lớn
source: content/F1-mathematics-for-chemists/11-counting-and-chance/03-big-numbers.md
source_hash: 5c9971fe
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai người bạn tung đồng xu. Một người tung 100 lần và được 53 mặt ngửa. Người kia tung 10 000 lần và được 5036. "Mình gần một nửa hơn," người thứ nhất nói, "mình lệch 3, còn cậu lệch 36." "Không, mình mới gần hơn," người thứ hai nói. "Cậu có 53 phần trăm, còn mình có 50,36 phần trăm."

Ai đúng? Hãy quyết định trước khi đọc tiếp.

Cả hai đều đúng. Họ trả lời hai câu hỏi khác nhau, và ngẫu nhiên đối xử với hai câu hỏi ấy theo hai cách ngược nhau. @fig:cha-share-of-heads cho thấy điều đó với một dãy lần tung.

::: figure fig:cha-share-of-heads {fig=f1-11-share-of-heads width=1 interactive=share-of-heads}
Mười nghìn lần tung một đồng xu liên tiếp, mô phỏng với số khởi đầu 1. (a) Số mặt ngửa trừ đi một nửa số lần tung. (b) Tỉ lệ mặt ngửa. Dải tô màu đi ra mỗi bên một $\sigma$.
:::

*Số* mặt ngửa chạy ra xa một nửa. Sau 100 lần tung, dải rộng 5 về mỗi bên, và sau 10 000 lần tung thì rộng 50. *Tỉ lệ* mặt ngửa thì chạy về một nửa, và dải của nó hẹp lại. Ở đây không có gì mâu thuẫn. Dải bên trái tăng như $\sqrt N$, tức là chậm hơn $N$. Chia cho $N$ thì nó hẹp lại.

## Độ phân tán viết thành tỉ lệ {#sec:cha-relative}

::: derivation der:cha-relative (Độ phân tán tương đối) {lean="none: một phép chia hai kết quả mà chương này đã có"}
Một số đếm có trung bình $\bar k = Np$ và độ phân tán $\sigma = \sqrt{Np(1-p)}$. Hãy chia:
$$ \frac{\sigma}{\bar k} = \frac{\sqrt{Np(1-p)}}{Np} = \sqrt{\frac{1-p}{Np}} = \sqrt{\frac{1-p}{\bar k}}. $$
Với một sự kiện hiếm, $1-p$ gần bằng 1, và kết quả ngắn đến mức không thể ngắn hơn:
$$ \frac{\sigma}{\bar k} = \frac{1}{\sqrt{\bar k}}. $$ {#eq:cha-relative}
:::

*Số đếm 100 tốt đến 10 phần trăm, số đếm 10 000 tốt đến 1 phần trăm, và số đếm một triệu tốt đến 0,1 phần trăm.* Muốn thêm một chữ số, bạn phải đếm nhiều gấp một trăm lần. Đếm bằng tay thì thế là rất mệt. Nhưng hoá học có sẵn những con số lớn, như bảng sau và @fig:cha-one-over-root cho thấy.

| Đếm cái gì | Trung bình | $\sigma$ | Tỉ lệ |
| :-- | --: | --: | --: |
| chớp sáng trong 7,5 s | 3,9 | 2,0 | 51 % |
| $\ce{H+}$ tự do trong tế bào | 29 | 5,3 | 19 % |
| $\ce{H+}$ tự do trong 1 mL ở pH 7 | $6{,}0\times10^{13}$ | $7{,}8\times10^{6}$ | 1 trên 8 triệu |
| phân tử trong một mol | $6{,}0\times10^{23}$ | $7{,}8\times10^{11}$ | 1 trên $8\times10^{11}$ |

::: figure fig:cha-one-over-root {fig=f1-11-one-over-root width=1}
Độ phân tán tương đối giảm theo căn của số đếm. Cả hai trục đều là trục logarit, nên @eq:cha-relative là một đường thẳng, cứ sang phải hai bậc thì xuống một bậc.
:::

Hãy đọc lại hàng thứ ba. Trong một mililít ở đầu chương, số ion lệch đi gần tám triệu. Con số ấy nhiều hơn tất cả các ion tự do của 200 000 tế bào. Thế mà không máy đo nào nhận ra, vì nó chỉ làm pH đổi đi 0,00000006. Cốc nước không thoát khỏi ngẫu nhiên. Chỉ là thứ gì trong cốc cũng nhiều đến nỗi ta không còn thấy ngẫu nhiên nữa.

Trong nước nguyên chất, các ion đi thành cặp, và độ phân tán còn nhỏ hơn nữa, chia thêm cho $\sqrt2$. Với lập luận này thì điều đó không quan trọng.

## Áp suất có thể nhỏ đến đâu? {#sec:cha-box-of-air}

"Áp suất trong căn phòng này là 1 bar." Bây giờ hãy nghĩ đến một căn phòng nhỏ dần, nhỏ dần. Áp suất là lực đẩy của các phân tử lên thành, và nó đi theo số phân tử trong thể tích. Ở 25 °C và 1 bar có $2{,}43\times10^{25}$ phân tử trong một mét khối. Một hình lập phương cạnh 10 nm, cỡ thường gặp của một lỗ xốp, có 24 phân tử. @fig:cha-sixteen-boxes có mười sáu hình lập phương như thế.

::: figure fig:cha-sixteen-boxes {fig=f1-11-sixteen-boxes width=1}
Không khí ở 25 °C và 1 bar, cắt thành 16 hình lập phương cạnh 10 nm. Các con số được mô phỏng với số khởi đầu 4. Trong một hình lập phương, chúng lệch 20 phần trăm. Cả 16 hình cộng lại có trung bình 389 phân tử và lệch 5 phần trăm.
:::

Không ai nói rằng mọi hình lập phương ấy có cùng một áp suất. Vậy mà chúng là các mảnh của cùng một khối khí đứng yên. Sự yên tĩnh bắt đầu từ đâu? Hãy dùng @eq:cha-relative.

| Cạnh hình lập phương | Số phân tử | Độ phân tán tương đối |
| :-- | --: | --: |
| 10 nm | 24 | 20 % |
| 100 nm | 24 000 | 0,6 % |
| 1 µm | $2{,}4\times10^{7}$ | 0,02 % |
| 1 mm | $2{,}4\times10^{16}$ | 6 trên $10^{9}$ |

Một áp kế tốt đọc được áp suất chính xác đến chừng 0,1 phần trăm. Vậy từ khoảng một micrômét trở lên, khối khí có *một* áp suất, và dưới cỡ ấy thì chỉ có áp suất trung bình. Vì thế các định luật chất khí của P1 nói về áp suất mà không nhắc một lời nào đến ngẫu nhiên. Đó là những định luật của các con số lớn.

::: example ex:cha-smallest-sample (Mẫu nhỏ nhất mà vẫn trung thực)
Bạn muốn biết tỉ lệ ¹³C trong một mẫu chính xác đến 1 phần trăm. Bạn cần bao nhiêu nguyên tử?

Bạn cần đếm được 10 000 nguyên tử ¹³C. Trong tất cả các nguyên tử carbon chỉ có 1,06 phần trăm là ¹³C, nên bạn phải có $10\,000/0{,}0106 = 940\,000$ nguyên tử carbon, và một máy đếm được hết chúng. Chúng nặng $2\times10^{-17}$ g.

*Nhìn lại.* Cái cân không bao giờ gặp giới hạn này. Một phần mười miligam carbon có $5\times10^{18}$ nguyên tử. Nhưng ai đếm từng ion, từng chớp sáng hay từng tế bào thì ngày nào cũng gặp nó.
:::

## Ngẫu nhiên không trả lại {#sec:cha-memory}

Tỉ lệ quay về một nửa. Đồng xu làm điều đó bằng cách nào?

::: pitfall pit:cha-memory (Bây giờ phải là mặt sấp)
Bạn tung được mười mặt ngửa liên tiếp. "Về lâu về dài thì mặt sấp cũng nhiều như mặt ngửa," người bạn ngồi cạnh nói, "nên bây giờ phải có thêm mấy mặt sấp." Nhiều người có cảm giác này.

Đồng xu không có trí nhớ và không mắc nợ ai. Lần tung sau vẫn là ½, như mọi lần. Thế còn về lâu về dài? Giả sử mười mặt ngửa là một chuyện bất ngờ, và từ nay mọi thứ đi đúng dự tính. Sau 100 lần tung nữa, bạn có khoảng $10 + 50 = 60$ mặt ngửa trong 110 lần, tức là 54,5 phần trăm. Sau 10 000 lần nữa là 5010 trong 10 010, tức là 50,05 phần trăm. Mười mặt ngửa vẫn còn đó. Không có gì trả chúng lại. Chúng chỉ *chìm* trong con số lớn, như ở @fig:cha-drown.

Một nguyên tử phóng xạ đã sống lâu cũng không "đến lượt", và một phân tử chưa phản ứng cũng thế.
:::

::: figure fig:cha-drown {fig=f1-11-drown width=1}
Mười mặt ngửa lúc đầu, rồi sau đó đúng như dự tính. (a) Phần dôi của số mặt ngửa so với một nửa đứng mãi ở 5. (b) Dù vậy, tỉ lệ vẫn đi về một nửa.
:::

## Tất cả về một phía {#sec:cha-half-empty}

Có thể nào toàn bộ không khí trong căn phòng này dồn sang nửa bên kia, để bạn ngồi lại mà không có gì để thở? Bạn đã biết phép đếm từ @fig:why-four-particles. Một phân tử ở nửa bên trái với xác suất ½. Với $N$ phân tử không để ý gì đến nhau, xác suất là $(\tfrac12)^N$.

@fig:cha-half-empty-room có ba cái hộp như thế.

::: figure fig:cha-half-empty-room {fig=f1-11-half-empty-room width=1}
Các phân tử trong một cái hộp, mô phỏng với số khởi đầu 6, và xác suất để vào một lúc nào đó tất cả đều ở nửa bên trái.
:::

Với 20 phân tử, xác suất là một phần triệu. Nếu cách sắp xếp thay đổi một nghìn triệu lần mỗi giây thì mỗi giây bạn sẽ thấy chuyện ấy một nghìn lần. Với 100 phân tử thì là một trên $1{,}3\times10^{30}$, và cùng tốc độ ấy, bạn phải đợi $4\times10^{13}$ năm. Vậy cái nửa trống mất đi ở đâu đó giữa 20 và 100 phân tử. Một lít không khí có $2{,}4\times10^{22}$.

Các phân tử không lấp đầy nửa trống *vì* nó trống. Không phân tử nào biết là có chỗ còn bỏ không. Chúng cứ chuyển động như chúng chuyển động, và trong tất cả các cách ở trong hộp, gần như mọi cách đều trải ra cả hai nửa.

Với một lít thì $2^{N}$ lớn đến đâu? Nó có $7\times10^{21}$ chữ số. Mỗi trang 3000 chữ số thì con số ấy chiếm hơn $10^{18}$ trang. Không thể viết ra những con số như thế. Nhưng ta viết được logarit của nó: $N \ln 2 = 1{,}7\times10^{22}$. Muốn đếm số cách của một mẫu thật, ta phải đếm bằng logarit.

## Logarit của N! {#sec:cha-stirling}

@eq:cha-ways đếm bằng giai thừa, và giai thừa tăng không nương tay. Hãy hỏi máy tính bỏ túi $69!$, nó trả lời $1{,}7\times10^{98}$. Với $70!$ thì nhiều máy báo lỗi, vì số mũ cần đến ba chữ số. Ta thì lại muốn giai thừa của một mol.

::: derivation der:cha-stirling ($\ln N!$ là một diện tích)
1. Một tích trở thành một tổng:
$$ \ln N! = \ln 1 + \ln 2 + \ln 3 + \dots + \ln N. $$
2. Hãy đọc mỗi số hạng như một dải rộng 1 và cao $\ln k$, như ở @fig:cha-stirling. Khi $N$ lớn, các dải ấy gần bằng diện tích dưới đường cong $\ln x$ từ 1 đến $N$.
3. Độ dốc của $x \ln x - x$ là $\ln x + x \cdot \tfrac1x - 1 = \ln x$. Vậy theo @eq:are-ends, diện tích là
$$ \int_1^N \ln x\,\mathrm{d}x = N \ln N - N + 1. $$
4. Nếu $N$ lớn thì không ai thấy thiếu số 1:
$$ \ln N! \approx N \ln N - N. $$ {#eq:cha-stirling}
:::

::: lean der:cha-stirling
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra xem các dải cách diện tích bao xa. Với mọi $N$ từ 1 trở lên, $\ln N!$ không nhỏ hơn $N\ln N - N + 1$, và chỉ lớn hơn nhiều nhất là $\ln N$. Từ $N = 8$ trở lên, @eq:cha-stirling thấp hơn giá trị đúng nhiều nhất là tỉ lệ $3/N$ của chính nó. Với 1000 hạt, đó là 0,3 phần trăm, và với một mol thì không ai đo được.
:::

::: figure fig:cha-stirling {fig=f1-11-stirling width=1}
(a) Các dải $\ln 2, \ln 3, \dots, \ln 12$ và đường cong $\ln x$. Mỗi dải đứng ở bên trái con số của nó. Những mẩu nhọn nhỏ trên đường cong là phần mà diện tích bỏ sót. (b) Sai số của @eq:cha-stirling, tính bằng phần trăm của $\ln N!$.
:::

Đây là [công thức Stirling]{.idx} ở dạng ngắn. Nó tốt đến đâu?

| $N$ | $\ln N!$ | $N\ln N - N$ | Sai số |
| --: | --: | --: | --: |
| 10 | 15,10 | 13,03 | 14 % |
| 100 | 363,74 | 360,52 | 0,9 % |
| 1000 | 5912,1 | 5907,8 | 0,07 % |
| $10^6$ | 12 815 518 | 12 815 511 | 0,00006 % |

Bản thân hiệu số thì tăng, từ 2 lên 3, lên 4 rồi lên 8. Nhưng tỉ lệ của nó mất dần. Lại là câu chuyện của hai người bạn.

::: example ex:cha-mole-of-ways (Số cách của một mol)
Có bao nhiêu cách lấp đầy một mol chỗ, một nửa bằng ⁷⁹Br và một nửa bằng ⁸¹Br? Gọi $N$ là số chỗ. Khi đó $W = N!/[(N/2)!\,(N/2)!]$, và
$$ \ln W = N\ln N - N - 2\left(\frac N2 \ln\frac N2 - \frac N2\right) = N \ln N - N\ln\frac N2 = N \ln 2. $$
Với nhà hoá học, con số này có ý nghĩa. Theo @eq:why-boltzmann, entropy của các cách ấy là $k_\mathrm{B}\ln W = N k_\mathrm{B}\ln 2$. Với một mol thì đó là $R \ln 2 = \qty{5.76}{J/(mol.K)}$.

*Nhìn lại.* $N\ln2$ là logarit của $2^N$, và đó là số của *tất cả* các cách, với mọi cách chia có thể có. Cách chia đều có chiếm hết chúng không? Không. Với 100 chỗ, nó có 8 phần trăm trong số đó. Nhưng $\ln 0{,}08$ là $-2{,}5$, và bên cạnh $\ln 2^{100} = 69{,}3$ thì thế là ít. Với một mol, phần ấy nhỏ đến mức bạn không thể đo được.
:::

Các nhà hoá học dùng entropy đều dựa vào điều này. Họ chỉ đếm các cách của cách chia có xác suất lớn nhất, và như thế cũng tốt như đếm tất cả.

::: check chk:big-numbers
1. Bạn tung một triệu đồng xu. Theo dự tính bạn lệch khỏi một nửa bao xa, tính bằng số mặt ngửa và tính bằng phần trăm?
2. Một máy dò đếm từng ion. Nó phải đếm bao nhiêu ion để sai số do ngẫu nhiên chỉ còn 0,01 phần trăm?
3. Một hình lập phương không khí ở 1 bar và 25 °C có trung bình 100 phân tử. Cạnh của nó dài bao nhiêu? Áp suất của nó lệch bao nhiêu?
4. Sau 1000 lần tung bạn có 520 mặt ngửa. Bạn tung thêm 1000 lần nữa. Theo dự tính, cả 2000 lần có bao nhiêu mặt ngửa? Người bạn ngồi cạnh nói 1000. Bạn ấy đã nhầm điều gì với điều gì?
5. Tính $\ln 50!$ bằng công thức ngắn. Giá trị đúng là 148,48. Sai số lớn hơn hay nhỏ hơn so với $N = 100$, xét về số và xét về tỉ lệ?
:::

Cho đến giờ, lúc nào cũng có ai đó cho ta biết xác suất $p$: một bảng đồng vị, hay đồng xu cân đối. Bây giờ hãy lấy một đám đông phân tử cùng chia nhau một kho năng lượng. Không ai cho ta biết xác suất để một phân tử có nhiều năng lượng. Ta sẽ phải tìm ra nó bằng cách đếm.
