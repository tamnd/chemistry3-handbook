---
title: Đọc cái vòng
source: content/O3-physical-organic-chemistry/13-dynamics-beyond-the-hill/07-read-the-ring.md
source_hash: 891f4dff
translator: agent:vi-2026-12
reviewed_by: ""
---

Bài thực hành này làm trên giấy. Hai năng lượng, bốn khối lượng và hai vòng tròn là tất cả những gì bạn cần để tìm ra một phân tử đã giữ lại bao nhiêu năng lượng.

## Từ một vòng tròn ra một năng lượng {#sec:dyn-circle-to-energy}

::: lab lab:dyn-read-the-ring (Bao nhiêu ở lại bên trong?) {kind=data data=iodide-ring}

Chưa có người nào làm bài thực hành này. Các kết quả dưới đây là do chúng tôi tự tính. Bạn cần một máy tính cầm tay, một cây bút chì và bốn mươi lăm phút. Bảng số được chép từ bài báo của nhóm đã dựng cái máy [@mikosch2010]. Máy ảnh chỉ đo các phần sáng. Các vòng tròn là những đường mà các tác giả *tính ra* từ các năng lượng và vẽ lên ảnh. Bán kính của chúng, cũng như mép của phần sáng, là do chúng tôi đọc trên bản in. Các tệp nằm trong `data/O3/iodide-ring`.

| | Lần gặp chậm | Lần gặp nhanh |
| --- | ---: | ---: |
| năng lượng của lần gặp | 0,39 eV | 1,90 eV |
| năng lượng mà phản ứng giải phóng | 0,55 eV | 0,55 eV |
| vòng tròn ngoài, đọc trên ảnh | 640 ± 20 m/s | 1040 ± 20 m/s |
| mép của phần sáng | 450 ± 50 m/s | |

Các khối lượng tính bằng g/mol là 35,45 cho Cl, 126,90 cho I, 141,94 cho $\ce{CH3I}$ và 50,49 cho $\ce{CH3Cl}$. Một electronvolt cho mỗi hạt ứng với 96,5 kJ/mol.

1. **Dự đoán.** Năng lượng của lần gặp nhanh lớn gấp năm lần của lần gặp chậm. Vòng tròn của nó có lớn gấp năm không? Viết ra tỉ số mà bạn đoán.
2. **Các khối lượng rút gọn.** Tính $\mu$ cho hai chất đầu và $\mu'$ cho hai sản phẩm.
3. **Các vòng tròn.** Tính tốc độ lớn nhất của iodide cho cả hai lần gặp bằng @eq:dyn-largest. So sánh với các vòng tròn mà chúng tôi đã đọc.
4. **Đi ngược lại.** Bây giờ hãy quên con số 0,55 eV. Lấy bán kính của mỗi vòng tròn cùng sai số của nó, và tính năng lượng mà phản ứng giải phóng. Đây là con đường của các tác giả đi ngược lại. Nó thử điều gì, và không thử điều gì?
5. **Mép sáng.** Trong lần gặp chậm, phần lớn các ion chậm hơn 450 m/s. Khi iodide có tốc độ này, bao nhiêu năng lượng ở lại trong chloromethane?
6. **Cái đốm.** Trong lần gặp nhanh, phần lớn các ion có khoảng 1000 m/s. Bao nhiêu năng lượng ở lại trong chloromethane?
7. **Phán quyết.** Mỗi con số loại bỏ mô hình nào trong hai mô hình của @sec:dyn-two-models?

:::

## Chúng tôi tìm được gì {#sec:dyn-ring-results}

Đây là các kết quả của chính chúng tôi. Hãy làm phần của bạn trước.

- *Phỏng đoán.* Tỉ số của hai vòng tròn là 1,6. Tốc độ tỉ lệ với căn của năng lượng, và năng lượng giải phóng được cộng vào cả hai. Căn của 2,45/0,94 là 1,61.
- *Các khối lượng.* $\mu = \qty{28.37}{g/mol}$ và $\mu' = \qty{36.12}{g/mol}$.
- *Các vòng tròn.* 638 và 1030 m/s. Chúng tôi đã đọc 640 và 1040, với sai số 20.
- *Trở lại năng lượng.* Ảnh chậm cho 0,56 ± 0,06 eV, và ảnh nhanh cho 0,60 ± 0,10 eV. Cả hai phù hợp với 0,55. Đây *không* phải là phép đo năng lượng thứ hai: các tác giả đã vẽ các vòng tròn từ chính năng lượng ấy. Nó thử cách chúng tôi đọc bản in và công thức của chúng tôi. Ảnh chậm cho sai số nhỏ hơn, vì ở đó năng lượng giải phóng là phần lớn hơn của tổng.
- *Mép sáng.* Ion có $(450/638)^2 = 0{,}50$ năng lượng dưới dạng chuyển động. Vậy một nửa ở lại bên trong, 0,47 eV hay 46 kJ/mol. Với mọi ion chậm hơn thì còn nhiều hơn.
- *Cái đốm.* Ion có $(1000/1030)^2 = 0{,}94$, nên 6 phần trăm ở lại bên trong, 0,14 eV.
- *Phán quyết.* Một nửa năng lượng trở lên ở bên trong, và mọi hướng như nhau: điều này loại bỏ cú đánh thẳng cho lần gặp chậm. Gần như tất cả năng lượng nằm trong chuyển động, và một hướng: điều này loại bỏ cặp dính nhau cho phần lớn các lần gặp nhanh.

**Số liệu không cho biết điều gì.** Chỉ các phần sáng là đo được, còn vòng tròn là tính ra. Số liệu không nói năng lượng được giữ *dưới dạng nào*, chuyển động quay hay dao động. Chúng không cho thấy các nguyên tử. Và chúng không nói chuyện gì xảy ra trong một cái bình ấm có dung môi, nơi không ai có hướng nào cả.

*Các con số tốt đến đâu?* Chúng tôi đã đọc các vòng tròn trên ảnh bằng một cái thước, và mép sáng không có ranh giới rõ. Nếu bạn đặt nó ở 400 hoặc ở 500 m/s, phần ở lại bên trong là 61 hoặc 39 phần trăm. Điều này có làm bạn đổi phán quyết không?
