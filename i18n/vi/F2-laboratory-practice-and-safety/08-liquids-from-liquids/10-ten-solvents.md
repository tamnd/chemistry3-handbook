---
title: Mười dung môi và một thìa muối
source: content/F2-laboratory-practice-and-safety/08-liquids-from-liquids/10-ten-solvents.md
source_hash: c78c5eaf
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần một cây bút chì và trang này, hoặc một bảng tính. Chưa có người nào làm thử trang này. Không ai mở một cái chai nào: mười dung môi chỉ là mười hàng số.

::: lab lab:dis-solvents (Mười dung môi và một thìa muối) {kind=data level=upper data=solvent-table}

**Câu hỏi.** "Muối lúc nào cũng giúp hai lớp tách ra." Điều đó có đúng với mọi dung môi không? Và trong số ấy có dung môi nào mà muối làm đảo thứ tự hai lớp không?

| Dung môi | g/mL | Trộn lẫn với nước? | Dung môi | g/mL | Trộn lẫn với nước? |
| ------------ | ------ | ------- | ------------ | ------ | ------- |
| acetone | 0,785 | có | ethyl acetate | 0,900 | không |
| anisole | 0,996 | không | hexane | 0,659 | không |
| chlorobenzene | 1,106 | không | methanol | 0,791 | có |
| dichloromethane | 1,326 | không | toluene | 0,867 | không |
| diethyl ether | 0,713 | không | ethanol | 0,789 | có |

Mọi giá trị là ở một nhiệt độ giữa 18 và 20 °C [@pubchem2026]. Tệp `extract/layers.csv` trong `data/F2/solvent-table/` có đủ chúng. Với nước muối, chúng tôi lấy một bảng các thể tích đã đo [@rogers1982, Table A-4], ở 20 °C:

| Muối trong 100 g nước, g | 0 | 5,8 | 11,7 | 17,5 | 23,4 | 29,2 |
| --- | --- | --- | --- | --- | --- | --- |
| Khối lượng riêng, g/mL | 0,998 | 1,038 | 1,074 | 1,108 | 1,139 | 1,169 |

**Việc của bạn.**

1. Với mỗi dung môi, trước khi tính hãy viết ra: không tạo lớp, ở trên, hay ở dưới.
2. Tính hiệu giữa khối lượng riêng của nước và của dung môi. Xếp bảy dung môi có tạo lớp theo thứ tự từ hiệu lớn nhất đến nhỏ nhất, không kể dấu. Dung môi nào sẽ cần nhiều thời gian nhất để tách ra?
3. Bây giờ nước chứa 29,2 g muối trong 100 g. Hãy tính lại bảy hiệu ấy. Với dung môi nào thì muối giúp được, với dung môi nào thì muối làm hại, và với dung môi nào thì hai lớp đổi chỗ?
4. Với bao nhiêu muối thì lớp ấy đổi chỗ? Ở độ đặc đó, bạn sẽ thấy gì trong phễu?
5. Một nhà hoá học làm việc với chlorobenzene và có hai mảnh giấy ghi của một đồng nghiệp. Một mảnh viết "sản phẩm ở dưới", mảnh kia viết "rửa bằng nước muối đặc, rồi giữ lớp dưới". Chuyện gì sẽ sai?
6. Hãy viết một quy tắc trong một câu, đúng cho cả bảy dung môi.

:::

## So sánh

Hãy tự làm trước đã.

| Dung môi | Nước trừ dung môi | Với 29,2 g muối | Muối |
| --- | --- | --- | --- |
| hexane | +0,339 | +0,510 | giúp |
| dichloromethane | −0,328 | −0,157 | làm hại |
| diethyl ether | +0,285 | +0,456 | giúp |
| toluene | +0,131 | +0,302 | giúp |
| chlorobenzene | −0,108 | +0,063 | đảo thứ tự |
| ethyl acetate | +0,098 | +0,269 | giúp |
| anisole | +0,002 | +0,173 | giúp, và phải có nó |

- **Ba dung môi không tạo lớp.** Acetone, ethanol và methanol trộn lẫn với nước thường theo mọi tỉ lệ. Khối lượng riêng của chúng không cho bạn biết gì về một lớp nào, vì chẳng có lớp nào.
- **Dung môi chậm** là anisole. Hai chất lỏng hơn kém nhau chưa đến 3 mg trong một mililít, và hầu như không có gì đẩy một giọt lên hay xuống. Có muối thì hiệu ấy lớn gấp khoảng 70 lần. @fig:dis-lab-solvents cho thấy vạch của nước chuyển động ra sao giữa các dung môi.

::: figure fig:dis-lab-solvents {fig=f2-08-lab-solvents width=1}
Bảy dung môi có tạo lớp, và khối lượng riêng của nước khi có càng lúc càng nhiều muối. Dung môi nào đứng bên trái đường của nước thì nổi trên nước. Đường ấy đi qua chlorobenzene.
:::

- **Dung môi đổi chỗ** là chlorobenzene. Đường của nó cắt đường của nước ở khoảng 17 g muối trong 100 g nước. Ở độ đặc này, không có gì đẩy các giọt nữa cả. Phễu cứ đục, dù cả hai chất lỏng đều sạch và không ai lắc quá mạnh.
- **Hai mảnh giấy.** Với nước thường, chlorobenzene ở dưới; với nước muối đặc, nó ở trên. Nhà hoá học làm theo cả hai mảnh giấy thì giữ nước muối và cho đi mất sản phẩm. Mảnh nào cũng đúng vào cái ngày nó được viết ra. Điều còn thiếu là điều mà @sec:dis-keep-both đòi hỏi: cả hai lớp ở lại cho đến cuối, và một giọt nước cho biết lớp nào là lớp nào.
- **Quy tắc.** Muối làm cho nước có khối lượng riêng lớn hơn, nên nó giúp mọi lớp nổi và làm hại mọi lớp chìm. Chữ "lúc nào cũng" là một quy tắc về những dung môi mà phần lớn mọi người dùng.

**Bạn kết luận được gì?** Sáu trong bảy dung môi giữ nguyên chỗ của mình, và chính đó là cái nguy hiểm của dung môi thứ bảy. Một quy tắc đúng trong sáu trường hợp thì người ta học thuộc, và đến ngày nó sai thì chẳng ai kiểm tra.

**Thay đổi một điều.** Một chất lỏng ấm lên thì khối lượng riêng của nó giảm đi. Giả sử mỗi độ làm anisole giảm 0,0009 g/mL, như nhiều chất lỏng cùng loại, còn nước thì gần như giữ nguyên. Ở khoảng nhiệt độ nào thì hai chất đổi chỗ? Với bốn chữ số trong tệp, 0,9956 cho anisole ở 18 °C và 0,9982 cho nước, chúng tôi được khoảng 15 °C. Vậy vào một buổi sáng lạnh, cái phễu lộn ngược.
