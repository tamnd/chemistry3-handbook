---
title: Nếu chúng không thấy nhau
source: content/Q1-quantum-chemistry/08-helium/01-if-they-did-not-see-each-other.md
source_hash: 64c3eaf5
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy tháo rời một nguyên tử helium trong đầu. Có một hạt nhân mang điện tích +2, và có hai electron (@fig:hli-three-views-helium). Ba hạt thì có ba khoảng cách. Hai khoảng cách đi từ hạt nhân đến một electron, và ta gọi chúng là $r_1$ và $r_2$. Khoảng cách thứ ba đi từ electron này đến electron kia, và ta gọi nó là $r_{12}$ (@fig:hli-three-distances).

::: figure fig:hli-three-views-helium {fig=q1-08-three-views-helium width=1}
Ba cách nhìn helium. Trái, điều bạn thấy: chỉ có một quả bóng bay lên. Giữa, một nguyên tử với hai electron của nó, vẽ lớn hơn thật rất nhiều. Phải, năng lượng dưới dạng một tổng có ba loại số hạng.
:::

::: figure fig:hli-three-distances {fig=q1-08-three-distances width=0.8}
Một hạt nhân, hai electron và ba khoảng cách. Các đường màu lục sẫm là lực hút, còn đường màu cam là lực đẩy. Với một cây bút chì, đường màu cam là toàn bộ cái khó.
:::

## Một dòng có năm số hạng {#sec:hli-five-terms}

Trước khi viết năng lượng, ta chọn những đơn vị không làm vướng tay. Chương 5 có chúng. Năng lượng tính bằng hartree, chiều dài tính bằng bohr:
$$ 1\ E_\mathrm{h} = \qty{27.2114}{eV}, \qquad 1\ a_0 = \qty{52.918}{pm}. $$
Trong các đơn vị này, electron của hydrogen có $-\tfrac12$. Hai điện tích, mỗi điện tích bằng một electron, ở cách nhau một bohr thì đẩy nhau với năng lượng đẩy một hartree.

Bây giờ hãy đọc toán tử năng lượng, từng số hạng một. Với một hạt nhân có $Z$ proton và hai electron, nó là
$$ \hat H = \underbrace{-\tfrac12\nabla_1^2 - \tfrac12\nabla_2^2}_{\text{chuyển động}} \; \underbrace{- \frac{Z}{r_1} - \frac{Z}{r_2}}_{\text{lực hút}} \; \underbrace{+ \frac{1}{r_{12}}}_{\text{lực đẩy}} . $$ {#eq:hli-energy}

Kí hiệu $\nabla_1^2$ viết gọn ba đạo hàm cấp hai theo ba chiều của electron 1. Đó là độ cong của Chương 2, bây giờ ở trong không gian. Vậy có hai năng lượng chuyển động, hai lực hút và một lực đẩy. (Hạt nhân nặng gấp khoảng 7300 lần một electron, và ta để nó đứng yên.)

Hàm sóng $\Psi$ thuộc về cả hai electron cùng một lúc. Nó cần sáu con số: ba cho vị trí của electron 1 và ba cho vị trí của electron 2. Nó không nói mỗi electron ở đâu. Nó nói khả năng tìm thấy một electron *ở đây* và electron kia *ở đó*, trong cùng một lần nhìn, lớn bao nhiêu.

## Không có lực đẩy {#sec:hli-without-the-push}

Hãy gạch bỏ số hạng cuối của @eq:hli-energy. Phần còn lại là một tổng có hai phần, và mỗi phần chỉ nói về một electron:
$$ \hat H = \hat h_1 + \hat h_2, \qquad \hat h = -\tfrac12\nabla^2 - \frac Zr . $$ {#eq:hli-parts}

Với một tổng như thế có một mẹo. Hãy thử một *tích* của hai hàm, mỗi electron một hàm, $\Psi = \psi(1)\,\psi(2)$. Toán tử $\hat h_1$ tác dụng lên thừa số thứ nhất và để yên thừa số thứ hai. Nếu $\hat h\psi = \varepsilon\psi$ thì
$$ (\hat h_1 + \hat h_2)\,\psi(1)\psi(2) = \varepsilon\,\psi(1)\psi(2) + \psi(1)\,\varepsilon\,\psi(2) = 2\varepsilon\,\psi(1)\psi(2). $$
Các năng lượng cộng lại, còn các xác suất nhân với nhau. Hai vật không biết gì về nhau thì hành xử như thế, giống như hai con xúc xắc.

Và ta đã biết đáp án cho một electron ở một hạt nhân có điện tích $Z$. Đó là một nguyên tử hydrogen bị nén lại: $\psi = \mathrm{e}^{-Zr}$ và $\varepsilon = -\tfrac12Z^2$. Vậy helium không có lực đẩy có năng lượng
$$ E = 2 \times \left(-\tfrac12 \times 2^2\right) = -4\ E_\mathrm{h} = -\qty{108.85}{eV}. $$

Tự nhiên nói gì? Lấy electron thứ nhất đi thì tốn 24,587 eV. Lấy electron thứ hai khỏi ion còn lại thì tốn 54,418 eV [@kramida2024]. Vậy hai electron cộng lại được giữ với
$$ \qty{24.587}{eV} + \qty{54.418}{eV} = \qty{79.005}{eV}, $$
và năng lượng đo được của nguyên tử là −79,005 eV, hay −2,9034 hartree. Số không của thang này là một hạt nhân trần, với cả hai electron ở rất xa.

Hãy nhìn lại dự đoán của bạn. Kết quả quá *thấp*, sai 29,84 eV. Đó là 38 %, hơn một phần ba (@fig:hli-ladder-of-answers-1).

::: figure fig:hli-ladder-of-answers-1 {fig=q1-08-ladder-of-answers-1 width=0.85}
Đáp án thứ nhất và đáp án đo được. Nếu không có lực đẩy, helium sẽ được giữ chặt hơn thật 30 eV. Hai đường nét đứt là hai cái giá lấy từ bảng [@kramida2024].
:::

Chiều của sai số không có gì lạ. Lực đẩy tốn năng lượng, và ta đã bỏ hoá đơn ấy ra ngoài. Nhưng chẳng phải có một định luật nói rằng năng lượng tính ra không bao giờ quá thấp sao? Có, ở Chương 7. Định luật ấy nói về một phỏng đoán cho $\Psi$ và toán tử $\hat H$ *đầy đủ*. Ở đây ta làm ngược lại. Ta đã giải một toán tử sai mà không mắc lỗi nào, và về việc đó thì định luật không nói gì.

## Lực đẩy làm gì với các khoản khác {#sec:hli-three-costs}

Bạn có thể nghĩ rằng lực đẩy tốn đúng 30 eV ấy. Không phải. @fig:hli-two-pulls-one-push có ba phần của năng lượng, một lần không có lực đẩy và một lần cho nguyên tử thật. Chúng tôi tính nguyên tử thật bằng một hàm có 50 số hạng, thuộc loại sẽ gặp ở @sec:hli-distance.

::: figure fig:hli-two-pulls-one-push {fig=q1-08-two-pulls-one-push width=0.95}
Chuyển động, lực hút, lực đẩy và tổng của chúng, tính bằng hartree. Trái, khi không có lực đẩy; phải, helium như nó vốn có. Chính lực đẩy là cột ngắn nhất. Tính ra.
:::

| Tính bằng hartree | Chuyển động | Lực hút | Lực đẩy | Tổng |
| --- | ---: | ---: | ---: | ---: |
| Không có lực đẩy | 4,000 | −8,000 | 0 | −4,000 |
| Helium thật | 2,904 | −6,753 | 0,946 | −2,904 |

Lực đẩy là 0,946 hartree, hay 25,7 eV. Số ấy nhỏ hơn 1,096 hartree mà năng lượng đã tăng. Khi lực đẩy vào cuộc, các electron đã dời *ra ngoài*. Lực hút yếu đi 1,25, và chuyển động bớt tốn 1,10. Vậy lực đẩy đã thay đổi đám mây, và đám mây đã thay đổi hai khoản kia. Ta sẽ theo việc này qua hai bước: trước hết là lực đẩy với đám mây giữ nguyên, rồi đến sự thay đổi của đám mây.

## Vì sao nó không tách ra {#sec:hli-does-not-part}

Bây giờ hãy đặt số hạng cuối trở lại rồi thử lại cái mẹo ấy. Số hạng $1/r_{12}$ chứa cả hai vị trí. Với electron 1, lực đẩy ở một chỗ nào đó tuỳ thuộc vào chỗ của electron 2 *ngay lúc ấy*. Không thừa số $\psi(1)$ nào biết được điều đó, vì ở trong nó chỉ có vị trí của electron 1 (@fig:hli-why-it-does-not-part).

::: figure fig:hli-why-it-does-not-part {fig=q1-08-why-it-does-not-part width=0.95}
Trái, một tổng có hai số hạng, mỗi số hạng chứa một vị trí: cắt nó ra, bạn có hai bài toán cho một electron. Phải, số hạng thứ ba nắm lấy cả hai vị trí. Không có nhát cắt nào để nó nguyên vẹn.
:::

Hãy nói bằng xác suất. Nếu $\Psi$ là một tích, thì nhìn electron 1 chẳng cho bạn biết gì về electron 2. Nhưng hai điện tích cùng dấu thì có cho biết chút gì về nhau. Ở chỗ có electron này, electron kia ít có mặt hơn một chút.

::: remark
**Chọn các vị trí theo cách khác có giúp được không?** Đôi khi có. Hydrogen cũng có hai vật, một proton và một electron. Ở đó bạn lấy khối tâm và một khoảng cách giữa chúng, và hai vật trở thành một. Ba vật của helium có ba khoảng cách, và cách chọn nào gỡ được một khoảng cách thì lại buộc chặt các khoảng cách kia. Người ta chưa biết cách chọn nào gỡ được cả ba.
:::

"Không có công thức" không có nghĩa là "không có lời giải". Phương trình có một năng lượng thấp nhất chính xác, và bạn có thể tính nó sắc nét đến mức nào tuỳ ý. Hàm 50 số hạng của chúng tôi cho −2,903724 hartree, và nhiều số hạng hơn chỉ thay đổi các chữ số ở phía sau. Cái còn thiếu là một con đường ngắn, một dòng mà bạn viết được lên trang giấy. Vì thế phần còn lại của chương không đi tìm dòng ấy. Nó hỏi một câu hay hơn: với một ý tưởng, với hai, và với ba, bạn đến gần được bao nhiêu?

::: check chk:hli-parting
1. Trong ba bài toán ở @fig:hli-check-parting, những bài nào tự tách thành hai bài dễ, không cần làm gì thêm? Bài nào chỉ tách sau khi khéo chọn hai vị trí?
2. Hãy bỏ lực đẩy đi cho Li⁺, ion có một hạt nhân với ba proton và hai electron. Năng lượng của nó là bao nhiêu hartree?
3. Một người bạn nói: "Helium không có lực đẩy có −108,85 eV, thấp hơn giá trị thật, vậy nguyên lí của Chương 7 sai." Bạn ấy đã bỏ sót điều gì?
4. Trong @fig:hli-two-pulls-one-push, chuyển động *bớt tốn* khi lực đẩy vào cuộc. Điều này nói gì về kích thước của đám mây?
:::

::: figure fig:hli-check-parting {fig=q1-08-check-parting width=0.97}
Cho câu 1 của phần tự kiểm tra. A: hai quả bóng, mỗi quả ở trên một lò xo riêng. B: vẫn hai quả bóng ấy, có thêm lò xo thứ ba ở giữa. C: một quả bóng được giữ bởi một lò xo ở bên trái và một lò xo khác ở phía sau.
:::
