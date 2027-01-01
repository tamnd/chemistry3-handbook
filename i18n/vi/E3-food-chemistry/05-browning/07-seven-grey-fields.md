---
title: Bảy ô xám
source: content/E3-food-chemistry/05-browning/07-seven-grey-fields.md
source_hash: 941d78f0
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Một tác nhân AI đã viết bài thực hành này. Các lát bánh do một chương trình vẽ ra từ một mô hình, và không có gì được nướng cả. Chưa có bạn đọc nào làm bài này cho chúng tôi.

## Câu hỏi {#sec:mad-paper-lab}

*Làm sao lấy được hệ số cho mười độ từ các màu?* Bạn không có dụng cụ đo và không có đơn vị nào cho màu nâu. Bạn có đôi mắt, và một cái thang mà bạn đặt được bên cạnh vật cần xem. Những người kiểm tra sơn, que thử nước tiểu và nước bể bơi cũng làm việc theo cách ấy.

::: figure fig:mad-grey-fields {fig=e3-05-lab-seven-grey-fields width=1}
*Ở trên:* cái thang, bảy ô xám từ 0 đến 6. *Ở dưới:* mười hai lát bánh vẽ ở ba nhiệt độ. Số dưới mỗi lát là thời gian của nó, tính bằng phút. Tất cả đến từ một mô hình có một năng lượng hoạt hoá duy nhất.
:::

::: lab lab:mad-brown-on-paper (Bảy ô xám) {kind=activity materials=none}

Bạn cần một cây bút chì, một cái thước, một tờ giấy và đủ ánh sáng. Công việc mất khoảng 40 phút. Mọi thứ nằm trên trang này, và không cần thức ăn nào.

1. **Đoán.** Nhìn ba hàng trong chốc lát. Mỗi hàng nhanh hơn hàng ở trên nó bao nhiêu lần? Hãy viết ra một con số.
2. **So.** So từng lát của @fig:mad-grey-fields với cái thang. Viết ra ô hợp nhất. Được phép dùng nửa bậc. Có một mẹo giúp bạn: cắt hai lỗ nhỏ trên một dải giấy trắng, để bạn chỉ thấy một lát và một ô, không thấy gì khác.
3. **Làm lại.** Làm hàng thứ nhất thêm một lần nữa mà không nhìn các số lần đầu. Hai lần cách nhau bao xa? Đó là độ nghi ngờ của mắt bạn.
4. **Vẽ.** Vẽ một đồ thị cho mỗi nhiệt độ: thời gian sang phải, độ nâu lên trên. Kẻ một nét trơn qua các điểm. Nó bắt đầu ngay, hay nó đợi?
5. **Đọc.** Kẻ một nét nằm ngang ở độ nâu 3. Mỗi đồ thị cắt nét ấy ở đâu? Đó là ba khoảng *thời gian để đến cùng một độ nâu*.
6. **Tính.** Chia các thời gian: 130 °C cho 140 °C, và 140 °C cho 150 °C. Tính năng lượng hoạt hoá từ mỗi thương bằng @law:mad-ten-degrees.
7. **Hỏi.** Ở độ nâu 2, bạn có được cùng hệ số ấy không? Hãy thử.

:::

## Mô hình nói gì

Chương trình vẽ các lát bánh biết câu trả lời. Đừng đọc tiếp khi bạn chưa có các số của mình.

| Nhiệt độ (°C) | Độ nâu của bốn lát | Thời gian đến độ nâu 3 (phút) |
| ---: | :---: | ---: |
| 130 | 0,5; 1,4; 2,5; 3,6 | 35,0 |
| 140 | 0,5; 1,5; 2,7; 3,9 | 16,4 |
| 150 | 0,7; 2,1; 3,5; 5,0 | 8,0 |

Các thương là $35{,}0/16{,}4 = 2{,}13$ và $16{,}4/8{,}0 = 2{,}05$. Mô hình có năng lượng hoạt hoá 105 kJ/mol. Từ thương thứ nhất, bạn được
$$E_\mathrm{a} = \frac{\qty{8.314}{} \times \qty{403.15}{} \times \qty{413.15}{} \times \ln \qty{2.13}{}}{10}\ \mathrm{J/mol} = 105\ \mathrm{kJ/mol}.$$

*Mắt nhìn tốt được đến đâu?* Giả sử ở 130 °C bạn lệch nửa ô. Ở đó độ nâu tăng khoảng 0,11 ô mỗi phút, nên thời gian lệch 4,5 phút, tức là 13 phần trăm. Với thương của hai hàng cạnh nhau, điều này làm năng lượng lệch khoảng 17 phần trăm. Bây giờ hãy dùng hàng đầu và hàng cuối cùng nhau. Bước là 20 độ chứ không phải 10, và cùng một chỗ lệch ấy chỉ gây ra một nửa sai số. *Vậy hãy đo trên một khoảng rộng.* Việc ấy không tốn gì và có ích hơn đôi mắt tinh.

**Những điều bài thực hành không nói.** Những lát bánh thật không đến từ một mô hình có một năng lượng. Chúng khô ở rìa, chúng nở lên, và ánh sáng trên chúng không bao giờ đều. Và một ô xám che mất sự khác nhau giữa nâu vàng và nâu đỏ.

**Thay đổi một điều.** Đặt một tờ giấy vàng quanh một ô xám, rồi một tờ giấy đen. Ô ấy trông có như nhau không? Người làm nghề so màu dùng những bức tường màu xám.
