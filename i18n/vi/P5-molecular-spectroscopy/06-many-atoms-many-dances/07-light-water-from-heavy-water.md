---
title: Nước nhẹ từ nước nặng
source: content/P5-molecular-spectroscopy/06-many-atoms-many-dances/07-light-water-from-heavy-water.md
source_hash: cd5aa30a
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chín vạch là số đo. Mọi con số khác do chúng tôi tính ra. Chưa có bạn đọc nào làm bài thực hành này.

## Câu hỏi

Trong @sec:nmd-turn-the-page, chúng ta đi từ nước nhẹ sang nước nặng. Bây giờ bạn đi chiều ngược lại. Lấy ba vạch của $\ce{D2O}$, tìm các lò xo, và báo trước ba vạch của $\ce{H2O}$. Đến lúc này bạn đã biết các vạch ấy. Điều bạn chưa biết là dự báo của bạn sẽ lệch về phía nào.

Hãy nghĩ đến @sec:nmd-one-percent và viết ra: Ba dự báo của tôi sẽ quá ______ khoảng ______ phần trăm.

::: lab lab:nmd-foretell-light-water (Lò xo từ D, vạch cho H) {kind=data data=water-light-and-heavy}

Bạn cần một cây bút chì và một máy tính bỏ túi. Công việc mất khoảng một tiếng. Việc 6 cần một máy tính có Python. Ở đây nước nặng chỉ là một hàng con số.

Ba vạch của $\ce{D2O}$ ở thể khí là 2671,46 (cùng nhịp); 1178,33 (uốn) và 2788,05 cm⁻¹ (ngược nhau) [@nistwatervib2026].

1. **Các bình phương.** Chia mỗi vạch cho 130,279 rồi bình phương. Bạn được $\lambda_1$, $\lambda_2$ và $\lambda_3$. Giữ năm chữ số.
2. **Lò xo đầu tiên.** Từ @eq:nmd-water với hàng cho D, tính $k - k_{12} = \lambda_3/b$.
3. **Hai lò xo kia.** Tính tích $pq = \lambda_1\lambda_2/2c$. Khi ấy $p$ đến từ tổng: $a\,p^2 - (\lambda_1 + \lambda_2)\,p + 2b\,(pq) = 0$. Lấy nghiệm lớn hơn, rồi tính $q$, sau đó tính $k$ và $k_{12}$.
4. **Dự báo.** Đưa các lò xo của bạn vào chính các phương trình ấy, với hàng cho H. Tính ba vạch của $\ce{H2O}$.
5. **Lật sang trang.** So với 3656,65; 1594,59 và 3755,79 cm⁻¹. Bạn lệch bao nhiêu phần trăm, và về phía nào?
6. **Mỗi thứ một nửa.** Với HDO không có công thức ngắn như thế. Hãy gõ chương trình này, với $k$, $k_{12}$ và $q$ của bạn ở dòng đặt số đầu tiên:

```python
import numpy as np
k, k12, q = 767.0, -9.4, 70.26
m1, m2, mO, c, s = 1.00783, 2.01410, 15.9949, np.cos(np.radians(104.5)), np.sin(np.radians(104.5))
F = np.array([[k, k12, 0], [k12, k, 0], [0, 0, q]])
G = np.array([[1/m1 + 1/mO, c/mO, -s/mO],
              [c/mO, 1/m2 + 1/mO, -s/mO],
              [-s/mO, -s/mO, 1/m1 + 1/m2 + 2*(1 - c)/mO]])
print(130.279 * np.sqrt(np.sort(np.linalg.eigvals(G @ F))))
```

Với các lò xo của nước nhẹ, đang nằm sẵn trong đó, nó in ra 1395, 2697 và 3709. Với các lò xo của bạn, nó in ra gì? Số nào trong ba số của bạn là tốt nhất, và vì sao lại đúng là số ấy?

:::

Bảng $\mathbf G$ trong chương trình là bảng khối lượng, viết cho hai liên kết và cái góc chứ không phải cho chín hướng của các nguyên tử. Nó làm việc của $\mathbf M^{-1}$ trong @law:nmd-secular.

## Chúng tôi tìm thấy gì

Hãy làm phần của bạn trước.

| | Lò xo từ $\ce{H2O}$ | Lò xo từ $\ce{D2O}$ |
| --- | ---: | ---: |
| $k$, N/m | 767,0 | 784,3 |
| $k_{12}$, N/m | −9,4 | −12,7 |
| $q$, N/m | 70,26 | 72,23 |
| $k_\theta$, aJ/rad² | 0,645 | 0,663 |

Trên đường đi, bạn đã phải gặp $\lambda$ = 420,5; 81,8 và 458,0, cùng $pq$ = 55 733.

| Vạch của $\ce{H2O}$ | Dự báo | Đo được | Lệch |
| --- | ---: | ---: | ---: |
| cùng nhịp | 3690,4 | 3656,65 | +0,9 % |
| uốn | 1616,7 | 1594,59 | +1,4 % |
| ngược nhau | 3805,1 | 3755,79 | +1,3 % |

@fig:nmd-lab-lines cho thấy các vạch đo được của cả hai.

::: figure fig:nmd-lab-lines {fig=p5-06-data-steam-and-heavy-steam width=1}
Ba vạch của nước nhẹ và của nước nặng [@nistwatervib2026] cùng các độ mạnh của nước nhẹ [@cccbdbfundamentals2022]. Với nước nặng, nguồn của chúng tôi không có độ mạnh, nên các vạch của nó được vẽ cao bằng nhau.
:::

**Dữ liệu nói gì.** Bây giờ cả ba đều quá *cao*. Nước nặng có lò xo cứng hơn, hay có vẻ như thế. Nhưng các electron vẫn như cũ, nên thung lũng thật cũng vẫn như cũ. Khác nhau là ở liên kết đã mệt: H đung đưa xa hơn và cảm thấy phần mệt nhiều hơn. Lò xo lấy từ một vạch như thế là số trung bình trên quãng đường nguyên tử đi, chứ không phải là tính chất của đáy thung lũng.

**Phân tử mỗi thứ một nửa.** Với các lò xo của $\ce{D2O}$, chúng tôi được 1414, 2727 và 3751 cm⁻¹. Người ta tìm thấy 1402,20; 2726,73 và 3707,47. Vạch O-D đúng đến một phần mười nghìn, còn vạch O-H cao hơn 1,2 phần trăm. Với các lò xo của $\ce{H2O}$ thì ngược lại: vạch O-H đúng, còn vạch O-D thấp hơn 1,1 phần trăm. Mỗi lò xo quen với nguyên tử đã làm ra nó.

**Điều mà dữ liệu không nói.** Ba vạch và ba lò xo thì lúc nào cũng khớp. Mô hình tốt hay không, điều đó chỉ thấy được từ những vạch được báo trước. Và không có gì ở đây cho bạn biết *vì sao* một liên kết có 767 chứ không phải 500 N/m. Đó là câu hỏi cho các electron, ở Q6.

**Thay đổi một điều.** Lấy trung bình của hai bộ lò xo, và báo trước cả chín vạch. Bây giờ sai lệch lớn nhất của bạn là bao nhiêu? (Chúng tôi được 0,7 phần trăm.)
