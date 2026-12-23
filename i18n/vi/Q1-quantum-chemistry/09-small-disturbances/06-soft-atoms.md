---
title: Các nguyên tử mềm
source: content/Q1-quantum-chemistry/09-small-disturbances/06-soft-atoms.md
source_hash: c8dadadc
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần trang này, một cây bút chì, giấy kẻ ô vuông, một máy tính có phím căn, và chừng 40 phút. Chưa có người nào làm thử.

## Câu hỏi

Những nguyên tử nào mềm, và bạn có thể biết điều đó từ một con số khác không? Mục 9.3 có hai ý nghĩ. Một nguyên tử *lớn* thì mềm, vì ở đó $z$ lớn. Một nguyên tử giữ electron của mình *lỏng lẻo* thì mềm, vì các khoảng chênh của nó nhỏ. Với một nguyên tử thật có 18 hay 54 electron, bạn không tính được tổng. Nhưng bạn có thể thử các ý nghĩ ấy.

::: lab lab:nud-soft-atoms (Những nguyên tử nào mềm?) {kind=data data=soft-atoms}

Bảng có độ phân cực hoá của mười nguyên tử [@cccbdbpolarizability2026] và năng lượng cần để lấy đi electron thứ nhất của chúng [@kramida2024].

| Nguyên tử | Độ phân cực hoá, Å³ | Năng lượng ion hoá, eV |
| ------ | -------- | -------- |
| H | 0,667 | 13,598 |
| He | 0,208 | 24,587 |
| Ne | 0,381 | 21,565 |
| Ar | 1,664 | 15,760 |
| Kr | 2,498 | 14,000 |
| Xe | 4,005 | 12,130 |
| Li | 24,33 | 5,392 |
| Na | 24,11 | 5,139 |
| K | 43,4 | 4,341 |
| Zn | 5,75 | 9,394 |

1. *Đoán trước đã.* Hãy che cột giữa lại. Xếp mười nguyên tử từ cứng đến mềm, chỉ theo cột cuối. Rồi nhìn xem. Bao nhiêu nguyên tử đứng sai chỗ?
2. *Làm ra một chiều dài.* Hãy lấy căn bậc ba của mỗi độ phân cực hoá. Với hydrogen, đó là 0,874 Å, hay 87 pm. Hãy tính cho helium, xenon và potassium. So với những gì bạn biết về kích thước của các nguyên tử này.
3. *Vẽ.* Hãy vẽ logarit của độ phân cực hoá theo logarit của năng lượng ion hoá. Bạn có thể dùng @fig:nud-lab-plot và chỉ vẽ thêm đường thẳng.
4. *Đọc độ dốc.* Khi logarit của năng lượng tăng thêm một, logarit của độ phân cực hoá giảm bao nhiêu?
5. *Thử một công thức.* Nếu bạn đặt năng lượng ion hoá vào mẫu số của bậc hai và không làm gì khác, bạn dự đoán độ dốc −1. Nếu kích thước của nguyên tử cũng do năng lượng quyết định, như ở các nguyên tử giống hydrogen, nơi một chiều dài tỉ lệ với $1/\sqrt{E_\mathrm{i}}$, bạn dự đoán −2. Bạn tìm thấy gì?

:::

::: figure fig:nud-lab-plot {fig=q1-09-data-lab-softness width=1}
Mười nguyên tử của bài thực hành, trên các thang logarit. Hai đường thẳng có độ dốc −2 và −3 và đi qua hydrogen.
:::

## So sánh

- *Thứ tự.* Theo năng lượng ion hoá: He, Ne, Ar, Kr, H, Xe, Zn, Li, Na, K. Theo độ phân cực hoá: He, Ne, H, Ar, Kr, Xe, Zn, Na, Li, K. Chỉ có hydrogen ở xa chỗ của nó, còn lithium (liti) và sodium (natri) đổi chỗ cho nhau vì 1 phần trăm.
- *Các chiều dài.* Helium 59 pm, hydrogen 87 pm, xenon 159 pm, potassium 351 pm. Đó là những chiều dài cỡ kích thước của một nguyên tử. Căn bậc ba của một độ mềm là một kích thước, dù chưa ai đặt thước vào đó.
- *Độ dốc.* Một đường thẳng đi giữa cả mười điểm có độ dốc −2,9. Vậy không dự đoán nào trong hai dự đoán đơn giản là đúng. Năng lượng ở mẫu số cho một luỹ thừa, kích thước của đám mây cho luỹ thừa thứ hai, và còn thừa ra một luỹ thừa thứ ba.
- *Luỹ thừa thứ ba ở đâu?* Ở số electron tham gia. Hydrogen có một electron để nghiêng, và helium có hai. Xenon có tám ở lớp vỏ ngoài và nhiều hơn nữa ở phía sau. Hãy nhân năng lượng trở lại và nhìn $\alpha_\mathrm{p}E_\mathrm{i}^2$ tính bằng Å³ eV²: 123 với H, 126 với He, nhưng 413 với argon, 589 với xenon và 818 với potassium. Các nguyên tử ở cuối danh sách có nhiều thứ để cho hơn mức mà một con số nói được.
- *Hydrogen thì lạ.* Trang nguồn gọi danh sách của mình là "thực nghiệm". Nhưng 0,667 Å³ chính là $\tfrac92a_0^3$ của @eq:nud-hydrogen, đúng đến mọi chữ số. Vì thế chúng tôi coi nó là một giá trị của lí thuyết. Trang ấy không nói như vậy, và chúng tôi chưa mở bộ sưu tập cũ mà nó nêu tên. Trước khi so một lí thuyết với một phép đo, hãy xem phép đo ấy có phải là phép đo không.

## Bài thực hành này không cho thấy điều gì?

Mười điểm và một đường thẳng chưa phải là một định luật. Chúng tôi đã chọn những nguyên tử có lớp vỏ đầy hoặc có một electron ở ngoài, và zinc (kẽm). Các giá trị của hydrogen, lithium và potassium đến từ một bộ sưu tập cũ hơn bảy giá trị còn lại. Nguồn của chúng tôi không cho độ bất định của từng giá trị. Nếu bạn muốn đi tiếp, hãy lấy thêm mười nguyên tử nữa từ trang nguồn và vẽ chúng bằng một dấu khác. Chúng có theo cùng một đường thẳng không?

## Hãy đổi một điều

- *Các phân tử.* Danh sách của nguồn có 1,710 Å³ với N₂ và 1,100 Å³ với một nguyên tử N, 0,787 Å³ với H₂ và 0,667 Å³ với H. Một phân tử có mềm bằng hai nguyên tử của nó cộng lại không? Liên kết làm nó thay đổi theo chiều nào? Hãy đưa ra một lí do bằng các khoảng chênh.
- *Mỗi lần một electron.* Ion He⁺ có một electron và $Z = 2$. Mọi chiều dài của nó bằng một nửa của hydrogen, và mọi năng lượng của nó lớn gấp bốn. Độ phân cực hoá của nó là bao nhiêu? ($\tfrac92/16 = 0{,}28\,a_0^3$.) Hãy so nó với một nửa giá trị của helium, và nói xem điều đó cho bạn biết gì về lực đẩy giữa hai electron.
