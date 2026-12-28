---
title: Bài tập
source: content/M2-solid-state-chemistry/02-which-patterns-can-repeat/exercises.md
source_hash: a0ee3668
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy 1 pm³ cho mỗi ô là $6{,}022\times 10^{-7}$ cm³ cho một mol ô. Mọi vị trí đều tính theo các phần của cạnh. Tinh thể nào do chúng tôi bịa ra thì đề bài có nói.

## Những bước đầu tiên

::: exercise exr:rpt-five-crystals {level=1 kind=data views=true}
Đây là năm tinh thể bịa ra, cùng tất cả những gì ta biết về tính đối xứng và ô mạng của chúng:

| Tinh thể | Các trục và mặt phẳng | Ô mạng |
| ---------- | ------------------------------------ | ------------------------------ |
| A | chỉ một phép nghịch đảo | $a=b=c$, ba góc 90° |
| B | một trục $6_3$ | $a=b$, $\gamma=120°$ |
| C | $2_1$ dọc theo cả ba cạnh | $a=b$, ba góc 90° |
| D | bốn trục bậc 3, không có trục bậc 4 | $a=b=c$, ba góc 90° |
| E | một trục $2_1$ với một mặt trượt vuông góc | $\beta = 90{,}0°$ |

- *(a)* Gọi tên hệ của từng tinh thể.
- *(b)* Với tinh thể nào thì dáng vẻ của ô mạng sẽ dắt bạn đi nhầm?
- *(c)* Vẽ cái lưới của đáy ô B, và đánh dấu trên đó một trục bậc 6.
:::

::: exercise exr:rpt-four-copies {level=1 kind=computation}
Nhóm $P2_12_12_1$ hay gặp ở những phân tử chỉ có một tay. Bốn phép của nó là
$$ (x,y,z), \quad (\tfrac12-x,\,-y,\,z+\tfrac12), \quad (-x,\,y+\tfrac12,\,\tfrac12-z), \quad (x+\tfrac12,\,\tfrac12-y,\,-z) . $$

- *(a)* Một nguyên tử nằm ở $(0{,}10;\ 0{,}20;\ 0{,}30)$. Tính ba vị trí kia, với mọi số nằm giữa 0 và 1.
- *(b)* Làm phép thứ hai rồi làm phép thứ ba. Bạn được phép nào, sai khác một bước của mạng?
- *(c)* Một phân tử 13 nguyên tử nằm ở vị trí tổng quát. Trong ô mạng có bao nhiêu nguyên tử?
:::

::: exercise exr:rpt-four-one {level=1 kind=derivation}
Một trục $4_1$ chạy dọc theo $c$ qua gốc toạ độ. Phép của nó là $(x,y,z)\to(-y,\,x,\,z+\tfrac14)$.

- *(a)* Theo dõi nguyên tử ở $(0{,}3;\ 0{,}1;\ 0)$ qua bốn lần làm phép.
- *(b)* Sau hai lần, tinh thể đã làm một phép riêng khác. Đó là trục nào?
- *(c)* Viết phép của $4_3$ ra, và chỉ ra rằng nó là ảnh trong gương: hãy đổi dấu $x$ trước và sau một lần làm phép $4_1$.
:::

::: exercise exr:rpt-warm-rutile {level=1 kind=computation}
Ở 300 °C, các cạnh của rutile là $a = 460{,}3$ và $c = 296{,}6$ pm, và oxygen có $x = 0{,}3045$ [@cod9004142]. Ở 25 °C, khối lượng riêng là 4,249 g/cm³.

- *(a)* Tính thể tích của ô mạng và khối lượng riêng ở 300 °C. Khối lượng mol là 79,87 g/mol.
- *(b)* Thể tích đã tăng bao nhiêu phần trăm?
- *(c)* Tính khoảng cách $x\sqrt2\,a$ từ titanium đến hai nguyên tử oxygen ở xa của nó. Nó đã thay đổi bao nhiêu? Điều đó cho bạn biết tinh thể đã nở ra ở đâu?
:::

## Hai ý cùng một lúc

::: exercise exr:rpt-smaller-box {level=2 kind=derivation}
Một ô tứ phương có $a = 600$ và $c = 500$ pm và chữ F: có điểm ở các đỉnh và ở giữa cả sáu mặt.

- *(a)* Nó có bao nhiêu điểm mạng?
- *(b)* Tìm một ô tứ phương nhỏ hơn, với chữ I. Cho biết các cạnh của nó, và kiểm tra thể tích ứng với mỗi điểm.
- *(c)* Một ô trực thoi với chữ F có $a = 600$, $b = 700$ và $c = 500$ pm. Vì sao mẹo ấy không cho được một ô trực thoi nhỏ hơn?
- *(d)* Trong câu (b), chuyện gì xảy ra nếu $c$ bằng $600/\sqrt 2 = 424$ pm? Khi ấy tinh thể có thuộc hệ lập phương không?
:::

::: exercise exr:rpt-hidden-glide {level=2 kind=derivation views=true}
Hãy nhìn hình mẫu trong @fig:rpt-problem-hidden-glide.

- *(a)* Vẽ hình chữ nhật nhỏ nhất lặp lại.
- *(b)* Tìm mọi đường gương thẳng đứng, nếu có.
- *(c)* Tìm một đường trượt. Phép đẩy của nó dài bao nhiêu, tính theo phần của đoạn lặp lại?
- *(d)* Bạn ngồi cạnh nói rằng hình mẫu này có gương, "chỉ cần xê dịch nó đi một chút". Hãy trả lời bạn ấy.
:::

::: figure fig:rpt-problem-hidden-glide {fig=m2-02-problem-hidden-glide width=1}
Một hình mẫu cho bài tập. Bản thân dấu nhỏ thì không đối xứng.
:::

::: exercise exr:rpt-one-hand-only {level=2 kind=derivation}
Một mẫu chỉ chứa một trong hai tay của một phân tử.

- *(a)* Các phép của $P2_1/c$ là $(x,y,z)$, $(-x,\,y+\tfrac12,\,\tfrac12-z)$, $(-x,-y,-z)$ và $(x,\,\tfrac12-y,\,z+\tfrac12)$. Phép nào sẽ làm ra tay kia?
- *(b)* Không cần hình vẽ, làm sao thấy được điều ấy từ các dấu trong một phép? Hãy đếm các dấu trừ.
- *(c)* Vì vậy, ít nhất bao nhiêu phần của các mục trong cơ sở dữ liệu là đóng cửa với mẫu này? Hãy dùng $P2_1/c$ với 30 phần trăm, $P\bar 1$ với 23 phần trăm và $C2/c$ với 8 phần trăm.
- *(d)* Một đồng nghiệp tìm ra $P2_1/c$ cho một tinh thể của mẫu này. Hãy nêu hai cách giải thích.
:::

::: exercise exr:rpt-two-rows {level=2 kind=data}
Bảng này cho số nhóm không gian trong mỗi hệ, và bao nhiêu nhóm trong đó chỉ có các bước, phép quay và phép xoắn. Hàng thứ hai do chúng tôi đếm từ danh sách các nhóm.

| | tam tà | đơn tà | trực thoi | tứ ph. | tam ph. | lục ph. | lập ph. |
| ------------------- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| tất cả | 2 | 13 | 59 | 68 | 25 | 27 | 36 |
| chỉ phép quay và phép xoắn | 1 | 3 | 9 | 16 | 11 | 12 | 13 |

- *(a)* Cộng từng hàng. Bạn có gặp lại các con số trong bài không?
- *(b)* Trong hệ nào thì phần của hàng thứ hai lớn nhất, và trong hệ nào thì nhỏ nhất?
- *(c)* Các hệ có những cặp ảnh trong gương là tứ phương (3 cặp), tam phương (3), lục phương (4) và lập phương (1). Vì sao không có cặp nào thuộc hệ trực thoi?
- *(d)* Từ các con số này, hãy tính ra 219.
:::

::: exercise exr:rpt-half-filled {level=2 kind=data}
Một tệp bịa ra về oxide của kim loại M ghi: $Fm\bar 3m$ với 192 phép, $a = 430{,}0$ pm, M ở một vị trí có 48 phép giữ yên, lấp đến 0,94, và O ở một vị trí có 48 phép giữ yên, lấp đến 1.

- *(a)* Trong ô mạng có bao nhiêu nguyên tử M và O? Viết công thức.
- *(b)* Khối lượng riêng theo tệp là 5,72 g/cm³. Tìm khối lượng mol của M. Đó có thể là kim loại nào?
- *(c)* Một người bạn đọc "0,94" và nói rằng mỗi nguyên tử kim loại đã mất sáu phần trăm khối lượng. Bạn nói gì với người bạn ấy?
- *(d)* Oxygen ở dạng $\mathrm{O^{2-}}$. Tính trung bình, điện tích của kim loại phải thế nào?
:::

::: exercise exr:rpt-check-a-sentence {level=2 kind=context}
Một trang dành cho trường học viết: "Muối thuộc hệ lập phương vì ô mạng của nó có các cạnh bằng nhau."

- *(a)* Chữ "vì" sai ở đâu?
- *(b)* Hãy viết một câu tốt hơn, dài nhiều nhất hai mươi tiếng.
- *(c)* Một em học sinh hỏi làm sao *nhìn* thấy trên hạt muối rằng câu tốt hơn ấy là đúng, mà không cần tia X. Bạn chỉ cho em xem được gì, và không chỉ được gì?
:::

## Cho một buổi tối dài

::: exercise exr:rpt-twice-a-glide {level=3 kind=derivation}
Hãy viết một phép thành một ma trận $W$ và một phép đẩy $\mathbf w$: nó đưa $\mathbf r$ đến $W\mathbf r+\mathbf w$.

- *(a)* Viết $W$ và $\mathbf w$ cho phép trượt gương $c$, $(x,\,\tfrac12-y,\,z+\tfrac12)$.
- *(b)* Chỉ ra rằng làm phép $(W,\mathbf w)$ hai lần liền nhau thì được $(W^2,\ W\mathbf w+\mathbf w)$.
- *(c)* Làm như thế với phép trượt gương ở câu (a). Chuyện gì xảy ra với số $\tfrac12$ ở chỗ thứ hai, và với số $\tfrac12$ ở chỗ thứ ba?
- *(d)* Với một phép có gương, hãy tách $\mathbf w$ bất kì thành phần nằm trong mặt phẳng và phần vuông góc với nó. Chọn gốc toạ độ khác thì bỏ được phần nào, và phần nào chính là phép trượt?
:::

::: exercise exr:rpt-missing-word {level=3 kind=data}
Có người làm đổ cà phê lên một tệp in ra giấy. Bạn còn đọc được "$P2_1/$" và bốn vị trí của một nguyên tử trong ô mạng:
$$ (\qty{0.10}{}\text{; }\qty{0.20}{}\text{; }\qty{0.30}{}), \quad (\qty{0.40}{}\text{; }\qty{0.70}{}\text{; }\qty{0.20}{}), \quad (\qty{0.90}{}\text{; }\qty{0.80}{}\text{; }\qty{0.70}{}), \quad (\qty{0.60}{}\text{; }\qty{0.30}{}\text{; }\qty{0.80}{}) . $$

- *(a)* Phép nào đi từ vị trí thứ nhất đến vị trí thứ ba?
- *(b)* Phép nào đi từ vị trí thứ nhất đến vị trí thứ hai? Trục ấy đứng ở đâu?
- *(c)* Phép nào làm ra vị trí thứ tư từ vị trí thứ nhất? Chữ nằm dưới vết cà phê là chữ gì?
- *(d)* Bạn có cất tinh thể này vào một ngăn kéo khác với một tinh thể $P2_1/c$ không?
:::

::: exercise exr:rpt-protein {level=3 kind=estimation}
Một tinh thể lysozyme, protein trong lòng trắng trứng, thuộc nhóm $P4_32_12$ với 8 phép, và có ô tứ phương với $a = 7{,}854$ và $c = 3{,}777$ nm [@pdb193l]. Một mol protein này nặng 14,3 kg. Protein không kèm nước có khối lượng riêng khoảng 1,35 g/cm³, còn tinh thể protein thì chứa nhiều nước: hãy lấy một nửa thể tích.

- *(a)* Ước lượng xem trong ô mạng có bao nhiêu phân tử.
- *(b)* Con số của bạn không nguyên. Nhóm này cho phép những con số nào, nếu đơn vị bất đối xứng chứa một phân tử, hai phân tử hay nhiều hơn? Bạn chọn số nào?
- *(c)* Với con số ấy, thật ra phần nước lớn bao nhiêu?
- *(d)* Vì sao ở đây phân tử không thể nằm trên một trong các trục bậc 2? Muốn thế thì nó phải có điều gì?
:::

::: exercise exr:rpt-five-sentences {level=3 kind=context}
Một người bạn mê bóng đá hỏi vì sao không tinh thể nào có phép quay bậc 5, trong khi quả bóng đá thì đầy hình năm cạnh.

- *(a)* Trả lời bằng năm câu, không dùng công thức và không dùng từ "mạng".
- *(b)* Đọc lại các câu của bạn. Một người bạn cẩn thận sẽ bắt bẻ câu nào? Hãy sửa câu ấy.
:::

::: exercise exr:rpt-three-records {level=3 kind=data}
Đây là ba tệp của rutile, tất cả đều có $P4_2/mnm$, Ti ở $(0,0,0)$ và O ở $(x,x,0)$. Chúng tôi đã cố ý làm hỏng một tệp.

| Tệp | $a$, pm | $c$, pm | $x$ |
| --- | -----: | -----: | -----: |
| 1 | 459,3 | 295,9 | 0,3051 |
| 2 | 460,3 | 296,6 | 0,3045 |
| 3 | 459,3 | 295,9 | 0,3501 |

- *(a)* Tính khối lượng riêng của cả ba. Nhờ nó, bạn có tìm ra tệp hỏng không?
- *(b)* Tính hai khoảng cách từ Ti đến O: $x\sqrt2\,a$, và $\sqrt{2(\tfrac12-x)^2a^2+c^2/4}$.
- *(c)* Tệp nào đã bị làm hỏng, và chúng tôi đã làm gì?
- *(d)* Bạn học được gì cho việc kiểm tra các tệp?
:::
