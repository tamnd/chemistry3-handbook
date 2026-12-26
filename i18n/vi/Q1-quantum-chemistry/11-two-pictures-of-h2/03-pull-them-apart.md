---
title: Kéo chúng ra xa
source: content/Q1-quantum-chemistry/11-two-pictures-of-h2/03-pull-them-apart.md
source_hash: a7109bf5
translator: agent:vi-2026-12
reviewed_by: ""
---

Một liên kết đáng giá đúng bằng cái giá phải trả để bẻ gãy nó. Vậy một bức tranh về liên kết phải đúng ở hai chỗ: ở đáy thung lũng và ở tít ngoài xa. Chúng ta đưa cả hai hàm đến đó.

## Ở thật xa {#sec:pic-far-away}

::: example ex:pic-far-away (Hai nguyên tử cách nhau một nanômét)
*Câu hỏi.* Hai hàm nói gì ở 20 bohr, tức hơn 1 nm một chút?

*Điều phải ra.* Hai nguyên tử hydrogen không cảm thấy nhau: $2 \times (-0{,}5) = -1{,}000$ hartree.

*Bức tranh thứ hai.* Mọi diện tích cần đến sự xen phủ đều mất. $Q$ là −1,0000 và $S^2$ bằng không. Năng lượng là −1,0000.

*Bức tranh thứ nhất.* Chương trình nói −0,7125. Như thế là quá cao 0,2875 hartree, tức 7,8 eV.

*Kiểm tra bằng suy nghĩ.* Một nửa của hàm này là hai nguyên tử, −1. Nửa kia là $\ce{H+}$ và $\ce{H-}$. Một $\ce{H-}$ có hai đám mây giữ nguyên thì có $2 \times (-0{,}5) + 0{,}625 = -0{,}375$, vì hai electron trong một nguyên tử đẩy nhau với $\frac58$ hartree (Chương 8). Ở 20 bohr, hai ion vẫn hút nhau với $1/20$. Trung bình là
$$ \tfrac12(-1) + \tfrac12(\qty{-0.375}{} - \qty{0.050}{}) = -\qty{0.7125}{} . $$
Khớp.
:::

::: figure fig:pic-apart-one-fails {fig=q1-11-apart-one-fails width=1}
Cả hai bức tranh ra đến 10 bohr, với kích thước tốt nhất ở từng khoảng cách. Bức tranh thứ hai đi đến hai nguyên tử tự do, như đường cong chính xác. Bức tranh thứ nhất leo lên một chỗ nằm giữa các nguyên tử và các ion.
:::

@fig:pic-apart-one-fails là đáp án cho câu hỏi ở đầu chương. Bức tranh có một đám mây cho cả hai thất bại, và nó kết thúc *quá cao*. Với kích thước nào của nguyên tử thì nó cũng quá cao. Nếu được chọn, các nguyên tử rộng ra một chút, với $\zeta = 27/32$, và đầu xa ở −0,712 thay vì −0,6875.

Ai tin đường cong này sẽ bán cho bạn một liên kết phải tốn 11,3 eV mới bẻ gãy được. Giá đúng là 4,75 eV. Chưa có phân tử hydrogen nào đắt đến thế.

::: figure fig:pic-far-corners {fig=q1-11-where-are-they-when-far width=1 interactive=where-are-they-when-far}
Hãy kéo hai nguyên tử ra xa và nhìn các góc. Bên trái là bức tranh thứ nhất, bên phải là bức tranh thứ hai. Trong bức tranh thứ nhất, cả bốn ngọn đồi ở lại, ở mọi khoảng cách. Trong bức tranh thứ hai, hai góc có cả hai electron ở một nguyên tử trở nên trống.
:::

@fig:pic-far-corners để bạn tự làm điều ấy. Nhìn vào là thấy ngay lí do: tích của một orbital với chính nó không có cách nào làm trống hai góc mà giữ lại hai góc kia. Nếu bạn đặt các miếng giấy, bức tranh thứ nhất luôn cần cả bốn ô.

## Cái giá của một ion {#sec:pic-price-of-an-ion}

Từ hai nguyên tử, làm ra $\ce{H+}$ và $\ce{H-}$ tốn bao nhiêu? Bạn tính được nó từ hai số đo. Lấy electron đi tốn 13,60 eV [@kramida2024]. Nguyên tử kia trả lại 0,75 eV khi nhận electron [@linstrom2026]. Vậy cái giá là 12,84 eV (@fig:pic-price-of-an-ion).

::: figure fig:pic-price-of-an-ion {fig=q1-11-the-price-of-an-ion width=0.95}
Hai nguyên tử, và hai ion ở xa nhau. Theo số đo, bước này là 12,84 eV. Với các đám mây giữ nguyên thì nó là 17,0 eV. Khi hai ion lại gần nhau, chúng hút nhau và lấy lại được một phần cái giá.
:::

Đưa hai ion lại gần thì chúng hút nhau. Ở khoảng cách $R$, việc này trả lại 14,40 eV chia cho $R$ tính bằng ångström. Hai ion sẽ ngang mức với hai nguyên tử ở $14{,}40/12{,}84 = 1{,}12$ Å. Đó là gấp rưỡi độ dài liên kết. Vậy ở gần độ dài liên kết, một số hạng ion không có gì vô lí. Ở xa thì có.

::: remark rem:pic-when-ions-win (Cuối cùng thì trung hoà)
Hai nguyên tử ở xa nhau là hai nguyên tử trung hoà, với mọi cặp nguyên tố đã được đo. Cái giá thấp nhất của electron đầu tiên là 3,89 eV, ở caesium (xesi), và phần thu lại cao nhất là 3,61 eV, ở chlorine (clo) (@sec:pul-who-pays).
:::

Vậy đầu xa của bức tranh thứ nhất không chỉ sai với hydrogen. Nó sai với mọi liên kết gãy ra thành hai nguyên tử.

## Vì sao người ta vẫn dùng nó {#sec:pic-why-still-used}

Phần lớn các chương trình ngày nay bắt đầu với bức tranh thứ nhất. Vì sao, nếu nó thất bại như thế?

- *Phân tử sống ở gần điểm thấp nhất của mình.* Ở đó, sai số chừng một electronvolt với liên kết này. Với những liên kết giống nhau thì sai số gần như nhau, nên khi so sánh, phần lớn sai số tự mất đi.
- *Hết orbital này đến orbital khác.* Trong một phân tử có 42 electron, bức tranh thứ nhất cần 21 orbital và một định thức (Chương 13). Bức tranh thứ hai phải ghép cặp các electron theo mọi cách hợp lí, và số cách tăng vọt.
- *Ánh sáng và ion.* Một photon lấy đi một electron là lấy nó ra khỏi một mức. Trong bức tranh thứ nhất, các mức có sẵn mà không phải làm gì thêm. Trong bức tranh thứ hai, bạn phải tốn công mới có chúng.

Và bạn cần cẩn thận ở đâu? Ở nơi các liên kết gãy dở: trên đỉnh đồi của một phản ứng, trong một phân tử bị ánh sáng xé ra, trong nhiều hợp chất của kim loại. Ở đó, một chương trình có một định thức có thể sai hàng electronvolt mà không cảnh báo gì.

::: figure fig:pic-check-far {fig=q1-11-check-far-apart width=0.95}
Cho câu 1 của phần tự kiểm tra. Đường cong của ba chương trình cho một phân tử, vẽ phác cho $\ce{N2}$, với các con số tự đặt ra.
:::

::: check chk:pull-them-apart
1. Trong @fig:pic-check-far, hai nguyên tử tự do có năng lượng bằng 0. Chương trình nào dùng một orbital cho mỗi cặp và không có gì hơn? Nhìn đầu bên phải, vì sao bạn biết?
2. Ở 10 bohr, chương trình cho −0,7386 với bức tranh thứ nhất. Hãy tìm lại con số này, gần đúng, từ các nguyên tử và các ion như trong @ex:pic-far-away.
3. Vì sao ở xa, làm cho các đám mây to ra hay nhỏ đi cũng không giúp được bức tranh thứ nhất?
4. Một nhà hoá học so sánh hai hình dạng của một phân tử, cả hai ở gần điểm thấp nhất của mình, bằng một chương trình loại thứ nhất. @fig:pic-apart-one-fails có phải là lí do để ngăn cô ấy lại không?
:::

Một bức tranh thì tốt ở gần liên kết và vô dụng ở xa. Bức tranh kia tốt ở xa và khá hơn một chút ở gần liên kết. Trông như đã rõ ai thắng. Nhưng chúng ta mới chỉ dùng *một* hàm của mỗi loại.
