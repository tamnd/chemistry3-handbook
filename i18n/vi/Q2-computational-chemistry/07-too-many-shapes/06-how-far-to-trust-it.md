---
title: Tin được đến đâu
source: content/Q2-computational-chemistry/07-too-many-shapes/06-how-far-to-trust-it.md
source_hash: "480a2ec9"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một danh sách các phần trông rất chính xác. Đằng sau nó là một cuộc tìm kiếm, một phương pháp và một nhiệt độ, và cái nào cũng có thể sai. Đây là độ lớn của các sai số ấy, trong chừng mực chúng tôi biết.

## Mười lăm khoảng chênh của ba mạch {#sec:cnf-fifteen}

Với các hình dạng của butane, pentane và hexane, có những năng lượng được tính tốt hơn [@gruzman2009]. Bộ sưu tập GMTKN55 có mười lăm khoảng chênh như thế và chỗ của mọi nguyên tử [@goerigk2017]. Mỗi khoảng chênh là năng lượng của một hình dạng phía trên hình dạng duỗi thẳng. Chúng tôi tính chính mười lăm số ấy bằng hai phương pháp rẻ của mình.

::: figure fig:cnf-trust {fig=q2-07-how-far-to-trust width=1}
Sai số của hai phương pháp rẻ với mười lăm khoảng chênh, giá trị tính ra trừ giá trị quy chiếu. Ô vuông cam: trường lực MMFF94. Vòng tròn xanh ngọc: GFN2-xTB. Bên trái là chín hình dạng không có va chạm, bên phải là sáu hình dạng có hai đầu gặp nhau. Chúng tôi tự tính, tại các hình dạng của bộ sưu tập.
:::

| Các hình dạng | MMFF94, trung bình | MMFF94, tệ nhất | GFN2-xTB, trung bình | GFN2-xTB, tệ nhất |
| --- | --- | --- | --- | --- |
| chín cái không va chạm | +1,3 | +3,3 | +0,3 | +2,1 |
| sáu cái có va chạm | +6,2 | +10,3 | −1,1 | −1,8 |

Mọi con số tính bằng kJ/mol. Trường lực đặt mọi hình dạng gập quá cao, cả mười lăm cái. Ở chỗ hai đầu gặp nhau, nó sai trung bình 6 kJ/mol. Với phép đếm ở @sec:cnf-bump, điều này không quan trọng, vì theo phương pháp nào thì những hình dạng ấy cũng hiếm. Sai số kia quan trọng hơn. Nó là khoảng nửa kJ/mol cho một chỗ gập, và ở chỗ gập tiếp theo nó vẫn cùng dấu. **Một sai số có dấu cố định thì lớn lên theo độ dài của mạch.**

GFN2-xTB gần hơn, và sai số của nó có cả hai dấu. Nhưng hãy nhìn hình dạng của hexane có ba chỗ gập như nhau liên tiếp. Giá trị quy chiếu là 5,2 kJ/mol, còn GFN2-xTB cho 7,3. Ba chỗ gập liên tiếp là khởi đầu của một vòng xoắn, và GFN2-xTB thấy các vòng xoắn quá đắt.

Trong chính các giá trị quy chiếu có một điều bất ngờ. Một chỗ gập tốn 2,5 kJ/mol. Ba chỗ có tốn 7,5 không? Không, chỉ 5,2. Các phần của một mạch cuộn hút nhau một chút, và chỗ gập thứ ba rẻ hơn chỗ thứ nhất. Vậy quy tắc đơn giản "mỗi chỗ gập từng ấy" là một phỏng đoán đầu tiên, không hơn.

## Một phân tử có liên kết hydrogen thì khó hơn {#sec:cnf-harder}

Trong một alkane, mọi hình dạng có cùng một kiểu tiếp xúc. Trong alanine, một tiếp xúc mạnh được đổi lấy một kiểu khác, và các sai số không triệt tiêu nhau tốt như vậy.

Hai phương pháp rẻ đã cảnh báo trong @fig:cnf-energies. Với hình dạng IIa, cả hai sai hơn 10 kJ/mol, và sai về hai hướng ngược nhau. Một phần tính từ bất kì cái nào trong hai cái đều vô nghĩa. Cho một danh sách đầu tiên về các chỗ thì cả hai đều đủ tốt.

Các phương pháp tốt hơn thì tốt đến đâu? Nghiên cứu đã so ba phương pháp với các năng lượng tốt nhất của nó cho mọi hình dạng của alanine.

| Phương pháp | Độ lớn trung bình của sai số | Sai số tệ nhất |
| --- | --- | --- |
| một phiếm hàm lai kép có lực hút tầm xa | 0,2 | 0,5 |
| MP2 | 0,3 | 1,2 |
| B3LYP có lực hút tầm xa | 1,1 | 2,7 |

Những con số này tính bằng kJ/mol. Chúng do người khác tính, với những bộ hàm mà chúng tôi không dùng, và chúng đúng cho một phân tử. Bây giờ hãy đọc chúng cùng với @fig:cnf-error-share. Với phương pháp thứ nhất, một phần đúng đến vài đơn vị trên 100. Với phương pháp cuối, nó có thể sai đến 20.

## Con số không chứa những gì {#sec:cnf-not-in}

Sai số của phương pháp chỉ là một trong năm. Hãy đi qua danh sách này trước khi bạn báo cáo một phần.

- **Cuộc tìm kiếm.** Một hình dạng không ai tìm thấy thì không có thanh sai số. Hãy cho biết số chỗ xuất phát, và hình dạng hiếm nhất đã được tìm thấy bao nhiêu lần (@sec:cnf-missed).
- **Năng lượng.** Một phương pháp, một con số. Một phương pháp thứ hai thuộc loại khác cho thấy con số có thể dời đi bao xa.
- **Các dao động.** Năng lượng không phải là năng lượng Gibbs. Với alanine, chỗ khác nhau là 2,5 kJ/mol (@ex:cnf-eighty).
- **Các hàng xóm.** Chúng tôi tính một phân tử trong khoảng không. Trong chất lỏng hay trong tinh thể, những hình dạng khác có thể thắng (Chương 8).
- **Đồng hồ.** Các phần cần thời gian để hình thành. Trong một chùm khí lạnh hoặc một tinh thể, các hình dạng có thể bị giữ trong một hỗn hợp mà không công thức nào của chương này cho ra.

Những khẳng định nào chịu được tất cả những điều này? "Có hai họ hình dạng, với các liên kết hydrogen khác nhau" thì chắc. "Bốn hình dạng cao không có mặt" cũng chắc, vì 20 kJ/mol lớn hơn nhiều so với mọi sai số trong danh sách. "Hình dạng I có 78 phần trăm" thì không. "Hình dạng I có hơn một nửa" có thể đúng, và các phương pháp tốt hơn cũng nói vậy.

## Viết nó ra như thế nào {#sec:cnf-report}

Báo cáo này là do chúng tôi nghĩ ra, nhưng một báo cáo thật có thể trông như thế.

> Chúng tôi tìm các hình dạng của hexane với 200 chỗ xuất phát ngẫu nhiên và MMFF94, rồi tối ưu hoá mọi hình dạng trong vòng 25 kJ/mol bằng GFN2-xTB. Hình dạng hiếm nhất được tìm thấy bốn lần. Năng lượng là từ B3LYP-D4/def2-TZVP, và năng lượng Gibbs là cho 298 K trong pha khí. Nếu mỗi chỗ gập sai 0,5 kJ/mol, phần của hình dạng duỗi thẳng nằm giữa 16 và 26 phần trăm. Chúng tôi dùng trung bình trên mọi hình dạng.

Bạn có thể làm lại việc này, và bạn thấy được nó có thể hỏng ở đâu. Hãy so nó với câu "Chúng tôi dùng hình dạng bền nhất". Câu ấy không nói hình dạng đã được tìm ra bằng cách nào, cũng không nói rằng còn những hình dạng khác.
