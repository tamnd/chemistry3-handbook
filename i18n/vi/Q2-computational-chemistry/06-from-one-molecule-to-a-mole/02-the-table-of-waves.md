---
title: Bảng các sóng
source: content/Q2-computational-chemistry/06-from-one-molecule-to-a-mole/02-the-table-of-waves.md
source_hash: "3f8da74c"
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi bậc trừ một bậc đều cần các sóng. Vậy bảng này là trái tim của kết quả in ra, và nó đáng được nhìn kĩ. Nó từ đâu ra, và vì sao không dòng nào của nó phải khớp với dải đo được?

## Từ một độ cong đến một sóng {#sec:ens-curvature}

Hãy đẩy một nguyên tử của một phân tử đang ở cực tiểu. Một lực đẩy nó trở lại. Với một cú đẩy nhỏ, lực lớn lên theo cú đẩy, và hằng số giữa hai bên là một đạo hàm bậc hai của $E$, một *độ cong*. Chương trình tính một độ cong cho mỗi cặp trong $3N$ hướng của các nguyên tử, bằng những bước nhỏ hoặc bằng một công thức. Bảng vuông của chúng là ma trận Hesse $\mathsf B$ của Chương 4.

::: figure fig:ens-from-bend-to-wave {fig=q2-06-from-bend-to-wave width=1}
Ba ô đi từ một đường cong đến một sóng, cho đường cong đo được của $\ce{N2}$. Độ cong ở đáy là 2295 N/m, khối lượng rút gọn là 7,00 u, và căn bậc hai của độ cong chia cho khối lượng cho 2359 cm⁻¹ [@huberherzberg2026].
:::

Với hai nguyên tử, phần còn lại chỉ là một dòng:
$$ \tilde\nu = \frac{1}{2\pi c}\sqrt{\frac{k}{\mu}}, $$ {#eq:ens-wave}
trong đó $k$ là độ cong và $\mu$ là khối lượng rút gọn. Với nhiều nguyên tử hơn, mỗi độ cong được chia cho căn của hai khối lượng, và chương trình tìm những hướng đặc biệt của bảng mà theo đó mọi nguyên tử đung đưa cùng một nhịp. Tập P5 đã làm việc này bằng tay cho nước (@law:nmd-secular, @sec:nmd-computer).

Trong căn bậc hai có hai bài học. Thứ nhất, một độ cong lớn quá 4 % chỉ làm sóng lớn quá 2 %. Thứ hai, *khối lượng chỉ xuất hiện ở đây*. Thung lũng không biết đến chúng. Nếu muốn có các sóng của nước nặng, bạn không cần tính lại các electron, chỉ cần bảng cũ và một khối lượng khác. Một bài tập dùng điều này.

::: figure fig:ens-six-not-waves {fig=q2-06-six-that-are-not-waves width=1}
Sáu chuyển động của một phân tử nước không phải là dao động: ba chuyển động bay và ba chuyển động quay của cả phân tử. Không lò xo nào kéo nó về, nên độ cong của chúng bằng không. Chương trình phải lấy chúng ra khỏi bảng.
:::

Trong một kết quả in ra thật, sáu con số ấy không bao giờ đúng bằng không. Chúng có thể là 0,0 hay 7, thậm chí là 15 cm⁻¹. Đó là cái nhiễu của phép tính, được in ra miễn phí. *Hãy nhìn nó.* Nếu sáu con số ấy nhỏ thì nhiễu trong sóng thật thấp nhất của bạn cũng nhỏ. Nếu một trong số chúng cỡ bằng sóng thấp nhất của bạn thì bạn không biết sóng ấy.

::: figure fig:ens-check-count-the-modes {fig=q2-06-check-count-the-modes width=1}
Các phân tử và số sóng của chúng, dành cho câu hỏi thứ nhất.
:::

## Điệu nhảy của nước {#sec:ens-modes-of-water}

Nước có $3\times3 - 6 = 3$ sóng. Phổ cho hai con số với mỗi sóng: dải, và sóng ứng với độ cong ở đáy thung lũng [@cccbdb2022; @cccbdbfundamentals2022].

| Sóng | Các nguyên tử làm gì | Dải, cm⁻¹ | Độ cong, cm⁻¹ |
| --- | --- | ---: | ---: |
| uốn | góc mở ra và khép lại | 1595 | 1649 |
| kéo giãn cùng nhịp | hai liên kết cùng dài ra và cùng ngắn lại | 3657 | 3832 |
| kéo giãn ngược nhịp | một liên kết dài ra trong khi liên kết kia ngắn lại | 3756 | 3943 |

Kết quả in ra có một khối số cho mỗi sóng: số sóng, và với mỗi nguyên tử là quãng nó đi theo $x$, $y$ và $z$. *Hãy nhìn những mũi tên ấy, hoặc để một chương trình xem phân tử làm chúng chuyển động.* Các tên trong bảng không có trong kết quả in ra. Bạn tìm ra tên khi thấy nguyên tử nào chuyển động. @fig:nmd-dances có ba điệu nhảy của nước.

Với một phân tử nhỏ, bạn gọi được tên từng sóng. Với một phân tử lớn, bạn chỉ nhìn hai loại: các sóng ở đầu mềm, và sóng mà bạn cần.

## Hai khoảng chênh chứ không phải một {#sec:ens-two-gaps}

Giả sử một chương trình cho ba sóng của nước, và cả ba đều nằm trên các dải đo được. Phương pháp có tồi không? Có thể. Nhưng một phần của khoảng chênh chẳng dính dáng gì đến phương pháp.

*Khoảng chênh thứ nhất là phương pháp.* Một phương pháp có thể làm một liên kết quá cứng hoặc quá mềm, và khi đó độ cong của nó sai. Chúng tôi chờ đợi những sóng cao quá nhiều từ Hartree-Fock, và một khoảng chênh nhỏ hơn từ một phiếm hàm. Các con số của chúng tôi cho điều này sẽ đứng ở đây (@rem:ens-to-come). Muốn thấy khoảng chênh này, bạn phải so hai thứ cùng loại: sóng *điều hoà* tính ra với sóng *điều hoà* đo được. Sóng điều hoà đo được là độ cong ở đáy của đường cong thật, và người ta có nó từ nhiều vạch của một phổ gộp lại.

*Khoảng chênh thứ hai là đường cong.* Công thức đặt một parabol vào thung lũng. Đường cong thật của một dao động kéo giãn thoải hơn ở phía xa, nên các mức của nó nằm sít nhau hơn. Dải mà bạn thấy trong phổ là bậc từ mức thứ nhất lên mức thứ hai, và nó nằm thấp hơn sóng điều hoà (@sec:shk-shorter-steps). Với các dao động kéo giãn của nước, khoảng chênh này chừng 180 cm⁻¹, còn với dao động uốn là 54 cm⁻¹ [@cccbdb2022; @cccbdbfundamentals2022]. *Một phương pháp hoàn hảo cũng sẽ có nó.*

::: figure fig:ens-too-high-and-why {fig=q2-06-the-gap-of-the-curve width=1}
Khoảng chênh thứ hai của ba sóng của nước. Chấm đặc: dải [@cccbdbfundamentals2022]. Vòng tròn: sóng của độ cong ở đáy thung lũng, tìm được từ nhiều vạch của phổ [@cccbdb2022]. Cả hai đều đo được, và không có phương pháp nào trong hình này.
:::

Vậy một sóng điều hoà tính ra mà trúng ngay vào dải thì không phải là chiến thắng. Hai sai số đã triệt tiêu nhau ở đó. Chương 10 nhân các sóng tính ra với một thừa số để khép cả hai khoảng chênh lại tính theo trung bình, và nói cách ấy tốt đến đâu.

::: misconception mis:ens-wave-is-band (Một chương trình tốt cho đúng dải đo được)
**Ý nghĩ.** Số sóng tính ra phải bằng dải trong phổ. Nếu không bằng, phép tính là tồi.

**Vì sao nghe có lí.** Cả hai đều được gọi là "tần số", cả hai đều tính bằng cm⁻¹, và chúng đứng cạnh nhau trong nhiều bảng.

**Sai ở đâu.** Đó là hai thứ khác nhau. Chương trình cho độ cong ở một điểm, đổi thành một sóng. Phổ cho khoảng cách giữa hai mức trong một đường cong không phải là parabol. Chúng tôi không tìm thấy nghiên cứu nào về người học với chuyện này. @sec:ens-two-gaps chia chỗ khác nhau ấy làm hai.

**Một phép thử.** Hãy nhìn các con số trong sách cho $\ce{N2}$: 2359 và 2330 cm⁻¹ [@huberherzberg2026]. Con số nào là dải và con số nào là độ cong? Nói được vì sao con số này cao hơn con số kia là bạn đã nắm được.
:::

Những khoảng chênh này có làm hỏng phần nhiệt hoá học không? Hãy nhìn các bậc. Entropy của một sóng cứng gần như bằng không, có sai số hay không cũng vậy. Năng lượng điểm không thì cảm thấy: một sóng cao quá 180 cm⁻¹ thêm vào 1,1 kJ/mol. Trong một phản ứng, một phần của nó triệt tiêu, vì cả hai vế đều có quá nhiều. Vì thế mục sau có thể hi vọng vào một hằng số tốt.

::: check chk:the-table-of-waves
1. Hãy dùng @fig:ens-check-count-the-modes. Mỗi phân tử có bao nhiêu sóng, và bạn dùng quy tắc nào cho hàng nguyên tử thẳng?
2. Sáu con số đáng lẽ bằng không lại là 3, 5, 6, 11, 14 và 22 cm⁻¹ trong một kết quả in ra. Sóng thấp nhất của nó là 31 cm⁻¹. Bạn nghĩ gì về sóng này?
3. Một sóng điều hoà tính ra nằm *dưới* dải đo được của một dao động kéo giãn. Điều này nói gì về phương pháp?
:::
