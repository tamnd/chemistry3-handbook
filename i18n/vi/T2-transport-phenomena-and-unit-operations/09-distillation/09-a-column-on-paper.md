---
title: Một cái tháp trên giấy
source: content/T2-transport-phenomena-and-unit-operations/09-distillation/09-a-column-on-paper.md
source_hash: 609376fa
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai chương vừa qua dẫn đến trang này. Bạn nhận bốn câu và một hình vuông trống. Đến cuối, bạn có một cái tháp. *Chưa có người nào làm trang này với cái đồng hồ bên cạnh.* Vì thế chúng tôi không nói được nó mất bao lâu. Nếu bạn làm, bạn là người đầu tiên.

Đây là bài thực hành bằng giấy và bút chì. Không ai đun thứ gì. Hai chất A và B là cặp của cả chương, và ở đây chúng chỉ là những con số.

::: lab lab:dst-a-column-on-paper (Một cái tháp trên một tờ giấy) {kind=activity materials=none}

Bạn cần giấy kẻ ô, bút chì nhọn, thước và máy tính bỏ túi. Trong cuốn sách, bạn chỉ được mở trang này.

**Nhiệm vụ.** Một chất lỏng đang sôi, có lượng A và B bằng nhau, đi vào với 100 mol mỗi phút. Sản phẩm đỉnh phải có 95 phần trăm A, và sản phẩm đáy phải có 5 phần trăm. Trên mỗi bậc, hơi giàu hơn 2,5 lần, hiểu theo nghĩa độ bay hơi tương đối. Muốn đun sôi một mol thì cần 32 kJ, cho cả hai chất.

**Điều ta muốn biết.** Danh sách này không theo thứ tự làm việc.

- Mỗi phút nồi đun cần bao nhiêu nhiệt, và đó là bao nhiêu kilôoát?
- Số bậc ít nhất làm được việc này là bao nhiêu?
- Bao nhiêu mol ra ở đỉnh, và bao nhiêu ra ở đáy?
- Tỉ số hồi lưu nào là quá nhỏ, dù tháp cao đến đâu?
- Tháp chạy với tỉ số gấp rưỡi con số ấy. Nó có bao nhiêu bậc, và nguyên liệu vào ở bậc nào?
- Một mâm làm được 60 phần trăm của một bậc. Bạn đặt mua bao nhiêu mâm?

**Bạn nộp gì.** Một hình vẽ cái tháp với năm dòng của nó, một giản đồ, và sáu con số có đơn vị. Rồi một câu trả lời câu hỏi này: *trong các con số của bạn, số nào bạn phải bỏ tiền ra mua, và số nào là bức tường?*

::: figure fig:dst-milestone-sheet {fig=t2-09-milestone-sheet width=1}
Tờ giấy trống, với hai thang đo và nét chéo nối hai góc. Hãy chép lại với cạnh 20 cm, vì trên hình vuông nhỏ này, các bước ở gần hai góc quá hẹp.
:::

:::

## Dừng lại: kiểm tra {#sec:dst-stop}

Nếu ba góc đầu tiên của bạn trên đường cong không nằm gần $x$ = 0,88; 0,80 và 0,70, hãy tìm lỗi ngay bây giờ. Rất có thể đường trên bắt đầu sai chỗ. Nếu chúng nằm đúng, hãy đi tiếp. Chín góc còn lại bạn phải tự tìm.

## Điểm của bạn {#sec:dst-points}

Chỉ so với @sec:dst-solved khi tờ giấy của bạn đã đầy.

| Phần việc | Điểm |
| --- | ---: |
| hình vẽ cái tháp với năm dòng | 2 |
| đường cong | 2 |
| giới hạn thứ nhất | 3 |
| giới hạn thứ hai | 3 |
| các bước, với góc gọn gàng trên mỗi đường | 4 |
| nhiệt | 2 |
| số mâm | 1 |
| trường hợp thứ hai (@lab:dst-second-pair) | 2 |
| hai câu viết | 1 |

*20 điểm.* Bạn ngồi xuống với một kĩ sư được rồi, và hai người nói cùng một thứ tiếng.

*Từ 15 điểm trở lên.* Hãy xem mình mất điểm ở đâu. Về hai giới hạn, hãy đọc lại @sec:dst-all-back và @sec:dst-least-reflux.

*Từ 10 điểm trở lên.* Các phép cân bằng đã đúng, còn các bước thì chưa. Hãy quay lại @fig:dst-one-corner-one-tray và nói to từng góc là gì.

*Dưới 10 điểm.* Trang này đến quá sớm. Hãy bắt đầu lại với @sec:eqs-steps và với ba tầng đầu tiên. Cái tháp sẽ đợi bạn.

## Trường hợp thứ hai có những con số thật {#sec:dst-second}

Trường hợp thứ nhất chưa ai đo. Hệ số 2,5 ở mỗi bậc là một mô hình. Vậy hãy lấy hai chất lỏng mà Jan von Zawidzki đo năm 1900 ở 85,05 °C: dibromoethane (A) và dibromopropane (B) [@zawidzki1900]. Ở Chương 8 bạn đã tính $\alpha$ từ bảng này (@lab:eqs-zawidzki). Bây giờ bạn xây một cái tháp trên đó. Bạn chỉ dùng các con số của ông, và không ai đụng đến các chất lỏng ấy, vì chúng độc hại.

::: lab lab:dst-second-pair (Vẫn tờ giấy ấy, với các điểm đo được) {kind=data data=zawidzki-1900}

Bạn cần những thứ như lần trước, và một tờ giấy mới. Zawidzki cho phần của dibromopropane, chất *khó* bay hơi hơn. Chúng tôi lấy 100 trừ đi từng con số của ông, để A là chất dễ bay hơi hơn, như ở mọi chỗ trong chương này. Cả bảng nằm trong dữ liệu của sách với tên `table-30`.

| $x_\mathrm{A}$, phần trăm | $y_\mathrm{A}$, phần trăm |
| ---: | ---: |
| 14,04 | 17,55 |
| 19,95 | 25,06 |
| 27,97 | 34,14 |
| 37,97 | 44,65 |
| 47,37 | 54,72 |
| 58,20 | 65,49 |
| 69,52 | 76,04 |
| 77,79 | 81,78 |
| 85,25 | 87,91 |

Nguyên liệu là nửa này nửa kia và đang sôi. Hai sản phẩm phải có 80 và 20 phần trăm. Hãy coi các dòng ở mọi tầng là như nhau.

1. Vẽ các điểm và nối chúng bằng những đoạn thẳng hoặc bằng một đường cong trơn.
2. Đặt thước lên đó và tìm hồi lưu nhỏ nhất.
3. Đếm số bậc ít nhất. Bạn không cần vẽ giản đồ thứ hai cho việc này. Bạn dùng đường nào?
4. Vẽ các đường cho hồi lưu gấp rưỡi con số nhỏ nhất, rồi đếm.
5. Bây giờ làm lại câu 2, 3 và 4 với $\alpha = 1{,}30$ thay cho cái bảng. Hai câu đầu chỉ cần công thức là đủ.

Rồi viết hai câu. Vì sao hai cột số khác nhau? Và ở gần góc của giản đồ, tại 98 phần trăm, bạn tin cột nào?

Bảng này đo ở một *nhiệt độ*. Một cái tháp thật có một áp suất, còn nhiệt độ thì thay đổi từ tầng này sang tầng khác. Vậy đây là một bài tập với số đo thật, không phải một thiết kế.
:::

## Đã giải: trường hợp thứ nhất {#sec:dst-solved}

*Hãy che phần này lại cho đến khi tờ giấy của bạn đã đầy.*

::: figure fig:dst-milestone-solution {fig=t2-09-milestone-solution width=1}
Tờ giấy đã đầy cho trường hợp thứ nhất, với $R = 1{,}65$, mười hai góc và nguyên liệu ở bậc 6. Do tính ra.
:::

*Hai sản phẩm.* Mỗi phút 50 mol ở đỉnh và 50 mol ở đáy.

*Giới hạn thứ nhất.* $\ln 361/\ln 2{,}5 = 6{,}43$ bậc. Trên giấy, đó là bảy góc.

*Giới hạn thứ hai.* $R_\mathrm{min} = (0{,}950 - 0{,}714)/(0{,}714 - 0{,}500) = 1{,}10$.

*Giữa hai giới hạn.* $R = 1{,}65$. Có mười hai góc, tức là 11,7 bậc, và nguyên liệu vào ở bậc số 6. Nếu bạn tìm được 12 góc và nguyên liệu ở bậc 6 thì đúng rồi. Nếu bạn tìm được 11 hoặc 13, hãy nhìn lại các góc gần nguyên liệu.

*Nhiệt.* Mỗi phút $50\times2{,}65 = 132{,}5$ mol hơi lấy 4240 kJ. Đó là 71 kW.

*Số mâm.* $10{,}7/0{,}60 = 17{,}8$, vậy là 18, và nồi đun tính riêng. Nếu bạn ra 20, bạn đã quên rằng nồi đun là một trong các bậc.

*Câu viết.* Đại khái như thế này: "Tôi mua mâm và mua nhiệt, và tôi có thể lấy thứ này nhiều lên và thứ kia ít đi. 6,4 bậc và hồi lưu 1,10 là hai bức tường, vì chúng đến từ đường cong và từ điều khách hàng muốn." Ở bức tường thứ hai, nhiệt sẽ là $50\times2{,}10\times32 = 3360$ kJ mỗi phút, với một cái tháp cao vô tận. Vậy ngay ở đó hoá đơn cũng không nhỏ. Chương 12 hỏi hoá đơn thấp nhất trong mọi hoá đơn là bao nhiêu.

## Đã giải: trường hợp thứ hai {#sec:dst-solved-second}

| | từ $\alpha = 1{,}30$ | từ các điểm đo được |
| --- | ---: | ---: |
| số bậc ít nhất | 10,6 | 9,6 |
| hồi lưu nhỏ nhất | 3,60 | 3,09 |
| số bậc khi hồi lưu gấp rưỡi con số nhỏ nhất | 18,4 | 17,0 |

Các số này được tính với những đoạn thẳng nối mọi điểm của `table-30`. Với chín hàng in ở trên thì cột cuối là 9,5; 3,09 và 16,7. Trên giấy của bạn, các số ở cột cuối có thể lệch nửa bậc. Đó không phải là lỗi.

*Vì sao chúng khác nhau?* Ở giữa bảng, $\alpha$ khoảng 1,33 chứ không phải 1,30. Nhìn thì chẳng đáng gì. Nhưng một bậc làm được $\ln\alpha$, và $\ln1{,}33$ lớn hơn $\ln1{,}30$ đến 9 phần trăm. *Với những cặp gần giống nhau, mỗi 0,01 của $\alpha$ đều quan trọng.*

*Ở gần góc bạn tin cột nào?* Chưa nhìn lại lần thứ hai thì không tin cột nào cả. Ở gần góc, $\alpha$ đo được tụt xuống 0,34, vì ở đó ta chia cho một phần rất nhỏ (@sec:eqs-zaw-answers). Con số tròn thì chẳng biết gì về hai chất lỏng. Nhưng với hai chất lỏng giống nhau đến thế, ở đó nó là phỏng đoán tốt hơn.

::: check chk:dst-milestone
Hãy so tờ giấy của bạn với hai lời giải. Con số nào của bạn lệch xa nhất, và vì sao?
:::
