---
title: Cách một nửa bao xa?
source: content/F1-mathematics-for-chemists/11-counting-and-chance/06-how-far-from-half.md
source_hash: cad8a3ad
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi lập bài thực hành này trên giấy và bằng một chương trình nhỏ. Chưa ai tung những đồng xu này cho cuốn sách, nên mọi lần tung in ở đây đều là mô phỏng.

## Câu hỏi {#sec:cha-lab-question}

@ex:cha-coins nói rằng hai mươi đồng xu cho mười mặt ngửa, xê dịch chừng 2,24. Đây là một phát biểu về đồng xu *của bạn*, trên bàn của bạn. Bạn có thể thử nó trước bữa tối. Và khi bạn gộp các lần tung lại, tỉ lệ mặt ngửa có đến gần một nửa hơn không?

Hãy viết dự đoán trước khi bắt đầu. Trong 25 lần tung, ______ lần sẽ có đúng mười mặt ngửa, và lần tung lệch nhất sẽ có ______ mặt ngửa.

::: lab lab:cha-coins (Hai mươi lăm lần tung) {kind=home kit=kitchen materials="coin 20 pieces"}

Bạn cần 20 đồng xu cùng loại, một cái cốc nhựa đựng vừa chúng, một cái khăn gấp lại, giấy kẻ ô và bút chì. Bài thực hành mất chừng 45 phút. Bạn tự làm được, không cần ai giúp.

::: safety {}

- **Đồng xu có thể mắc trong họng trẻ nhỏ.** Vì vậy hãy làm bài này ở nơi không có trẻ dưới sáu tuổi trong phòng, và không ai cho đồng xu vào miệng. Nếu có người bị hóc hoặc đã nuốt đồng xu, hãy gọi ngay số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số vào đây trước khi bắt đầu: ______
- **Cái cốc:** hãy dùng cốc nhựa, không dùng cốc thuỷ tinh, vì đồng xu có thể làm vỡ thuỷ tinh.
- **Tay:** đồng xu đã qua tay rất nhiều người. Làm xong hãy rửa tay, và không ăn ở bàn này.
- **Mắt:** ở đây không cần kính bảo hộ, vì không có gì bắn hay văng ra được.
- **Vứt bỏ:** không có gì phải bỏ vào thùng rác hay bồn rửa. Cuối buổi hãy đếm lại đồng xu. Phải còn đủ 20, vì đồng xu rơi trên sàn sẽ bị trẻ nhỏ nhặt được. Rồi cất chúng lại vào ví.

:::

@fig:cha-lab-sheet cho thấy tờ giấy của bạn có thể trông thế nào sau mười lần tung.

::: figure fig:cha-lab-sheet {fig=f1-11-lab-sheet width=1}
Tờ giấy sau mười lần tung, mô phỏng. Bên phải: các đồng xu của một lần tung. Lần ấy có mười một mặt ngửa, nên thêm một dấu chéo phía trên số 11.
:::

1. Kẻ một vạch và ghi các số từ 3 đến 17 ở dưới. Mỗi ô của tờ giấy là một lần tung.
2. Lắc đồng xu trong cốc rồi đổ ra khăn. Nếu hai đồng nằm chồng lên nhau thì hãy tính cả hai đúng như chúng nằm.
3. Đếm số mặt ngửa. Ghi số đó vào một danh sách, và đánh một dấu chéo vào ô trống đầu tiên phía trên nó.
4. Làm như vậy 25 lần. Lần tung nào cũng tính, kể cả lần mà bạn thấy có vẻ sai.
5. Tính trung bình của 25 con số và độ lệch chuẩn $s$ của chúng (@def:sca-standard-deviation).
6. Cộng từng năm lần tung liền nhau trong danh sách. Bạn được năm lần tung 100 đồng xu. Cuối cùng cộng cả 25 lần, và bạn có một lần tung 500 đồng xu.

| | Nói trước | Mô phỏng | Của bạn |
| ------------------------------ | ---------- | ---------- | ---------- |
| Số lần có đúng 10 mặt ngửa | 4,4 | 3 | |
| Số lần có từ 8 đến 12 mặt ngửa | 18 | 18 | |
| Trung bình của số mặt ngửa | 10 | 9,8 | |
| Độ phân tán của số mặt ngửa | 2,24 | 2,3 | |
| Số mặt ngửa trong năm lần tung 100 đồng xu | 50 ± 5 | 47; 54; 50; 54; 41 | |
| Số mặt ngửa trong một lần tung 500 đồng xu | 250 ± 11 | 246 | |
| Tỉ lệ mặt ngửa lúc cuối | 50 ± 2,2 % | 49,2 % | |

:::

Bạn đã làm việc này rồi? Nếu tờ giấy của @lab:ato-random-walk vẫn còn, thì trên đó có 20 lần tung 20 đồng xu. Vị trí sau đồng xu cuối cùng là hai lần số mặt ngửa trừ 20. Vậy lấy một nửa vị trí cộng 10 thì được số mặt ngửa.

## So sánh {#sec:cha-lab-compare}

Con số của bạn không giống của chúng tôi. Chúng được phép khác nhau bao nhiêu? Trung bình của 25 lần tung lệch $2{,}24/\sqrt{25} = 0{,}45$. Với các con số khác, chúng tôi cho một chương trình làm bài thực hành này 3000 lần. Cứ ba lần thì hai lần những điều sau là đúng, xét từng điều một:

- trung bình nằm từ 9,6 đến 10,4;
- độ phân tán nằm từ 1,9 đến 2,5;
- từ 16 đến 21 lần tung có từ 8 đến 12 mặt ngửa;
- từ 3 đến 6 lần tung có đúng mười.

@fig:cha-lab-results là lần làm mô phỏng của chúng tôi, và @fig:cha-lab-many có bốn trăm lần làm như thế.

::: figure fig:cha-lab-results {fig=f1-11-lab-results width=1}
Một lần làm bài thực hành, mô phỏng với số khởi đầu 1. (a) Cột: số lần tung theo dự tính. Chấm: số lần tung của lần làm này. (b) Tỉ lệ mặt ngửa khi gộp dần các lần tung lại. Dải tô màu đi ra mỗi bên của một nửa một $\sigma$.
:::

Hãy nhìn các chấm bên trái. Cột ở số 10 cao nhất, nhưng lần làm này có nhiều lần tung được 9 và 11 mặt ngửa hơn. Với 25 lần tung thì không hình nào trơn cả. Trung bình và độ phân tán đáng tin hơn hình dạng nhiều.

::: figure fig:cha-lab-many {fig=f1-11-lab-many width=1}
Bốn trăm lần làm, mô phỏng. Mỗi chấm là một lần làm, với trung bình $\bar{k}$ theo chiều ngang và độ phân tán $s$ theo chiều đứng. Dấu chéo là kết quả chính xác, và chấm đỏ là lần làm trong bảng. Hai phần ba số trung bình, và hai phần ba số độ phân tán, nằm trong các mép của ô tô màu.
:::

Trong một lớp học, mỗi nhóm tìm chấm của mình ở @fig:cha-lab-many. Hãy vẽ tất cả lên bảng. Rồi gộp các lần tung của mọi nhóm vào một tờ giấy, và xem quả đồi trơn dần thế nào.

**Bạn thấy gì, bên trong có gì, kí hiệu nói gì.** Bạn thấy các dấu chéo chồng lên nhau quanh số mười. Bên trong là $2^{20}$, tức khoảng một triệu, cách rơi của các đồng xu, và 184 756 cách trong số đó có mười mặt ngửa. Các kí hiệu gói điều này vào hai con số, $Np$ và $\sqrt{Np(1-p)}$. Đặt nguyên tử bromine vào chỗ của đồng xu thì không có gì thay đổi, trừ $p$.

## Không thành công? {#sec:cha-lab-trouble}

Đây là những nguyên nhân mà chúng tôi nghĩ đến.

- **Độ phân tán nhỏ hơn 1,9 nhiều.** Đồng xu đã được lắc kĩ chưa? Nếu bạn cho chúng trượt nhẹ ra, một số đồng giữ nguyên mặt cũ, và các lần tung không còn độc lập nữa.
- **Trung bình trên 11 hoặc dưới 9.** Do ngẫu nhiên thì chuyện này xảy ra khoảng 2 lần trong 100 lần làm. Hãy làm lại. Nếu nó lại lệch về đúng phía ấy, hãy xem cách bạn đổ cốc.
- **Có một lần tung chỉ được 3 mặt ngửa.** Chuyện này hiếm, khoảng một trong 900 lần tung. Hãy giữ nó lại. Quy tắc nào gạch bỏ những gì hiếm thì làm cho mọi độ phân tán quá nhỏ.

## Thay đổi một điều {#sec:cha-lab-change}

- Dùng mười đồng xu. Hãy nói trước độ phân tán. Con số lệch ít hơn, còn tỉ lệ lệch nhiều hơn.
- Trước lần làm sau, hãy nhờ một người bạn *bịa ra* 25 lần tung 20 đồng xu. Tính trung bình và độ phân tán của danh sách bịa ấy. Con số nào trong hai con số làm lộ người bạn?
- Hãy nhìn danh sách chứ không nhìn quả đồi. Chuỗi dài nhất gồm những lần tung liền nhau có mười mặt ngửa hay nhiều hơn dài bao nhiêu? Phần lớn mọi người nghĩ rằng một chuỗi như thế phải ngắn.
