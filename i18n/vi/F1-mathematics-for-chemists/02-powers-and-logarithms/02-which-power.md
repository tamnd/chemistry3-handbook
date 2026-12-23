---
title: Mười mũ mấy?
source: content/F1-mathematics-for-chemists/02-powers-and-logarithms/02-which-power.md
source_hash: 1d57f61e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phòng thí nghiệm có một mẩu DNA. Chừng ấy quá ít để nhìn thấy hay để đo. Vì vậy người ta dùng một cái máy để sao chép nó. Máy làm nóng rồi làm nguội ống nghiệm hết lần này đến lần khác, và sau mỗi vòng, mỗi mẩu thành hai. Đó là phản ứng chuỗi polymerase, viết tắt là PCR. Cần bao nhiêu vòng để từ một mẩu có một tỉ mẩu?

Trước hết hãy giả sử mỗi vòng biến một mẩu thành *mười* mẩu. Khi đó bạn đã biết câu trả lời. Một tỉ là 1 000 000 000. Số này có chín chữ số 0, nên chín vòng là đủ.

Nhưng máy chỉ nhân đôi. Bạn có thể tính tay tiếp, 2, 4, 8, 16 và cứ thế cho đến khi vượt qua một tỉ. Có một cách ngắn hơn. Trên cây thước luỹ thừa của mười (@sec:lgs-second-ruler), một tỉ cách 1 đúng 9 bước. Một lần nhân đôi là 0,301 bước. Trong 9 có bao nhiêu lần 0,301?

$$ \frac{9}{\qty{0.301}{}} = \qty{29.9}{} $$ {#eq:lgs-rounds}

Vậy 30 vòng là đủ, như @fig:lgs-doublings cho thấy. Kết quả này khớp với một tờ thông tin của Viện Nghiên cứu Bộ gen Người Quốc gia Hoa Kì. Tờ ấy viết rằng quá trình được lặp lại "đến 30 hoặc 40 lần" và cho hơn một tỉ bản sao [@genomepcr2020].

::: figure fig:lgs-doublings {fig=f1-02-doublings width=1}
Ba mươi lần nhân đôi trên cây thước luỹ thừa của mười. Mỗi bước nhảy là một vòng của máy. Mười bước nhảy thì quá một nghìn một chút, hai mươi thì quá một triệu một chút, và ba mươi thì quá một tỉ một chút.
:::

Bạn tìm ra số vòng bằng phép *chia*, tuy các mẩu DNA thì nhân lên. Làm được thế là nhờ vị trí trên cây thước. Bây giờ ta đặt tên cho vị trí ấy.

## Một câu hỏi có tên ngắn {#sec:lgs-question}

::: definition def:lgs-logarithm (Logarit) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Logarit thập phân** của một số dương $x$ là số mũ biến 10 thành $x$. Ta viết nó là $\log_{10} x$:
$$ y = \log_{10} x \qquad\text{nghĩa là}\qquad 10^y = x. $$
:::

Vậy $\log_{10}$ là một câu hỏi: *số này là mười mũ mấy?* Mỗi lần gặp kí hiệu ấy, hãy đọc to câu hỏi. Khi đó những câu trả lời đầu tiên không cần đến phím nào. @fig:lgs-which-power vẽ chúng thành hình.

- $\log_{10} 1000$: một nghìn là mười mũ mấy? Mũ ba. Vậy logarit là 3.
- $\log_{10} 0{,}01$: một phần trăm là mười mũ mấy? Mũ $-2$.
- $\log_{10} 1$: một là mười mũ mấy? Mũ 0.
- $\log_{10} 2$: hai là mười mũ mấy? Đó là vị trí của 2 trên cây thước, 0,301.

Dòng cuối cho cây thước thứ hai ở @sec:lgs-second-ruler cái tên đúng của nó. Trên thước ấy, mỗi số đứng ở vị trí bằng logarit của nó, nên cây thước là một **thang logarit**.

::: figure fig:lgs-which-power {fig=f1-02-which-power width=1}
Một câu hỏi, năm lần. Hàng trên là các con số, hàng dưới là các câu trả lời. Mũi tên xuống là lấy logarit, còn mũi tên lên là lấy mười mũ số ấy.
:::

::: remark rem:lgs-new (Nếu bạn mới gặp điều này)
Hãy đọc @fig:lgs-which-power như một cuốn từ điển hai chiều. Từ số mũ đến con số, bạn *lấy mười mũ số ấy*. Từ con số đến số mũ, bạn *lấy logarit*. Việc này gỡ việc kia ra, như buộc dây giày rồi tháo dây giày. Từ logarit chỉ có thế thôi. Khi một công thức có logarit làm bạn rối, hãy thay chữ cái bằng $10^y$ hay bằng 100 rồi đặt lại câu hỏi.
:::

Hãy thử câu hỏi ấy với số không. 0 là mười mũ mấy? Không có câu trả lời, vì mỗi bước sang trái để lại một phần mười, chứ không bao giờ hết hẳn. $-5$ là mười mũ mấy? Cũng không có, vì mười nhân với chính nó, hay một chia cho nhiều số mười, luôn là số dương. Vậy số không và các số âm không có logarit. Máy tính bỏ túi của bạn báo "Error", tức là lỗi, và nó đúng.

Còn bản thân logarit thì có thể âm. $\log_{10} 0{,}01$ là $-2$. Điều đó cho bạn biết con số nhỏ hơn 1, và chỉ thế thôi.

## Ba quy tắc và nguồn gốc của chúng {#sec:lgs-rules}

Hãy nhìn các độ dài trên cây thước một lần nữa. Đoạn từ 1 đến 6 là đoạn từ 1 đến 2 nối tiếp với đoạn từ 1 đến 3. Sáu là hai nhân ba. Các con số nhân với nhau, còn các độ dài cộng với nhau. @fig:lgs-three-rules vẽ trường hợp này và hai trường hợp nữa.

::: figure fig:lgs-three-rules {fig=f1-02-three-rules width=1}
Ba quy tắc, vẽ bằng độ dài. (a) Nhân 3: đặt độ dài của 3 nối sau độ dài của 2. (b) Chia cho 2: lấy độ dài của 10 bớt đi độ dài của 2. (c) Hai mũ ba: đặt độ dài của 2 ba lần.
:::

::: derivation der:lgs-rules (Ba quy tắc của logarit) {lean="none: thư viện Mathlib có sẵn ba quy tắc này, và các chứng minh khác dùng chúng"}
Lấy hai số dương $a$ và $b$. Gọi logarit của chúng là $p$ và $q$. Nói như thế cũng là nói
<!-- chb:allow U003, U004 the letters are pure numbers, and p and q are exponents -->
$$ a = 10^p, \qquad b = 10^q. $$

<!-- chb:allow U003, U004 the letters are pure numbers, and p and q are exponents -->
**Nhân.** Theo @eq:lgs-add các số mũ cộng với nhau, nên $ab = 10^p \times 10^q = 10^{p+q}$. Bây giờ hãy đặt câu hỏi cho $ab$: nó là mười mũ mấy? Mũ $p + q$. Vậy
<!-- chb:allow U003, U004 the letters are pure numbers, and p and q are exponents -->
$$ \log_{10}(ab) = \log_{10} a + \log_{10} b. $$ {#eq:lgs-product}

<!-- chb:allow U003, U004 the letters are pure numbers, and p and q are exponents -->
**Chia.** Cũng theo cách ấy $a/b = 10^{p-q}$, và
<!-- chb:allow U003, U004 the letters are pure numbers, and p and q are exponents -->
$$ \log_{10}\frac{a}{b} = \log_{10} a - \log_{10} b. $$ {#eq:lgs-quotient}

**Lấy luỹ thừa.** $a^3$ là $a \times a \times a$, nên số mũ của nó là $p + p + p = 3p$. Với $n$ thừa số thì là $np$:
<!-- chb:allow U003, U004 the letters are pure numbers, and p and q are exponents -->
$$ \log_{10} a^n = n \log_{10} a. $$ {#eq:lgs-power}

Hãy thử từng quy tắc với những con số tính nhẩm được. $\log_{10}(100 \times 1000) = 2 + 3 = 5$, và 100 000 có năm chữ số 0. $\log_{10}(1000/10) = 3 - 1 = 2$. $\log_{10} 100^3 = 3 \times 2 = 6$, và một trăm nhân một trăm nhân một trăm là một triệu.
:::

Quy tắc thứ ba còn dùng được vào việc khác. Với $n = -1$, nó nói rằng $\log_{10}(1/a) = -\log_{10} a$. Lấy nghịch đảo của một số thì logarit của nó đổi dấu. Quy tắc cũng đúng với $n = \frac12$: logarit của căn bậc hai bằng một nửa logarit của số ấy.

Với @eq:lgs-power, phép tính ba mươi vòng chỉ còn một dòng. Ta cần $2^n = 10^9$. Hãy lấy logarit hai vế. Vế trái là $n \times 0{,}301$, vế phải là 9. Vậy $n = 9/0{,}301$, đúng như @eq:lgs-rounds. Ẩn số lúc đầu nằm trên số mũ, và logarit đã đưa nó xuống dòng. Đó là lí do người làm hoá học lấy logarit thường xuyên đến thế. Thời gian nằm trong số mũ của một sự phân rã, và năng lượng nằm trong số mũ của một tốc độ.

::: example ex:lgs-by-hand (Tính tay với các số có luỹ thừa)
*Từ con số đến logarit.* $\log_{10}$ của $\const[4]{N_A}$, bỏ đơn vị, bằng bao nhiêu? Hãy tách con số thành hai thừa số và dùng @eq:lgs-product:
<!-- chb:allow U008 the number is taken apart by hand here -->
$$ \log_{10}(\qty{6.022}{} \times 10^{23}) = \log_{10} \qty{6.022}{} + 23 = \qty{0.78}{} + 23 = \qty{23.78}{}. $$

*Từ logarit đến con số.* Logarit của một số là $-3{,}30$. Số ấy là số nào? Hãy đi xuống số nguyên kế tiếp, $-4$, rồi xem còn thiếu bao nhiêu: $-3{,}30 = -4 + 0{,}70$. Vị trí 0,70 là của số 5. Vậy con số là $5{,}0 \times 10^{-4}$.

*Kiểm tra lại.* $5{,}0 \times 10^{-4}$ nằm giữa $10^{-4}$ và $10^{-3}$, còn $-3{,}30$ nằm giữa $-4$ và $-3$. Lần nào cũng nên kiểm tra như vậy. Nó phát hiện lỗi hay gặp nhất, là đọc $-3{,}30$ thành $-3 + 0{,}30$ và được 0,0020.
:::

::: pitfall pit:lgs-sum (Không có quy tắc nào cho một tổng)
$\log_{10}(100 + 100)$ là $\log_{10} 200 = 2{,}30$. Nó không phải là $2 + 2 = 4$. Các quy tắc chỉ nói về tích, thương và luỹ thừa, vì đó là những bước đi trên cây thước. Phép cộng không phải là một bước đi trên cây thước. Khi thấy $\log_{10}(a + b)$, hãy tính tổng trước rồi mới lấy logarit.
:::

## Hai dải giấy biết nhân {#sec:lgs-strips}

Từ lâu, khi chưa có máy tính bỏ túi, người ta đã dùng quy tắc thứ nhất bằng tay. Bạn cũng làm được. Lấy hai dải giấy kẻ ô, mỗi dải dài hơn 10 cm một chút. Trên cả hai dải, hãy đánh mười vạch cách đầu trái những khoảng sau:

| Vạch | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cm | 0 | 3,0 | 4,8 | 6,0 | 7,0 | 7,8 | 8,5 | 9,0 | 9,5 | 10,0 |

Đây là các vị trí ở @sec:lgs-between, phóng to mười lần.

Bây giờ đặt dải này ngay dưới dải kia, rồi đẩy dải dưới cho đến khi số 1 của nó nằm dưới số 2 của dải trên, như trong @fig:lgs-slide-rule. Hãy nhìn số 3 của dải dưới. Phía trên nó là 6. Nhìn số 4 thì phía trên nó là 8. Hai dải giấy đang nhân với 2.

::: figure fig:lgs-slide-rule {fig=f1-02-slide-rule width=1 interactive=slide-strips}
Hai dải giấy có vạch giống nhau. Dải dưới được đẩy sang phải một đoạn bằng độ dài của 2, tức là 3,0 cm. Bây giờ mỗi số của dải dưới nằm ngay dưới số gấp đôi nó.
:::

Trong tờ giấy không có gì biết nhân. Nó cộng hai độ dài, còn lại là việc của @eq:lgs-product. Dụng cụ có những dải như vậy gọi là [thước loga]{.idx}, hay thước tính. Nó cho khoảng ba chữ số, và để bạn tự lo luỹ thừa của mười: với $20 \times 0{,}3$ bạn cũng tìm ra số 6 ấy, và đếm chữ số 0 trong đầu.

## Hình dạng của logarit {#sec:lgs-shape}

Hãy vẽ $\log_{10} x$ theo $x$ trên giấy thường, và bạn được @fig:lgs-log-curve. Từ 1 đến 10 nó tăng thêm 1. Muốn tăng thêm 1 nữa, nó phải đi đến 100, tức là rộng gấp mười lần đồ thị này. Nó không có đỉnh. Một tỉ có logarit là 9, và độ cao nào rồi cũng tới. Chỉ có điều càng lúc càng lâu.

::: figure fig:lgs-log-curve {fig=f1-02-log-curve width=1}
Đồ thị của $\log_{10} x$. Mỗi khi $x$ tăng gấp đôi, đường cong luôn lên thêm 0,30 như nhau, dù đi từ 1 đến 2 hay từ 5 đến 10. Bên trái số 1 đường cong âm, và nó đi xuống mãi khi $x$ tiến gần đến 0.
:::

Hãy nhìn cả đầu kia. Gần số không, đường cong dốc xuống rất mạnh. Đoạn từ 0 đến 1 chỉ là một mẩu nhỏ của trục, nhưng mọi logarit âm đều ở đó. Máy đo pH làm việc trong góc này. Nó xem xét những nồng độ thấp hơn 1 mol/L rất nhiều, và nó phân biệt được một phần triệu với một phần mười triệu.

Đồ thị này là một người quen cũ, lật lại. @fig:lgs-mirror vẽ đường cong $10^x$ bên cạnh nó. Mỗi điểm của đường này là một điểm của đường kia với hai số đổi chỗ cho nhau. $(0{,}30;\, 2)$ nằm trên đường thứ nhất, và $(2;\, 0{,}30)$ nằm trên đường thứ hai. Trên hình, "việc này gỡ việc kia" trông như thế.

::: figure fig:lgs-mirror {fig=f1-02-mirror width=0.75}
Mười mũ $x$, và logarit của $x$. Gấp trang giấy dọc theo đường nét đứt thì đường cong này trùng lên đường cong kia.
:::

::: check chk:which-power
1. Không dùng máy tính bỏ túi: $\log_{10} 100\,000$, $\log_{10} 0{,}0001$, $\log_{10} \sqrt{10}$.
2. $\log_{10} 3 = 0{,}477$. Hãy tìm $\log_{10} 9$, $\log_{10} 30$ và $\log_{10} \frac13$.
3. Logarit của một số là $-6{,}70$. Số ấy là số nào?
4. Cần bao nhiêu vòng PCR để một mẩu thành một triệu mẩu? Và bao nhiêu vòng để một nghìn mẩu thành một triệu mẩu?
5. Một bài làm ở nhà viết $\log_{10}(1000 - 10) = 3 - 1 = 2$. Giá trị đúng là bao nhiêu, và người viết đã nghĩ đến điều gì?
:::

Cho đến giờ, mỗi con số đều là con số trơ trọi: 2, 1000 hay $10^{-4}$. Nhưng một nồng độ thì là 0,001 *mol/L*, và nó có đơn vị. Một mol trong một lít là mười mũ mấy? Câu hỏi ấy không có câu trả lời. Vậy làm sao máy đo pH lấy được logarit của một nồng độ?
