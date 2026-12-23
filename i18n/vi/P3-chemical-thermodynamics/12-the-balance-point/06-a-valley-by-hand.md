---
title: Một thung lũng vẽ bằng tay
source: content/P3-chemical-thermodynamics/12-the-balance-point/06-a-valley-by-hand.md
source_hash: 6df6eccc
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần giấy kẻ ô, một cây bút chì và một máy tính bỏ túi có logarit. Ngoài những người viết sách, chưa có ai làm thử bài này, và chúng tôi đã tính các đáp số bằng một chương trình.

## Câu hỏi

Trong chương này bạn đã thấy cả chục thung lũng, và tất cả đều do máy tính vẽ. Bạn có tin rằng một đường thẳng và một sợi dây chùng cộng lại thì cho một điểm thấp nhất ở gần 12 phần trăm không? Bạn có thể tự tìm ra nó trong nửa tiếng. Và khi đã cộng các con số bằng tay một lần, bạn biết trong hai số hạng, cái nào thắng ở đâu.

::: lab lab:ext-bottom-by-hand (Cộng một vạch thẳng và một sợi dây chùng) {kind=activity materials=none}

Phản ứng là phản ứng của @ex:ext-uphill: A biến thành B, cả hai là khí lí tưởng ở 25 °C và 1 bar, và $\Delta G^\circ = \qty{+5.00}{kJ/mol}$. Tổng cho một mol là @eq:ext-valley, với $RT = \qty{2.479}{kJ/mol}$.

1. **Đoán.** Viết ra: bạn chờ điểm thấp nhất ở phần $x$ nào của B?
2. **Vạch thẳng.** Lập một bảng mười một hàng, $x = 0$; $0{,}1$; $0{,}2$ và cứ thế đến 1. Ở cột thứ hai, viết $5{,}00\,x$.
3. **Sợi dây.** Ở cột thứ ba, viết $2{,}479\,[x\ln x + (1-x)\ln(1-x)]$. Máy tính của bạn không chịu tính $\ln 0$. Hãy viết 0 cho cả hai đầu, và nói vì sao như thế là đúng. Trong chín giá trị còn lại, bạn phải tính bao nhiêu giá trị?
4. **Tổng.** Cộng hai cột lại ở cột thứ tư, đến ba chữ số sau dấu phẩy.
5. **Hình vẽ.** Lấy giấy, cho 10 cm ứng với $x$ từ 0 đến 1 và 2 cm ứng với mỗi kilôjun, như trong @fig:ext-lab-bottom-by-hand. Vẽ vạch thẳng, sợi dây và tổng.
6. **Điểm thấp nhất.** Đồ thị của bạn thấp nhất ở đâu đó giữa hai trong mười một điểm. Hãy thêm các hàng 0,05 và 0,15, rồi một hai hàng do bạn chọn. Cho biết vị trí kèm một khoảng trung thực.
7. **Độ dốc.** Đặt một cây thước áp vào đồ thị của bạn ở $x = 0{,}5$ rồi đọc độ dốc. Nó phải bằng bao nhiêu?
:::

::: figure fig:ext-lab-bottom-by-hand {fig=p3-12-lab-bottom-by-hand width=1}
Tờ giấy cho bài thực hành, có vạch thẳng và ba điểm của sợi dây. Các điểm khác và tổng là việc của bạn.
:::

## So sánh

Hãy tự làm phần của bạn trước.

| $x$ | vạch thẳng | sợi dây | tổng |
| ---- | ------ | ------ | ------ |
| 0 | 0 | 0 | 0 |
| 0,1 | 0,500 | −0,806 | −0,306 |
| 0,2 | 1,000 | −1,240 | −0,240 |
| 0,3 | 1,500 | −1,514 | −0,014 |
| 0,4 | 2,000 | −1,668 | +0,332 |
| 0,5 | 2,500 | −1,718 | +0,782 |
| 0,6 | 3,000 | −1,668 | +1,332 |
| 0,7 | 3,500 | −1,514 | +1,986 |
| 0,8 | 4,000 | −1,240 | +2,760 |
| 0,9 | 4,500 | −0,806 | +3,694 |
| 1 | 5,000 | 0 | +5,000 |

**Sợi dây.** Bạn cần năm giá trị, từ 0,1 đến 0,5. Nhìn từ hai đầu, sợi dây giống nhau, vì $x$ và $1-x$ đổi chỗ cho nhau. Hai đầu bằng 0 vì $x\ln x$ tiến đến không cùng với $x$: số phân tử ít đi một triệu lần thì thắng một logarit chỉ thấp hơn 14.

**Điểm thấp nhất.** Ở 0,05 tổng là −0,242, và ở 0,15 là −0,298. Với 0,12 bạn được −0,310, với 0,11 và 0,13 là −0,309 và −0,308. Vậy vị trí là 0,12, hơn kém 0,01. Công thức nói 0,117. Đáy thung lũng phẳng, và vì thế hình vẽ cho độ cao của nó rất tốt nhưng cho vị trí của nó thì kém.

**Độ dốc.** Ở chính giữa, sợi dây nằm ngang, nên độ dốc là độ dốc của vạch thẳng, 5 kJ cho một mol. Đó là @eq:ext-slope-ab với $\ln 1 = 0$. Từ bất cứ đồ thị nào như thế, bạn có thể đọc được $\Delta G^\circ$ bằng cách đặt một cây thước vào chính giữa.

## Thay đổi một điều

- Lấy $\Delta G^\circ = \qty{+2.00}{kJ/mol}$. Bạn chỉ cần tính lại các giá trị của đường thẳng. Bây giờ điểm thấp nhất ở đâu?
- Lấy −5,00 kJ/mol. Bạn có vẽ được đường cong này mà không cần phép cộng nào mới không?
- Giả sử xi lanh ở 1000 K, và cứ coi như $\Delta G^\circ$ vẫn là +5,00 kJ/mol. Sợi dây chùng xuống sâu gấp 3,35 lần. Điểm thấp nhất ra sao?

**Đáp số của chúng tôi.** Với +2,00, nó ở 0,31, và tổng ở đó là −0,91 kJ. Với −5,00, hình vẽ là ảnh trong gương của hình bạn có, nghiêng về phía bên kia: điểm thấp nhất ở 0,883, và nó nằm thấp hơn B tinh khiết 0,31 kJ. Ở 1000 K, nó ở 0,35. Hỗn hợp nóng hơn thì ít bận tâm đến đường thẳng hơn.
