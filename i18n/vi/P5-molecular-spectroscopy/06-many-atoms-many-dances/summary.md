---
title: Tóm tắt
source: content/P5-molecular-spectroscopy/06-many-atoms-many-dances/summary.md
source_hash: 5ae758a3
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn @fig:nmd-summary-map và che những chữ trên các mũi tên. Mũi tên nào cần một máy tính? Mũi tên nào cần một đồng vị thứ hai?

::: figure fig:nmd-summary-map {fig=p5-06-summary-map width=1}
Từ các nguyên tử đến các vạch, và từ các vạch trở về các lò xo. Trên mỗi mũi tên là thứ bạn cần cho nó.
:::

- *Điệu múa.* Một chuyển động giữ nguyên hình dạng thì có một nhịp, và ánh sáng tìm được nó. Có $3N - 6$ điệu múa, hoặc $3N - 5$ với một phân tử thẳng (@eq:nmd-count).
- *Sự ghép.* Hai liên kết có chung một nguyên tử thì cảm thấy nhau. Khi ấy hai nốt bằng nhau trở thành hai vạch (@def:nmd-coupling).
- *Hai cái bảng.* Bạn chỉ cần các lò xo và các khối lượng, và máy tính làm bước cuối (@law:nmd-secular).
- *Một dự báo.* Ba lò xo từ ba vạch không chứng minh gì. Sáu vạch của $\ce{D2O}$ và HDO mà chúng báo trước, trong vòng 1,4 phần trăm, chứng minh nhiều (@sec:nmd-turn-the-page).
- *Sai lệch của nó.* Dự báo gần như luôn lệch về cùng một phía, vì liên kết thật thì mệt dần và H cảm thấy điều đó nhiều hơn D (@ex:nmd-what-is-one-percent).
- *Hai mức gặp nhau.* Hai mức đẩy nhau ra xa. Điều quyết định là sự ghép lớn hơn hay nhỏ hơn khoảng cách của chúng (@law:nmd-two-that-meet).
- *Thừa một vạch.* Đó có thể là một cặp Fermi, như trong carbon dioxide, hoặc một cặp gồm hai chỗ bằng nhau, như trong ammonia (@sec:nmd-fermi, @sec:nmd-umbrella).
- *Các cái tên.* Những nhóm có H ở cuối và các liên kết đôi có một chỗ gần như của riêng mình. Dưới 1500 cm⁻¹, một vạch thuộc về cả phân tử (@sec:nmd-shared).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------------------ | ------------ | ------------------------------ |
| $3N - 6$ hoặc $3N - 5$ | @eq:nmd-count | một phân tử, tự do trong chất khí |
| $\det(\mathbf F - \omega^2\mathbf M) = 0$ | @eq:nmd-secular | các độ dịch chuyển nhỏ |
| $\tilde\nu = 130{,}28\sqrt\lambda$ | @eq:nmd-units | lò xo tính bằng N/m, khối lượng bằng u, kết quả bằng cm⁻¹ |
| $\lambda_1$, $\lambda_2$, $\lambda_3$ của nước | @eq:nmd-water | một phân tử gấp khúc có hai đầu bằng nhau, góc 104,5° |
| $d = \sqrt{\Delta^2 + 4w^2}$ | @eq:nmd-push | chỉ có hai mức gặp nhau |

Có ba điều đáng thuộc lòng. Nước có các vạch gần 1595, 3657 và 3756 cm⁻¹. Một liên kết O-H được để yên đứng ở 3707. Và khi chỉ có H chuyển động rồi H thành D, một vạch tụt theo thừa số 1,41, không bao giờ nhiều hơn.

## Những chỗ hay sai

| Người ta nói | Điều đúng |
| ------------------------------ | ------------------------------------------ |
| "Mỗi liên kết có vạch của nó." | Mỗi điệu múa có vạch của nó (@sec:nmd-one-line). |
| "Phân tử múa một điệu." | Mọi điệu diễn ra cùng lúc (@sec:nmd-all-at-once). |
| "Không có vạch, vậy không có điệu múa." | Điệu múa có thể tối với ánh sáng này (@sec:nmd-dark). |
| "Nhiều nguyên tử hơn, vạch mạnh hơn." | Nhiều nguyên tử hơn, nhiều vạch hơn (@sec:nmd-larger). |
| "Mô hình khớp cả ba vạch." | Ba lò xo thì luôn khớp ba vạch (@sec:nmd-turn-the-page). |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $N$ | số nguyên tử | @eq:nmd-count |
| $\nu_1$, $\nu_2$, $\nu_3$ | tên của các điệu múa: cùng nhịp, uốn, ngược nhau | @fig:nmd-dances |
| $\mathbf F$, $\mathbf M$ | bảng lò xo, N/m, và bảng khối lượng, u | @eq:nmd-secular |
| $\lambda$ | $\omega^2$ tính bằng (N/m)/u | @eq:nmd-units |
| $k$, $k_{12}$ | lò xo của một liên kết, và giữa hai liên kết, N/m | @fig:nmd-tables |
| $k_\theta$, $q$ | lò xo của góc, aJ/rad², và $k_\theta/R^2$, N/m | @eq:nmd-water |
| $a$, $b$, $c$ | những số chỉ chứa khối lượng và góc | @eq:nmd-abc |
| $\Delta$, $w$, $d$ | khoảng cách khi không có sự ghép, sự ghép, khoảng cách tìm thấy, cm⁻¹ | @eq:nmd-push |

## Sáu câu hỏi cho ngày mai

1. Nước có hai liên kết O-H bằng nhau và hai vạch cho chúng. Hãy nói vì sao trong một câu không có công thức.
2. Khi H thành D, các lò xo của một phân tử không để ý đến điều gì?
3. Một mô hình khớp mọi vạch đã dùng để làm ra nó. Bạn hỏi gì tiếp theo?
4. Khi nào hai điệu múa trộn mạnh vào nhau, và khi nào mỗi điệu giữ hình dạng riêng?
5. Một vạch đã tụt theo thừa số 1,5 sau khi thay H bằng D. Bạn nói gì về cái tên của nó?
6. Vì sao nửa phải của một phổ thì tốt để so sánh mà dở để đặt tên?
