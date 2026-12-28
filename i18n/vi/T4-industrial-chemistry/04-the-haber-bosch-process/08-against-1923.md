---
title: Đường cong của bạn và năm 1923
source: content/T4-industrial-chemistry/04-the-haber-bosch-process/08-against-1923.md
source_hash: ea934764
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Một chương trình đã tính các con số của bài thực hành này, và chưa bạn đọc nào làm các phép tính. Các số đo được gõ lại hai lần từ trang giấy năm 1923, cả hai lần đều do một chương trình gõ, và chưa có người nào so chúng với bài báo.

## Câu hỏi

Đường cong của bạn có ít nhất hai chỗ sai. Các nhiệt dung được coi là cố định, và chất khí được coi là lí tưởng. Một bảng số cho thấy cả hai cùng lúc. *Bạn có tách được chúng ra không?*

Hãy đoán trước. Nếu chỗ sai nằm ở $K$ thì phần đo được chia cho phần tính ra sẽ (như nhau ở mọi áp suất, lớn hơn ở áp suất cao). Nếu chỗ sai là đám đông phân tử thì tỉ số ấy sẽ (như nhau ở mọi áp suất, lớn hơn ở áp suất cao).

Hai tập khác cũng dùng bảng này, và chúng hỏi điều khác. Ở @lab:far-one-constant, bạn đi từ các phần trăm đến một hằng số. Ở @lab:sqz-ammonia-1923, bạn ở lại 450 °C và sửa các chất khí. Ở đây bạn lấy *tất cả* các nhiệt độ và tìm quy luật trong phần còn thừa lại.

::: lab lab:hab-against-1923 (Hai mươi bốn điểm và hai chỗ sai) {kind=data data=P2/larson-dodge-1923 materials=none}

Bạn cần một máy tính bỏ túi có $\ln$ và $\mathrm{e}^x$, hoặc tốt hơn là một bảng tính, giấy kẻ ô và một giờ. Không cần chất nào. Cái ống của năm 1923 không phải là thí nghiệm cho nhà ở hay cho trường học.

**Bảng số.** Phần trăm ammonia khi cân bằng. Chất khí có 76,2 phần trăm hydrogen, 23,5 phần trăm nitơ và 0,3 phần trăm argon [@larson1923].

| °C | 10 atm | 30 atm | 50 atm | 100 atm |
| ---: | ---: | ---: | ---: | ---: |
| 375 | 5,25 | 13,35 | 19,44 | 30,95 |
| 400 | 3,85 | 10,09 | 15,11 | 24,91 |
| 425 | 2,80 | 7,59 | 11,71 | 20,23 |
| 450 | 2,04 | 5,80 | 9,17 | 16,35 |
| 475 | 1,61 | 4,53 | 7,13 | 12,98 |
| 500 | 1,20 | 3,48 | 5,58 | 10,40 |

**Phần 1. Đường cong của bạn.**

1. Tính $\ln K$ cho sáu nhiệt độ như trong @ex:hab-one-point: trước là đường thẳng, sau là chỗ uốn cong. Lấy $\Delta H^\circ = -46{\,}110$ J/mol, $\Delta S^\circ = -99{,}4$ J/(K mol) và $\Delta C_p^\circ = -22{,}7$ J/(K mol).
2. Tính $c$ bằng @eq:hab-share cho từng nhiệt độ và từng áp suất. 1 atm là 1,01325 bar.
3. Tính 24 phần ammonia bằng @eq:hab-share-solved.

**Phần 2. Phần còn thừa lại.**

4. *Trừ.* Ghi "đo được trừ tính ra" cho từng điểm. Hiệu số lớn nhất ở đâu?
5. *Chia.* Ghi "đo được chia cho tính ra" cho từng điểm.
6. Vẽ các tỉ số theo áp suất, mỗi nhiệt độ một đường. So hình vẽ với @fig:hab-ideal-and-measured.
7. Ở 10 atm bạn thấy chỗ sai nào? Chỗ sai nào xuất hiện giữa 50 và 100 atm?

**Phần 3. Lượng nhiệt từ cái ống.**

8. Lấy cột 10 atm. Đổi từng phần đo được trở lại thành một hằng số: $K = y/\bigl(0{,}3248\,(1-y)^2\,p/p^\circ\bigr)$, với $y$ là một số từ 0 đến 1.
9. Vẽ $\ln K$ theo chiều lên và $1000/T$ về bên phải, rồi đặt thước dọc theo các điểm. Độ dốc nhân với $-R$ là nhiệt của phản ứng ở giữa khoảng này, cho một mol ammonia (@eq:rfm-straight-line).

:::

## So sánh {#sec:hab-1923-compare}

Hãy tự tính trước.

| °C | $\ln K$ | 10 atm | 30 atm | 50 atm | 100 atm |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 375 | −4,04 | 5,19 | 13,09 | 18,97 | 29,07 |
| 400 | −4,42 | 3,68 | 9,71 | 14,51 | 23,34 |
| 425 | −4,77 | 2,65 | 7,22 | 11,06 | 18,55 |
| 450 | −5,10 | 1,93 | 5,39 | 8,42 | 14,64 |
| 475 | −5,41 | 1,43 | 4,06 | 6,44 | 11,52 |
| 500 | −5,70 | 1,07 | 3,09 | 4,95 | 9,06 |

Chữ số cuối của bạn có thể khác vài đơn vị, vì chúng tôi tính với entropy có thêm một chữ số.

**Các hiệu số** lớn lên theo áp suất, ở hàng nào cũng vậy. Ở 10 atm chúng là 0,1 đến 0,2 phần trăm, còn ở 100 atm là 1,3 đến 1,9. Trông như thể mô hình kém đi mười lần. Nhưng chính phần ammonia cũng đã lớn lên. Lệch 0,2 trong 2 và lệch 2 trong 20 là cùng một chỗ sai. *Phép trừ cho thấy thiếu bao nhiêu. Phép chia cho thấy sai kiểu gì.*

**Các tỉ số.**

| °C | 10 atm | 30 atm | 50 atm | 100 atm |
| ---: | ---: | ---: | ---: | ---: |
| 375 | 1,01 | 1,02 | 1,02 | 1,06 |
| 400 | 1,05 | 1,04 | 1,04 | 1,07 |
| 425 | 1,06 | 1,05 | 1,06 | 1,09 |
| 450 | 1,06 | 1,08 | 1,09 | 1,12 |
| 475 | 1,13 | 1,12 | 1,11 | 1,13 |
| 500 | 1,12 | 1,13 | 1,13 | 1,15 |

**Hãy đọc từ trên xuống.** Ở 10 atm, tỉ số đi từ 1,01 đến 1,12. Khí ở 10 atm gần như lí tưởng, vậy đây là chỗ sai của $K$, và nó lớn lên khi đi xa khỏi 25 °C. Đó là việc mà một $\Delta C_p^\circ$ cố định gây ra. Bạn xuất phát ở 25 °C với những con số đúng ở đó, rồi giữ nguyên một trong số chúng suốt 475 độ, tuy nó thay đổi trên đường đi.

**Hãy đọc theo hàng ngang.** Từ 10 đến 50 atm, các đường lên hoặc xuống không quá 3 phần trăm, và không có quy luật nào chung cho tất cả. Từ 50 đến 100 atm thì đường nào cũng đi lên, 2 đến 4 phần trăm. Một hằng số không làm được điều đó, vì nó không biết gì về áp suất. Đám đông của @sec:hab-crowd bắt đầu ở đây. Vậy là bạn đã tách được hai chỗ sai, bằng một phép chia và một cây bút chì.

**Lượng nhiệt.** Sáu hằng số ở 10 atm là 0,0178; 0,0127; 0,0090; 0,0065; 0,0050 và 0,0037. Giữa điểm đầu và điểm cuối, độ dốc là $(-4{,}03 + 5{,}59)/(1{,}543 - 1{,}293) = 6{,}25$, tính bằng nghìn kelvin. Nhân với $-8{,}314$ thì được $-52$ kJ/mol. Bảng cho 25 °C nói $-46{,}1$. Khi một chương trình đi theo các nhiệt dung [@nistheats2026], chúng đưa con số này đến $-52{,}9$ ở giữa khoảng của chúng ta, còn nếu coi $\Delta C_p^\circ$ là cố định thì đến $-55{,}4$. *Vậy phép phân tích khí và một cái thước cho ta nhiệt của phản ứng, chỉ lệch chừng một kilôjun, mà không ai phải đo chút nhiệt nào.* Chúng còn thấy được rằng $\Delta C_p^\circ$ cố định đã đi quá đà.

**Điều còn thiếu.** Chất khí của năm 1923 không đúng hẳn một phần với ba phần. Điều này thay đổi $K$ chưa đến 1 phần trăm. Và 100 atm chưa phải là một nhà máy. Ở 300 bar, đám đông đáng kể hơn nhiều, và không ai nên kéo dài các đường cong của chúng ta đến đó rồi theo chúng mà đặt mua thép.

**Nếu các con số của bạn lệch xa.** Mọi phần ammonia đều nhỏ quá nhiều: bạn đã dùng $K$ cho hai mol với @eq:hab-share, vốn là của một mol. Phần ammonia ra 0,05 trong khi bảng ghi 5: một bên là một số, bên kia là phần trăm. Mọi tỉ số đều lớn hơn chừng 1 phần trăm: bạn đã coi 1 atm là 1 bar.
