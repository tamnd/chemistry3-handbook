---
title: Leo cái thang của Henry
source: content/E2-environmental-chemistry/02-will-it-move-will-it-last/08-climb-the-ladder-of-henry.md
source_hash: 12de7403
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là một bài thực hành trên giấy. Các con số do nhiều người đo trong nhiều năm, và Rolf Sander đã tập hợp lại [@sander2023]. Bạn biến mười lăm con số trong đó thành một cái thang, rồi nói trước xem mưa gặp mỗi chất khí ở đâu.

::: lab lab:mvl-henry-ladder (Mười lăm chất khí và cơn mưa) {kind=data data=henry-constants}

Bạn cần cái bảng, một máy tính bỏ túi, giấy kẻ ô và một giờ. Hằng số $K_\mathrm{H}$ là nồng độ trong nước chia cho áp suất trong không khí, ở 25 °C. Cột bên phải nói hằng số thay đổi theo nhiệt độ thế nào: ở nhiệt độ $T$, giá trị là $K_\mathrm{H}\,\mathrm{e}^{B\,(1/T - 1/298)}$. Mười lăm chất này là một phần của tập tin có 26 dòng, `data/E2/henry-constants`.

| Chất khí | Công thức | $K_\mathrm{H}$ theo mol/(m³ Pa) | $B$ theo K |
| --- | --- | ---: | ---: |
| oxygen | $\ce{O2}$ | $1{,}3\times 10^{-5}$ | 1500 |
| methane | $\ce{CH4}$ | $1{,}4\times 10^{-5}$ | 1600 |
| nitrogen monoxide | $\ce{NO}$ | $1{,}9\times 10^{-5}$ | 1600 |
| ozone | $\ce{O3}$ | $1{,}0\times 10^{-4}$ | 2800 |
| dinitrogen monoxide | $\ce{N2O}$ | $2{,}4\times 10^{-4}$ | 2600 |
| carbon dioxide | $\ce{CO2}$ | $3{,}4\times 10^{-4}$ | 2300 |
| thuỷ ngân | $\ce{Hg}$ | $1{,}3\times 10^{-3}$ | 2600 |
| benzene | $\ce{C6H6}$ | $1{,}8\times 10^{-3}$ | 3800 |
| sulfur dioxide | $\ce{SO2}$ | $1{,}3\times 10^{-2}$ | 2900 |
| propanone | $\ce{C3H6O}$ | 0,27 | 5500 |
| ammonia | $\ce{NH3}$ | 0,59 | 4200 |
| ethanol | $\ce{C2H6O}$ | 1,9 | 6400 |
| ethanoic acid | $\ce{C2H4O2}$ | 40 | 6200 |
| hydrogen peroxide | $\ce{H2O2}$ | 860 | 7300 |
| nitric acid | $\ce{HNO3}$ | 2100 | 8700 |

1. **Dự đoán.** Che các con số lại. Chia mười lăm công thức thành ba nhóm: "rời nước", "ở lại trong nước" và "cả hai". Chỉ dựa vào cấu trúc. Rồi mở ra xem.
2. **Phép tính.** Với mỗi chất, tính $K_\mathrm{aw} = 1/(K_\mathrm{H}RT)$, với $RT = 2479$ J/mol. Rồi lấy logarit.
3. **Cái thang.** Hãy vẽ một cái: một trục từ $-7$ đến 2 cho $\log K_\mathrm{aw}$, và ở mỗi giá trị một vạch kèm công thức. So với @fig:mvl-kaw-ladder.
4. **Đám mây.** Với 0,5 mL nước trong một mét khối, phần nằm trong giọt nước là một nửa khi $K_\mathrm{aw} = 5\times 10^{-7}$. Hãy đánh dấu chỗ này. Những chất khí nào nằm bên trái nó?
5. **Một mức nhẹ hơn.** Đánh dấu chỗ mà đám mây lấy đi một phần trăm. Chất khí nào nằm giữa hai dấu?
6. **Các nhóm.** Trong mười lăm chất, những chất nào có nhóm OH? Chúng nằm ở đâu? Trong các phân tử không có nhóm OH, phân tử nào nằm xa nhất về bên trái, và vì sao lại ở đó?
7. **Cái lạnh.** Tính $K_\mathrm{aw}$ của oxygen và của ethanol ở 5 °C. Chất nào thay đổi nhiều hơn? Đừng quên rằng $T$ có mặt hai lần trong công thức.
8. **Chỗ cái thang nói sai.** Ba trong mười lăm chất phản ứng với nước và cho ra ion. Với những chất khí nào thì mưa lấy vào nhiều hơn mức mà cái thang của bạn nói?

:::

## Chúng tôi tìm thấy gì

Đây là kết quả của chính chúng tôi, tính từ cái bảng. Hãy tự làm trước.

- *Cái thang.* $\log K_\mathrm{aw}$ là 1,5 với oxygen và methane; 1,3 với nitrogen monoxide; 0,6 với ozone; 0,2 với dinitrogen monoxide; 0,1 với carbon dioxide; $-0{,}5$ với thuỷ ngân; $-0{,}7$ với benzene và $-1{,}5$ với sulfur dioxide. Rồi đến một khoảng trống. Tiếp theo là $-2{,}8$ với propanone; $-3{,}2$ với ammonia; $-3{,}7$ với ethanol; $-5{,}0$ với ethanoic acid; $-6{,}3$ với hydrogen peroxide và $-6{,}7$ với nitric acid.
- *Đám mây.* Bên trái dấu một nửa có hai chất: hydrogen peroxide với 52 phần trăm nằm trong giọt nước, và nitric acid với 72 phần trăm. Dấu một phần trăm nằm ở $K_\mathrm{aw} = 5\times 10^{-5}$. Giữa hai dấu là ethanoic acid với 4,7 phần trăm.
- *Các nhóm.* Ethanol, ethanoic acid, hydrogen peroxide và nitric acid có nhóm OH, và đó là bốn chất cuối cùng. Kế đến là ammonia. Ammonia có ba liên kết N-H và một cặp electron nhận được liên kết hydrogen.
- *Cái lạnh.* Từ 25 xuống 5 °C, tỉ số của oxygen giảm từ 31 còn 23. Tỉ số của ethanol giảm từ $2{,}1\times 10^{-4}$ còn $0{,}49\times 10^{-4}$. Chất thứ nhất mất một phần tư, chất thứ hai mất hơn ba phần tư.
- *Các ion.* Ammonia, sulfur dioxide và nitric acid. Với ba chất này, mưa giữ nhiều hơn mức cái thang nói. Carbon dioxide cũng vậy, nhưng trong nước mưa, vốn hơi có tính acid, thì hầu như không đáng kể. Ethanoic acid cũng vậy, khi giọt nước không quá acid.

**Số liệu loại bỏ điều gì.** "Khí nặng bị rửa trôi trước." Thuỷ ngân nặng 200 gam một mol mà lại nằm bên phải benzene. Ammonia chỉ có 17 gam mà nằm mãi về bên trái.

**Số liệu không nói điều gì.** Một giọt nước lấy chất khí vào *nhanh* đến đâu. Cái thang nói cuối cùng ra sao, còn giọt mưa thì chỉ rơi trong vài phút.

*Các con số tốt đến đâu?* Với những chất khí đơn giản, các phòng thí nghiệm khác nhau khớp nhau trong vòng vài phần trăm. Với phân tử lớn thì không. Với DDT, các hằng số đo được trong bộ sưu tập đi từ 0,77 đến 1,2 mol/(m³ Pa), còn một bài tổng quan cũ hơn ghi 0,19. Trên cái thang, giá trị nhỏ nhất và giá trị lớn nhất trong số đó cách nhau tám phần mười của một bậc. Với câu hỏi mưa gặp chất ấy ở đâu, như thế là đủ gần.
