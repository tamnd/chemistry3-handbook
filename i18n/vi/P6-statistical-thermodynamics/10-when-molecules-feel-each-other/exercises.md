---
title: Bài tập
source: content/P6-statistical-thermodynamics/10-when-molecules-feel-each-other/exercises.md
source_hash: 1f66c605
translator: agent:vi-2026-12
reviewed_by: ""
---

Các hằng số của thiên nhiên có ở phần đầu tập sách. Nếu bài không nói gì khác, argon có thung lũng với $d = 0{,}307$ nm, $\lambda = 1{,}70$ và $\varepsilon/k = 93$ K. Để tính nhanh: $b = 1261\,d^3$ tính bằng cm³/mol, với $d$ tính bằng nm, và $\lambda^3 - 1 = 3{,}913$.

::: exercise exr:vir-long-rods {level=1 kind=computation}
**Đếm trước đã.** Một đường thẳng có mười chỗ. Một cái que phủ *ba* chỗ. Bạn có một que xanh và một que đỏ.

*(a)* Một que nằm trên đường này được theo bao nhiêu cách?

*(b)* Que xanh phủ các chỗ 1, 2 và 3. Còn lại bao nhiêu cách cho que đỏ? Còn lại bao nhiêu khi que xanh phủ các chỗ 4, 5 và 6?

*(c)* Có bao nhiêu cách đặt cả hai que, và mất bao nhiêu cách?

*(d)* Với $n$ chỗ, số cách là $(n-5)(n-4)$. Hai que đẩy đầu đường thẳng mạnh hơn hai điểm bao nhiêu?
:::

::: exercise exr:vir-hard-gas {level=1 kind=computation}
Một chất khí gồm những quả cầu cứng có $d = 0{,}40$ nm.

*(a)* Tính $B$.

*(b)* Ở 300 K và 1 bar, $pV_\mathrm{m}/(RT)$ lớn hơn một bao nhiêu phần trăm?

*(c)* Ở 600 K, $B$ bằng bao nhiêu?

*(d)* Đường kính của các quả cầu còn một nửa. $B$ thay đổi thế nào?
:::

::: exercise exr:vir-colour-the-sign {level=1 kind=data views=true}
Ba chất khí được vẽ như @fig:vir-hole-hill rồi đếm số ô. Khí A có 40 ô ở cái hố và 90 ô ở ngọn đồi. Khí B có 55 và 55. Khí C có 60 và 22.

*(a)* Vẽ mỗi chất khí thành hai cột, cái hố đi xuống và ngọn đồi đi lên.

*(b)* $B(T)$ của mỗi chất khí mang dấu gì?

*(c)* Hai cái bình giống nhau có cùng nhiệt độ và cùng ở 1 bar. Một bình chứa khí A, bình kia chứa khí C. Bình nào chứa nhiều phân tử hơn? Hãy vẽ cả hai thành một mẫu phân tử.

*(d)* Có người nói rằng khí B không có lực nào. Bạn nói gì?
:::

::: exercise exr:vir-ten-bar {level=1 kind=computation}
Một mol argon ở 200 K và 10 bar.

*(a)* Định luật chất khí cho thể tích bao nhiêu?

*(b)* Hãy sửa nó bằng $B(200\ \mathrm{K}) = -48{,}0$ cm³/mol.

*(c)* Bảng số có 1614,5 cm³ [@nistgas2026]. Độ lệch là bao nhiêu, và khi chưa sửa thì là bao nhiêu?

*(d)* Bạn có tin con đường này ở 200 bar không?
:::

::: exercise exr:vir-well-again {level=2 kind=computation}
Hãy dùng thung lũng của argon.

*(a)* Tính ngọn đồi chia cho cái hố ở 400 K, và $B(T)$.

*(b)* Làm như thế ở 1000 K.

*(c)* Giá trị lớn nhất mà $B(T)$ của thung lũng này có thể có là bao nhiêu?

*(d)* Trang số liệu có giá trị cho argon đến 700 K. Bạn có tin câu trả lời của mình ở (b) không? Hãy xem @fig:vir-misfit.
:::

::: exercise exr:vir-a-and-b {level=2 kind=derivation}
*(a)* Tìm $a$ và $b$ từ các con số của thung lũng.

*(b)* Với $a$ và $b$ này, van der Waals đặt chỗ đổi dấu ở đâu? Trước hết hãy cho một công thức với $\lambda$ và $\varepsilon$.

*(c)* Chính thung lũng thì đổi dấu ở 409 K. Vì sao van der Waals cho con số thấp hơn?

*(d)* Chỉ ra rằng nhiệt độ Boyle của ông không phụ thuộc vào kích thước của nguyên tử.
:::

::: exercise exr:vir-neon {level=2 kind=data}
**Đây có phải là một phép thử không?** $B(T)$ của neon đổi dấu ở 119,5 K, và ở 690 K nó là 13,9 cm³/mol [@nistgas2026]. Lấy $\lambda = 1{,}70$ như với argon.

*(a)* Tìm $\varepsilon/k$ rồi tìm $d$.

*(b)* Dự đoán $B(T)$ ở 290 K và ở 50 K. Bảng số có 11,4 và −36,5.

*(c)* Trong bốn con số của bạn, con số nào là kết quả của phép khớp, và con số nào là phép thử?

*(d)* So neon với argon. Chất nào có thung lũng sâu hơn, và sâu gấp mấy lần? Tập P1 nói gì về lí do?
:::

::: exercise exr:vir-energy {level=2 kind=derivation}
Năng lượng của một khí thực không phải là $\tfrac32NkT$.

*(a)* Bắt đầu từ @eq:vir-ln-z và @eq:vir-b-from-room, và dùng $U = kT^2\,\partial\ln Q/\partial T$. Chỉ ra rằng một mol có thêm năng lượng
$$ \Delta U = -\frac{RT^2}{V_\mathrm{m}}\,\frac{\mathrm{d}B}{\mathrm{d}T}. $$

*(b)* Từ 250 đến 350 K, $B(T)$ của argon tăng 20,8 cm³/mol. Tìm $\Delta U$ ở 300 K và 1 bar.

*(c)* Ở 300 K, bảng năng lượng giảm 0,60 J/mol khi đi từ 0,1 đến 0,2 bar. Hai bên có khớp nhau không?

*(d)* Dấu ấy nghĩa là gì? Năng lượng của một chất khí gồm những quả cầu cứng là bao nhiêu?
:::

::: exercise exr:vir-helium {level=2 kind=context}
@fig:vir-problem-helium vẽ $B(T)$ của helium.

*(a)* Đọc nhiệt độ mà ở đó dấu đổi.

*(b)* Độ sâu là bao nhiêu, nếu $\lambda$ bằng 1,70? So với argon.

*(c)* Một chất khí chảy qua một cái van hẹp chỉ lạnh đi khi trước đó nó đã đủ lạnh (Tập P3). Vì sao helium phải lạnh hơn nitơ rất nhiều thì cách này mới được?

*(d)* Bước sóng $\Lambda$ của helium ở 5 K là 0,39 nm. Vì sao bạn không hoàn toàn tin con số ở (b)?
:::

::: figure fig:vir-problem-helium {fig=p6-10-problem-helium width=1}
Hệ số virial thứ hai của helium, tính từ thể tích ở 0,2 và 0,4 bar [@nistgas2026].
:::

::: exercise exr:vir-how-near {level=2 kind=estimation}
Argon ở 300 K và 1 bar.

*(a)* Ước lượng khoảng cách trung bình giữa hai nguyên tử. Đó là mấy lần đường kính?

*(b)* Ước lượng phần nguyên tử có một nguyên tử khác ở trong thung lũng của mình. Phần thưởng là 1,36.

*(c)* Ở áp suất nào thì trung bình mỗi nguyên tử có một láng giềng trong thung lũng của mình?

*(d)* Một nguyên tử mất khoảng $\varepsilon$ khi có một láng giềng vào thung lũng. Ở 1 bar, một mol được thêm hay mất đi bao nhiêu năng lượng theo cách ấy? So với @exr:vir-energy.
:::

::: exercise exr:vir-two-sheets {level=2 kind=data views=true}
Hai tờ giấy của bài thực hành bị mất chỗ ghi nhiệt độ. Cả hai là của argon. Tờ P có 63 ô ở cái hố và 128 ô ở ngọn đồi. Tờ Q có 59 và 60. Cái đuôi đã được đếm vào.

*(a)* Tờ nào nóng hơn? Ngọn đồi cho bạn thấy điều đó thế nào?

*(b)* Tính $B(T)$ cho cả hai. Mỗi ô là 0,757 cm³/mol. Rồi tìm hai nhiệt độ từ bảng số của bài thực hành với dữ liệu.

*(c)* Vì sao cái hố ở tờ nóng hơn lại nhỏ hơn? Với quả cầu cứng, nó có thay đổi không?

*(d)* Với mỗi tờ, hãy vẽ một chỗ ở 0,39 nm được tính là bao nhiêu: năng lượng của cặp vẽ thành một bậc, và bên cạnh là thừa số vẽ thành một cột.
:::

::: exercise exr:vir-far-pull {level=3 kind=derivation}
Những quả cầu cứng có đường kính $d$ hút nhau từ xa: $u(r) = -\varepsilon\,(d/r)^6$ khi $r > d$.

*(a)* Viết $B(T)$ cho một chất khí nóng, khi $\mathrm{e}^x - 1$ gần bằng $x$.

*(b)* Tính tổng theo các lớp. Chỉ ra rằng $a = b\,N_\mathrm{A}\varepsilon$.

*(c)* Phần nào của $a$ đến từ những khoảng cách xa hơn $2d$?

*(d)* Một lực hút có năng lượng giảm theo $1/r^3$ sẽ gây rắc rối. Rắc rối gì?
:::

::: exercise exr:vir-two-gases {level=3 kind=derivation}
Một hỗn hợp có phần mol $x_1$ và $x_2$ của hai chất khí.

*(a)* Trong $N$ phân tử, mỗi loại cặp có bao nhiêu?

*(b)* Tìm $B$ của hỗn hợp theo con đường của @der:vir-pairs. So với @eq:fug-b-mix.

*(c)* Cả hai đều là quả cầu cứng, có đường kính 0,20 và 0,40 nm. Hai quả khác loại đến gần nhau được đến đâu? Tính $B$ khi hai lượng chất bằng nhau.

*(d)* Một sinh viên lấy trung bình của hai giá trị nguyên chất. Cách này sai bao nhiêu, và về phía nào?
:::

::: exercise exr:vir-wrong-point {level=3 kind=data}
Một hàng số của krypton. Có một giá trị bị gõ sai 10 cm³/mol.

| $T$, K | 190 | 230 | 270 | 310 | 350 | 410 | 490 | 570 | 690 |
| ------------- | -----: | ----: | ----: | ----: | ----: | ----: | ---: | ---: | ---: |
| $B(T)$, cm³/mol | −126,6 | −87,8 | −63,2 | −56,3 | −33,9 | −20,5 | −8,4 | −0,1 | 8,2 |

*(a)* Vẽ hàng số theo $1/T$ và tìm giá trị sai.

*(b)* Sửa nó bằng một đường thẳng theo $1/T$ giữa hai giá trị ở hai bên.

*(c)* Tìm độ sâu của thung lũng với $\lambda = 1{,}70$ từ chỗ bằng không. So tỉ số với argon với tỉ số của các nhiệt độ tới hạn, 209,5 và 150,7 K.

*(d)* Lỗi nằm ở một trong chín giá trị. Một chương trình khớp thung lũng có nhận ra nó không? Bạn sẽ nhìn vào đâu?
:::

::: exercise exr:vir-rods-in-full {level=3 kind=derivation}
Những cái que cứng có chiều dài $d$ trượt trên một đường thẳng dài $L$, và có $N$ que. Chất khí này đếm được đầy đủ, ở mọi mật độ.

*(a)* Hãy tưởng tượng đẩy tất cả các que sát vào nhau, và nhìn phần chiều dài còn trống. Vì sao số cách bằng số cách của $N$ điểm trên một đường dài $L - Nd$?

*(b)* Tìm áp suất (trên một đường thẳng thì đó là một lực). Viết nó với $\rho = N/L$.

*(c)* Viết kết quả thành một chuỗi theo $\rho$. Hệ số thứ hai và thứ ba là gì?

*(d)* Với các quả cầu, hệ số thứ hai là bốn lần thể tích của quả cầu. Ở đây nó là bao nhiêu, tính theo chiều dài của que? Hãy giải thích bằng hình ảnh của phần chỗ bị đóng.
:::
