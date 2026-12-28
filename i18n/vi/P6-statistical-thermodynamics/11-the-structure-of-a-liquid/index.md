---
title: Cấu trúc của chất lỏng
source: content/P6-statistical-thermodynamics/11-the-structure-of-a-liquid/index.md
source_hash: 0d6d12ec
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đứng trên một mái nhà và nhìn xuống một quảng trường đông người. Không ai đứng theo ô kẻ sẵn. Không ai sắp đặt gì cả. Nhưng cũng không ai giẫm lên chân người khác, nên quanh mỗi cái đầu có một vòng tròn nhỏ còn trống. Ngay bên ngoài vòng tròn ấy có nhiều cái đầu. Còn xa hơn một chút thì sao? Ở đó đám đông đã quên người đầu tiên, hay chưa?

::: figure fig:rdf-opening {fig=p6-11-opening-crowd-from-a-roof width=1}
Một đám đông nhìn từ trên cao, mô phỏng: 150 người ở những chỗ ngẫu nhiên, nhưng không ai cách người khác dưới nửa mét. Hãy nhìn người màu đỏ. Những người khác cách người ấy bao xa, có phải hoàn toàn do ngẫu nhiên không?
:::

Chất lỏng là một đám đông như thế. Trong tinh thể, mỗi nguyên tử có chỗ của mình, và một cái hộp nhỏ cho bạn biết tất cả. Trong chất khí, các nguyên tử ở đâu cũng được. Chất lỏng thì đầy như tinh thể, hoặc gần như thế, mà lại chảy như chất khí. Suốt một thời gian dài không ai biết phải mô tả nó ra sao, vì không bức tranh nào của một khoảnh khắc giống bức tranh sau. Lối ra là một lối cũ của tập sách này: đừng mô tả bức tranh, hãy *đếm* trong nó.

::: figure fig:rdf-three-views {fig=p6-11-three-views-liquid width=1}
Ba cách nhìn cùng một thứ. Trái: một cốc nước. Giữa: vài phân tử của nó ở một khoảnh khắc, hình vẽ. Phải: đường cong của chương này, đo bằng tia X trong nước ở 20 °C [@benmorewater2019], từ 0,24 nm trở đi. Nó nói có bao nhiêu phân tử ở mỗi khoảng cách tính từ một phân tử khác.
:::

Đường cong bên phải của @fig:rdf-three-views là tất cả những gì còn lại của một cốc nước khi bạn chỉ hỏi về các khoảng cách. Nó bắt đầu ở không, vọt lên, hạ xuống, rồi làm thêm một ngọn đồi nhỏ. Sau đó nó nằm ngang. Đến cuối chương này, bạn nói được mỗi phần có nghĩa là gì. Bạn cũng tự làm ra được một đường cong như thế, bằng một khay hạt cườm và một cái thước.

Và có một điều đáng ngạc nhiên. @fig:rdf-crystal-liquid-gas có ba cái hộp với cùng một loại nguyên tử. Chất lỏng ở giữa có một cái đỉnh ở khoảng cách của láng giềng. Các nguyên tử argon hút nhau, nên điều này có vẻ chẳng lạ. *Thế nhưng một khay hạt cườm không hề hút nhau cũng có cái đỉnh ấy.* Nó từ đâu ra?

::: figure fig:rdf-crystal-liquid-gas {fig=p6-11-crystal-liquid-gas width=1}
Một lát mỏng cắt qua ba mô hình argon đã đếm: tinh thể ở 50 K, chất lỏng ở 100 K và chất khí ở 150 K. Cả ba đều là mô phỏng, với đường cong của cặp ở Chương 10.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- đếm láng giềng trong các vòng, rồi chia cho số mà sự ngẫu nhiên sẽ cho;
- đọc đồ thị của $g(r)$, và tìm ra từ đó số láng giềng gần nhất;
- đếm trọn vẹn một chất lỏng nhỏ, và nói vì sao chạm nhau là chuyện thường gặp dù không có lực hút;
- nói sóng đo khoảng cách ra sao trong một chất lỏng mà không ai chụp ảnh được;
- đi từ $g(r)$ đến năng lượng của chất lỏng, và nói $-kT\ln g(r)$ là gì và không là gì.

## Bạn đã sẵn sàng chưa?

1. Năng lượng của hai nguyên tử argon phụ thuộc vào khoảng cách giữa chúng ra sao?
2. Một chỗ có năng lượng $u$. Nó được tính nhiều hơn một chỗ ở xa theo thừa số nào?
3. Một lớp có bán kính $r$ và bề dày nhỏ $\mathrm{d}r$ thì rộng bao nhiêu?
4. Hai sóng gặp nhau. Khi nào chúng làm nhau mạnh lên?
5. Nhiệt làm sôi một mol argon lớn bao nhiêu, và nó đi vào đâu?

Các câu trả lời là: một bức tường dốc, rồi một thung lũng, rồi số không (@def:vir-pair-potential). Theo $\mathrm{e}^{-u/(kT)}$ (@sec:vir-pair-energy). Diện tích nhân với bề dày, $4\pi r^2\,\mathrm{d}r$ (@sec:vir-shells). Khi sóng này trễ hơn sóng kia một số nguyên sóng (@sec:brg-two-waves-in-step). Ở câu 5, 6,51 kJ/mol [@gosman1969, page 19]. Gần như tất cả đi vào việc tách các nguyên tử vốn ở gần nhau.

## Dự đoán

Hãy nghĩ đến những quả cầu cứng trong một cái hộp đầy một nửa. Chúng có kích thước, và chúng không hút nhau. Lấy một quả. Nếu so những phần chỗ rộng bằng nhau thì bạn hay gặp quả thứ hai ở đâu nhất: ngay sát quả thứ nhất, cách đó nửa đường kính, hay ở đâu cũng như nhau? Hãy viết ra, kèm một lí do. Mục 2 có câu trả lời, và bạn sẽ tự đếm lấy.
