---
title: Một hàng điểm nóng chảy
source: content/M2-solid-state-chemistry/07-from-molecule-to-band/08-the-melting-row.md
source_hash: 9dc60a7d
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một cây bút chì, một tờ giấy kẻ ô và một máy tính bỏ túi có phím sin.

## Câu hỏi {#sec:rtb-melting-question}

Một vùng đầy một nửa giải thích được bao nhiêu phần của ngọn đồi các điểm nóng chảy: tất cả, khoảng một nửa, hay không chút nào? Tôi nghĩ sẽ là ______.

::: lab lab:rtb-melting-row (Một hàng điểm nóng chảy) {kind=data data=M2/melting-row}

**Các con số lấy từ đâu.** Robie và Hemingway ở Cục Khảo sát Địa chất Hoa Kỳ đã thu thập tính chất của các khoáng vật và nguyên tố, và bảng của họ cho điểm nóng chảy của mỗi kim loại ở trang của kim loại ấy [@robie1995]. Không có trang nào cho scandium. Chúng tôi để trống chỗ của nó và không lấy con số từ nơi khác.

| Kim loại | Electron ngoài | Điểm nóng chảy / K |
| --- | ---: | ---: |
| K | 1 | 336,4 |
| Ca | 2 | 1115 |
| Sc | 3 |  |
| Ti | 4 | 1939 |
| V | 5 | 2175 |
| Cr | 6 | 2130 |
| Mn | 7 | 1517 |
| Fe | 8 | 1809 |
| Co | 9 | 1768 |
| Ni | 10 | 1728 |
| Cu | 11 | 1357,8 |
| Zn | 12 | 692,7 |

**Phần của bạn.**

1. **Vẽ.** Đặt các điểm nóng chảy theo số electron ngoài. Đừng xem @fig:rtb-melting trước.
2. **Đỉnh đồi.** Ngọn đồi cao nhất ở đâu? Sáu orbital ở mỗi nguyên tử, một s và năm d, có 12 chỗ. Với bao nhiêu electron thì một vùng như thế đầy một nửa?
3. **Hai sườn.** Nếu chỉ số electron là quan trọng thì kim loại có $n$ electron và kim loại có $12 - n$ electron phải nóng chảy ở cùng một nhiệt độ. Hãy so K với Cu, Ca với Ni, Ti với Fe, V với Mn.
4. **Một đường cong cho mô hình.** Trong @der:rtb-gain, phần lợi đi theo một hàm sin. Hãy lấy $T = 2130\ \text{K} \cdot \sin(15° \cdot n)$. Vẫn là hàm sin ấy, kéo dài ra cho đủ 12 electron và đặt cho khớp với điểm nóng chảy của chromium. Tính nó cho cả mười hai chỗ, và vẽ vào hình của bạn.
5. **Phần còn lại.** Lấy các giá trị đo được trừ đi đường cong. Đường cong cao quá ở đâu, và thấp quá ở đâu?
6. **Quyết định.** Viết mỗi thứ một câu: vùng đầy một nửa giải thích được gì, và không giải thích được gì.
:::

## So sánh {#sec:rtb-melting-compare}

*Bước 2.* Nó cao nhất ở vanadium, với 5 electron, và chromium với 6 electron chỉ thấp hơn 45 K. Đầy một nửa là ở 6. Hai điều khớp nhau.

*Bước 3.* Ở đây thì không khớp lắm.

| Cặp | Bên trái / K | Bên phải / K |
| --- | ---: | ---: |
| K, Cu | 336,4 | 1357,8 |
| Ca, Ni | 1115 | 1728 |
| Ti, Fe | 1939 | 1809 |
| V, Mn | 2175 | 1517 |

Hai cặp gần giữa thì sát nhau, hay không lệch quá nhiều. Ở hai đầu, sườn phải của ngọn đồi nằm cao hơn hẳn.

*Bước 4 và 5.*

| Kim loại | Đường cong / K | Đo được trừ đường cong / K |
| --- | ---: | ---: |
| K | 551 | −215 |
| Ca | 1065 | +50 |
| Ti | 1845 | +94 |
| V | 2057 | +118 |
| Cr | 2130 | 0 |
| Mn | 2057 | −540 |
| Fe | 1845 | −36 |
| Co | 1506 | +262 |
| Ni | 1065 | +663 |
| Cu | 551 | +807 |
| Zn | 0 | +693 |

*Bước 6.* Đây là câu trả lời của chúng tôi, và câu của bạn có thể khác. Hình ảnh này giải thích được rằng *có* một ngọn đồi, rằng đỉnh của nó ở giữa, và rằng kali thấp như vậy. Sườn trái đi theo đường cong, lệch trong khoảng 200 K. Nó không giải thích được chỗ lõm ở manganese, và nó sai ở bên phải. Một vùng đầy không được lợi gì, vậy đáng lẽ kẽm không thể là chất rắn chắc. Nhưng kẽm là một kim loại rắn mà bạn cầm được trong tay.

Vì sao nó sai ở đó? Mô hình nói rằng cả mười hai chỗ thuộc về một vùng với một loại mối nối. Trong kim loại thật, các orbital d co lại từ trái sang phải và xuống thấp hơn các orbital kia, nên những electron cuối cùng của đồng và kẽm nằm trong các vùng rộng hơn, gồm những orbital s và p. Các vùng ấy chạy lấn vào nhau. Chương 8 dùng magnesium (magie) để cho thấy điều đó dẫn đến gì.

## Các con số này không làm được gì {#sec:rtb-melting-limits}

Điểm nóng chảy so một chất rắn với *chất lỏng* của nó. Kim loại lỏng cũng do chính những electron ấy giữ lại, nên điểm nóng chảy cao chỉ là một nhân chứng cho một chất rắn chắc, chứ không phải là phép đo độ chắc. Nhiệt cần để tách một chất rắn ra thành từng nguyên tử sẽ là nhân chứng tốt hơn.

Và chính chúng tôi đã chọn thang của đường cong, ở chromium. Chỉ có hình dạng của nó là đến từ vùng.
