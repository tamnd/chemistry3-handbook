---
title: Mười dung môi và một cái bếp
source: content/F2-laboratory-practice-and-safety/06-heat-cold-and-stirring/08-ten-solvents-and-a-plate.md
source_hash: 13e32b28
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần một máy tính có phần mềm bảng tính, hoặc một tờ giấy kẻ ô, và không cần chất nào cả. Chưa có người nào làm thử trang này. Các con số ở phần "So sánh" là do một chương trình tính ra.

## Câu hỏi

Một cái bếp điện ở 200 °C. Trong tủ có mười cái chai, và chai nào cũng có một điểm chớp cháy trên phiếu an toàn. Với bao nhiêu chai trong số mười chai ấy thì bếp quá nóng? Và đó có phải là câu hỏi đúng không?

::: lab lab:bat-ten-solvents (Mười dung môi và một cái bếp) {kind=data data=solvent-table}

**Lấy bảng số.** Đó là tệp `data/F2/solvent-table/extract/solvents.csv` trong thư mục của bộ sách này. Tệp có mười dung môi, với các giá trị lấy từ trang của chúng trong PubChem [@pubchem2026]. Phần lớn giá trị đến từ các phiếu an toàn của hai tổ chức thuộc Liên Hợp Quốc. Tệp có nhiều cột hơn những gì bạn thấy ở đây, trong đó có giá trị thứ hai cho nhiệt độ mà hơi tự bốc cháy, lấy từ một bộ dữ liệu khác.

| Dung môi | Sôi ở, °C | Điểm chớp cháy, °C | Tự bốc cháy ở, °C | Áp suất hơi ở 20 °C, kPa |
| --- | --- | --- | --- | --- |
| diethyl ether | 35 | −45 | 160 đến 180 | 58,6 |
| dichloromethane | 40 | không có số | 605 | 47,4 |
| acetone | 56 | −18 | 465 | 24 |
| methanol | 65 | 9 | 440 | 12,9 |
| hexane | 69 | −22 | 225 | 17 |
| ethyl acetate | 77 | −4 | 427 | 10 |
| ethanol | 78 | 12 | 400 | 5,8 |
| cyclohexane | 81 | −18 | 260 | 10,3 |
| 2-propanol | 83 | 11,7 | 456 | 4,4 |
| toluene | 111 | 4 | 480 | 3,8 ở 25 °C |

Hãy ghi hai điều bạn đoán. Trong mười chất, ______ chất có điểm chớp cháy dưới 200 °C. Hơi của ______ chất có thể tự bốc cháy khi gặp một cái bếp 200 °C.

**Việc của bạn.**

1. **Lần đếm thứ nhất.** Với bao nhiêu chất trong mười chất thì cái bếp 200 °C nóng hơn điểm chớp cháy? Rồi đếm cho một cái bếp 60 °C, và cho một mặt bàn 20 °C không có bếp nào. Bạn nhận thấy điều gì?
2. **Lần đếm thứ hai.** Với bao nhiêu chất thì bếp nóng hơn nhiệt độ mà hơi tự bốc cháy? Hãy đếm cho 200 °C, 350 °C và 550 °C, cái bếp nóng nhất của @sec:bat-sensor. Chỗ nào tệp có hai giá trị thì lấy giá trị thấp hơn.
3. **Cái bể.** Chất nào trong mười chất cũng phải sôi hồi lưu, trong một kế hoạch trên giấy. Cho bể nóng hơn điểm sôi 20 °C. Con số này là do chúng tôi chọn cho bài tập. Với mỗi chất thì bể nóng đến đâu? Với chất nào thì nước là đủ, nếu bể nước được phép lên đến 95 °C?
4. **Không khí.** Chia áp suất hơi cho 101,3 kPa. Đó là phần của hơi trong không khí đã đứng trên chất lỏng trong một cái chai đóng kín ở 20 °C. Hãy xếp mười chất theo con số này, rồi so với thứ tự của điểm sôi.
5. **Ống sinh hàn.** Trong @ex:bat-condenser, 94 W làm 25 mL nước sôi thành hơi trong mười phút. Hãy dùng nhiệt hoá hơi, khối lượng mol và khối lượng riêng để tính xem cũng 94 W ấy làm bao nhiêu mililít của mỗi dung môi bay lên.

:::

## So sánh

Hãy tự đếm xong phần của bạn trước.

**Lần đếm thứ nhất.** Chín trong mười chất có điểm chớp cháy, và bếp 200 °C nóng hơn cả chín điểm ấy. Bếp 60 °C cũng thế. Mặt bàn cũng thế: cả chín điểm chớp cháy đều dưới 20 °C. Đếm như vậy là đúng, mà không giúp bạn chọn được cái bếp nào. Điểm chớp cháy thấp hơn nhiệt độ phòng thì nói rằng *ngay bây giờ* trên mặt chất lỏng để hở đã có đủ hơi, và tia lửa nào cũng đủ sức.

**Lần đếm thứ hai.** Ở đây các bếp khác nhau. Ở 200 °C có một chất, diethyl ether. Ở 350 °C có ba chất, thêm hexane và cyclohexane. Ở 550 °C có chín chất, và theo một trong hai nguồn thì dichloromethane chỉ còn cách 6 độ. @fig:bat-count-against-plate có đủ các bậc ở giữa. Vậy cột thứ hai trả lời câu hỏi về cái bếp, còn cột thứ nhất trả lời câu hỏi về tia lửa. Nhà hoá học cần cả hai.

::: figure fig:bat-count-against-plate {fig=f2-06-count-against-plate width=0.92}
Lần đếm thứ hai cho mọi nhiệt độ, với giá trị thấp hơn trong hai giá trị của mỗi dung môi. Bậc thấp nhất ở 160 °C, cao hơn một bể nước rất nhiều. Cái bếp điện đặt dưới bể cũng là một mặt nóng, và nó cũng phải tính.
:::

Bạn có thấy hai nguồn cách nhau bao xa không? Với 2-propanol, trên phiếu là 456 °C, còn trong bộ dữ liệu kia là 399 °C. Với ethanol là 400 °C và 363 °C. Không ai nên lập kế hoạch với con số cao hơn, và cũng không ai nên đến gần con số thấp hơn.

**Chỗ để trống.** Phiếu của dichloromethane không có điểm chớp cháy. Nếu bạn đọc điều đó là "không cháy được" thì hãy nhìn sang cột kế bên: cả hai nguồn đều có một nhiệt độ mà hơi của nó bắt cháy. Một chỗ không có số là một câu hỏi, không phải một câu trả lời. Bạn đã gặp chuyện như thế với từ "none" trong @lab:lbl-registry-count.

**Cái bể.** Nước đủ cho năm chất: ether (55 °C), dichloromethane (60 °C), acetone (76 °C), methanol (85 °C) và hexane (89 °C). Với ethyl acetate, ethanol, cyclohexane và 2-propanol thì bể phải ở giữa 97 và 103 °C, quá sức của nước vài độ. Toluene cần 131 °C. Với những chất này thì dùng bể dầu hoặc khối kim loại. Và trong mười cái bể, không bể nào đến gần nhiệt độ mà hơi tự bốc cháy. Ether là chất gần nhất, mà vẫn còn cách hơn 100 độ. Người ta dùng bể chính là vì thế.

**Không khí.** Phần của hơi đi từ 58 phần trăm với ether xuống khoảng 4 phần trăm với 2-propanol và toluene. Thứ tự gần giống thứ tự của điểm sôi: chất nào sôi sớm thì khi còn nguội đã có nhiều hơi. Cũng có ngoại lệ. Methanol sôi ở nhiệt độ thấp hơn hexane mà ở 20 °C lại có ít hơi hơn.

**Ống sinh hàn.** Đây là lần đếm có điều bất ngờ.

| Dung môi | mL trong mười phút với 94 W |
| --- | --- |
| nước | 25 |
| methanol | 61 |
| ethanol | 78 |
| 2-propanol | 96 |
| dichloromethane | 125 |
| acetone | 134 |
| ethyl acetate | 155 |
| toluene | 159 |
| cyclohexane | 186 |
| diethyl ether | 210 |
| hexane | 233 |

Cùng một lượng nhiệt, hexane bay lên nhiều gấp chín lần nước (@fig:bat-same-heat-more-vapour). Phần nhiệt mà ống sinh hàn phải lấy đi thì chất nào cũng như nhau, 94 W. Nhưng nếu một chỗ nối bị hở thì hexane rò ra nhiều gấp chín lần. Và một bình hexane bị bỏ quên thì cạn khô trong một phần chín thời gian. Các giá trị nhiệt ở đây là của 25 °C hoặc 30 °C, không phải của điểm sôi, nên con số thật lớn hơn một chút.

::: figure fig:bat-same-heat-more-vapour {fig=f2-06-same-heat-more-vapour width=1}
Cái bảng vẽ thành các thanh. Cả mười một hàng đều dùng cùng một lượng nhiệt.
:::

## Thay đổi một điều

Hãy tự chọn giới hạn. Ở New York, bài học là giữ ít nhất 50 °C giữa bể và điểm chớp cháy của *dầu* (@sec:bat-sensor). Hãy đòi đúng 50 °C ấy giữa mặt nóng nhất trong phòng và nhiệt độ thấp nhất mà hơi tự bốc cháy. Với mỗi chất trong mười chất, mặt ấy được phép nóng đến đâu? Chất nào thì bạn không bao giờ để trong một căn phòng có bếp điện?
