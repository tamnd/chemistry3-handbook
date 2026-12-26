---
title: Thuốc nhuộm là một cái hộp
source: content/Q1-quantum-chemistry/02-waves-in-boxes/03-a-dye-as-a-box.md
source_hash: 56c547e5
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ đến bốn cái cốc. Ta cần hai điều: hộp dài bao nhiêu, và trong đó có bao nhiêu electron. Cả hai đều nằm trong công thức của phân tử.

## Mạch và các electron của nó {#sec:box-chain}

Mỗi phân tử trong bốn phân tử là một ion mang một điện tích dương. Bạn có thể vẽ điện tích ở nguyên tử nitơ bên trái, cũng có thể vẽ nó ở nguyên tử bên phải. Chỗ nào hình này có liên kết đôi thì hình kia có liên kết đơn. Hai hình tốt như nhau, vậy không hình nào là sự thật. Mỗi liên kết của mạch nằm ở quãng giữa liên kết đơn và liên kết đôi, như các liên kết của benzene (benzen), và Kuhn cho chúng cùng một độ dài, 139 pm [@kuhn1949].

Vì thế mà cái hộp có sàn phẳng. Không liên kết nào của mạch tốt hơn liên kết bên cạnh, nên electron không có lí do gì để thích chỗ này hơn chỗ kia. Hãy nhớ điều này khi bạn gặp một mạch có hai loại liên kết (@exr:box-gap-that-stays).

::: figure fig:box-chain-of-a-cyanine {fig=q1-02-chain-of-a-cyanine width=1}
Mạch của bốn thuốc nhuộm, từ nguyên tử nitơ này đến nguyên tử nitơ kia. Mỗi nguyên tử carbon của mạch góp một electron vào đám mây chung, và hai nguyên tử nitơ góp ba electron. Hình bỏ đi các nguyên tử lưu huỳnh (sulfur) và các vòng ở hai đầu. Ở mỗi bên, hộp vươn ra quá nguyên tử nitơ một liên kết.
:::

Hãy đếm ở thuốc nhuộm thứ nhất (@fig:box-chain-of-a-cyanine). Giữa hai nguyên tử nitơ có ba nguyên tử carbon, mỗi nguyên tử có một electron cho đám mây. Hai nguyên tử nitơ góp cả thảy ba electron, vì có một electron bị thiếu. Vậy $N = 6$. Từ nitơ đến nitơ có bốn liên kết. Kuhn cho hộp dài thêm một liên kết ở mỗi bên, vì lực hút lên electron không dừng ngay ở hạt nhân cuối cùng. Vậy hộp cũng có sáu liên kết. Mỗi thuốc nhuộm dài hơn thêm hai nguyên tử carbon, tức là thêm hai electron và hai liên kết. Ở cả bốn thuốc nhuộm, *số electron bằng số liên kết*:
$$ L = N \times 139\ \mathrm{pm}, \qquad N = 6, 8, 10, 12. $$ {#eq:box-dye-length}

## Bước nhảy nhỏ nhất {#sec:box-jump}

Mỗi mức chứa được hai electron (@sec:orb-two-in-one trong P1). $N$ electron lấp đầy các mức từ 1 đến $N/2$. Bước nhảy nhỏ nhất đi từ đó lên mức kế tiếp (@fig:box-two-in-each-level).

::: figure fig:box-two-in-each-level {fig=q1-02-two-in-each-level width=0.9}
Các electron của thuốc nhuộm đầu tiên và thuốc nhuộm cuối cùng trên các mức của hộp chúng, vẽ trên cùng một thang năng lượng. Mũi tên là bước nhảy nhỏ nhất. Trong hộp dài hơn có nhiều mức đầy hơn, thế mà bước nhảy còn chưa bằng một nửa.
:::

Nhờ các bình phương, phép tính này gọn. Theo @eq:box-levels, bước nhảy là
$$ \Delta E = \frac{h^2}{8m_\mathrm{e}L^2}\left[\left(\frac N2 + 1\right)^2 - \left(\frac N2\right)^2\right] = \frac{h^2}{8m_\mathrm{e}L^2}\,(N + 1). $$ {#eq:box-gap}

Ở đây có hai điều giằng co nhau. Nhiều electron hơn thì chúng leo lên các mức cao hơn, nơi các bước nhảy dài hơn. Hộp dài hơn thì mọi bước nhảy đều ngắn lại. Chiều dài thắng, vì nó được bình phương. Vậy mạch dài hơn chỉ cần một photon nhỏ hơn, và đó là ánh sáng đỏ hơn.

Lấy $L$ từ @eq:box-dye-length và bước sóng của photon $\lambda = hc/\Delta E$, mọi hằng số gộp lại thành một chiều dài:
$$ \lambda = \frac{8m_\mathrm{e}c\,(139\ \mathrm{pm})^2}{h}\;\frac{N^2}{N + 1} = \qty{63.7}{nm} \times \frac{N^2}{N+1}. $$ {#eq:box-kuhn}

::: example ex:box-four-dyes (Bốn thuốc nhuộm, không có số nào để chỉnh)
Với thuốc nhuộm thứ nhất, $N = 6$, nên
$$ \lambda = \qty{63.7}{nm} \times \frac{6^2}{6 + 1} = \qty{328}{nm}. $$
Bằng cách ấy, các thuốc nhuộm khác có 453, 579 và 706 nm. Hãy đặt chúng bên cạnh các số đo được [@lakehead2013, Table 7.1].

| Số carbon giữa hai nitơ | $N$ | $L$, nm | Tính ra, nm | Đo được, nm | Còn thiếu, nm |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 6 | 0,834 | 328 | 423 | 95 |
| 5 | 8 | 1,112 | 453 | 557 | 104 |
| 7 | 10 | 1,390 | 579 | 650 | 71 |
| 9 | 12 | 1,668 | 706 | 758 | 52 |

Không có gì được chỉnh cho khớp. Chiều dài lấy từ một bảng độ dài liên kết, còn $N$ thì do đếm.
:::

::: figure fig:box-gap-against-length {fig=q1-02-gap-against-length width=0.9}
Năng lượng của photon theo chiều dài của mạch. Các chấm: đo được. Đường cong: @eq:box-gap, tính ra. Cả hai giảm theo cùng một kiểu, và đường tính ra nằm quá cao.
:::

Bạn nghĩ gì về một bảng như thế? Nhìn lần đầu thì thất vọng. Số nào cũng sai, và nếu tin cái hộp thì thuốc nhuộm thứ nhất phải không màu. Nhìn lần thứ hai thì khá hơn. Thứ tự đúng. Mỗi lần thêm hai nguyên tử carbon, mô hình tăng 126 nm, còn các cốc thật trung bình tăng 112 nm. Một lí thuyết chỉ biết khối lượng của electron và độ dài của một liên kết, không biết gì về thuốc nhuộm, vậy mà tính được màu của thuốc nhuộm, sai chừng một phần năm.

## Màu còn lại {#sec:box-colour-left}

Thuốc nhuộm không sáng lên bằng thứ ánh sáng mà nó lấy đi. Bạn thấy phần còn lại (@fig:box-colour-taken-colour-seen). Thuốc nhuộm thứ nhất lấy ánh sáng tím 423 nm ra khỏi ánh sáng trắng, và phần còn lại trông vàng. Thuốc nhuộm thứ hai lấy màu lục, còn lại đỏ và xanh lam: tím đỏ. Thuốc nhuộm thứ ba lấy màu đỏ và trông xanh lam lục. Thuốc nhuộm thứ tư lấy ánh sáng ở nơi mắt bạn gần như không thấy gì, nên nó trông nhạt.

::: figure fig:box-colour-taken-colour-seen {fig=q1-02-colour-taken-colour-seen width=0.95}
Bốn thuốc nhuộm lấy đi ánh sáng nào, và để lại màu nào cho mắt bạn. Các dải đều vẽ với cùng một bề rộng tự đặt ra. Chỉ tâm của chúng là đo được.
:::

Vậy câu "mạch dài hơn thì trông đỏ hơn" là sai, còn câu "mạch dài hơn thì *lấy đi* ánh sáng đỏ hơn" là đúng. Màu trong cốc đi theo chiều ngược lại: vàng, tím đỏ, xanh lam lục. @fig:box-three-views-dye kể trọn câu chuyện của một cái cốc trên một hàng.

::: figure fig:box-three-views-dye {fig=q1-02-three-views-dye width=1}
Thuốc nhuộm thứ hai qua ba góc nhìn. Bên trái là màu trong cốc. Ở giữa là mạch với đám mây của nó. Bên phải là tám electron trên các mức của cái hộp 1,11 nm. Cái hộp cho bước nhảy 2,74 eV. Ánh sáng lục mà thuốc nhuộm thật lấy đi có 2,23 eV.
:::

## Cái hộp hỏng ở đâu {#sec:box-fails}

Cả bốn sai số mang cùng một dấu. Bước nhảy tính ra quá lớn, vậy hoặc cái hộp quá ngắn, hoặc có gì khác giúp electron. Có ba kẻ tình nghi.

*Các bức tường.* Không phân tử nào có tường cứng. Mục sau cho thấy sóng ngấm vào một bức tường mềm. Khi đó cái hộp xử sự như thể nó dài hơn.

*Hai đầu.* Các vòng benzene ở hai đầu cũng là những đám mây mềm. Kuhn biết điều này. Với bốn thuốc nhuộm này, ông kéo hộp dài thêm một đoạn không đổi [@kuhn1949, footnote f]. Đoạn ấy dài bao nhiêu? Đó là việc của bài thực hành với số liệu (@lab:box-the-dyes-of-kuhn).

*Các electron khác.* Sáu hay mười hai electron ở chung một hộp, và chúng đẩy nhau. Mô hình làm như thể mỗi electron ở một mình. Đó là điều nó nói dối tệ nhất, và kéo dài hộp không chữa được. Nếu chỉ có hai đầu sai, một đoạn thêm duy nhất phải chữa được cả bốn thuốc nhuộm. @fig:box-where-the-box-fails cho thấy không phải thế.

::: figure fig:box-where-the-box-fails {fig=q1-02-where-the-box-fails width=0.9}
Bước sóng tính ra trừ bước sóng đo được, với bốn thuốc nhuộm. Dấu đặc: cái hộp của Kuhn. Dấu rỗng: cái hộp dài hơn 95 pm, khớp với cả bốn. Các sai số nhỏ đi, nhưng vẫn còn lại một độ dốc.
:::

Một mô hình sai có quy củ đáng giá hơn một mô hình đúng nhờ may. Độ dốc trong hình là một lời nhắn về các electron. Electron đẩy nhau mạnh đến đâu là đề tài của Chương 8 và Chương 13.

::: check chk:box-dye
1. Giả sử có một thuốc nhuộm của họ này với mười một nguyên tử carbon giữa hai nguyên tử nitơ. @eq:box-kuhn cho bao nhiêu? Rồi hãy nhìn bốn sai số, và đoán xem thuốc nhuộm thật hấp thụ ánh sáng ở đâu (@fig:box-check-fifth-dye).
2. Hãy lấy đi một electron của thuốc nhuộm thứ nhất. Bây giờ những bước nhảy nào tốn ít năng lượng hơn trước?
3. Khi mạch thêm hai nguyên tử carbon, vì sao hộp thêm hai electron chứ không phải một?
4. Một người bạn kéo hộp dài gấp 1,1 lần để chữa thuốc nhuộm thứ nhất. Bước sóng thay đổi bao nhiêu lần?
:::

::: figure fig:box-check-fifth-dye {fig=q1-02-check-fifth-dye width=0.85}
Dùng cho câu hỏi thứ nhất. Bốn thuốc nhuộm, tính ra và đo được, và một chỗ trống cho thuốc nhuộm thứ năm.
:::
