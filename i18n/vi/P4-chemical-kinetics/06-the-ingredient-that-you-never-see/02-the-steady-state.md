---
title: Trạng thái dừng
source: content/P4-chemical-kinetics/06-the-ingredient-that-you-never-see/02-the-steady-state.md
source_hash: 6f937c85
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy mở vòi nước trên một cái bồn không đậy nút. Nước dâng lên một chút rồi đứng yên, vì nước chảy ra bằng nước chảy vào. Bây giờ hãy đóng vòi thật chậm, trong một giờ. Nước trong bồn có biết là dòng đang thay đổi không? Có, nhưng nó luôn chậm một lúc. Nó cho thấy cái vòi đã làm gì nửa phút trước.

Một chất nấp bên trong cũng làm như thế. Nó đi theo nguồn của mình, và nó chậm một chút. Nếu "chậm một chút" là ngắn so với khoảng thời gian mà nguồn thay đổi thì bạn có thể quên sự chậm trễ ấy đi. Đó là toàn bộ ý của mục này, và việc còn lại là nói nó bằng những con số.

## Hai dòng và một phần dư nhỏ {#sec:nev-two-flows}

Trong chuỗi, sự thay đổi của B là hiệu của hai dòng:
$$ \frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t} = k_1[\mathrm{A}] - k_2[\mathrm{B}]. $$ {#eq:nev-balance}

@fig:nev-two-flows cho thấy ba số hạng ấy với $k_2/k_1 = 10$. Lúc đầu chưa có B, không có gì đi ra, và phần dư lớn bằng dòng vào. Rồi dòng ra lớn lên. Sau một thời gian ngắn, hai dòng chạy cạnh nhau xuống đến 0, và phần nằm giữa chúng thì nhỏ.

::: figure fig:nev-two-flows {fig=p4-06-two-flows-nearly-equal width=1}
Dòng vào B, dòng ra khỏi B và phần dư giữa chúng, với $k_1$ = 1 và $k_2$ = 10 mỗi giờ. Sau khoảng nửa giờ, phần dư bằng một phần mười của mỗi dòng. Tính ra.
:::

Nhỏ so với cái gì? Đây là chỗ nhiều người học đi sai. Phần dư *không* bằng 0, vì về lâu dài thì B có giảm. Nó nhỏ so với hai dòng. Vậy bạn được bỏ nó đi trong một tổng có mặt hai dòng ấy, và không được ở nơi nào khác.

::: definition def:nev-steady-state (Phép gần đúng trạng thái dừng) {lean="none: một định nghĩa, không có gì để chứng minh"}
Trong **phép gần đúng trạng thái dừng**, sự thay đổi nồng độ của một chất nấp bên trong được đặt bằng 0 trong bản cân đối của chính nó. Khi ấy phần được thêm của nó bằng phần mất đi, và điều này cho nồng độ của nó ở mỗi thời điểm từ nồng độ của các chất khác.
:::

::: figure fig:nev-steady-is-not-still {fig=p4-06-steady-is-not-still width=1}
Ba hình đều có một mực nước đứng yên. Bên trái, không có gì chảy. Ở giữa, nước chảy qua. Bên phải, đi sang bao nhiêu thì trở về bấy nhiêu, và không có gì đi qua cả. Chỉ hình ở giữa là trạng thái dừng theo nghĩa của chúng ta, còn hình bên phải là một cân bằng.
:::

Chữ "dừng" không phải là một chữ hay, vì nghe như nghỉ ngơi. @fig:nev-steady-is-not-still đặt nó cạnh hai thứ khác. Trong trạng thái dừng có một dòng đi *qua* chất nấp bên trong. Trong cân bằng, mỗi giai đoạn đi theo chiều thuận nhiều bằng theo chiều nghịch, và không có gì đi qua cả.

## Năm dòng chữ từ các giai đoạn đến một định luật {#sec:nev-five-lines}

Bây giờ là một cơ chế mà giai đoạn đầu cũng đi ngược lại được. Nó là cơ chế nhỏ nhất có đủ mọi thứ, và chúng ta sẽ dùng nó đến hết chương:
$$ \ce{A <=> B}, \qquad \mathrm{B} \longrightarrow \mathrm{C}, $$
với $k_1$ cho đường đến B, $k_{-1}$ cho đường về và $k_2$ cho đường đi tiếp.

::: derivation der:nev-whole (Định luật của một chất nấp bên trong có đường về) {lean="none: cân đối hai dòng, và bốn bước đại số"}
*Một.* Viết tốc độ của mỗi giai đoạn: $k_1[\mathrm{A}]$, $k_{-1}[\mathrm{B}]$ và $k_2[\mathrm{B}]$.

*Hai.* Viết bản cân đối của chất nấp bên trong, phần được thêm mang dấu cộng và phần mất đi mang dấu trừ: $\frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t} = k_1[\mathrm{A}] - k_{-1}[\mathrm{B}] - k_2[\mathrm{B}]$.

*Ba.* Cho phần được thêm bằng phần mất đi: $k_1[\mathrm{A}] = (k_{-1} + k_2)\,[\mathrm{B}]$.

*Bốn.* Giải theo chất nấp bên trong:
$$ [\mathrm{B}] = \frac{k_1}{k_{-1} + k_2}\,[\mathrm{A}]. $$ {#eq:nev-hidden}

*Năm.* Đặt nó vào tốc độ tạo thành sản phẩm, $r = k_2[\mathrm{B}]$:
$$ r = \frac{k_1k_2}{k_{-1} + k_2}\,[\mathrm{A}]. $$ {#eq:nev-whole}
Chất nấp bên trong đã biến khỏi định luật, còn các hằng số của nó thì vẫn ở đó.
:::

::: figure fig:nev-five-lines {fig=p4-06-five-lines-of-algebra width=1}
Năm bước đi của @der:nev-whole. Dòng hai là bản cân đối của chất nấp bên trong, và ở dòng năm thì nồng độ của nó đã biến mất.
:::

Hãy đọc lại kết quả một lần trước khi đi tiếp. Phản ứng có bậc 1 theo A, và hằng số của nó là $k_1$ nhân với phân số $k_2/(k_{-1} + k_2)$. Phân số này có một ý nghĩa giản dị. Một phân tử B có hai cánh cửa, một cửa để về và một cửa để đi tiếp. Phân số nói bao nhiêu phần của những phân tử là B đi qua cửa đi tiếp. Vậy định luật nói: *số lần mở ra, nhân với phần không quay về*.

Năm bước đi này cũng dùng được cho những danh sách giai đoạn dài. Với mỗi chất nấp bên trong, bạn viết một bản cân đối, và bạn không bao giờ viết cho A, vì A là thứ bạn theo dõi. Lỗi thường gặp là quên một phần mất đi ở dòng hai. Hãy lấy ngón tay dò chữ B dọc theo danh sách các giai đoạn, và viết một số hạng cho mỗi giai đoạn có chữ ấy.

## Sai bao nhiêu? {#sec:nev-how-wrong}

Với chuỗi không có đường về, chúng ta biết B chính xác. Hãy chia công thức ngắn cho công thức chính xác. Tính theo đơn vị của giai đoạn đầu, với $x = k_1t$ và $r = k_2/k_1$, @eq:req-steady và @eq:req-chain cho
$$ \frac{\text{ngắn}}{\text{chính xác}} = \frac{1 - 1/r}{1 - \mathrm{e}^{-(r-1)x}}. $$ {#eq:nev-error}

Trong đó có hai phần, và chúng thuộc về hai nỗi phiền khác nhau.

- *Lúc bắt đầu.* Mẫu số bắt đầu từ 0, nên lúc đầu công thức ngắn hứa hẹn quá nhiều B. Với một tỉ số lớn, hàm mũ xuống dưới một phần trăm sau $5/k_2$, và nỗi phiền này hết. @fig:nev-short-beginning cho thấy nó như trong phim quay chậm.
- *Suốt thời gian còn lại.* Khi ấy chỉ còn $1 - 1/r$. Công thức ngắn cho quá *ít* B, thiếu một phần $1/r$, và chờ thêm thì điều này cũng không khá hơn.

::: figure fig:nev-short-beginning {fig=p4-06-the-short-beginning width=0.8}
Một phần mười giờ đầu tiên với $k_2/k_1$ = 100. Công thức ngắn có B ngay từ thời điểm đầu. Đường cong thật cần vài lần $1/k_2$ để đến được đó. Tính ra.
:::

Vì sao lại quá ít? Vì B đến chậm, và A đang giảm. B của lúc này được tạo ra từ A của một lúc trước, và khi ấy có nhiều A hơn. Đây là cái cảm biến chậm của Chương 1. Hãy viết @eq:nev-balance thành
$$ \frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t} = \frac{\frac{k_1}{k_2}[\mathrm{A}] - [\mathrm{B}]}{1/k_2}, $$
rồi so với @eq:rat-late-sensor. Chất nấp bên trong là một dụng cụ có thời gian đáp ứng $\tau = 1/k_2$, và thứ nó đọc là $\frac{k_1}{k_2}[\mathrm{A}]$. Ở Chương 1, một phản ứng chậm nhìn qua một cảm biến nhanh thì chỉ bị trễ, còn độ dốc của logarit thì đúng. Ở đây cũng thế: B sai một chút, còn hằng số cho sự giảm của nó là $k_1$, đúng như phải thế.

| Tỉ số $k_2/k_1$ | Sai số của công thức ngắn ở $t = 1/k_1$ | Sai số về sau, $-1/r$ |
| --- | --- | --- |
| 2 | −21 % | −50 % |
| 5 | −19 % | −20 % |
| 10 | −10 % | −10 % |
| 50 | −2,0 % | −2,0 % |
| 100 | −1,0 % | −1,0 % |

::: figure fig:nev-how-wrong {fig=p4-06-how-wrong-is-it width=1}
Sai số của công thức ngắn cho B theo thời gian, với bốn tỉ số. Mỗi đường cong đến từ rất cao, đi qua 0 vào lúc B ở đỉnh, và dừng ở $-1/r$. Tính ra.
:::

Mỗi đường cong trong @fig:nev-how-wrong đi qua 0, và nó làm thế ở đỉnh của B. Ở đó sự thay đổi của B *đúng là* bằng 0, nên công thức ngắn chính xác trong một khoảnh khắc.

::: law law:nev-steady-state-fair (Khi nào được dùng trạng thái dừng)
Cho một chất nấp bên trong được tạo ra từ A với $k_1$ và rời đi với tổng cộng $k_{-1} + k_2$. Trạng thái dừng là một phép gần đúng tốt khi có cả hai điều sau:

- phần mất đi nhanh hơn nguồn rất nhiều, sao cho $q = \dfrac{k_1}{k_{-1} + k_2}$ nhỏ hơn 1 rất nhiều;
- thời gian dài hơn vài lần $1/(k_{-1} + k_2)$.

Khi ấy sai số tương đối của [B], và của một hằng số tốc độ mà bạn thu được nhờ nó, nhiều nhất là khoảng $q$.
:::

Con số $q$ dễ nhớ, vì theo @eq:nev-hidden nó là chất nấp bên trong tính theo phần của A. *Nếu có ít B, bạn được quên sự thay đổi của nó.* Một lượng tồn nhỏ so với nguồn của nó thì không giữ lại được nhiều. Với chuỗi, $q$ là $1/r$, và cái bảng cho thấy sai số lớn đúng chừng ấy. Khi có đường về, hằng số của @eq:nev-whole tốt hơn điều $q$ nói. Sai số của nó vào khoảng $q$ nhân với $k_{-1}/(k_{-1} + k_2)$, và @exr:nev-equal-constants kiểm tra điều này bằng những con số.

::: figure fig:nev-fair-or-not {fig=p4-06-fair-or-not width=1 interactive=fair-or-not}
Hãy chọn đường về và đường đi tiếp. Đường liền là B thật, còn đường đứt nét là trạng thái dừng. Hãy xem khi nào chúng nằm chồng lên nhau.
:::

Định luật này có một giới hạn mà bạn nên nhớ. Nó nói về một chất được tạo ra với một tốc độ giảm chậm. Nó không đúng cho một chất nấp bên trong tự tạo thêm chính mình, và Chương 10 có những trường hợp như thế. Khi ấy một lượng nhỏ có thể lớn lên không ngừng, và không có gì dừng cả.

::: check chk:the-steady-state
1. Trong một chuỗi, $k_1$ là 0,02 và $k_2$ là 0,5 mỗi giây. Lúc bắt đầu kéo dài bao lâu, và sau đó sai số của công thức ngắn là bao nhiêu?
2. Một người học viết $\frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t} = 0$ và kết luận rằng không có C nào được tạo ra, "vì không có gì thay đổi". Người ấy đang nghĩ đến hình nào trong @fig:nev-steady-is-not-still?
3. Một cơ chế có các giai đoạn $\ce{A -> B + D}$, $\ce{B + D -> A}$ và $\mathrm{B} \longrightarrow \mathrm{C}$. Hãy viết bản cân đối của B, với $k_1$, $k_{-1}$ và $k_2$.
4. @fig:nev-check-fair cho thấy ba lần chạy. Ở lần nào thì bạn được dùng trạng thái dừng cho B, và từ khi nào?
:::

::: figure fig:nev-check-fair {fig=p4-06-check-fair width=1}
Cho câu 4 của phần tự kiểm tra. A và B trong ba lần chạy, tính theo phần của A lúc đầu. Tính ra với những hằng số tự đặt ra.
:::

Định luật có $k_{-1} + k_2$ ở mẫu số có hai đầu. Một đầu gặp nhiều trong hoá học đến mức nó có tên riêng, và công thức ngắn của nó được dùng thường xuyên hơn nhiều so với mức được phép.
