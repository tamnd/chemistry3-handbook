---
title: Bài tập
source: content/Q1-quantum-chemistry/02-waves-in-boxes/exercises.md
source_hash: b4788799
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả buổi tối, và bài nào cũng có gợi ý trong phần lời giải. Hãy đoán câu trả lời trước khi tính, và viết điều bạn đoán ra giấy. Những con số không ghi nguồn là do chúng tôi đặt ra. Lúc nào bạn cũng có thể dùng $h^2/8m_\mathrm{e} = 0{,}376$ eV nm² và $hc = 1240$ eV nm.

## Những bước đầu tiên

::: exercise exr:box-left-quarter {level=1 kind=computation}
Một electron ở trong cái hộp phẳng. Chỉ nhìn một phần tư bên trái của hộp.

- *(a)* Một quả bóng lăn qua lăn lại sẽ cho xác suất nào?
- *(b)* Dùng @eq:box-chance, hãy tìm xác suất ở mức 1 và ở mức 2.
- *(c)* Với mức 2, trả lời không cần công thức. Vì sao?
:::

::: exercise exr:box-eight-electrons {level=1 kind=computation}
Một cái hộp phẳng 1,5 nm chứa tám electron.

- *(a)* Những mức nào đầy?
- *(b)* Tìm bước nhảy nhỏ nhất, tính bằng eV.
- *(c)* Nó hấp thụ ánh sáng nào? Một cốc đựng những cái hộp như thế trông ra sao?
:::

::: exercise exr:box-how-many-nodes {level=1 kind=computation}
Một electron trong cái hộp phẳng 2,0 nm có năng lượng 4,61 eV.

- *(a)* Ở trong hộp, hàm sóng của nó có bao nhiêu nút?
- *(b)* Bước sóng của nó dài bao nhiêu?
- *(c)* Nút gần tường trái nhất nằm ở đâu?
:::

::: exercise exr:box-which-dye {level=1 kind=context views=true}
Ba cái lọ đựng thuốc nhuộm của chương này bị rơi mất nhãn. Một lọ trông có màu vàng, một lọ tím đỏ và một lọ xanh lam lục.

- *(a)* Với mỗi lọ, hãy vẽ ba thứ cạnh nhau: màu mà bạn thấy, cái mạch có các carbon nằm giữa hai nitơ, và cái hộp có các electron trên các mức.
- *(b)* Một ngọn đèn chỉ cho ánh sáng đỏ 650 nm. Đặt trước đèn ấy, lọ nào trông tối nhất, và vì sao?
- *(c)* Một người bạn ghi "bước sóng dài nhất" lên cái lọ trông đỏ nhất. Sai ở đâu?
:::

## Hai ý cùng một lúc

::: exercise exr:box-parabola {level=2 kind=derivation}
Có người không biết hàm sin, nên thử đường cong $\psi = Bx(L - x)$ cho trạng thái thấp nhất của cái hộp.

- *(a)* Nó đáp ứng hai đòi hỏi nào của cái hộp? Số nút của nó có đúng không?
- *(b)* Chứng tỏ rằng nó đã chuẩn hoá khi $B^2 = 30/L^5$.
- *(c)* Tìm xác suất ở một phần ba chính giữa, rồi so với @ex:box-middle-third.
- *(d)* Tính độ cong chia cho độ cao ở chính giữa, và ở gần tường. Vì sao đường cong này không phải là nghiệm của @eq:box-wave-equation?
:::

::: exercise exr:box-proton {level=2 kind=computation}
*Trước khi tính.* Trong cái hộp 1 nm, một proton thay chỗ electron. Năng lượng thấp nhất của nó cao hơn hay thấp hơn, và chừng bao nhiêu lần? Bạn sẽ viết câu trả lời bằng đơn vị nào? Hãy ghi điều này ra trước.

- *(a)* Tính mức thấp nhất của proton trong 1 nm và trong 0,1 nm.
- *(b)* Ở nhiệt độ phòng, một hạt lúc nào cũng nhận từ xung quanh chừng 0,026 eV. Điều này nói gì về hai cái hộp?
- *(c)* Trong bức tường cao hơn năng lượng của nó 1 eV, cái đuôi của proton dài bao nhiêu?
:::

::: exercise exr:box-one-soft-wall {level=2 kind=computation views=true}
Một cái giếng rộng 0,5 nm. Tường trái cứng, tường phải cao 5 eV (@fig:box-problem-one-soft-wall).

- *(a)* Vẽ hàm sóng của trạng thái thấp nhất. Ở trong giếng có bao nhiêu nút?
- *(b)* Lấy đối xứng hình vẽ của bạn qua bức tường cứng, và đổi dấu. Bây giờ bạn thấy cái giếng nào, và mức nào của nó?
- *(c)* Đọc hai mức của cái giếng ban đầu từ bảng ở @sec:box-soft-levels, không tính gì thêm.
:::

::: figure fig:box-problem-one-soft-wall {fig=q1-02-problem-one-soft-wall width=0.7}
Dùng cho @exr:box-one-soft-wall. Một cái giếng có một tường cứng và một tường mềm.
:::

::: exercise exr:box-two-boxes-joined {level=2 kind=context views=true}
Hai cái hộp phẳng 0,5 nm đứng sát nhau, mỗi hộp có một electron. Người ta bỏ bức tường ở giữa đi.

- *(a)* Vẽ các mức trước và sau, cùng với các electron.
- *(b)* Năng lượng của hai electron giảm bao nhiêu, nếu chúng không đẩy nhau?
- *(c)* Hai nguyên tử hydrogen được lợi 4,5 eV khi tạo thành phân tử [@cox1989]. Hãy nêu hai điều mà các cái hộp bỏ qua, và nói xem mỗi điều làm phần lợi ấy lớn lên hay nhỏ đi.
:::

::: exercise exr:box-without-the-rings {level=2 kind=data}
Có một thuốc nhuộm mang cùng cái mạch như thuốc nhuộm thứ hai của ta, với tám electron. Nó chỉ thiếu hai vòng benzene ở hai đầu. Nó hấp thụ ánh sáng mạnh nhất ở 445 nm [@kuhn1949, p. 1207].

- *(a)* Cái hộp của @eq:box-dye-length, không có đoạn thêm nào, cho kết quả gì?
- *(b)* Hộp dài bao nhiêu thì cho 445 nm? Đoạn thêm là bao nhiêu?
- *(c)* Hãy so với đoạn thêm của thuốc nhuộm thứ hai, 121 pm. Hai cái vòng có liên quan gì ở đây?
- *(d)* Điều này nói gì về câu hỏi ở cuối @lab:box-the-dyes-of-kuhn?
:::

::: exercise exr:box-two-currents {level=2 kind=data}
Một cây kim đứng phía trên một kim loại. Khi nâng nó lên 75 pm, dòng điện giảm còn 0,21 lần giá trị cũ. Các con số là do chúng tôi đặt ra (@fig:box-problem-two-currents).

- *(a)* Tìm $\kappa$ và chiều dài $1/\kappa$.
- *(b)* Tường cao hơn năng lượng của các electron bao nhiêu?
- *(c)* Số đọc khoảng cách lớn hơn thật 5 %. Độ cao của tường sai bao nhiêu?
:::

::: figure fig:box-problem-two-currents {fig=q1-02-problem-two-currents width=0.8}
Dùng cho @exr:box-two-currents. Dòng điện của một cây kim tưởng tượng ở sáu khoảng cách, trên thang logarit.
:::

::: exercise exr:box-benzene-wire {level=2 kind=estimation}
Hãy coi benzene là một sợi dây khép kín, dài 0,83 nm.

- *(a)* Một electron có $j = 1$ chạy quanh nó. Bước sóng của electron dài bao nhiêu, và nó nhanh đến đâu?
- *(b)* Đi hết một vòng mất bao lâu?
- *(c)* Một nguyên tử carbon trong benzene dao động qua lại một lần trong chừng 20 fs. Trong lúc đó electron đã đi được bao nhiêu vòng? Điều này có nghĩa gì với hình ảnh rằng electron thấy các nguyên tử đứng yên?
:::

## Cho một buổi tối dài

::: exercise exr:box-pencil-again {level=3 kind=computation}
Một cái giếng rộng 1 nm, và tường của nó chỉ cao 2 eV. Hãy tìm mức thấp nhất của nó bằng bút chì.

- *(a)* Nó phải nằm giữa hai số nào?
- *(b)* Dùng bước 0,10 nm. Viết quy tắc cho một bước ở trong giếng, ở mép và ở trong tường.
- *(c)* Thử 0,23 và 0,24 eV, và đi ra đến 1,0 nm. Mức nằm ở đâu?
- *(d)* Phép tính với bước nhỏ cho 0,229 eV. Sai số của bạn lớn bao nhiêu, và bước ngắn đi một nửa thì nó thay đổi thế nào?
:::

::: exercise exr:box-gap-that-stays {level=3 kind=data}
Trong carotene và những chất họ hàng của nó, liên kết đôi và liên kết đơn thật sự xen kẽ nhau. Đây là bước sóng đo được của dải hấp thụ mạnh đầu tiên, với những mạch có $q$ liên kết đôi [@kuhn1949, Table I].

| $q$ | 2 | 3 | 4 | 5 | 6 | 11 | 12 | 15 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $\lambda$, nm | 217 | 260 | 302 | 346 | 369 | 451 | 475 | 504 |

- *(a)* Mỗi liên kết đôi mang đến hai electron, và cái hộp có $2q + 1$ liên kết. Trong những mạch này, Kuhn lấy 146 pm cho liên kết đơn và 135 pm cho liên kết đôi. Hãy dùng trung bình của hai số. Chứng tỏ rằng bước nhảy của cái hộp phẳng là $19{,}0\ \mathrm{eV}/(2q + 1)$. (Kuhn in 18,8.) Nó cho kết quả gì với $q = 2$ và với $q = 15$?
- *(b)* Vẽ năng lượng photon đo được theo $1/(2q + 1)$, và kẻ một đường thẳng qua các điểm. Nó nói gì về một mạch dài vô tận?
- *(c)* Làm như thế với bốn thuốc nhuộm của ta, theo $1/N$. Có gì khác?
- *(d)* Một cái sàn có đồi và thung lũng giữ các electron của mức đầy cao nhất trong các thung lũng, tức là ở các liên kết đôi. Mức kế tiếp có các ngọn đồi của $\psi^2$ ở các liên kết đơn. Dựa vào đó, hãy giải thích vì sao luôn còn lại một khoảng chênh năng lượng.
- *(e)* Một mạch dài loại này có thể trông xanh lam không?
:::

::: figure fig:box-problem-two-chains {fig=q1-02-problem-two-chains width=0.9}
Dùng cho @exr:box-gap-that-stays. Năng lượng photon theo một chia cho chiều dài của mạch, tính bằng số liên kết. Chấm đặc: những mạch có liên kết xen kẽ. Ô vuông: bốn thuốc nhuộm. Tất cả đều đo được.
:::

::: exercise exr:box-no-overlap {level=3 kind=derivation}
Lấy hai hàm khác nhau của cùng một cái hộp phẳng, có số $i$ và $j$.

- *(a)* Vẽ tích $\psi_1\psi_2$. Diện tích dưới nó, kể cả dấu, là bao nhiêu?
- *(b)* Chứng tỏ rằng $\int_0^L \psi_i\psi_j\,\mathrm{d}x = 0$ với mọi $i \neq j$.
- *(c)* Bây giờ hãy làm mà không dùng hàm sin. Viết @eq:box-wave-equation cho cả hai hàm, nhân mỗi phương trình với hàm kia, rồi lấy hiệu. Ở hai bức tường, điều gì phải đúng?
- *(d)* Câu (c) có đúng cho cái giếng có tường mềm không?
:::

::: exercise exr:box-dot-of-a-crystal {level=3 kind=context}
Những tinh thể li ti của cùng một chất có thể phát sáng đủ mọi màu, và chúng chỉ khác nhau ở kích thước. Ánh sáng nâng một electron lên và để lại một lỗ trống. Cả hai bị nhốt trong tinh thể, và mỗi thứ xử sự như một hạt có khối lượng riêng. Khi chúng gặp lại nhau, một photon bay ra.

Lấy một chất tưởng tượng. Trong một tinh thể lớn, bậc là 1,70 eV. Electron xử sự như thể nó chỉ có 0,13 khối lượng của một electron, còn lỗ trống thì 0,45. Tinh thể là một hình lập phương có tường cứng và cạnh $a$.

- *(a)* Chứng tỏ rằng photon có năng lượng $E = E_\infty + \frac{3h^2}{8m_\mathrm{e}a^2}\left(\frac{1}{0{,}13} + \frac{1}{0{,}45}\right)$ với $E_\infty = 1{,}70$ eV.
- *(b)* Tính bước sóng với $a$ = 3, 4, 5 và 6 nm. Đó là những màu nào?
- *(c)* Giữa electron và lỗ trống, thứ nào quan trọng hơn?
- *(d)* Nhà sản xuất muốn có ánh sáng lục 530 nm, và cho phép lệch 10 nm. Kích thước phải đúng đến đâu?
:::

::: figure fig:box-problem-quantum-dots {fig=q1-02-problem-quantum-dots width=0.97}
Dùng cho @exr:box-dot-of-a-crystal. Các tinh thể của một chất tưởng tượng với bốn kích thước, và ánh sáng chúng phát ra. Hình tính ra.
:::
