---
title: Tốc độ của một electron
source: content/Q1-quantum-chemistry/03-states-and-operators/08-the-speed-of-one-electron.md
source_hash: 851938f2
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần máy tính bỏ túi, giấy kẻ ô vuông và cái bảng ở trang này.

## Câu hỏi

Tính trung bình thì một nguyên tử hydrogen đứng yên. Electron của nó lại có nhiều động lượng. Làm sao một nguyên tử đứng yên cho được nhiều câu trả lời khác nhau đến thế, và gộp lại thì chúng nói gì?

::: lab lab:ope-the-speed-of-one-electron (Nhiều động lượng từ một nguyên tử) {kind=data data=hydrogen-momentum}

Người ta đã đo những danh sách như thế. Một electron nhanh đập vào nguyên tử và đánh bật electron của nó ra, rồi hai electron bay đi. Từ hướng bay và năng lượng của chúng, có thể tính ra electron bị giữ lúc trước có động lượng nào. Phương pháp này có tên *phổ động lượng electron* (electron momentum spectroscopy) [@mccarthy1991], và năm 1981 người ta đo danh sách của hydrogen bằng nó [@lohmann1981].

Chúng tôi muốn in ở đây các điểm đo được. Nhưng chúng tôi không mở được bài báo năm 1981, và không tìm thấy bảng nào in các điểm ấy mà được dùng tự do. Vì vậy bảng này được *tính ra* bằng @eq:ope-hydrogen-momentum, và bạn làm việc với điều mà lí thuyết nói. Động lượng tính theo đơn vị $\hbar/a_0$, và mỗi ô xác suất ứng với một khoảng. Hãy để ý rằng có hai khoảng rộng hơn các khoảng khác.

| Động lượng | Xác suất, % | Động lượng | Xác suất, % |
| --- | ---: | --- | ---: |
| 0 đến 0,2 | 2,5 | 1,4 đến 1,6 | 4,1 |
| 0,2 đến 0,4 | 12,8 | 1,6 đến 1,8 | 2,6 |
| 0,4 đến 0,6 | 20,5 | 1,8 đến 2,0 | 1,6 |
| 0,6 đến 0,8 | 20,1 | 2,0 đến 2,4 | 1,8 |
| 0,8 đến 1,0 | 15,4 | 2,4 đến 3,0 | 1,0 |
| 1,0 đến 1,2 | 10,4 | trên 3,0 | 0,6 |
| 1,2 đến 1,4 | 6,6 | | |

**Việc của bạn.**

1. **Hình.** Vẽ các cột. Cột cao nhất ở đâu? So nó với giá trị hay gặp nhất của công thức, 0,577.
2. **Trung bình.** Nhân chỗ giữa của mỗi khoảng với xác suất của nó rồi cộng. Với khoảng cuối, lấy 3,8. Đó là *độ lớn* trung bình của động lượng. Còn động lượng có kể hướng thì trung bình bằng bao nhiêu?
3. **Trung bình của các bình phương.** Làm như trên với bình phương của chỗ giữa. Với khoảng cuối, lấy 15,8.
4. **Năng lượng.** Một đơn vị động lượng bình phương ứng với 13,6 eV năng lượng chuyển động. Năng lượng trung bình của bạn là bao nhiêu? Trong 1000 electron, bao nhiêu electron có hơn bốn lần 13,6 eV?
5. **Một nguyên tử nhỏ hơn.** Trong ion He⁺, cũng hàm ấy bị ép lại còn một nửa kích thước. Khi đó mỗi con số trong bảng thay đổi thế nào?

:::

## So sánh

Hãy tự làm trước đã. Đây là các con số của chúng tôi.

- **Hình.** Hai cột từ 0,4 đến 0,6 và từ 0,6 đến 0,8 gần bằng nhau. Đường cong có đỉnh nằm giữa chỗ giữa của hai cột ấy, ở 0,577.
- **Trung bình.** Độ lớn trung bình của động lượng là 0,848. Giá trị chính xác là $8/3\pi = 0{,}849$. Kể cả hướng thì động lượng có trung bình bằng không.
- **Các bình phương.** Tổng là 1,00, và giá trị chính xác là 1.
- **Năng lượng.** Vậy năng lượng chuyển động trung bình là 13,6 eV. Bốn lần năng lượng này nghĩa là động lượng trên 2 đơn vị. Ba khoảng cuối cộng lại có 3,4 %, tức 34 trong 1000 electron.
- **Nguyên tử nhỏ hơn.** Kích thước còn một nửa thì mỗi động lượng trong bảng gấp đôi, với các xác suất như cũ. Năng lượng trung bình gấp bốn, 54,4 eV.

**Vậy một nguyên tử đứng yên làm điều đó thế nào?** Hạt nhân đứng yên, hoặc gần như thế, và đám mây không chuyển động. Nhưng đám mây thì hẹp, và một đám mây hẹp là tổng của nhiều sóng (@sec:ope-narrow). Mỗi lần, phép đo chọn ra một sóng trong số ấy. Mỗi động lượng đều có một động lượng cùng độ lớn, ngược hướng, với cùng xác suất. Vậy trung bình có kể hướng bằng không, và nguyên tử vẫn ở chỗ của nó.

Còn động lượng mà electron đã mang đi thì sao? Trước đó, nguyên tử có động lượng bằng không. Vậy hạt nhân ở lại sẽ bay đi với động lượng ngược lại. Trong thí nghiệm này không ai theo dõi hạt nhân. Người ta so sánh các electron. Hai electron bay đi có tổng động lượng hơi lớn hơn hoặc hơi nhỏ hơn động lượng của electron bay tới. Phần hơn kém ấy là động lượng mà electron bị giữ đã có.

**Điều cái bảng không nói được.** Nó là một đường cong tính ra, và một đường cong tính ra không chứng minh gì về tự nhiên. Chúng tôi biết rằng phép đo đã được làm, và chúng tôi chưa thấy các điểm của nó. Vì vậy chúng tôi không nói với bạn hai bên khớp nhau đến đâu. Nếu bạn tìm được các điểm đo mà ta được phép in, hãy gửi cho chúng tôi, và trang này sẽ có cột thứ hai.
