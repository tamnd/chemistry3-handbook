---
title: Trang giấy trước chương trình
source: content/Q2-computational-chemistry/01-a-question-before-a-calculation/05-the-page-before-the-program.md
source_hash: "7dae91ec"
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi điều trong chương này vừa vặn trên một tờ giấy. Bạn điền nó trước khi khởi động một chương trình. Việc này mất một khắc đồng hồ, và đó là phần rẻ nhất của toàn bộ công việc.

## Bảy phần {#sec:pln-seven-parts}

::: figure fig:pln-page {fig=q2-01-plan-of-one-page width=1}
Kế hoạch của một phép tính trên một trang, có bảy phần. Bạn có thể chép tay lại.
:::

1. **Câu hỏi.** Một câu có dấu hỏi, nói về chất chứ không nói về chương trình.
2. **Hiệu số.** Hai vế, với cùng các nguyên tử và cùng số electron. Viết chúng thành một phương trình hoặc thành hai hình vẽ.
3. **Mô hình.** Pha nào, hình dạng nào, nhiệt độ nào. Rồi danh sách những thứ rơi mất, và vì sao được phép bỏ chúng.
4. **Phương pháp.** Phương pháp và các hàm, như nhau cho cả hai vế. Một lí do cho lựa chọn ấy, và một nguồn cho sai số thường gặp của nó.
5. **Sai số cho phép.** Cỡ sai số làm câu trả lời của bạn đổi. So nó với sai số thường gặp ở phần 4. Nếu nó nhỏ hơn, hãy dừng ở đây.
6. **Phép thử.** Một trường hợp cùng loại mà đáp án đã biết nhờ đo đạc. Ghi giá trị đo được ra giấy *trước khi* chạy.
7. **Kết thúc.** Kết quả nào khiến bạn dừng lại, và các tệp sẽ nằm ở đâu.

Bursch và các đồng tác giả, viết lời khuyên cho những người tính toán hằng ngày, cũng bắt đầu từ đúng chỗ này: trước hết là mô hình của câu hỏi hoá học, rồi mới đến phương pháp [@bursch2022]. Phần lớn các mục trên bạn đã biết. Có hai mục mới, mục thứ sáu và mục thứ bảy.

## Trước hết là một đáp án đã biết {#sec:pln-known-answer}

Trong phòng thí nghiệm, không ai đo một mẫu chưa biết trước tiên. Bạn chạy một mẫu trắng và một mẫu chuẩn, tức là mẫu mà bạn đã biết hàm lượng. Nếu mẫu chuẩn ra sai, bạn khỏi nhìn đến mẫu chưa biết.

::: figure fig:pln-known {fig=q2-01-known-answer-first width=1}
Mẫu trắng, mẫu chuẩn, mẫu chưa biết. Ba thứ ấy có ở cả hai bên, trên bàn thí nghiệm và trước máy tính.
:::

::: law law:pln-known-first (Trước hết là một đáp án đã biết) {lean="none: một quy tắc làm việc tốt, không phải một mệnh đề toán học"}
Trước khi tính một phân tử chưa biết đáp án, hãy tính một phân tử cùng loại đã biết đáp án, theo cùng một cách. Báo cáo cả hai.
:::

Có hai mẫu chuẩn, và chúng thử hai điều khác nhau. Mẫu thứ nhất thử xem bạn có dùng đúng *chương trình* không. Hãy lấy một con số mà người khác đã thu được từ cùng mô hình ấy, như −74,942079928192 $E_\mathrm{h}$ ở @sec:pln-same-digits. Nếu số của bạn lệch ở chữ số thập phân thứ ba thì bạn đã gõ sai gì đó. Mẫu thứ hai thử xem *mô hình* có đủ tốt không. Hãy lấy một phân tử cùng loại, có cùng kiểu hiệu số, và đã được đo. Với ethanol dạng gập, đó có thể là butane dạng gập, vì khoảng chênh của nó đã biết đến 0,1 kJ/mol [@balabin2009].

Còn mẫu trắng? Trước máy tính, đó là một phép tính mà đáp án phải bằng không. Hãy tính dạng gập trái và dạng gập phải của ethanol. Chúng là ảnh trong gương của nhau, nên hiệu phải là 0,0. Nếu không phải, phương pháp của bạn có nhiễu, và giờ bạn biết nhiễu ấy lớn chừng nào.

## Khi nào thì dừng? {#sec:pln-stop}

Một con số bạn không thích là một cám dỗ lớn. Bạn thử phương pháp khác, bộ hàm lớn hơn, chỗ khởi đầu khác, và sau lần thử thứ năm thì ra một con số vừa ý. Thế là bạn dừng, và ghi lại lần thứ năm. Không hề nói dối, bạn vừa làm ra một kết quả không nói gì cả. Bạn đã chọn nó.

::: figure fig:pln-stop {fig=q2-01-stop-rule width=1}
Một cái cổng trên đường. Con số nào mở cổng, con số nào đóng cổng, điều đó đã được ghi ra trước khi đi.
:::

Chỉ có một cách tự bảo vệ: *trước* lần chạy đầu tiên, hãy viết ra điều gì sẽ khiến bạn dừng, và khi ấy bạn sẽ làm gì. Chẳng hạn: "Nếu phép thử trên butane lệch khỏi khoảng chênh đo được hơn 1 kJ/mol, tôi không dùng phương pháp này để tính phân tử chưa biết. Nếu hai phương pháp cho hai dấu khác nhau, tôi báo cáo rằng câu hỏi còn bỏ ngỏ." Và nếu sau đó bạn vẫn thử cách khác thì hãy nói ra và đưa đủ mọi lần thử. Làm thế thì được. Giấu chúng đi thì không.

Chỗ để các tệp cũng thuộc về phần này. Một phép tính mà nửa năm sau bạn không tìm lại được thì coi như chưa làm. Tập F5 có các quy tắc cho một thư mục (@def:onc-provenance), và Chương 13 dùng chúng.

::: remark rem:pln-programs (Chương trình nào?)
Tập này in ra những gì một chương trình đã cho, và ghi phương pháp cùng bộ hàm bên cạnh. Bạn không cần chương trình nào để đọc nó. Nếu bạn muốn có một cái thì bốn chương trình sau đây miễn phí, và mã nguồn của chúng mở cho mọi người.

- PySCF tính năng lượng của phân tử từ các electron. Nó là một thư viện cho ngôn ngữ Python. Giấy phép Apache 2.0 [@pyscfprogram2026].
- Psi4 làm cùng loại việc và đọc tệp đầu vào kiểu riêng của nó. Giấy phép LGPL 3.0 [@psi4program2026].
- xtb là một phương pháp nhanh và thô hơn, có những con số được khớp trước, dành cho phân tử lớn hơn. Giấy phép LGPL 3.0 [@xtbprogram2026].
- RDKit dựng hình dạng phân tử từ một công thức viết ra. Giấy phép BSD [@rdkit2026].

Dự án nào cũng có một trang nói cách cài đặt, và trang ấy mới hơn bất kì cuốn sách nào. Hãy ghi lại phiên bản bạn nhận được. Các con số của chương này do PySCF 2.15.1 cho ra.
:::

## Kế hoạch cho alanine {#sec:pln-alanine}

Cuối tập này bạn nộp một nghiên cứu của riêng mình. Phân tử của nó là alanine, một amino acid có 13 nguyên tử. Nó đủ nhỏ để dùng được các phương pháp tốt, và đủ lớn để gây phiền.

::: figure fig:pln-alanine {fig=q2-01-alanine-in-two-worlds width=1}
Alanine trong pha khí và trong nước. Trong pha khí, phân tử có một nhóm acid và một nhóm amine. Trong nước, một proton đã chuyển từ nhóm này sang nhóm kia, và phân tử mang hai điện tích.
:::

@fig:pln-alanine cho thấy vì sao đó là lựa chọn hay. Một cái tên chỉ hai phân tử khác nhau, và môi trường xung quanh quyết định bạn đang có phân tử nào. "Hãy tính alanine" là một mệnh lệnh không ai thực hiện được. Vậy đây là trang giấy, đã điền xong (@fig:pln-alanine-plan). Hãy đọc phần 3 hai lần.

::: figure fig:pln-alanine-plan {fig=q2-01-plan-for-alanine width=1}
Kế hoạch nghiên cứu alanine. Các Chương 4 đến 8 làm từng phần của nó, Chương 12 cho nó một thanh sai số, và Chương 13 nộp nó.
:::

- *Câu hỏi.* Trong pha khí alanine có hình dạng nào, và nước kéo hình dạng có hai điện tích xuống sâu bao nhiêu?
- *Hiệu số.* Hình dạng này so với hình dạng kia trong pha khí. Rồi phân tử trung hoà so với phân tử mang hai điện tích, một lần trong pha khí và một lần trong nước. Tất cả đều có $\ce{C3H7NO2}$ và 48 electron.
- *Mô hình.* Trước hết là chất khí ở 0 K, với mọi hình dạng mà cuộc tìm kiếm thấy được. Sau đó là nước dưới dạng một môi trường trơn quanh phân tử.
- *Phương pháp.* B3LYP-D4 với một bộ hàm cỡ vừa cho các hình dạng, và một phương pháp tốt hơn cho những năng lượng cuối cùng.
- *Sai số cho phép.* Các hình dạng thấp nhất chỉ cách nhau vài kJ/mol. Vậy cần 1 đến 2 kJ/mol, nhỏ hơn mức mà phần lớn các phương pháp hứa. Đó là một lời cảnh báo, và nó nằm trên trang giấy trước lần chạy đầu tiên.
- *Phép thử.* Các hằng số quay, đã được đo cho hai hình dạng trong pha khí [@barone2023]. Chúng chỉ phụ thuộc vào hình dạng, nên chúng thử mô hình mà không cần đến năng lượng nào.
- *Kết thúc.* Nếu hai phương pháp tốt đặt hai hình dạng khác nhau ở dưới cùng thì nghiên cứu nói đúng như vậy và không trao giải nhất cho dạng nào.

Toàn bộ con đường, cùng những chỗ người ta hay ngã, nằm trong @fig:pln-flow.

::: figure fig:pln-flow {fig=q2-01-flow-of-a-calculation width=1}
Từ một câu hỏi đến một con số mà bạn bảo vệ được. Bên cạnh mỗi bước là lỗi thường gặp nhất của bước ấy. Nên treo một bản chép trang này trên tường, cạnh máy tính.
:::

::: check chk:pln-find-the-hole
1. Kế hoạch trong @fig:pln-hole thiếu một trong bảy phần. Phần nào, và giờ chuyện gì có thể hỏng?
2. Có người viết vào phần 1: "Làm một phép tính B3LYP cho acetone." (Acetone là một chất lỏng dễ bắt lửa [@pubchemacetone2026].) Xét như một câu hỏi thì nó sai ở đâu?
3. Sai số cho phép của một kế hoạch là 2 kJ/mol, còn sai số thường gặp của phương pháp là 8. Hãy nêu hai cách trung thực để đi tiếp.
4. Vì sao giá trị đo được của phép thử phải có trên trang giấy *trước khi* chạy phép thử?
:::

::: figure fig:pln-hole {fig=q2-01-check-find-the-hole width=1}
Dành cho câu 1 của @chk:pln-find-the-hole. Câu hỏi là: xoay quanh một liên kết $\ce{C-C}$ của propane có khó hơn của ethane không.
:::

## Tin được đến đâu {#sec:pln-trust}

Chương này không có phương pháp của riêng nó, nhưng đã in ra những năng lượng toàn phần, nên đây là sai số của chúng. Dòng tốt nhất trong bảng về nước, Hartree-Fock với 201 hàm, nằm cao hơn giá trị thật khoảng 0,4 $E_\mathrm{h}$, tức 1000 kJ/mol. Thêm hàm cũng không chữa được. Bước cuối của bộ hàm, từ 115 lên 201 hàm, vẫn còn mang lại 6 kJ/mol, và phần còn lại sau đó thuộc về phương pháp. Vì vậy một năng lượng toàn phần trong tập này không bao giờ là lời khẳng định về thiên nhiên. Chỉ các hiệu số mới là thế, và mỗi hiệu số có sai số của riêng nó.

Với hai khoảng chênh của ta thì sai số như sau. Nhiệt giữa ether và ethanol tính bằng B3LYP với cc-pVTZ ra thấp hơn 8,4 kJ/mol (@ex:pln-ethanol-and-ether). Giá trị đo được 49,9 kJ/mol có dải ±2,1. Với dạng gập của ethanol, cũng cơ sở dữ liệu ấy có ba mức lí thuyết, và chúng đặt nó cao hơn dạng thẳng 0,3; 0,4 và 0,7 kJ/mol [@cccbdbenergy2022]. Cả ba đều đúng dấu, và khoảng chênh đo được là 0,5. Nhưng chúng khác nhau gần bằng chính khoảng chênh ấy. Nếu bạn chỉ có một trong ba và không có phép đo nào, bạn không thể chắc về dấu. Con số 0,5 kJ/mol cho các hình dạng của ethanol được đo bằng vi sóng và ánh sáng hồng ngoại. Chúng tôi lấy nó từ phần mở đầu của một bài báo về sau [@nandi2022] và không mở các bài cũ hơn.

Còn một giới hạn nữa. Quy tắc của @law:pln-factor nói về sai số trong $\Delta G$. Sai số trong $E$ chỉ là một phần của nó. Chuyển động của các hạt nhân và các hàng xóm mang theo sai số riêng, có khi còn lớn hơn. Một phép tính có $E$ tuyệt vời mà không có dung môi có thể trượt hằng số trong nước đến hai mươi bậc của mười.
