---
title: Mỗi nguyên tử một electron
source: content/Q1-quantum-chemistry/11-two-pictures-of-h2/02-one-at-each-atom.md
source_hash: 3ec849b5
translator: agent:vi-2026-12
reviewed_by: ""
---

Heitler và London bắt đầu từ đầu kia. Ở xa nhau là hai nguyên tử hydrogen, và không ai nghi ngờ hình dạng của chúng. Điều gì xảy ra với hàm này khi hai nguyên tử lại gần?

## Một electron cho mỗi nguyên tử {#sec:pic-an-atom-each}

Đặt electron 1 ở A và electron 2 ở B. Hàm là A(1)B(2). Nhưng như thế là đặt tên cho các electron, và Chương 6 đã cấm điều đó. B(1)A(2) cũng tốt như vậy, và chỉ tổng hoặc hiệu của hai tích mới được phép. Spin là singlet, nên phần vị trí lấy dấu cộng.

::: definition def:pic-valence-bond (Bức tranh thứ hai: mỗi nguyên tử một electron) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Thuyết liên kết hoá trị** bắt đầu với những electron thuộc về các nguyên tử, rồi ghép chúng thành cặp. Với hai nguyên tử hydrogen:
$$ \Psi_\mathrm{VB} = \frac{\mathrm{A}(1)\mathrm{B}(2) + \mathrm{B}(1)\mathrm{A}(2)}{\sqrt{2 + 2S^2}}\times\tfrac{1}{\sqrt2}(\uparrow\downarrow - \downarrow\uparrow) . $$ {#eq:pic-vb-function}
:::

Bạn biết hàm này. Nó là nửa cộng hoá trị của @eq:pic-four-terms, và không có gì khác. Trên tờ giấy của bạn, hãy lấy hai miếng giấy khỏi AA và BB rồi đặt chúng lên AB và BA.

::: figure fig:pic-one-at-each-atom {fig=q1-11-one-at-each-atom width=0.95}
Hàm của bức tranh thứ hai trên cùng mặt phẳng ấy, ở 4 bohr. Còn lại hai ngọn đồi, mỗi ngọn cho một cách chia mỗi nguyên tử một electron. Hai góc có cả hai electron ở một nguyên tử thì gần như trống.
:::

@fig:pic-one-at-each-atom có hai ngọn đồi thay vì bốn. Bức tranh này có ý kiến riêng về hai electron: chúng tránh ở cùng một nguyên tử. Ở gần độ dài liên kết, đám mây của hai nguyên tử xen phủ nhau, nên chúng vẫn gặp nhau. Ở 1,4 bohr, cả hai ở cùng một nửa trong 39 phần trăm số lần nhìn.

## Diện tích nào làm nên độ sâu {#sec:pic-which-area}

Bây giờ đến năng lượng. Trong hàm có hai tích, và từ đó ra hai diện tích. Cho $\hat H$ gồm đủ mọi thứ: chuyển động, lực hút, lực đẩy giữa các electron và giữa các proton. Khi ấy
$$ Q = \iint \mathrm{A}(1)\mathrm{B}(2)\,\hat H\,\mathrm{A}(1)\mathrm{B}(2)\,\mathrm{d}\tau_1\mathrm{d}\tau_2, \qquad X = \iint \mathrm{A}(1)\mathrm{B}(2)\,\hat H\,\mathrm{B}(1)\mathrm{A}(2)\,\mathrm{d}\tau_1\mathrm{d}\tau_2 , $$ {#eq:pic-q-and-x}
và với đúng bốn dòng đại số như trong Chương 10,
$$ E_\pm = \frac{Q \pm X}{1 \pm S^2} . $$ {#eq:pic-heitler-london}
Dấu cộng dành cho singlet. Dấu trừ thì ta để dành cho sau. Chỗ của $S$ bây giờ là $S^2$, vì hai electron cùng đổi nguyên tử một lúc, và mỗi electron mang đến một thừa số $S$.

*Diện tích thứ nhất, $Q$,* là năng lượng của hai nguyên tử giữ nguyên electron và tên của chúng. @fig:pic-exchange vẽ đường cong của nó. Đường này có một thung lũng, nhưng là một thung lũng nghèo nàn: 0,53 eV ở 99 pm.

*Diện tích thứ hai, $X$,* thuộc về tích trong đó mỗi electron "vừa ở A vừa ở B". Có nó thì thung lũng sâu 3,16 eV, ở 86,9 pm. Vậy số hạng trao đổi làm nên năm phần sáu của liên kết.

::: figure fig:pic-exchange {fig=q1-11-exchange-makes-the-depth width=1}
Năng lượng của hai nguyên tử giữ nguyên. Nét đứt: electron 1 ở lại A và electron 2 ở lại B. Nét liền: hàm có cả hai tích. Hai điểm thấp nhất cách nhau 2,6 eV.
:::

Bên trong $X$ có gì? Hãy mở nó ra ở 1,6 bohr. Nó có ba phần, tính bằng hartree:

| Phần của $X$ | Nó là gì | Giá trị |
| --- | ------------------------------- | --: |
| $2S\,b$ | chuyển động và lực hút của cả hai proton, cho vùng chung $\phi_\mathrm{A}\phi_\mathrm{B}$ | −1,2181 |
| $K$ | lực đẩy giữa hai electron trong vùng ấy | +0,2716 |
| $S^2/R$ | lực đẩy giữa hai proton | +0,3038 |
| $X$ | tất cả cộng lại | −0,6427 |

Con số $b$ là diện tích trên $\phi_\mathrm{A}\phi_\mathrm{B}$ với năng lượng của một electron, −0,8735. Nó là $\beta$ của Chương 10 khi không có lực đẩy giữa hai proton. Vậy hãy nhìn các dấu. Lực đẩy giữa các electron, thứ mà Chương 6 gọi là năng lượng trao đổi, mang dấu *dương*. Nó chống lại liên kết. Độ sâu đến từ hàng thứ nhất. Đó là một electron có được hai nguyên tử, và bạn đã biết điều này từ ion.

::: example ex:pic-exchange-by-hand (Trao đổi mang lại bao nhiêu)
*Câu hỏi.* Ở 1,6 bohr, tích thứ hai làm năng lượng giảm bao nhiêu?

*Công thức.* Lấy @eq:pic-heitler-london trừ đi $Q$:
$$ E_+ - Q = \frac{X - QS^2}{1 + S^2} . $$

*Phép tính.* $Q = -1{,}0154$, $X = -0{,}6427$ và $S^2 = 0{,}4861$. Vậy $E_+ - Q = (-0{,}6427 + 0{,}4936)/1{,}4861 = -0{,}1003$ hartree, tức −2,73 eV. Năng lượng là $-1{,}0154 - 0{,}1003 = -1{,}1157$.

*Có hợp lí không?* Cũng như trong Chương 10, một phần lớn của $X$ chỉ là sự xen phủ: 0,4936 trong 0,6427. Cái đáng kể là phần còn lại.
:::

## "Trao đổi" nghĩa là gì {#sec:pic-what-exchange-means}

Từ này đã gây nhiều tai hại. Nghe nó, người ta tưởng hai electron chạy từ nguyên tử này sang nguyên tử kia, và sự chạy ấy giữ hai nguyên tử lại với nhau. @fig:pic-what-changes-places tách ba thứ ra khỏi nhau.

::: figure fig:pic-what-changes-places {fig=q1-11-what-changes-places width=1}
Ba thứ mang một tên. Trao đổi có thể là một bước trên giấy: viết 2 thay cho 1 và 1 thay cho 2. Diện tích trao đổi là một con số của vùng mà cả hai hàm cùng có. Còn cảnh các electron đi lại giữa hai nguyên tử thì không có trong công thức nào trong hai công thức ấy.
:::

1. *Một bước trên giấy.* Bạn viết 1 thay cho 2 và 2 thay cho 1, rồi nhìn dấu. Không có gì chuyển động cả.
2. *Một diện tích.* Trong $X$ có hai tích khác nhau đúng ở bước ấy. Nó là một con số cho một khoảng cách cố định, và trong nó không có thời gian.
3. *Một sự đi lại.* Thứ này không có trong hàm. Trạng thái này là trạng thái dừng (Chương 3). Các xác suất của nó bây giờ và sau này đều như nhau.

Điều *đúng* là: bạn không nói được electron nào ở A. Hàm có cả hai cách ở trong nó, và nó có năng lượng thấp hơn một hàm có tên.

## Hai độ sâu {#sec:pic-two-depths}

::: example ex:pic-two-depths (Hai đường cong so với một)
*Câu hỏi.* Bức tranh nào cho phân tử tốt hơn?

*Trước hết với nguyên tử giữ nguyên.* @fig:pic-curve-of-each có cả hai đường cong.

::: figure fig:pic-curve-of-each {fig=q1-11-curve-of-each-picture width=1}
Cả hai bức tranh với nguyên tử giữ nguyên, và đường cong chính xác. Năng lượng được tính từ hai nguyên tử tự do.
:::

| Hàm | Độ dài, pm | Độ sâu, eV |
| --- | --: | --: |
| cả hai trong một orbital, nguyên tử giữ nguyên | 84,8 | 2,70 |
| mỗi nguyên tử một electron, nguyên tử giữ nguyên | 86,9 | 3,16 |
| cả hai trong một orbital, kích thước tốt nhất | 73,3 | 3,49 |
| mỗi nguyên tử một electron, kích thước tốt nhất | 74,8 | 3,78 |
| chính xác | 74,1 | 4,75 |

*Rồi với kích thước tốt nhất.* Bạn còn nhớ từ Chương 10 rằng nguyên tử co lại trong phân tử. Hãy viết $\mathrm{e}^{-\zeta r}$ và để mỗi đường cong tự chọn $\zeta$ của nó ở từng khoảng cách. Ở điểm thấp nhất, bức tranh thứ nhất lấy 1,193 và bức tranh thứ hai lấy 1,166. Cả hai thung lũng đều sâu thêm, và cả hai độ dài đều nhảy về đúng chỗ (@fig:pic-let-both-shrink).

*Đáp án.* Bức tranh thứ hai gần sự thật hơn, từ 0,3 đến 0,5 eV. Cả hai đều thiếu chừng một electronvolt. Cả hai chỉ có thể sai về phía trên (Chương 7), và cả hai đều sai như thế.
:::

::: figure fig:pic-let-both-shrink {fig=q1-11-let-both-shrink width=1}
Vẫn hai bức tranh ấy, khi các nguyên tử được chọn kích thước của mình. Nét mảnh: nguyên tử giữ nguyên. Nét đậm: kích thước tốt nhất ở từng khoảng cách.
:::

Bức tranh thứ nhất đã thua hiệp đầu. Nó quá công bằng: nó cho hai electron ở một nguyên tử thường xuyên như ở hai nguyên tử. Bức tranh thứ hai thì quá nghiêm: nó không bao giờ tính đến một lần ghé thăm. Trong @sec:pic-how-ionic, chúng ta sẽ thấy ai gần sự thật hơn ở điểm này.

::: figure fig:pic-check-which {fig=q1-11-check-which-picture width=0.95}
Cho câu 1 của phần tự kiểm tra. Ba hàm trên mặt phẳng của hai electron, không ghi tên.
:::

::: check chk:one-at-each-atom
1. Trong @fig:pic-check-which, một mặt phẳng thuộc về bức tranh thứ nhất, một thuộc về bức tranh thứ hai, và một thuộc về một hàm mà quy tắc của Chương 6 cấm. Cái nào là cái nào?
2. Ở 2 bohr, $Q$ là −1,0191, $X$ là −0,4640 và $S$ là 0,5865. Hãy tính $E_+$, rồi tìm độ sâu ở khoảng cách này theo electronvolt.
3. Lực đẩy giữa các electron nằm ở hàng nào của bảng cho $X$, và nó có giúp liên kết không?
4. Một đoạn phim trên mạng cho thấy hai electron nhảy qua nhảy lại giữa hai proton, càng lúc càng nhanh khi hai nguyên tử lại gần nhau. Bạn sẽ viết gì ở dưới đoạn phim, trong một câu?
:::

Ở gần độ dài liên kết, hai bức tranh khác nhau vài phần mười electronvolt. Bây giờ hãy kéo.
