---
title: Một dòng số liệu
source: content/M1-polymer-chemistry/11-metals-that-knit/06-one-line-of-data.md
source_hash: 2f819702
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các phép tính dưới đây đến từ một chương trình. Chưa ai làm bài thực hành này bằng giấy và bút chì giúp chúng tôi.

## Câu hỏi {#sec:tac-data-lab}

Bạn nhận một dòng số từ một bảng, và bạn nói ai đã dựng nên mạch. Rồi chính bạn dựng một mạch bằng đồng xu, và đưa nó qua cùng phép thử ấy. Bạn cần giấy, một cây bút chì, một đồng xu và bốn mươi lăm phút.

Hai dòng lấy từ Bảng 1 và Bảng 2 của bài báo năm 2023 [@barranco2023]. Cả hai chất dẻo được làm ở một loại tâm kim loại, L với một chất xúc tác và H với một chất khác. Các phần là diện tích các vạch trong phổ cộng hưởng từ.

::: figure fig:tac-lab-table {fig=m1-11-datalab-table width=1}
Bảng để điền. Các phần là số đo, tính bằng phần trăm. Các cột trống dành cho bạn.
:::

::: lab lab:tac-who-decides (Ai quyết định?) {kind=data data=polypropylene-hands}

Ở đây không có chất nào, chỉ có các con số, giấy và một đồng xu.

1. *Hãy nhìn.* Cộng $mm$, $mr$ và $rr$ cho mỗi mẫu. Bạn có được 100 không? Điều này cho bạn biết gì về chữ số cuối cùng?
2. *Hãy đoán.* Trước khi tính: hai mẫu có cùng một người phân xử không?
3. *Hãy thử.* Tính $2\,rr/mr$ và $4\,mm\,rr/mr^2$ cho cả hai.
4. *Tìm tâm.* Tính $\sigma$ từ $mm$ với @eq:tac-sigma.
5. *Dự báo.* Tính $mmmm$ từ $\sigma$ với @eq:tac-pentad và so với phần đo được.
6. *Lay thử nó.* Đổi $rr$ của mẫu L đi nửa điểm, lên rồi xuống. Phép thử thứ nhất dịch đi bao xa?
7. *Dựng mạch của bạn.* Tung một đồng xu 21 lần và vẽ một chiếc lược: mặt ngửa thì lên, mặt sấp thì xuống. Viết 20 chữ ở dưới, và đếm 19 khúc ba.
8. *Thử mạch của bạn* theo cùng cách ấy. Cả hai phép thử có bằng 1 không? Chúng có phải bằng 1 không?
9. *Hãy phân xử.* Viết một câu về L, một câu về H và một câu về mạch của chính bạn. Rồi mới đọc tiếp.

:::

## Chúng tôi tìm thấy gì {#sec:tac-one-line}

Hãy tự làm phần của bạn trước.

| | L | H |
| --- | ---: | ---: |
| tổng của ba phần | 99,9 | 99,3 |
| $2\,rr/mr$ | 1,04 | 0,93 |
| $4\,mm\,rr/mr^2$ | 21 | 25 |
| $\sigma$ | 0,955 | 0,964 |
| $mmmm$, dự báo | 79,3 | 83,1 |
| $mmmm$, đo được | 78,6 | 82,7 |

*Trong cả hai, tâm quyết định.* Phép thử thứ nhất gần 1, còn phép thử thứ hai thì ở xa.

*Điều đó chắc đến đâu?* Nếu $rr$ của mẫu L là 3,9 hoặc 4,9 chứ không phải 4,4, phép thử thứ nhất cho 0,92 hoặc 1,15. Phép thử thứ hai cho 19 hoặc 24. Vậy giá trị chính xác của phép thử thứ nhất nói được ít, còn khoảng cách giữa hai phép thử nói lên tất cả. Các phần của H còn chẳng cộng lại được 100, nên nửa điểm là một ước đoán hợp lí cho sai số.

*Đồng xu.* Chương trình của chúng tôi tung cho 21 đơn vị và được 4 lần $mm$, 9 lần $mr$ và 6 lần $rr$. Các phép thử cho 1,33 và 1,19. Thế có phải là 1 không? Với 19 khúc thì không ai nói được. Rồi chương trình dựng một mạch 2002 đơn vị và được 549, 959 và 492. Bây giờ các phép thử cho 1,03 và 1,17. Ngay cả với 2000 khúc, một phép thử vẫn có thể lệch đi một phần sáu. Một phổ thì làm tốt hơn, vì nó đếm cùng lúc các khúc của mọi mạch trong ống. Sai số của nó đến từ cách đọc diện tích chứ không từ sự ngẫu nhiên.

Còn dự đoán của bạn? Trong các khúc năm của một mạch do đồng xu làm ra, cứ mười sáu khúc thì một khúc có mọi nhóm ở một phía. Trong chất dẻo của chiếc hộp, đó là chừng tám trong mười.
