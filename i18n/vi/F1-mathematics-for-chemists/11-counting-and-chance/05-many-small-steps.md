---
title: Nhiều bước nhỏ
source: content/F1-mathematics-for-chemists/11-counting-and-chance/05-many-small-steps.md
source_hash: be5c69b5
translator: agent:vi-2026-12
reviewed_by: ""
---

Một vết màu leo lên một dải giấy cùng với nước. Lúc đầu nó là một chấm nhỏ. Lúc cuối nó rộng và mềm, sẫm ở giữa và nhạt ở rìa. Mọi phân tử trong vết đều cùng một loại, và tất cả có cùng một khoảng thời gian. Vì sao chúng không ở lại bên nhau?

Đường đi của một phân tử có câu trả lời. Nó bơi một lúc, rồi bám vào giấy một lúc, rồi lại bơi (@sec:tlc-on-and-off). Lúc nào bơi, lúc nào bám là do ngẫu nhiên. Vậy đường đi của nó là *tổng của nhiều bước nhỏ*, và mỗi bước thì có hoặc không. Đó chính là tung đồng xu.

Nếu đằng sau là những đồng xu thì vết màu có hình dạng của @fig:cha-hundred-coins. Mọi thứ khác là tổng của nhiều bước nhỏ cũng thế. Ta chỉ còn phải tìm xem hình dạng ấy là gì.

## Đường cong đằng sau các đồng xu {#sec:cha-curve}

Các xác suất của 100 đồng xu là những con số khó coi. Hãy lấy logarit của chúng rồi nhìn @fig:cha-parabola.

::: figure fig:cha-parabola {fig=f1-11-parabola width=1}
Một trăm đồng xu, số mặt ngửa hơn năm mươi là $j$. (a) Các xác suất và đường cong của @eq:cha-bell. (b) Logarit của mỗi xác suất chia cho xác suất lớn nhất, $P_0$, và một parabol.
:::

Quả đồi đã thành một parabol. Đây không phải là tình cờ.

::: derivation der:cha-gauss (Logarit là một parabol)
1. Cho $N$ đồng xu có $k$ mặt ngửa. Theo @eq:cha-ways, xác suất kế tiếp là
$$ P(k+1) = P(k) \cdot \frac{N-k}{k+1}. $$
2. Viết $k = N/2 + j$ và bỏ số 1, vì nó nhỏ bên cạnh $N/2$. Thừa số là
$$ \frac{N/2 - j}{N/2 + j} = \frac{1 - 2j/N}{1 + 2j/N}. $$
3. Lấy logarit. Theo @eq:lgs-small-x, với $x$ nhỏ thì $\ln(1+x)$ gần bằng $x$. Vậy thêm một mặt ngửa làm $\ln P$ thay đổi
$$ -\frac{2j}{N} - \frac{2j}{N} = -\frac{4j}{N}. $$
4. Đó là độ dốc của $\ln P$ tại $j$. Nó bằng không ở giữa và tăng tỉ lệ với $j$. Chỉ parabol mới có độ dốc như thế:
$$ \ln P = \ln P_0 - \frac{2j^2}{N}. $$
5. Độ phân tán của các đồng xu là $\sigma = \sqrt N/2$, nên $2/N = 1/(2\sigma^2)$. Diện tích dưới đường cong phải bằng 1. Theo @eq:are-gauss, diện tích ấy là $\sqrt{2\pi}\,P_0\,\sigma$, và từ đó ta có $P_0$. Gộp lại:
$$ P \approx \frac{1}{\sigma\sqrt{2\pi}}\;\mathrm{e}^{-j^2/(2\sigma^2)}. $$ {#eq:cha-bell}
:::

::: lean der:cha-gauss
**Một máy tính đã kiểm tra điều này.** Lean đã lấy $N = 2n$ đồng xu, với $n$ là số bất kì, và không bỏ số 1. Xác suất của $n+j$ mặt ngửa là một phần của xác suất của $n$ mặt ngửa. Với mọi $j$ nhỏ hơn $n$, phần ấy nằm giữa $\mathrm{e}^{-j^2/(n-j)}$ và $\mathrm{e}^{-j^2/(n+j)}$. Đường cong hình chuông có $\mathrm{e}^{-j^2/n}$, nằm giữa hai giá trị ấy. Vậy nó tốt ở gần giữa và thô ở xa. Lean cũng đã kiểm tra chiều cao. Xác suất ở giữa, nhân với $\sigma\sqrt{2\pi}$, đi đến 1 khi số đồng xu tăng. Chứng minh này nói về đồng xu có hai mặt như nhau.
:::

Đó là đường cong hình chuông. F3 vẽ nó từ những đồng xu của mình và dùng nó cho độ phân tán của các lần đọc (@sec:sca-more-causes). Ở đây bạn thấy công thức của nó từ đâu ra. Nó cũng đúng cho đồng xu lệch. Nếu mỗi chỗ được chọn với xác suất $p$ thì cũng các bước ấy dẫn đến cũng đường cong ấy quanh trung bình $Np$, với $\sigma^2 = Np(1-p)$.

Với 100 đồng xu thì nó tốt đến đâu? Bảng ghi các xác suất tính bằng phần trăm.

| Số mặt ngửa hơn 50 | Đếm | Hình chuông |
| --: | --: | --: |
| 0 | 7,96 | 7,98 |
| 5 | 4,85 | 4,84 |
| 10 | 1,08 | 1,08 |
| 20 | 0,0023 | 0,0027 |

::: example ex:cha-friend (Người bạn với 10 000 đồng xu)
Ở @sec:big-numbers có người tung 10 000 đồng xu và được 5036 mặt ngửa. Xác suất để được đúng con số ấy là bao nhiêu, và để được đúng 5000 là bao nhiêu?

Không máy tính bỏ túi nào cho được $10\,000!$. Đường cong hình chuông làm việc này trong một dòng. Với $\sigma = 50$, đỉnh là $1/(50\sqrt{2\pi}) = 0{,}80\,\%$. Ở $j = 36$, thừa số là $\mathrm{e}^{-36^2/(2 \cdot 50^2)} = 0{,}77$, và xác suất là 0,62 phần trăm.

*Nhìn lại.* Kết quả của người bạn có xác suất gần bằng kết quả tốt nhất. Với 5500 mặt ngửa thì số mũ là $-50$, và thừa số là $2\times10^{-22}$.
:::

## Một chuyến đi không có kế hoạch {#sec:cha-walk}

Cho một phân tử trong một ống mảnh bước sang phải khi được mặt ngửa và sang trái khi được mặt sấp. Mỗi mặt ngửa thêm vào đưa nó sang phải thêm hai chỗ, vì cùng lúc cũng bớt đi một bước sang trái. Vậy độ phân tán của vị trí là $2 \times \sqrt N/2 = \sqrt N$ bước. @fig:cha-walk có mười phân tử như thế.

Đây lại là chuyến đi của người say rượu trong P1 (@eq:gas-walk), bây giờ có thêm hình dạng. Điểm cuối có xác suất lớn nhất chính là điểm xuất phát, vậy mà chỉ có 8 phần trăm số người đi ở đó. Mỗi bước mất cùng một thời gian, nên bề rộng của đám đông tăng theo *căn* của thời gian.

::: figure fig:cha-walk {fig=f1-11-walk width=1}
Mô phỏng với số khởi đầu 5. (a) Mười chuyến đi 100 bước, tất cả từ vị trí 0. Dải tô màu đi ra mỗi bên $\sqrt N$. (b) Nơi 2000 chuyến đi 100 bước kết thúc, và hình chuông với $\sigma = 10$.
:::

::: example ex:cha-band (Đợi một dải màu)
Một dải chất màu mỏng nằm trong một ống nước đứng yên. Sau một giờ, $\sigma$ của nó là 1 mm. Khi nào thì $\sigma$ là 2 mm, và khi nào là 10 mm?

Bề rộng gấp đôi cần thời gian gấp bốn, tức là 4 giờ (@fig:cha-band). Bề rộng gấp mười cần thời gian gấp một trăm, tức là 100 giờ, hay bốn ngày.

*Nhìn lại.* Bước từng bước ngẫu nhiên là cách nhanh để đi một quãng ngắn và là cách chậm để đi một quãng dài. Tế bào cỡ 1 µm không cần cái bơm nào để các phân tử của nó trải ra. Cơ thể cỡ 1 m thì cần.
:::

::: figure fig:cha-band {fig=f1-11-band width=1}
Dải màu của ví dụ sau 1, 4 và 16 giờ, tính bằng @eq:cha-bell. Đoạn thẳng trong mỗi quả đồi đi ra mỗi bên một $\sigma$. Thời gian gấp bốn cho bề rộng gấp đôi và chiều cao còn một nửa.
:::

## Vì sao đường dài thì tách được {#sec:cha-separates}

Trở lại với dải giấy. Hai chất màu xuất phát trong cùng một vết. Chất màu lam bơi trong một nửa thời gian, chất màu đỏ trong 0,4 thời gian. Các tỉ lệ ấy là hệ số lưu của chúng (@eq:tlc-retention-factor). Hãy cắt thời gian thành $N$ mẩu ngắn, và cho rằng trong mỗi mẩu, một phân tử bơi hay bám là do ngẫu nhiên.

::: model mod:cha-swim-or-sit (Bơi hay bám)
- Trong mỗi mẩu thời gian, một phân tử bơi với xác suất $p$ và bám với xác suất $1-p$.
- Mỗi mẩu không phụ thuộc vào mẩu trước, và mỗi phân tử không phụ thuộc vào các phân tử khác.
- Phân tử nào bơi thì đi một bước cùng với chất lỏng.
:::

Khi đó quãng đường của một phân tử là một số đếm, với trung bình $Np$ và độ phân tán $\sqrt{Np(1-p)}$. @fig:cha-column cho thấy bảy mươi phân tử của mỗi chất màu.

::: figure fig:cha-column {fig=f1-11-column width=1}
Hai chất màu trên một dải sau 25, 100 và 400 mẩu thời gian, mô phỏng với số khởi đầu 2. Một dấu nhỏ dưới dải chỉ trung bình của mỗi màu. Độ cao trong dải không có ý nghĩa gì.
:::

Cả hai đám mây cứ rộng ra mãi. Vậy làm sao chúng tách nhau ra được? Khoảng cách giữa hai tâm tăng theo $N$, còn bề rộng của chúng chỉ tăng theo $\sqrt N$. Từ 100 đến 400 mẩu, khoảng cách đi từ 10 bước lên 40 bước, còn $\sigma$ từ 5 lên 10. *Quãng đường thắng bề rộng.* Lại một lần nữa là câu chuyện của các con số lớn, và @fig:cha-two-spots kể nó theo cách nhìn của nhà hoá học, trên thang của tuyến dung môi.

::: figure fig:cha-two-spots {fig=f1-11-two-spots width=1 interactive=two-spots}
Cũng hai chất màu ấy, theo @eq:cha-bell, với quãng đường chia cho quãng đường của tuyến dung môi. Mọi quả đồi được vẽ cao bằng nhau. Vị trí của chúng ở lại 0,4 và 0,5, còn các quả đồi thon dần.
:::

::: example ex:cha-plates (Đã mất bao nhiêu bước?)
Một vết của chất màu lam đã đi 40 mm, và $\sigma$ của nó là 1 mm. Mô hình của ta cần bao nhiêu mẩu thời gian để ra như thế?

Theo @der:cha-relative, độ phân tán tương đối là $\sqrt{(1-p)/(Np)}$. Với $p = 0{,}5$ thì đó là $1/\sqrt N$. Nó phải bằng $1/40$, nên $N = 1600$.

*Nhìn lại.* Nhà hoá học làm việc với cột sắc kí cũng tính đúng con số ấy, tức là trung bình chia cho $\sigma$ rồi bình phương, và gọi nó là [số đĩa]{.idx}. Nó không phải là số lần dừng thật. Mọi nguyên nhân khác làm vết rộng ra, chẳng hạn giọt đầu tiên quá to, đều làm nó nhỏ đi. Vì vậy nó cho biết một cái cột tốt đến đâu.
:::

Còn những lần dừng? Chúng không dài bằng nhau. Một số thì ngắn, và một ít thì dài. @fig:cha-many-waits cộng lại những lần đợi lệch hẳn về một phía. Sau năm mươi lần đợi, tổng đã gần như mất hết dấu vết của sự lệch ấy. Đó là chỗ mạnh của đường cong hình chuông. Từng bước có thể có gần như bất kì hình dạng nào, miễn là có nhiều bước và không bước nào lớn hơn hẳn các bước khác.

::: figure fig:cha-many-waits {fig=f1-11-many-waits width=1}
Tổng của 1, 3, 10 và 50 lần đợi, tính ra. Một lần đợi thường gặp nhất là ngắn, như thời gian cho đến chớp sáng kế tiếp. Đường nét đứt là hình chuông.
:::

## Hình chuông hết đúng ở đâu {#sec:cha-bell-ends}

Suy luận vừa rồi dùng hai điều: có nhiều chỗ, và $j$ nhỏ bên cạnh $N$. Thiếu hai điều ấy thì đường cong hình chuông sai, như @fig:cha-bell-and-flashes cho thấy.

::: figure fig:cha-bell-and-flashes {fig=f1-11-bell-and-flashes width=1}
Hình chuông với trung bình đúng và độ phân tán đúng. (a) Các chớp sáng năm 1910, với trung bình 3,87 [@rutherford1910]. (b) Các xác suất chính xác cho các ion của tế bào, với trung bình 29.
:::

Với các chớp sáng, nó còn cho một xác suất cả cho những số đếm nhỏ hơn không. Nó hứa 76 khoảng trống, mà chỉ có 57. Chỗ tệ nhất nằm ở xa. Mười một chớp sáng hay nhiều hơn đã đến 6 lần. @eq:cha-poisson nói 5,8 lần, còn hình chuông nói 0,9. Với tế bào, hình chuông tốt ở gần giữa, đến 10 phần trăm giữa 22 và 39 ion. Theo kinh nghiệm, hãy tin nó khi trung bình của một số đếm hiếm lớn hơn khoảng 25, và khi không ở xa giữa quá vài độ phân tán.

Mô hình cũng có thể hỏng theo một cách khác. Nếu một dải giấy nhận quá nhiều chất màu thì các phân tử chiếm chỗ của nhau. Khi đó phân tử này phụ thuộc vào phân tử kia, và vết màu kéo theo một cái đuôi. Một đỉnh nghiêng là một lời nhắn: hoặc có quá ít bước, hoặc các bước không độc lập.

::: check chk:many-small-steps
1. Bạn tung 400 đồng xu. Xác suất để có đúng 200 mặt ngửa là bao nhiêu? Còn đúng 220?
2. Một dải màu trong ống có $\sigma = 5$ mm sau một ngày. Khi nào nó là 10 mm, và khi nào là 50 mm?
3. Với hai chất màu của mục này, phải qua bao nhiêu mẩu thời gian để hai đỉnh cách nhau 6 $\sigma$? Hãy lấy $\sigma$ của chất màu lam.
4. Một máy đếm có trung bình 2 tiếng tách mỗi giây. Xác suất để một giây không có tiếng nào là bao nhiêu, theo @eq:cha-poisson và theo hình chuông? Còn một giây có 8 tiếng?
5. Một người bạn nói: "Vị trí có xác suất lớn nhất của người đi là điểm xuất phát, nên phần lớn người đi ở điểm xuất phát." Sai ở đâu?
:::

Bây giờ bạn có bốn công cụ của chương này: đếm số cách, tìm độ phân tán, chia nó cho trung bình, và nhìn hình dạng. Hai mươi đồng xu và một tờ giấy là đủ để thử cả bốn.
