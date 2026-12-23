---
title: Tóm tắt
source: content/F1-mathematics-for-chemists/09-matrices-and-eigenvalues/summary.md
source_hash: de555629
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai liên kết bằng nhau, và hai con số trong bảng: 1333 và 2349 cm⁻¹. Con số thứ hai từ đâu mà có? Mỗi con số là của một chuyển động của cả phân tử, và hai chuyển động ấy là hai mũi tên mà một bảng số nhỏ giữ nguyên hướng. @fig:eig-chapter-map đặt bốn bảng của chương này cạnh nhau. Câu hỏi cho chúng lúc nào cũng như nhau. *Những mũi tên nào giữ nguyên hướng?*

::: figure fig:eig-chapter-map {fig=f1-09-chapter-map width=1}
Bốn bảng, hai hướng mà mỗi bảng giữ nguyên, và ý nghĩa của giá trị riêng. Chỉ các bảng đối xứng mới có góc vuông.
:::

- *Ma trận là một cái máy.* Nó nhận một mũi tên và cho một mũi tên. Các cột của nó là những gì mà (1; 0) và (0; 1) trở thành, và mọi điều khác suy ra từ đó (@def:eig-matrix).
- *Hai cái máy nối tiếp nhau* là một cái máy, và bước làm trước đứng bên phải. Thứ tự là quan trọng (@def:eig-product).
- *Những hướng giữ nguyên.* Một vectơ riêng chỉ nhận thêm một thừa số, và thừa số ấy là giá trị riêng của nó (@def:eig-value). Muốn tìm bằng tay, hãy dùng tổng và tích của các giá trị riêng, rồi một hàng để tìm mũi tên, và sau đó cho mũi tên đi qua ma trận để thử.
- *Tách, nhân, cộng.* Hãy viết điểm xuất phát thành tổng của những mũi tên giữ nguyên hướng. Khi ấy mỗi phần đi tiếp một cách độc lập, và nhiều bước cũng dễ như một bước.
- *Dao động.* Trong một mode chuẩn, mọi phần dao động với cùng một tần số (@def:eig-mode). Hai liên kết bằng nhau có chung một nguyên tử thì có một dao động kéo dãn đối xứng và một dao động kéo dãn phản đối xứng.
- *Phản ứng.* Các giá trị riêng là những nhịp độ với dấu trừ, và số không là trạng thái đứng yên. Phần gần không nhất tắt sau cùng và quyết định đoạn cuối.
- *Orbital.* Sự ghép đẩy hai mức ra xa nhau, và trung bình giữ nguyên. Năng lượng của hai orbital càng gần nhau thì chúng chia phần càng đều.
- *Các bảng đối xứng* có đủ mọi hướng, vuông góc với nhau. Khi ấy mỗi phần của điểm xuất phát là một cái bóng, và tính riêng được (@thm:eig-spectral).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------------ | ------------ | ------------------------------ |
| $\mathsf{M}\mathbf{v} = \lambda\mathbf{v}$ | @eq:eig-value | $\mathbf{v}$ không phải là mũi tên không |
| $\lambda^2 - (a + d)\lambda + (ad - bc) = 0$ | @eq:eig-quadratic | hai hàng và hai cột |
| $\omega_\mathrm{s}^2 = k/m_\mathrm{O}$, còn $\omega_\mathrm{a}^2$ có thêm $2/m_\mathrm{C}$ | @eq:eig-co2-modes | các bước nhỏ trên một đường thẳng, hai liên kết bằng nhau, chỉ ghép qua nguyên tử chung |
| [B] trong A → B → C | @eq:eig-chain-b | bậc một, lúc đầu là A tinh khiết, $k_1$ khác $k_2$ |
| hai mức từ hai mức | @eq:eig-levels | một sự ghép, và bỏ qua sự chồng lên nhau |
| phần = cái bóng | @eq:eig-shadow | ma trận đối xứng |
| $x_j = 2\cos\bigl(j\pi/(n + 1)\bigr)$ | @eq:eig-long-chain | $n$ orbital bằng nhau thành hàng, và chỉ những orbital kề nhau mới ghép |

Dòng thứ nhất, thứ hai và thứ sáu là toán học. Ở các dòng khác, cái bảng đến từ hoá học, và nó chỉ tốt bằng ý nghĩ đứng sau nó. Các lò xo của $\ce{CO2}$ lệch 9 phần trăm, dù phép tính đại số đúng hết.

## Các kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\mathsf{M}$ | một ma trận; các con số của nó có thể có đơn vị | @sec:eig-columns |
| $\lambda$ | giá trị riêng, cùng đơn vị với các con số trong ma trận | @sec:eig-stay |
| $\omega_0^2$, $\kappa$ | lực kéo của Trái Đất và lực kéo của sợi dây, s⁻² | @sec:eig-sum |
| $s_1$, $s_2$ | liên kết dài hơn bình thường bao nhiêu, m | @sec:eig-co2 |
| $k$ | trong Mục 9.3 là độ cứng của một liên kết, N/m; trong Mục 9.4 là một hằng số tốc độ, min⁻¹ | @sec:eig-co2, @sec:eig-rate-table |
| $\tilde\nu$ | số sóng, cm⁻¹ | @sec:eig-test |
| $\beta$ | sự ghép của hai orbital, một năng lượng; với glucose thì chỉ là một cái tên | @sec:eig-levels |
| $x$ | mức của một chuỗi, đếm từ $E_0$ theo đơn vị $\beta$ | @sec:eig-chains |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, một ngày sau hôm nay. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Trong một ma trận, bạn thấy mũi tên (0; 1) trở thành gì ở chỗ nào? (@sec:eig-columns)
2. Các hàng là (2; 1) và (1; 2). Hãy tìm cả hai mũi tên giữ nguyên hướng, rồi thử chúng. (@sec:eig-way)
3. Hai con lắc bằng nhau treo trên một sợi dây, và một con được kéo ra rồi thả. Vì sao dao động của nó sang con kia rồi trở về? (@sec:eig-beats)
4. Với một cái bình có mười chất, bạn biết mọi giá trị riêng. Giá trị nào cho bạn biết khi nào nên quay lại? (@sec:eig-fast-dies)
5. Bốn electron và hai mức bằng nhau: vì sao năng lượng không giảm chút nào? (@sec:eig-equal)
6. Khi nào bạn được tìm các phần của một điểm xuất phát bằng cái bóng, và khi nào phải giải các phương trình? (@sec:eig-shadows)
