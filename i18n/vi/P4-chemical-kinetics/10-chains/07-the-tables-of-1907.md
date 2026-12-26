---
title: Những bảng số năm 1907
source: content/P4-chemical-kinetics/10-chains/07-the-tables-of-1907.md
source_hash: 2269d038
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một thí nghiệm trên giấy.** Bạn cần các bảng của chương này và một bảng tính, hoặc một máy tính cầm tay và chút kiên nhẫn. Một chương trình đã gõ các con số từ ảnh chụp những trang in. Một lần gõ thứ hai, cũng do một chương trình, trùng với nó. Chưa có người nào so chúng với bài báo.

## Câu hỏi

Bây giờ bạn đã biết bánh xe. Bodenstein và Lind thì chưa. Không có nó, các con số của họ đưa ta đi được bao xa? Phần nào của định luật là phần chúng buộc bạn phải nhận, và phần nào là phần phải có người đoán ra?

::: lab lab:whl-the-tables-of-1907 (Từ một bảng số đến một bánh xe) {kind=data data=bodenstein-lind-1907}

Đừng điều chế chất này. Bromine và hydrogen bromide gây bỏng da và phổi, còn hydrogen cháy trong không khí. Mọi việc ở đây đều làm với các con số.

**Các điểm đầu.** Mọi lần chạy đều ở 301,3 °C. Các cột $a$ và $b$ là hydrogen và bromine lúc đầu, tính bằng mol trong 22,42 L. Sau thời gian $t$, phần $x$ của mỗi chất đã phản ứng.

| Dãy | $a$ | $b$ | $t$, min | $x$ |
| --- | --- | --- | --- | --- |
| 1 | 0,5637 | 0,2947 | 14,5 | 0,0669 |
| 2 | 0,2881 | 0,1517 | 19,5 | 0,0322 |
| 3 | 0,3103 | 0,5064 | 15 | 0,0492 |
| 4 | 0,1552 | 0,2554 | 15 | 0,0190 |
| 11 | 0,9000 | 0,9000 | 25 | 0,2728 |
| 12 | 0,6750 | 0,6750 | 15 | 0,1228 |
| 13 | 0,4500 | 0,4500 | 15 | 0,0670 |
| 14 | 0,2400 | 0,2400 | 20 | 0,0352 |

**Hai dãy đầy đủ.** Dãy 1 có ít bromine và dãy 3 có nhiều.

| Dãy 1: $t$, min | $x$ | Dãy 3: $t$, min | $x$ |
| --- | --- | --- | --- |
| 14,5 | 0,0669 | 15 | 0,0492 |
| 24,5 | 0,0985 | 35 | 0,1031 |
| 34,5 | 0,1262 | 55 | 0,1406 |
| 49,5 | 0,1644 | 80 | 0,1752 |
| 79,5 | 0,2093 | 102 | 0,1963 |
| 99,5 | 0,2306 | 125 | 0,2179 |
| 124,5 | 0,2502 | 155 | 0,2360 |
| 149,5 | 0,2619 | 196 | 0,2533 |

**Bốn nhiệt độ.** Hằng số của bài báo là 0,0856 ở 301,3 °C; 0,0159 ở 277,5 °C; 0,00260 ở 251,4 °C và 0,000324 ở 225,7 °C. Hãy chia cho 5 để có hằng số của ta.

**Việc của bạn.**

1. **Hai bậc.** Với mỗi điểm đầu, hãy lấy tốc độ trung bình $x/t$, và các lượng trung bình $a - x/2$ và $b - x/2$. Dãy 1 và dãy 4 có lượng bromine gần như bằng nhau. Chúng nói gì về hydrogen? Sau đó chia mỗi tốc độ cho lượng hydrogen của nó và tìm bậc theo bromine từ cả tám dãy.
2. **Cái phanh.** Hãy nhìn lại năm lần chạy có bromide lúc đầu (@ex:whl-brake). Hai lần chạy nào cho bạn biết có thể tin một hiệu số đến mức nào?
3. **Ai nới lỏng nó?** Trong dãy 1 và trong dãy 3, hãy lấy độ dốc của đoạn cuối, giữa hai số đọc cuối cùng. Chia nó cho $k(a-x)(b-x)^{1/2}$ với $k$ = 0,0171 và $x$ trung bình của đoạn ấy. Trong mỗi trường hợp có bao nhiêu bromide, và còn lại bao nhiêu phần của tốc độ khi không có phanh?
4. **Định luật từ bánh xe.** Hãy gấp sách lại, viết ra năm giai đoạn, và suy ra định luật. So với @fig:whl-lines.
5. **Tám điểm.** Hãy để định luật đi tới từ $x = 0$ bằng những bước nửa phút, với công thức ở dưới. Bạn cách các số đọc của dãy 1 bao xa? Làm lại một lần nữa khi không có phanh.
6. **Nhiệt trong hằng số.** Hãy vẽ $\ln k$ theo $1/T$ cho bốn nhiệt độ và tìm $E_\mathrm{a}$. Nó là tổng của những độ cao nào?
7. **Giới hạn.** Hãy viết hai câu. Các con số này cho thấy điều gì, và không cho thấy điều gì?

:::

## Công thức cho các bước {#sec:whl-step-formula}

Định luật theo đơn vị của bảng, với $x$ thay cho ba nồng độ, là
$$ \frac{\mathrm{d}x}{\mathrm{d}t} = \frac{k\,(a - x)(b - x)^{1/2}}{1 + \dfrac{x}{5(b - x)}}, \qquad k = \frac{\qty{0.0856}{}}{5} = \qty{0.0171}{}. $$ {#eq:whl-in-x}
Ở đây có số 5 chứ không có số 10, vì mỗi $x$ cho *hai* phân tử bromide. Với một bước thời gian nhỏ $h$, $x$ mới bằng $x$ cũ cộng $h$ nhân với vế phải. Trong một bảng tính, đó là một dòng, chép lại 299 lần.

Hãy thử dòng đầu tiên. Với dãy 1, vế phải ở $x = 0$ là $0{,}0171 \times 0{,}5637 \times \sqrt{0{,}2947}$ = 0,00524 mỗi phút. Vậy sau nửa phút, $x$ = 0,0026.

## So sánh

Hãy tự làm phần của bạn trước. Đây là các con số của chúng tôi.

- **Hai bậc.** Tốc độ trung bình là 0,00461 mỗi phút ở dãy 1 và 0,00127 ở dãy 4, còn hydrogen là 0,530 và 0,146. Tốc độ cho mỗi đơn vị hydrogen ở cả hai dãy đều là 0,0087. Vậy bậc theo hydrogen là một. Theo bromine, tám điểm đầu cho độ dốc 0,49.
- **Cái phanh.** Lần chạy 1 và 2 khác nhau 0,0003. Thay đổi nhỏ nhất mà bromide gây ra là 0,013, gấp bốn mươi lần.
- **Ai nới lỏng nó?** Ở cuối dãy 1, bromide là 0,51 đơn vị, và còn lại 45 phần trăm của tốc độ khi không có phanh. Ở cuối dãy 3, bromide gần như bằng thế, 0,49, và còn lại 73 phần trăm. Vậy lượng bromide không quyết định. Lượng bromine còn lại là 0,039 trong trường hợp thứ nhất và 0,262 trong trường hợp thứ hai. *Nhiều bromine, phanh yếu.*
- **Tám điểm.** Với các bước nửa phút, bạn được 0,0657; 0,1008; 0,1297; 0,1640; 0,2103; 0,2303; 0,2478 và 0,2597. Khoảng cách lớn nhất đến các số đọc là 0,0035. Với các bước nhỏ hơn, nó là 0,0030. Không có phanh thì điểm cuối là 0,289 (@fig:whl-data-lab-series).
- **Nhiệt trong hằng số.** 175 kJ/mol, với độ không đảm bảo đo là 2 do độ phân tán quanh đường thẳng. Nó là một nửa liên kết của bromine cộng với rào năng lượng của nửa đầu vòng quay (@ex:whl-the-constant-175).

::: figure fig:whl-data-lab-series {fig=p4-10-data-lab-series width=1}
Hai dãy với định luật của chúng. Bên trái, dãy 1 có ít bromine: đường gạch không có phanh chạy xa khỏi các điểm. Bên phải, dãy 3 có nhiều bromine: hai đường ở gần nhau hơn. Các điểm: [@bodenstein1907], Bảng 8.
:::

::: pitfall pit:whl-table-that-fits-less (Một bảng khớp kém hơn)
Hãy đặt năm lần chạy của @fig:whl-opening vào định luật. Cả hai khí bắt đầu ở 0,450 theo đơn vị của bài báo, và bromide của ba lần cuối là 0,920; 1,250 và 1,692. Hãy lấy $k$ cho 0,1192 khi không có bromide, và đọc cột của bài báo là số phân tử. Khi ấy định luật cho 0,1016; 0,0966 và 0,0906 ở ba lần cuối, còn bài báo có 0,1068; 0,0916 và 0,0806. Nếu đọc là số cặp thì nó cho 0,0888; 0,0815 và 0,0736. *Cả hai cách đọc đều không khớp.* Trang báo không nói cách nào là đúng ý, và nó không cho nhiệt độ của những lần chạy này. Vậy chỉ nên dùng bảng này để biết chiều. Nếu chỉ thấy các dãy tốt, bạn sẽ nghĩ rằng định luật tốt hơn sự thật.
:::

Còn một chỗ nữa mà bài báo không trùng với chính nó. Với dãy 14, một bảng in 0,2250 cho cả hai khí và một bảng khác in 0,2400. Với 0,2400, các hằng số của bài báo ra đúng như đã in, còn với 0,2250 thì không. Vì vậy chúng tôi lấy 0,2400. Bạn chỉ tìm được một chỗ sơ suất như thế khi người ta in các số đọc chứ không chỉ in kết quả.

**Các số liệu loại bỏ điều gì.** Một tốc độ tỉ lệ với $[\mathrm{H_2}][\mathrm{Br_2}]$. Hằng số tốt nhất để lại một khoảng cách điển hình 0,021 trên cả 64 số đọc, gấp tám lần khoảng cách của định luật. Một cái phanh so bromide với *hydrogen* để lại 0,006, gấp đôi của định luật.

**Chúng không nói được điều gì.** Các giai đoạn. Hai tác giả đã tìm lí do của cái phanh, và họ nói thẳng rằng họ không tìm thấy. Bánh xe đến vào năm 1919, từ những người khác. Và ngay cả bây giờ, các con số của trang này cũng không loại được một danh sách giai đoạn khác cho cùng định luật ấy. Muốn thế thì phải có người đổi câu hỏi và cầm lấy một cái đèn (@sec:whl-the-test).
