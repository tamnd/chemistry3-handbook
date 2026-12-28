---
title: Hãy cân diện tích
source: content/P6-statistical-thermodynamics/10-when-molecules-feel-each-other/06-how-many-squares-is-the-pull.md
source_hash: a71a39fd
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các số ô ở dưới đây đến từ một chương trình. Nếu bạn làm bài này, hãy cho chúng tôi biết bạn mất bao lâu.

Một chương trình đã cộng các lớp của argon giúp chúng ta. Bạn tự làm được việc ấy bằng bút chì. Bài thực hành tốn một trang giấy in và chừng 20 phút, theo ước lượng của chính chúng tôi.

::: lab lab:vir-weigh-the-area (Lực hút bằng bao nhiêu ô?) {kind=home kit=kitchen materials="paper 2 piece"}

Bạn cần @fig:vir-squares in ra giấy và một cây bút chì. Bạn chỉ đếm, nên không phải cắt gì cả.

::: safety {}

- **Mép giấy cứa được tay.** Hãy cầm góc tờ giấy mà nhấc lên, và đừng miết ngón tay dọc theo mép.
- **Bút chì:** đặt xuống khi đứng dậy. Không ngậm trong miệng. Để xa trẻ nhỏ.
- **Sàn nhà:** tờ giấy trên sàn nhẵn rất trơn. Hãy nhặt lên ngay.
- **Mắt:** ở đây không cần kính bảo hộ. Hãy ngồi chỗ đủ sáng.
- **Dọn dẹp:** bỏ các tờ giấy vào thùng rác, hoặc vào chỗ gom giấy vụn.
- **Khi cần giúp:** với vết đứt nhỏ, hãy để dưới vòi nước chảy rồi băng lại. Khi khẩn cấp thì gọi ngay số cấp cứu. **Nếu có chuyện không ổn, hãy gọi trung tâm chống độc hoặc số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113.** Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số vào đây trước khi bắt đầu: ____________.

:::

1. Hãy nhìn hình trên của @fig:vir-squares. Hình này là ở 300 K. Trước hết hãy đoán: cái hố lớn hơn, hay ngọn đồi lớn hơn?
2. Đếm các ô nằm giữa vạch số không và cái hố. Chấm một chấm vào mỗi ô nguyên. Với những ô bị đồ thị cắt ngang, hãy ghép hai ô lại thành khoảng một ô.
3. Làm như thế với ngọn đồi.
4. Hình vẽ dừng ở 1,0 nm, nhưng ngọn đồi thì không. Cái đuôi của nó còn đi tiếp, thấp đến mức không thấy được. Hãy thêm 5 ô cho nó.
5. Lấy cái hố trừ đi ngọn đồi. Kết quả có dấu.
6. Mỗi ô là 0,757 cm³/mol. Hãy nhân lên. Đó là $B(T)$ của bạn.
7. Bây giờ đến hình dưới, ở 700 K. Hãy làm lại một lần nữa. Ở đây cái đuôi có 2 ô.

:::

::: figure fig:vir-squares {fig=p6-10-lab-count-squares width=1}
Hai tờ giấy của bài thực hành: $f(r)\,r^2$ của argon trên giấy kẻ ô, ở 300 K và ở 700 K. Mỗi ô rộng 0,02 nm và cao 0,01 nm².
:::

## Bạn sẽ thấy gì {#sec:vir-squares-result}

Hãy đếm xong phần của mình rồi mới đọc tiếp.

| | 300 K | 700 K |
| ------------------------------ | ----: | ----: |
| số ô của cái hố | 61 | 56 |
| số ô của ngọn đồi đến 1,0 nm | 77 | 31 |
| số ô của cái đuôi | 5 | 2 |
| cái hố trừ ngọn đồi | −21 | 23 |
| $B(T)$, cm³/mol | −16 | 17 |
| $B(T)$ của bảng số | −15,2 | 15,1 |

Table: Phép đếm của một chương trình cộng những dải hẹp, làm tròn đến ô nguyên.

*Con số 0,757 từ đâu ra?* Thừa số đứng trước tích phân của @eq:vir-b-of-t là $2\pi N_\mathrm{A}$. Mỗi ô có diện tích $0{,}02\times0{,}01 = 2\times10^{-4}$ nm³. Nhân hai con số với nhau, rồi đổi nm³ ra cm³.

*Phép đếm của bạn tốt đến đâu?* Nếu bạn sai hai ô ở mỗi diện tích thì hiệu của chúng có thể sai bốn ô, tức là 3 cm³/mol. Trên tờ thứ nhất, cái hố và ngọn đồi đều lớn, còn bạn đi tìm hiệu nhỏ của chúng. Ai cân một con tàu khi có thuyền trưởng rồi khi không có, để biết thuyền trưởng nặng bao nhiêu, cũng gặp đúng nỗi khổ ấy.

## Thay đổi một điều {#sec:vir-squares-change}

Nếu bạn quên cái đuôi thì sao? Trên tờ thứ nhất, bạn mất 5 ô, và $B(T)$ ra −12. Cái đuôi là phần lực hút mà bạn không thấy được trong hình. Nhưng một lớp ở 1,5 nm có nhiều chỗ gấp mười bốn lần một lớp ở 0,4 nm. *Nhiều lực hút yếu cộng lại cũng thành một lực hút.*
