---
title: Bài tập
source: content/Q1-quantum-chemistry/13-the-hartree-fock-method/exercises.md
source_hash: 29422f77
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả buổi tối, và bài nào cũng có gợi ý trong phần lời giải. Hãy đoán trước khi tính, và viết điều bạn đoán ra giấy. Nếu không ghi gì khác, mọi năng lượng tính bằng $E_\mathrm{h}$ và mọi khoảng cách tính bằng bohr. Tất cả đều là việc trên giấy.

## Những bước đầu tiên

::: exercise exr:scf-next-density {level=1 kind=computation}
Một vòng cho $\ce{HeH+}$ kết thúc với $c_1 = 0{,}8168$ và $c_2 = 0{,}3163$. Độ xen phủ là 0,4508.

- *(a)* Tìm $P_{11}$, $P_{12}$ và $P_{22}$.
- *(b)* Đếm electron. Bạn có được 2 không?
- *(c)* Bao nhiêu trong số đó ở helium, nếu mỗi nguyên tử được một nửa phần chung?
:::

::: exercise exr:scf-energy-from-a-matrix {level=1 kind=computation}
Với $\ce{H2}$ ở 1,4 bohr, cả ba phần tử của $\mathsf P$ là 0,6027. Ma trận Fock có $F_{11} = F_{22} = -0{,}3655$ và $F_{12} = -0{,}5939$. Tấm thẻ ở trong @fig:scf-card-of-h2.

- *(a)* Tính năng lượng của các electron bằng @eq:scf-energy-from-p, rồi cộng phần các proton.
- *(b)* Tính mức từ $\mathsf F$ và các hệ số.
- *(c)* Bạn nói với một người bạn: "Hydrogen có −1,1167 $E_\mathrm{h}$." Con số này không nói điều gì? Hãy nêu ba điều mà người bạn phải biết trước khi dùng nó.
:::

::: exercise exr:scf-terms-of-carbon {level=1 kind=computation}
Hãy viết năng lượng của một nguyên tử carbon có ba cặp đầy, 1s² 2s² 2p².

- *(a)* Có bao nhiêu số hạng $h$, bao nhiêu $J$ và bao nhiêu $K$, nếu mỗi electron hoặc mỗi cặp được đếm một lần?
- *(b)* Kiểm tra bằng @eq:scf-energy.
- *(c)* Trong nguyên tử carbon thật, hai electron cuối nằm trong hai orbital 2p khác nhau và cùng spin. Ba con số của bạn thay đổi thế nào? Số hạng mới nào làm năng lượng giảm?
:::

::: exercise exr:scf-which-card-is-wrong {level=1 kind=data}
Trên bàn có bốn tấm thẻ cho $\ce{H2}$ ở 1,4 bohr. Ba tấm có một chỗ chép sai. Hãy tìm chỗ sai mà không tính tích phân nào, và nêu quy tắc bị vi phạm.

| | A | B | C | D |
| --- | --- | --- | --- | --- |
| $S$ | 0,6593 | 1,6593 | 0,6593 | 0,6593 |
| $(11\vert11)$ | 0,7746 | 0,7746 | 0,7746 | 0,7746 |
| $(11\vert22)$ | 0,5697 | 0,5697 | 0,5697 | 0,5697 |
| $(12\vert12)$ | 0,2970 | 0,2970 | 0,6970 | 0,2970 |
| $(11\vert12)$ | 0,4441 | 0,4441 | 0,4441 | −0,4441 |
:::

## Hai ý, hoặc một đồ thị

::: exercise exr:scf-middle-of-a-product {level=2 kind=derivation}
Hãy xem lại @eq:scf-product-letters và @eq:scf-one-square.

- *(a)* Nhân ra cả hai vế của @eq:scf-one-square, rồi so các số hạng có $x^2$, có $x$ và không có $x$.
- *(b)* Một hình chuông có $g$ = 9 đứng ở oxygen (oxi), và một hình chuông có $g'$ = 1 đứng ở hydrogen, cách đó 1,8 bohr. Tâm của tích ở đâu?
- *(c)* Điều gì xảy ra với tâm và với $\mu$ nếu $g$ tăng mãi? Hãy nói trong một câu, không dùng công thức.
:::

::: exercise exr:scf-equal-start {level=2 kind=computation}
Hãy bắt đầu các vòng cho $\ce{HeH+}$ bằng một orbital có hai phần bằng nhau ở hai nguyên tử.

Trước khi tính: khởi đầu này tốt hơn hay kém hơn "không có lực đẩy", và năng lượng của đám mây đầu tiên sẽ nằm cao hơn hay thấp hơn −4,2275?

- *(a)* Cả ba phần tử của $\mathsf P$ bằng nhau. Hãy tìm chúng từ điều kiện rằng có hai electron.
- *(b)* Làm một vòng với tấm thẻ. Cho biết năng lượng của đám mây đầu tiên, mức và tỉ số $k$.
- *(c)* Tính năng lượng của đám mây thứ hai. Nó còn cách chỗ kết thúc bao xa?
:::

::: exercise exr:scf-hydrogen-at-two-bohr {level=2 kind=computation}
Tấm thẻ của $\ce{H2}$ ở 2,0 bohr có $S$ = 0,4628; $H_{11}$ = −0,9544; $H_{12}$ = −0,6294; $(11|11)$ = 0,7746; $(11|22)$ = 0,4595; $(12|12)$ = 0,1352 và $(11|12)$ = 0,2832.

- *(a)* Trong các con số này, số nào bạn đã có thể viết ra mà không cần nhìn?
- *(b)* Tính năng lượng của phân tử.
- *(c)* Hai hình chuông của @ex:scf-one-of-each cho −0,886 ở cùng khoảng cách. Ba hình chuông và hàm hẹp hơn đem lại bao nhiêu, tính bằng eV?
:::

::: exercise exr:scf-equal-spins {level=2 kind=derivation views=true}
Hai electron ở trong các orbital $a$ và $b$. Ở trạng thái I chúng khác spin, ở trạng thái II chúng cùng spin.

- *(a)* Bằng kí hiệu: viết lực đẩy cho cả hai trạng thái.
- *(b)* Bằng một bức vẽ: vẽ hai chỗ trên một đường thẳng. Orbital $a$ lớn ở chỗ bên trái và $b$ lớn ở chỗ bên phải, và cả hai đều nhỏ, nhưng không bằng không, ở chỗ kia. Với mỗi trạng thái, hãy đánh dấu xem bạn gặp cả hai electron ở *cùng* một chỗ thường xuyên đến mức nào.
- *(c)* Bằng lời, và không dùng từ "trao đổi": vì sao lực đẩy trong trạng thái II nhỏ hơn?
- *(d)* Khi nào thì hai trạng thái không khác gì nhau?
:::

::: exercise exr:scf-prices-of-water {level=2 kind=data}
Một định thức cho nước với bộ cc-pVTZ có các mức −36,61; −19,30; −15,72 và −13,73 eV, và một mức nằm sâu bên dưới ở −559,33 eV. Ánh sáng lấy electron ra khỏi nước ở 32,4; 18,72; 14,82 và 12,62 eV [@marie2024] (@fig:scf-ionize-water).

- *(a)* Tính bốn chỗ lệch bằng eV và bằng phần trăm. Chúng lệch về phía nào?
- *(b)* Hai sai số của định lí kéo ngược chiều nhau. Trong nước, bên nào thắng?
- *(c)* Với 115 hàm thay cho 58, các mức là −36,71; −19,43; −15,83 và −13,83 eV. Bộ hàm lớn hơn có sửa được các chỗ lệch không?
- *(d)* Thứ tự của các mức thì đúng. Hãy nêu một cách dùng phép tính này mà chỉ cần thứ tự là đủ.
:::

::: figure fig:scf-ionize-water {fig=q1-13-problem-ionize-water width=1}
Cho @exr:scf-prices-of-water. Bốn cái giá của các electron trong nước, tính với các orbital cố định và đo được.
:::

::: exercise exr:scf-three-starts {level=2 kind=data views=true}
@fig:scf-three-starts có bốn cuộc đi cho $\ce{HeH+}$. Ba cuộc bắt đầu từ những đám mây khác nhau và ở mỗi vòng đều lấy orbital thấp hơn. Cuộc thứ tư thì lần nào cũng lấy orbital *cao hơn*.

- *(a)* Từ đồ thị: bốn cuộc đi kết thúc ở đâu, và sau bao nhiêu vòng?
- *(b)* Cuộc thứ tư cũng dừng lại. Vậy orbital của nó tạo ra lực đẩy đã tạo ra chính orbital ấy. Nó có tự hợp không? Nó có phải là trạng thái mà bạn muốn không?
- *(c)* Đổi góc nhìn. Hãy vẽ đám mây ở chỗ kết thúc thứ tư dọc theo trục. Nó có 0,12 electron ở helium, và hàm của nó đổi dấu ở giữa hai hạt nhân.
- *(d)* Một chương trình in ra "converged" (đã hội tụ). Bạn còn kiểm tra điều gì nữa?
:::

::: figure fig:scf-three-starts {fig=q1-13-problem-start-from-nothing width=1}
Cho @exr:scf-three-starts. Năng lượng của các electron của $\ce{HeH+}$, từng vòng một, cho bốn cuộc đi.
:::

::: exercise exr:scf-size-of-the-job {level=2 kind=estimation}
Với $N$ hàm thì có chừng $N^4/8$ lực đẩy khác nhau (@fig:scf-size-of-the-job).

- *(a)* Đoán trước đã: một máy tính xách tay có bộ nhớ 16 GB chứa được bao nhiêu hàm, nếu mỗi con số chiếm 8 byte? Rồi hãy tính.
- *(b)* Bạn kéo dài một phân tử lên gấp đôi. Số lực đẩy tăng bao nhiêu lần?
- *(c)* Một chương trình tính mười triệu lực đẩy trong một giây. Nó cần bao lâu cho $N$ = 1000? Và nó có phải làm việc ấy ở mỗi vòng không?
:::

::: figure fig:scf-size-of-the-job {fig=q1-13-problem-size-of-the-job width=1}
Cho @exr:scf-size-of-the-job. Số lực đẩy khác nhau theo số hàm. Cả hai thang đều là thang logarit.
:::

## Cho một buổi tối dài

::: exercise exr:scf-overlap-of-two-bells {level=3 kind=derivation}
Hai hình chuông đã chuẩn hoá có hai số mũ *khác nhau* $g$ và $g'$, và cách nhau $R$.

- *(a)* Hãy chứng tỏ rằng
$$ S = \left(\frac{2\sqrt{gg'}}{g + g'}\right)^{3/2}\mathrm{e}^{-\mu R^2}. $$
- *(b)* Kiểm tra rằng khi $g = g'$, công thức này cho lại @eq:scf-overlap.
- *(c)* Hai hình chuông đứng ở cùng một chỗ, và $g$ của hình chuông này gấp bốn lần $g$ của hình chuông kia. Độ xen phủ của chúng là bao nhiêu? Vì sao không phải là 1?
:::

::: exercise exr:scf-how-many-pushes {level=3 kind=derivation}
Với $N$ hàm thì có bao nhiêu lực đẩy *khác nhau*?

- *(a)* Tìm số tích $\phi_\mu\phi_\nu$ khác nhau.
- *(b)* Tìm số lực đẩy, và thử công thức của bạn với $N = 1$ và $N = 2$.
- *(c)* Hãy chứng tỏ rằng khi $N$ lớn, số ấy gần bằng $N^4/8$. Với $N$ = 7, dạng rút gọn này sai bao nhiêu?
- *(d)* Vì sao $\ce{H2}$ chỉ cần bốn chứ không phải sáu?
:::

::: exercise exr:scf-helium-two-plus {level=3 kind=computation}
Hai hạt nhân helium chung nhau hai electron, $\ce{He2^{2+}}$. Hãy lấy hàm helium trong tấm thẻ của ta cho cả hai. Ở 1,3 bohr, tấm thẻ là $S$ = 0,4071; $H_{11}$ = −3,4889; $H_{12}$ = −1,8658; $(11|11)$ = 1,3072; $(11|22)$ = 0,7237; $(12|12)$ = 0,1720 và $(11|12)$ = 0,4073.

- *(a)* Tính năng lượng kể cả hạt nhân.
- *(b)* Cũng tính như vậy, ở 1,2 bohr được −3,5107 và ở 1,4 bohr được −3,5188. Điều này nói gì với bạn về 1,3 bohr?
- *(c)* Với hàm này, hai ion $\ce{He+}$ tách rời có $2 \cdot (-1{,}9755) = -3{,}9510$. Hãy so sánh. Phân tử có liên kết không?
- *(d)* Ở 4 bohr, định thức cho −3,187. Hai ion $\ce{He+}$ đẩy nhau như hai điểm thì ở đó có $-3{,}951 + 1/4$. Bạn tin số nào trong hai số, và điều đó có nghĩa gì cho ngọn đồi ở giữa 1,3 bohr và nơi rất xa?
:::

::: exercise exr:scf-sum-of-levels {level=3 kind=derivation}
Mọi electron đều ở trong các cặp đầy.

- *(a)* Bắt đầu với $\varepsilon_a = h_a + \sum_b(2J_{ab} - K_{ab})$ và suy ra @eq:scf-half-sum từ @eq:scf-energy.
- *(b)* Thử với beryllium: $\varepsilon$ = −4,7326 và −0,3093; $h$ = −7,9421 và −1,5890.
- *(c)* Với một nguyên tử trung hoà, tổng của tất cả các mức, mỗi electron một mức, nằm *cao hơn* năng lượng. Có phải lúc nào cũng vậy không?
- *(d)* Lấy một electron ra khỏi $a$ và giữ nguyên các orbital. Dùng @eq:scf-energy để chứng tỏ rằng năng lượng thay đổi $-\varepsilon_a$.
:::

::: exercise exr:scf-program-for-lithium {level=3 kind=context}
Một sinh viên muốn sửa chương trình trong @sec:scf-program để nó làm được lithium, có hai electron spin ↑ và một electron spin ↓. Đừng viết chương trình. Hãy viết các bước cho bạn ấy, bằng những câu có đánh số.

- *(a)* Bây giờ có hai bảng mật độ, mỗi chiều spin một bảng. Các phần tử của mỗi bảng là gì?
- *(b)* Một electron có spin ↑ chịu phần nào của lực đẩy từ *tất cả* các electron khác, và phần nào chỉ từ những electron cùng spin với nó? Hãy viết $\mathsf F_\uparrow$ theo kiểu của @eq:scf-fock.
- *(c)* Cuối cùng, cái gì phải giống nhau thì chương trình mới dừng?
- *(d)* Với một bộ hàm lớn, hai mức 1s ra là −2,487 và −2,469. Mức nào thuộc về spin ↑, và vì sao?
:::
