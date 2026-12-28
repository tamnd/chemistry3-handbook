---
title: Từng phân tử nước một
source: content/Q2-computational-chemistry/08-water-around-it/04-water-by-the-piece.md
source_hash: "bd7b63e3"
translator: agent:vi-2026-12
reviewed_by: ""
---

Môi trường trơn không có liên kết hydrogen. Vậy hãy đặt lại vài liên kết: lấy một, ba hoặc sáu phân tử nước thật rồi tính chúng cùng với ion. Trong mục này, bạn thấy cách ấy sửa được gì, nó tốn bao nhiêu, và vì sao thêm phân tử chưa chắc đã cho câu trả lời tốt hơn.

## Điều môi trường trơn không cho thấy được {#sec:sur-hydrogen-bond-lost}

@sec:sur-half kết thúc bằng một câu đố. Với quả cầu Born, cồn và nước gần như là một chất lỏng. Trong cốc thì không phải: muối ăn tan trong nước, và hầu như không tan trong cồn.

::: figure fig:sur-hydrogen-bond-lost {fig=q2-08-hydrogen-bond-lost width=1}
Cùng một ion chloride, hai lần. Trái: các phân tử nước thật, mỗi phân tử chĩa một nguyên tử hydrogen về phía ion, và mỗi phân tử còn giữ lấy các hàng xóm của nó. Phải: môi trường trơn, với cùng một hằng số điện môi ở mọi phía.
:::

Hãy nhìn phía trái của @fig:sur-hydrogen-bond-lost. Một liên kết hydrogen có hướng và có đối tác. Nguyên tử hydrogen của nước đến gần ion hơn nhiều so với phần giữa của phân tử, và một chút đám mây của ion chuyển sang nước. Khi đó số đối tác là quan trọng. Một phân tử nước có hai nguyên tử hydrogen để cho, trong một thể tích nhỏ. Một phân tử ethanol có một, và nó mang theo hai nguyên tử carbon chiếm chỗ mà không cho gì.

Không điều nào trong số này có trong $\varepsilon_\mathrm{r}$. Một mô hình được khớp như SMD giấu một phần chuyện ấy trong các bán kính và trong phần lớp đầu, và với nhiều phân tử trung hoà thì thế là đủ. Nó sai trước tiên ở những nơi một chỗ nhỏ giữ nhiều điện tích: ở các ion, ở một ngọn đèo nơi điện tích di chuyển, và ở một nhóm giữ riêng một phân tử nước nhất định.

::: definition def:sur-explicit (Dung môi tường minh) {concept=explicit-solvent lean="none: một định nghĩa, không có gì để chứng minh"}
Trong một phép tính với **dung môi tường minh**, một số hoặc tất cả các phân tử dung môi có nguyên tử riêng, có vị trí và năng lượng, giống như phân tử mà bạn hỏi đến.
:::

Bạn có thể dùng cả hai cùng lúc: vài phân tử đặt từng cái một, và môi trường trơn bao quanh cả cụm. Người ta gọi đó là phép tính *cluster-continuum* (cụm trong môi trường liên tục).

## Một, ba, sáu {#sec:sur-clusters}

Lấy một ion chloride trong khoảng không rồi thêm các phân tử nước, hết cái này đến cái khác. P1 tìm được 59 kJ/mol cho phân tử đầu tiên, tính trên giấy từ một điện tích và một lưỡng cực (@ex:sti-ion-in-water). Bạn chờ đợi gì ở phân tử thứ sáu? Nó gặp đúng điện tích ấy, nhưng ở đó đã có năm phân tử khác. Tất cả đều đã quay một nguyên tử hydrogen về phía ion. Vì thế các lưỡng cực của chúng chỉ cùng một chiều, và các hàng xóm chỉ cùng chiều thì đẩy nhau. Kẻ mới đến phải đứng trong đám đông này hoặc ra phía ngoài. Vậy mỗi phân tử mới phải đem lại ít hơn phân tử đầu. (Lần chạy của chúng tôi cho một đến sáu phân tử là một trong những lần chạy ở @rem:sur-to-come.)

Bây giờ hãy đi từ cụm đến chất lỏng. Bạn lại cần một chu trình, và mỗi bước có một cái bẫy.

::: example ex:sur-cycle (Từ một cụm đến một ion trong nước)
*Bạn có một ion chloride với $n$ phân tử nước trong pha khí. Làm sao từ đó có được* $\Delta G_\mathrm{hyd}$ *của chính ion ấy?*

1. *Dựng cụm trong pha khí.* $\ce{Cl-} + n\,\ce{H2O} \to \ce{Cl(H2O)}_n^-$. Năng lượng giảm. Nhưng $n$ phân tử tự do mất tự do, nên phần nhiệt của năng lượng Gibbs tăng. Mỗi phân tử trong $n$ phân tử ấy còn phải được nén từ 1 bar đến 1 mol/L, và điều này đáng giá 7,96 kJ/mol cho mỗi phân tử, có lợi cho cụm.
2. *Đặt cụm vào môi trường trơn.* Bây giờ nó là một ion lớn hơn, nên nó được lợi ít hơn ion trần.
3. *Lấy $n$ phân tử ra khỏi nước lỏng.* Bạn không nhặt được chúng trong pha khí. Trong nước, chúng được các hàng xóm giữ, nên mỗi phân tử tốn đúng năng lượng hydrat hoá của chính nó, đổi dấu. Một phần được trả lại. Một lít nước có 55,3 mol phân tử nước chứ không phải một mol, và lấy từ một cái kệ đầy thì dễ. Điều này đáng giá $RT\ln 55{,}3 = \qty{9.95}{kJ/mol}$ cho mỗi phân tử, có lợi cho cụm.

Tổng của ba bước là $\Delta G_\mathrm{hyd}$ của ion. Nếu bạn quên con số 55,3, kết quả cao quá 10 kJ/mol cho mỗi phân tử. Với sáu phân tử, đó là 60 kJ/mol.
:::

Bây giờ hãy làm như vậy với $n = 0, 1, 2$ và tiếp tục, rồi vẽ tổng theo $n$. Nếu phương pháp hoàn hảo thì đường này sẽ nằm ngang. Số phân tử mà *bạn* lấy ra khỏi nước không thể thay đổi phần lợi của ion. Vậy độ lên xuống của đường này là một thước đo sai số, và nó miễn phí: bạn không cần cái bình nào để thấy nó.

## Vì sao nhiều hơn chưa chắc đã tốt hơn {#sec:sur-more}

Sáu phân tử biết nhiều hơn ba. Vậy chẳng phải cứ thêm một phân tử thì câu trả lời phải tốt lên sao? Có ba điều chống lại chuyện đó.

*Hình dạng.* Một phân tử có một chỗ tốt bên ion. Sáu phân tử có nhiều cách đứng, và vài cách trong đó gần tốt bằng cách tốt nhất.

Bạn đã biết vấn đề này từ Chương 7: khi có nhiều hình dạng nằm sát nhau, hình dạng thấp nhất không nói thay cho tất cả. Trong nước thật, sáu phân tử ấy còn đổi chỗ suốt, và không một cụm đứng yên nào cho thấy điều đó.

*Phần nhiệt.* Mỗi phân tử bạn cố định thêm vào những chuyển động mềm, trong đó nó lắc lư và trượt đi. Với chuyển động mềm, công thức quen dùng cho lò xo cứng thì kém (Chương 5). Sai số 2 kJ/mol cho mỗi phân tử làm thành 12 cho sáu.

*Bề mặt.* Trong một cụm ở pha khí, các phân tử nước ở phía ngoài giữ lấy nhau, vì chẳng có gì khác để giữ. Trong chất lỏng, chúng sẽ quay ra ngoài, về phía nước khác. Như vậy cụm có hình dạng không đúng với chỗ mà cuối cùng bạn đặt nó vào.

::: pitfall pit:sur-one-more (Thêm một phân tử nữa, cho đến khi khớp)
Bạn thêm từng phân tử nước một, và với bốn phân tử, giá trị tính ra khớp với giá trị đo. Bạn dừng lại và viết "cần bốn phân tử nước". Nhưng một đường như thế đi lên đi xuống, và nó có thể cắt giá trị đo một cách tình cờ. Hãy nói *trước khi* bắt đầu rằng bạn sẽ lấy bao nhiêu phân tử, và vì sao. Một lí do tốt là một chỗ trong phân tử. "Ba, vì ion có ba nguyên tử giữ được một liên kết hydrogen" là một lí do như vậy.
:::

Rốt cuộc khi nào bạn cần từng phân tử một? Vài quy tắc ước chừng:

- *Môi trường trơn trước,* cho các phân tử trung hoà và cho hiệu số giữa những phân tử cùng loại.
- *Vài phân tử,* khi một phân tử nước có việc để làm: nó giữ một điện tích nằm gọn trong chỗ nhỏ, nó chuyền một proton đi, hoặc nó ngồi ở một chỗ nhất định mà thí nghiệm đã cho thấy.
- *Hộp đầy,* khi bạn hỏi về chính nước, về nhiều hình dạng, hay về bất cứ thứ gì cần một trung bình theo thời gian.

## Giá của một cái hộp {#sec:sur-price}

Sao không lần nào cũng dùng hộp đầy? Hãy nhìn một cái hộp đã được trả tiền. Năm 2019, hai nhà hoá học tính phản ứng ở trang đầu của chúng ta với 740 phân tử nước trong một cái hộp [@tiradorives2019]. Nước được làm bằng những quả cầu và lò xo mang điện tích cố định (Chương 9). Chỉ ion chloride và chloromethane được tính bằng phương pháp lượng tử, tổng cộng sáu nguyên tử.

::: figure fig:sur-price-of-a-box {fig=q2-08-price-of-a-box width=1}
Số nguyên tử và số lần tính, cho một hình dạng trong môi trường trơn, và cho hộp đầy của phép tính năm 2019. Thang chia theo từng bước một trăm lần.
:::

::: example ex:sur-price (Một tỉ phép tính nhỏ)
*Cái hộp cần* $1{,}05\times10^9$ *lần tính lượng tử cho sáu nguyên tử, và 84 000 giờ trên một lõi xử lí. Mỗi lần tính mất bao lâu, và một lõi phải làm việc bao lâu?*

*Mỗi lần.* $84\,000 \times 3600 / 1{,}05\times10^9 = \qty{0.29}{s}$.

*Một lõi.* $84\,000 / 8766 = 9{,}6$ năm. Một nghìn lõi làm xong trong ba ngày rưỡi.

*Còn với nước thật trong phần lượng tử?* Các tác giả ước tính rằng lớp đầu tiên ở ngọn đèo, khoảng 20 phân tử nước, sẽ làm nó lâu gấp 3000 lần.
:::

Như vậy một phần ba giây bị nhân lên một tỉ lần, vì các phân tử trong chất lỏng chuyển động và bạn phải lấy trung bình trên các vị trí của chúng. Môi trường trơn *chính là* một trung bình như thế, do thiên nhiên làm ra, và được đo một lần thành một con số. Đó là cái bạn tiết kiệm được, và cũng là cái bạn bỏ mất.

::: figure fig:sur-check-smooth-or-pieces {fig=q2-08-check-smooth-or-pieces width=1}
Năm việc. Với mỗi việc, hãy chọn môi trường trơn, vài phân tử đặt từng cái một, hoặc một cái hộp đầy.
:::

::: check chk:water-by-the-piece
1. Hãy chọn cho năm việc ở @fig:sur-check-smooth-or-pieces, mỗi việc một lí do.
2. Ở bước 2 của @ex:sur-cycle, cụm được môi trường trơn cho ít hơn ion trần. Quả cầu Born giải thích điều này thế nào?
3. Có người vẽ tổng của @ex:sur-cycle theo $n$, và đường ấy không nằm ngang. Trong hai bên, bên nào sai, ion hay phép tính? Làm sao bạn biết?
4. Một người bạn lấy sáu phân tử nước từ một chất khí 1 mol/L và quên bước 3. Hơi trên mặt nước ở 25 °C có 0,00128 mol/L. Kết quả của cậu ấy thấp quá bao nhiêu, cho mỗi phân tử?
:::
